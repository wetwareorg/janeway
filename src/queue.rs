//! Edges between observers, outside the git/1 core: `join` merges independently observed
//! protocol 3 runs of one SRC, and the bit/1 queue admits a run only with a fresh Hashcash stamp
//! over its trace root (scope `janeway.submit`). Stamps never enter a trace graph.

use crate::bit1;
use crate::git1::{self, Graph};
use crate::rule::{self, Outcome};
use anyhow::{Context, Result, bail};
use serde_json::{Value, json};
use std::collections::{BTreeMap, BTreeSet};
use std::path::Path;

pub const SCOPE: &str = "janeway.submit";

/// One observer's audited run: its trace graph and, per claim canon, (well formed, falsifiable,
/// attack outcomes, formula outcomes).
type Claims = BTreeMap<String, (bool, bool, Vec<Outcome>, Vec<Outcome>)>;

fn observe(dir: &Path) -> Result<(String, Graph, Claims)> {
    crate::pipeline::audit(dir).with_context(|| format!("{} does not audit", dir.display()))?;
    let text = std::fs::read_to_string(dir.join("trace.txt"))?;
    let (g, ev) = crate::trace::parse_git1(&text)
        .with_context(|| format!("{} is not a protocol 3 trace", dir.display()))?;
    let s = |v: &Value, k: &str| v[k].as_str().unwrap_or("").to_string();
    let canon: BTreeMap<String, String> = ev
        .iter()
        .filter(|e| e["e"] == "claim")
        .map(|e| (s(e, "id"), s(e, "canon")))
        .collect();
    let kind: BTreeMap<String, String> = ev
        .iter()
        .filter(|e| e["e"] == "check")
        .map(|e| (s(e, "id"), s(e, "kind")))
        .collect();
    let mut claims = Claims::new();
    for e in &ev {
        let c = canon.get(&s(e, "claim")).or(canon.get(&s(e, "id")));
        let Some(c) = c.filter(|c| !c.is_empty()) else {
            continue;
        };
        let entry = claims
            .entry(c.clone())
            .or_insert((true, false, vec![], vec![]));
        match e["e"].as_str() {
            Some("critique") => entry.1 |= e["falsifiable"] == true,
            Some("outcome") => {
                let o = Outcome::parse(&s(e, "outcome")).context("unknown outcome")?;
                if kind.get(&s(e, "check")).map(String::as_str) == Some("formula") {
                    entry.3.push(o);
                } else {
                    entry.2.push(o);
                }
            }
            _ => {}
        }
    }
    Ok((s(&ev[0], "src"), g, claims))
}

/// The join of independently observed runs: the union of their trace graphs, and each claim
/// decided by `status2` over every observer's outcomes (Rule.lean
/// `refuted2_join_never_corroborated`: a refuted claim is never corroborated by a join).
pub fn join(runs: &[&Path]) -> Result<Value> {
    let mut src = None;
    let mut g = Graph::default();
    let mut steps = vec![];
    let mut all = Claims::new();
    for r in runs {
        let (s, rg, claims) = observe(r)?;
        if src.get_or_insert(s.clone()) != &s {
            bail!("{} observed another SRC", r.display());
        }
        steps.push(git1::hex(&git1::step(&g, &rg)?));
        g = g.join_validated(&rg)?;
        for (c, (wf, fz, a, f)) in claims {
            let e = all.entry(c).or_insert((wf, false, vec![], vec![]));
            e.1 |= fz;
            e.2.extend(a);
            e.3.extend(f);
        }
    }
    let claims: Vec<Value> = all
        .iter()
        .map(|(c, (wf, fz, a, f))| json!({"canon": c, "status": rule::status2(*wf, *fz, a, f).as_str()}))
        .collect();
    Ok(
        json!({"src": src, "root": git1::hex(&g.root()), "max_rank": g.max_rank(), "steps": steps, "claims": claims}),
    )
}

fn set(path: &Path) -> Result<BTreeSet<git1::H>> {
    let text = std::fs::read_to_string(path).unwrap_or_default();
    text.lines()
        .map(|l| git1::unhex32(l.trim()).context("not a challenge"))
        .collect()
}

/// Issues a fresh challenge, recorded in `queue/challenges`.
pub fn challenge(queue: &Path) -> Result<String> {
    std::fs::create_dir_all(queue)?;
    let mut b = [0u8; 32];
    std::io::Read::read_exact(&mut std::fs::File::open("/dev/urandom")?, &mut b)?;
    let c = git1::hex(&b);
    let mut f = std::fs::OpenOptions::new()
        .create(true)
        .append(true)
        .open(queue.join("challenges"))?;
    std::io::Write::write_all(&mut f, format!("{c}\n").as_bytes())?;
    Ok(c)
}

/// The trace root of an audited protocol 3 run: the payload its stamp must cover.
pub fn payload(run: &Path) -> Result<String> {
    let a = crate::pipeline::audit(run)?;
    if a["protocol"] != 3 {
        bail!("only protocol 3 runs are admitted");
    }
    Ok(a["head"].as_str().unwrap_or("").to_string())
}

pub fn mint(run: &Path, challenge: &str, bits: u8) -> Result<Value> {
    let p = git1::unhex32(&payload(run)?).context("no trace root")?;
    let c = git1::unhex32(challenge).context("the challenge is not 32 bytes of hex")?;
    Ok(serde_json::to_value(bit1::mint(SCOPE, &p, &c, bits))?)
}

/// Admits `run` if `stamp` is a valid bit/1 stamp of at least `bits` over its trace root, under
/// an issued and unused challenge, which it then consumes. Consuming is atomic (creating
/// `queue/used/<challenge>` fails if it exists), so concurrent admissions cannot both spend one
/// challenge, and is undone if the admission cannot be recorded. Records the admission in
/// `queue/admitted` (`<root> <challenge>`), beside the graph rather than in it.
pub fn admit(queue: &Path, run: &Path, stamp: &Value, bits: u8) -> Result<Value> {
    let root = payload(run)?;
    let known = set(&queue.join("challenges"))?;
    let used_dir = queue.join("used");
    let mut used = BTreeSet::new();
    if let Ok(rd) = std::fs::read_dir(&used_dir) {
        for e in rd {
            if let Some(h) = git1::unhex32(&e?.file_name().to_string_lossy()) {
                used.insert(h);
            }
        }
    }
    let s = bit1::verify(stamp, bits, &known, &mut used)
        .map_err(|r| anyhow::anyhow!("refused: {r}"))?;
    if s.scope != SCOPE || s.payload != root {
        // The challenge stays unused: verify consumed it only in memory.
        bail!("refused: stamp_mismatch (the stamp is not over this run's trace root)");
    }
    std::fs::create_dir_all(&used_dir)?;
    let mark = used_dir.join(&s.challenge);
    match std::fs::OpenOptions::new()
        .write(true)
        .create_new(true)
        .open(&mark)
    {
        Ok(_) => {}
        Err(e) if e.kind() == std::io::ErrorKind::AlreadyExists => {
            bail!("refused: stale_challenge (spent by a concurrent admission)")
        }
        Err(e) => return Err(e.into()),
    }
    let logged = std::fs::OpenOptions::new()
        .create(true)
        .append(true)
        .open(queue.join("admitted"))
        .and_then(|mut o| {
            std::io::Write::write_all(&mut o, format!("{root} {}\n", s.challenge).as_bytes())
        });
    if let Err(e) = logged {
        let _ = std::fs::remove_file(&mark);
        return Err(e.into());
    }
    Ok(json!({"admitted": root, "challenge": s.challenge, "bits": s.bits}))
}
