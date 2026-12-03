//! describe → falsify → verify → redescribe.

use crate::fol;
use crate::mind::Mind;
use crate::rule::{self, Outcome, Status};
use crate::sandbox::{self, Run, Sandbox, Verdict};
use crate::trace::{Tracer, sha256_hex};
use anyhow::{Context, Result, bail};
use serde_json::{Value, json};
use std::collections::{BTreeMap, BTreeSet};
use std::path::{Path, PathBuf};
use std::sync::Mutex;

pub const GENERATOR: &str = include_str!("../charters/generator.md");
pub const CRITIC: &str = include_str!("../charters/critic.md");
pub const GENERATOR_HARNESS: &str = include_str!("../harnesses/generator.md");
pub const CRITIC_HARNESS: &str = include_str!("../harnesses/critic.md");
const MAX_SRC_CHARS: usize = 150_000;

/// A charter worn with a persona harness: the role's rules, then the distilled persona.
pub fn wear(charter: &str, harness: &str) -> String {
    format!("{}\n\n{}\n", charter.trim_end(), harness.trim())
}

pub struct Claim {
    pub id: String,
    pub nl: String,
    pub fol: String,
    pub canon: Option<String>,
    pub error: Option<String>,
    pub assembly: usize,
    pub falsifiable: bool,
    pub objection: String,
    pub outcomes: Vec<Outcome>,
    pub status: Status,
    pub witnesses: Vec<Value>,
}

pub struct Check {
    pub id: String,
    pub claim: String,
    pub attack: String,
}

/// The program as the models see it: every UTF-8 file with its path, in sorted order.
pub fn render_src(dir: &Path, files: &[(String, String)]) -> (String, bool) {
    let mut s = String::new();
    let mut truncated = false;
    for (p, _) in files {
        let Ok(text) = std::fs::read_to_string(dir.join(p)) else {
            continue;
        };
        let block = format!("=== {p} ===\n{text}\n");
        if s.len() + block.len() > MAX_SRC_CHARS {
            truncated = true;
            let mut cut = MAX_SRC_CHARS.saturating_sub(s.len());
            while !block.is_char_boundary(cut) {
                cut -= 1;
            }
            s.push_str(&block[..cut]);
            s.push_str("\n=== truncated: the rest of SRC is not shown ===\n");
            break;
        }
        s.push_str(&block);
    }
    (s, truncated)
}

pub(crate) fn str_of(v: &Value, k: &str) -> String {
    v.get(k)
        .and_then(Value::as_str)
        .unwrap_or("")
        .trim()
        .to_string()
}

pub(crate) fn snake(s: &str) -> String {
    let s: String = s
        .chars()
        .map(|c| {
            if c.is_ascii_alphanumeric() {
                c.to_ascii_lowercase()
            } else {
                '_'
            }
        })
        .collect();
    let s = s.trim_matches('_').to_string();
    if s.is_empty() {
        "x".into()
    } else {
        s.chars().take(48).collect()
    }
}

pub(crate) fn unique(id: String, seen: &mut BTreeSet<String>) -> String {
    let mut k = id.clone();
    let mut n = 2;
    while !seen.insert(k.clone()) {
        k = format!("{id}_{n}");
        n += 1;
    }
    k
}

pub struct Config {
    pub src: PathBuf,
    pub out: PathBuf,
    pub generator: Mind,
    pub critic: Mind,
    pub sandbox: Box<dyn Sandbox>,
    pub jobs: usize,
    pub max_claims: usize,
    /// 1 and 2 replay older runs; new runs use 3. See README.
    pub protocol: u8,
    /// Protocol 2: describe-falsify-verify rounds; later rounds refine refuted claims.
    pub rounds: usize,
    /// Protocol 2: the build profile, JSON.
    pub profile: String,
    pub allow_secrets: bool,
    /// Protocol 2 replay: what the original snapshot left out, since the frozen copy cannot say.
    pub skipped: Option<Vec<(String, String)>>,
    /// Bundle replay: the bundle's checks/; every regenerated check must equal its file before it
    /// runs, and `src` is the bundle's frozen SRC. `run --replay` on a live checkout leaves it unset.
    pub reviewed: Option<PathBuf>,
    /// Protocol 3 replay: the run's entropy; new runs draw their own.
    pub entropy: Option<String>,
}

/// Parses a claim and checks its symbols against the signature of the claims before it.
fn parse_claim(f: &str, sig: &mut BTreeMap<String, (String, usize)>) -> Result<fol::F, String> {
    fol::parse(f).and_then(|p| {
        let mut s = sig.clone();
        fol::signature(&p, &mut s)?;
        *sig = s;
        Ok(p)
    })
}

pub fn run(cfg: Config) -> Result<Value> {
    match cfg.protocol {
        1 => run_v1(cfg),
        2 | 3 => crate::protocol2::run(cfg),
        p => bail!("unknown protocol {p}"),
    }
}

/// Checks that `out` may hold a new run and lays out its directories.
pub(crate) fn prepare(out: &Path) -> Result<()> {
    if out.join("trace.txt").exists() {
        bail!("{} already holds a run", out.display());
    }
    if out.read_dir().is_ok_and(|mut d| d.next().is_some()) {
        bail!("{} is not empty", out.display());
    }
    std::fs::create_dir_all(out.join("checks"))?;
    // The run holds a world-readable copy of SRC for the sandbox user, so only the owner may enter it.
    sandbox::chmod(out, 0o700)?;
    sandbox::chmod(&out.join("checks"), 0o755)?;
    Ok(())
}

fn run_v1(cfg: Config) -> Result<Value> {
    let out = &cfg.out;
    if out.join("trace.txt").exists() {
        bail!("{} already holds a run", out.display());
    }
    if out.read_dir().is_ok_and(|mut d| d.next().is_some()) {
        bail!("{} is not empty", out.display());
    }
    std::fs::create_dir_all(out.join("checks"))?;
    // The run holds a world-readable copy of SRC for the sandbox user, so only the owner may enter it.
    sandbox::chmod(out, 0o700)?;
    sandbox::chmod(&out.join("checks"), 0o755)?;
    let src_dir = out.join("src");
    let (src_hash, files) = {
        let s = sandbox::snapshot(&cfg.src, &src_dir, out, false, cfg.reviewed.is_some())
            .inspect_err(|_| {
                std::fs::remove_dir(out.join("checks")).ok();
            })?;
        (s.hash, s.files)
    };
    let sham = out.join("sham");
    std::fs::create_dir_all(&sham)?;
    sandbox::chmod(&sham, 0o755)?;
    std::fs::write(out.join("charter-generator.md"), &cfg.generator.charter)?;
    std::fs::write(out.join("charter-critic.md"), &cfg.critic.charter)?;
    let mut t = Tracer::create(&out.join("trace.txt"))?;
    let (text, truncated) = render_src(&src_dir, &files);
    t.emit(json!({
        "e": "run", "janeway": env!("CARGO_PKG_VERSION"), "src": src_hash, "files": files.len(),
        "truncated": truncated, "sandbox": cfg.sandbox.describe(),
        "generator": {"model": cfg.generator.model, "id": cfg.generator.id(), "charter": sha256_hex(cfg.generator.charter.as_bytes())},
        "critic": {"model": cfg.critic.model, "id": cfg.critic.id(), "charter": sha256_hex(cfg.critic.charter.as_bytes())},
    }))?;
    for (p, h) in &files {
        t.emit(json!({"e": "file", "path": p, "sha256": h}))?;
    }

    // 1. describe
    eprintln!("describe: {} files, {} chars", files.len(), text.len());
    let r = cfg.generator.ask(&format!(
        "Describe SRC. Reply {{\"summary\": <one paragraph: what SRC is and does>, \"claims\": [<at most {} claims>]}}.\n\nSRC:\n{text}",
        cfg.max_claims
    ), "claims")?;
    let summary = str_of(&r.json, "summary");
    t.emit(json!({"e": "describe", "request": r.request, "summary": summary}))?;
    let mut seen = BTreeSet::new();
    let mut claims: Vec<Claim> = Vec::new();
    let mut sig = BTreeMap::new();
    for c in r
        .json
        .get("claims")
        .and_then(Value::as_array)
        .cloned()
        .unwrap_or_default()
        .iter()
        .take(cfg.max_claims)
    {
        let id = unique(snake(&str_of(c, "id")), &mut seen);
        let (nl, f) = (str_of(c, "nl"), str_of(c, "fol"));
        let parsed = parse_claim(&f, &mut sig);
        let (canon, error, assembly) = match &parsed {
            Ok(p) => (Some(fol::canon(p)), None, fol::assembly_index(p)),
            Err(e) => (None, Some(e.clone()), 0),
        };
        t.emit(json!({"e": "claim", "id": id, "nl": nl, "fol": f, "canon": canon, "error": error, "assembly_index": assembly, "well_formed": parsed.is_ok()}))?;
        claims.push(Claim {
            id,
            nl,
            fol: f,
            canon,
            error,
            assembly,
            falsifiable: false,
            objection: String::new(),
            outcomes: vec![],
            status: Status::IllFormed,
            witnesses: vec![],
        });
    }

    // 2. falsify
    let listing: Vec<Value> = claims
        .iter()
        .filter(|c| c.canon.is_some())
        .map(|c| json!({"id": c.id, "nl": c.nl, "fol": c.canon}))
        .collect();
    eprintln!("falsify: {} well-formed claims", listing.len());
    let mut checks: Vec<Check> = Vec::new();
    if !listing.is_empty() {
        let r = cfg.critic.ask(
            &format!(
                "Claims:\n{}\n\nSRC:\n{text}",
                serde_json::to_string_pretty(&listing)?
            ),
            "critiques",
        )?;
        let by_id: BTreeMap<String, Value> = r
            .json
            .get("critiques")
            .and_then(Value::as_array)
            .cloned()
            .unwrap_or_default()
            .into_iter()
            .map(|v| (str_of(&v, "id"), v))
            .collect();
        let mut cseen = BTreeSet::new();
        for c in claims.iter_mut().filter(|c| c.canon.is_some()) {
            let k = by_id.get(&c.id).cloned().unwrap_or(
                json!({"falsifiable": true, "objection": "critic gave no critique", "checks": []}),
            );
            c.falsifiable = k
                .get("falsifiable")
                .and_then(Value::as_bool)
                .unwrap_or(false);
            c.objection = str_of(&k, "objection");
            t.emit(json!({"e": "critique", "claim": c.id, "request": r.request, "falsifiable": c.falsifiable, "objection": c.objection}))?;
            if !c.falsifiable {
                continue;
            }
            for k in k
                .get("checks")
                .and_then(Value::as_array)
                .cloned()
                .unwrap_or_default()
                .iter()
                .take(3)
            {
                let id = unique(format!("{}__{}", c.id, snake(&str_of(k, "id"))), &mut cseen);
                let code = k
                    .get("code")
                    .and_then(Value::as_str)
                    .unwrap_or("")
                    .to_string();
                if let Some(dir) = &cfg.reviewed
                    && std::fs::read(dir.join(format!("{id}.py"))).ok().as_deref()
                        != Some(code.as_bytes())
                {
                    bail!("replay made check {id} differently from the bundle's checks/{id}.py");
                }
                let path = out.join("checks").join(format!("{id}.py"));
                std::fs::write(&path, &code)?;
                sandbox::chmod(&path, 0o644)?;
                t.emit(json!({"e": "check", "id": id, "claim": c.id, "attack": str_of(k, "attack"), "code_sha256": sha256_hex(code.as_bytes())}))?;
                checks.push(Check {
                    id,
                    claim: c.id.clone(),
                    attack: str_of(k, "attack"),
                });
            }
        }
    }

    // 3. verify: SRC, sham, and SRC again when SRC fails.
    eprintln!("verify: {} checks", checks.len());
    let results = execute(
        &checks,
        out,
        &src_dir.canonicalize()?,
        &sham.canonicalize()?,
        cfg.sandbox.as_ref(),
        cfg.jobs,
    );
    for (k, (real, sham_run, again)) in checks.iter().zip(&results) {
        for (u, r) in [
            ("src", Some(real)),
            ("sham", Some(sham_run)),
            ("src-again", again.as_ref()),
        ] {
            if let Some(r) = r {
                t.emit(json!({"e": "exec", "check": k.id, "universe": u, "run": r.json()}))?;
            }
        }
        let o = rule::outcome(
            real.verdict,
            again.as_ref().map(|r| r.verdict),
            sham_run.verdict,
        );
        t.emit(json!({"e": "outcome", "check": k.id, "claim": k.claim, "outcome": o.as_str()}))?;
        let c = claims.iter_mut().find(|c| c.id == k.claim).unwrap();
        c.outcomes.push(o);
        if o == Outcome::Refutes {
            c.witnesses
                .push(json!({"check": k.id, "attack": k.attack, "witness": real.witness}));
        }
    }
    for c in claims.iter_mut() {
        c.status = rule::status(c.canon.is_some(), c.falsifiable, &c.outcomes);
        t.emit(json!({"e": "status", "claim": c.id, "status": c.status.as_str()}))?;
    }

    // 4. redescribe
    let survivors: Vec<&Claim> = claims
        .iter()
        .filter(|c| c.status == Status::Corroborated)
        .collect();
    let verdicts: Vec<Value> = claims.iter().map(|c| json!({"id": c.id, "nl": c.nl, "status": c.status.as_str(), "objection": c.objection, "counterexamples": c.witnesses})).collect();
    eprintln!(
        "redescribe: {} of {} claims survived",
        survivors.len(),
        claims.len()
    );
    let r = cfg.generator.ask(&format!(
        "Your description of SRC was:\n{summary}\n\nThe critic ran attacks in sandboxes. Results:\n{}\n\nRewrite the description so it asserts only what survived. Reply {{\"summary\": <one paragraph built only from corroborated claims; say plainly what was refuted>, \"claims\": [{{\"id\": <a corroborated id>, \"nl\": <the claim restated as tested>}}]}}. Use exactly the corroborated ids: {}.",
        serde_json::to_string_pretty(&verdicts)?,
        serde_json::to_string(&survivors.iter().map(|c| &c.id).collect::<Vec<_>>())?
    ), "claims")?;
    let restated: BTreeMap<String, String> = r
        .json
        .get("claims")
        .and_then(Value::as_array)
        .cloned()
        .unwrap_or_default()
        .iter()
        .map(|v| (str_of(v, "id"), str_of(v, "nl")))
        .collect();
    let dropped: Vec<&String> = restated
        .keys()
        .filter(|k| !survivors.iter().any(|c| &&c.id == k))
        .collect();
    let spec_star = json!({
        "src": src_hash,
        "summary": str_of(&r.json, "summary"),
        "corroborated": survivors.iter().map(|c| json!({"id": c.id, "nl": restated.get(&c.id).filter(|s| !s.is_empty()).unwrap_or(&c.nl), "fol": c.canon, "assembly_index": c.assembly})).collect::<Vec<_>>(),
        "refuted": claims.iter().filter(|c| c.status == Status::Refuted).map(|c| json!({"id": c.id, "nl": c.nl, "fol": c.canon, "counterexamples": c.witnesses})).collect::<Vec<_>>(),
        "inconclusive": claims.iter().filter(|c| c.status == Status::Inconclusive).map(|c| json!({"id": c.id, "nl": c.nl})).collect::<Vec<_>>(),
        "unfalsifiable": claims.iter().filter(|c| c.status == Status::Unfalsifiable).map(|c| json!({"id": c.id, "nl": c.nl, "objection": c.objection})).collect::<Vec<_>>(),
        "ill_formed": claims.iter().filter(|c| c.status == Status::IllFormed).map(|c| json!({"id": c.id, "nl": c.nl, "fol": c.fol, "error": c.error})).collect::<Vec<_>>(),
    });
    let spec_text = serde_json::to_string_pretty(&spec_star)? + "\n";
    std::fs::write(out.join("spec.json"), &spec_text)?;
    t.emit(json!({"e": "redescribe", "request": r.request, "dropped": dropped, "spec_sha256": sha256_hex(spec_text.as_bytes())}))?;
    let head = t.emit(json!({"e": "end", "claims": claims.len(), "checks": checks.len(), "corroborated": survivors.len()}))?;
    let md = render_md(&spec_star, &head);
    std::fs::write(out.join("SPEC.md"), md)?;
    std::fs::remove_dir_all(&sham).ok();
    Ok(json!({"head": head, "spec": spec_star}))
}

fn execute(
    checks: &[Check],
    out: &Path,
    src: &Path,
    sham: &Path,
    sb: &dyn Sandbox,
    jobs: usize,
) -> Vec<(Run, Run, Option<Run>)> {
    let next = Mutex::new(0usize);
    let res: Mutex<Vec<Option<(Run, Run, Option<Run>)>>> =
        Mutex::new((0..checks.len()).map(|_| None).collect());
    std::thread::scope(|s| {
        for _ in 0..jobs.max(1) {
            s.spawn(|| {
                loop {
                    let i = {
                        let mut n = next.lock().unwrap();
                        let i = *n;
                        *n += 1;
                        i
                    };
                    if i >= checks.len() {
                        break;
                    }
                    let script = out
                        .join("checks")
                        .join(format!("{}.py", checks[i].id))
                        .canonicalize()
                        .unwrap();
                    let real = sb.run(&script, src, &crate::sandbox::Grant::legacy());
                    let sham_run = sb.run(&script, sham, &crate::sandbox::Grant::legacy());
                    let again = (real.verdict == Verdict::Fail)
                        .then(|| sb.run(&script, src, &crate::sandbox::Grant::legacy()));
                    eprintln!(
                        "  {:<60} {} / sham {}",
                        checks[i].id,
                        real.verdict.as_str(),
                        sham_run.verdict.as_str()
                    );
                    res.lock().unwrap()[i] = Some((real, sham_run, again));
                }
            });
        }
    });
    res.into_inner()
        .unwrap()
        .into_iter()
        .map(Option::unwrap)
        .collect()
}

pub fn render_md(s: &Value, head: &str) -> String {
    let mut m = format!(
        "# SPEC*\n\nSRC `{}` · trace head `{head}`\n\n> Summary written by the generator from the results; only the claims below were tested.\n\n{}\n",
        s["src"].as_str().unwrap_or(""),
        s["summary"].as_str().unwrap_or("")
    );
    let sec = |m: &mut String, title: &str, key: &str, extra: &dyn Fn(&Value) -> String| {
        let a = s[key].as_array().cloned().unwrap_or_default();
        if a.is_empty() {
            return;
        }
        m.push_str(&format!("\n## {title} ({})\n\n", a.len()));
        for c in a {
            m.push_str(&format!(
                "- **{}**: {}{}\n",
                c["id"].as_str().unwrap_or(""),
                c["nl"].as_str().unwrap_or(""),
                extra(&c)
            ));
        }
    };
    let fol = |c: &Value| {
        c["fol"]
            .as_str()
            .map(|f| format!("  \n  `{f}`"))
            .unwrap_or_default()
    };
    sec(&mut m, "Corroborated", "corroborated", &fol);
    sec(&mut m, "Refuted", "refuted", &|c: &Value| {
        let w: Vec<String> = c["counterexamples"]
            .as_array()
            .cloned()
            .unwrap_or_default()
            .iter()
            .map(|w| {
                format!(
                    "  \n  counterexample ({}): `{}`",
                    w["check"].as_str().unwrap_or(""),
                    w["witness"]
                        .to_string()
                        .chars()
                        .take(300)
                        .collect::<String>()
                )
            })
            .collect();
        fol(c) + &w.concat()
    });
    sec(&mut m, "Inconclusive", "inconclusive", &|_| String::new());
    sec(&mut m, "Unfalsifiable", "unfalsifiable", &|c: &Value| {
        format!("  \n  critic: {}", c["objection"].as_str().unwrap_or(""))
    });
    sec(&mut m, "Ill-formed", "ill_formed", &|c: &Value| {
        format!(
            "  \n  `{}`: {}",
            c["fol"].as_str().unwrap_or(""),
            c["error"].as_str().unwrap_or("")
        )
    });
    m
}

/// Re-derives a run from its directory: the chain, file hashes, pins, outcomes, statuses and SPEC*.
pub(crate) fn list_files(root: &Path, rel: &Path, out: &mut Vec<String>) -> Result<()> {
    for e in std::fs::read_dir(root.join(rel))? {
        let e = e?;
        let r = rel.join(e.file_name());
        if e.file_type()?.is_symlink() {
            bail!(
                "{} is a symlink; a bundle must hold its own files",
                r.display()
            );
        }
        if e.file_type()?.is_dir() {
            list_files(root, &r, out)?;
        } else {
            out.push(r.to_string_lossy().to_string());
        }
    }
    Ok(())
}

/// A trace path must stay inside the run bundle.
pub(crate) fn contained(p: &str) -> Result<()> {
    let ok = !p.is_empty()
        && Path::new(p)
            .components()
            .all(|c| matches!(c, std::path::Component::Normal(_)));
    if !ok {
        bail!("path {p:?} leaves the run");
    }
    Ok(())
}

pub fn audit(dir: &Path) -> Result<Value> {
    let (head, ev) = crate::trace::read(&dir.join("trace.txt"))?;
    let git1 = crate::trace::is_git1(&std::fs::read_to_string(dir.join("trace.txt"))?);
    if git1 != (ev.first().map(|r| &r["protocol"]) == Some(&json!(3))) {
        bail!("the trace's encoding is not its protocol's (protocol 3 is a git/1 graph)");
    }
    match ev.first().map(|r| r["protocol"].as_u64().unwrap_or(1)) {
        Some(2 | 3) => return crate::protocol2::audit(dir, &head, &ev),
        Some(1) | None => {}
        Some(p) => bail!("unknown protocol {p}"),
    }
    let get = |e: &'static str| ev.iter().filter(move |v| v["e"] == e);
    let run = get("run").next().context("no run event")?;
    // Shape: run first, end last, and no repeated event where one is expected.
    if ev[0]["e"] != "run" || ev.last().map(|e| &e["e"]) != Some(&json!("end")) {
        bail!("the trace does not run from a run event to an end event");
    }
    let mut keys = BTreeSet::new();
    for e in &ev {
        let k = match e["e"].as_str().unwrap_or("") {
            k @ ("run" | "describe" | "redescribe" | "end") => format!("{k}"),
            "file" => format!("file {}", e["path"]),
            "claim" => format!("claim {}", e["id"]),
            "check" => format!("check {}", e["id"]),
            "critique" => format!("critique {}", e["claim"]),
            "status" => format!("status {}", e["claim"]),
            "outcome" => format!("outcome {}", e["check"]),
            "exec" => format!("exec {} {}", e["check"], e["universe"]),
            k => bail!("unknown event {k:?}"),
        };
        if !keys.insert(k.clone()) {
            bail!("repeated event: {k}");
        }
    }
    for (role, f) in [
        ("generator", "charter-generator.md"),
        ("critic", "charter-critic.md"),
    ] {
        let h = sha256_hex(&std::fs::read(dir.join(f))?);
        if run[role]["charter"] != h {
            bail!("{role} charter does not match its pin");
        }
    }
    let mut manifest = String::new();
    for f in get("file") {
        let p = f["path"].as_str().unwrap();
        contained(p)?;
        if sha256_hex(&std::fs::read(dir.join("src").join(p))?) != f["sha256"] {
            bail!("src/{p} does not match the trace");
        }
        manifest.push_str(&format!("{}  {p}\n", f["sha256"].as_str().unwrap()));
    }
    let mut on_disk = Vec::new();
    list_files(&dir.join("src"), Path::new(""), &mut on_disk)?;
    on_disk.sort();
    let mut listed: Vec<String> = get("file")
        .map(|f| f["path"].as_str().unwrap().to_string())
        .collect();
    listed.sort();
    if on_disk != listed {
        bail!("src/ holds files the trace does not list");
    }
    if run["src"] != sha256_hex(manifest.as_bytes()) {
        bail!("SRC manifest does not match the trace");
    }
    let mut outcomes: BTreeMap<String, Vec<Outcome>> = BTreeMap::new();
    for k in get("check") {
        let id = k["id"].as_str().unwrap();
        if id.contains('/') {
            bail!("check id {id:?} is not a file name");
        }
        contained(id)?;
        if sha256_hex(&std::fs::read(dir.join("checks").join(format!("{id}.py")))?)
            != k["code_sha256"]
        {
            bail!("check {id} does not match the trace");
        }
        let v = |u: &str| {
            get("exec")
                .find(|x| x["check"] == id && x["universe"] == u)
                .map(|x| match x["run"]["verdict"].as_str() {
                    Some("pass") => Verdict::Pass,
                    Some("fail") => Verdict::Fail,
                    _ => Verdict::Error,
                })
        };
        let o = rule::outcome(
            v("src").context("no src run")?,
            v("src-again"),
            v("sham").context("no sham run")?,
        );
        let rec = get("outcome")
            .find(|x| x["check"] == id)
            .context("no outcome")?;
        if rec["outcome"] != o.as_str() {
            bail!(
                "check {id}: recorded {} but the rule gives {}",
                rec["outcome"],
                o.as_str()
            );
        }
        outcomes
            .entry(k["claim"].as_str().unwrap().to_string())
            .or_default()
            .push(o);
    }
    let mut counts: BTreeMap<&str, usize> = BTreeMap::new();
    let mut sig = BTreeMap::new();
    for c in get("claim") {
        let id = c["id"].as_str().unwrap();
        let wf = c["well_formed"].as_bool().unwrap_or(false);
        if wf != parse_claim(c["fol"].as_str().unwrap_or(""), &mut sig).is_ok() {
            bail!("claim {id}: well_formed disagrees with the parser");
        }
        let fz = get("critique")
            .find(|x| x["claim"] == id)
            .and_then(|x| x["falsifiable"].as_bool())
            .unwrap_or(false);
        let s = rule::status(wf, fz, outcomes.get(id).map(Vec::as_slice).unwrap_or(&[]));
        let rec = get("status")
            .find(|x| x["claim"] == id)
            .context("no status")?;
        if rec["status"] != s.as_str() {
            bail!(
                "claim {id}: recorded {} but the rule gives {}",
                rec["status"],
                s.as_str()
            );
        }
        *counts.entry(s.as_str()).or_default() += 1;
    }
    let spec = std::fs::read(dir.join("spec.json"))?;
    if get("redescribe").next().context("no redescribe")?["spec_sha256"] != sha256_hex(&spec) {
        bail!("spec.json does not match the trace");
    }
    let spec: Value = serde_json::from_slice(&spec)?;
    // Every section of SPEC* lists exactly the claims with that status, in trace order; outside
    // the restated corroborated section, claims appear as tested.
    for (key, st) in [
        ("corroborated", "corroborated"),
        ("refuted", "refuted"),
        ("inconclusive", "inconclusive"),
        ("unfalsifiable", "unfalsifiable"),
        ("ill_formed", "ill-formed"),
    ] {
        let want: Vec<&Value> = get("claim")
            .filter(|c| get("status").any(|s| s["claim"] == c["id"] && s["status"] == st))
            .collect();
        let got = spec[key].as_array().cloned().unwrap_or_default();
        let ids = |v: &[&Value]| v.iter().map(|c| c["id"].clone()).collect::<Vec<_>>();
        if ids(&got.iter().collect::<Vec<_>>()) != ids(&want) {
            bail!("SPEC* section {key} does not list exactly the {st} claims");
        }
        for (g, w) in got.iter().zip(&want) {
            // Protocol 1 writes no formula for inconclusive or unfalsifiable claims.
            let fol = match st {
                "ill-formed" => &w["fol"],
                "inconclusive" | "unfalsifiable" => &Value::Null,
                _ => &w["canon"],
            };
            if (st != "corroborated" && g["nl"] != w["nl"]) || g["fol"] != *fol {
                bail!("SPEC* changes claim {} from what was tested", w["id"]);
            }
        }
    }
    if spec["src"] != run["src"] {
        bail!("SPEC* names another SRC");
    }
    // Stored model calls exist, hash to their names and were asked of the pinned minds.
    for e in ev.iter().filter(|e| e.get("request").is_some()) {
        let role = if e["e"] == "critique" {
            "critic"
        } else {
            "generator"
        };
        let req = e["request"].as_str().context("request is not a string")?;
        contained(req)?;
        let stored: Value = serde_json::from_slice(
            &std::fs::read(dir.join("minds").join(format!("{req}.json")))
                .with_context(|| format!("no stored call minds/{req}.json"))?,
        )?;
        let charter = std::fs::read_to_string(dir.join(format!("charter-{role}.md")))?;
        if sha256_hex(serde_json::to_string(&stored["request"])?.as_bytes()) != req
            || stored["request"]["model"] != run[role]["model"]
            || stored["request"]["messages"][0]["content"] != json!(charter)
        {
            bail!("minds/{req}.json is not the call the trace names");
        }
    }
    let mut on_disk = Vec::new();
    if dir.join("checks").exists() {
        list_files(&dir.join("checks"), Path::new(""), &mut on_disk)?;
    }
    on_disk.sort();
    let mut want: Vec<String> = get("check")
        .map(|k| format!("{}.py", k["id"].as_str().unwrap_or("")))
        .collect();
    want.sort();
    if on_disk != want {
        bail!("checks/ does not hold exactly the checks the trace lists");
    }
    for e in get("exec").chain(get("outcome")) {
        if !get("check").any(|k| k["id"] == e["check"]) {
            bail!("the trace runs unknown check {}", e["check"]);
        }
    }
    for c in spec["corroborated"].as_array().cloned().unwrap_or_default() {
        if counts.is_empty()
            || get("status")
                .find(|x| x["claim"] == c["id"])
                .map(|x| x["status"] != "corroborated")
                .unwrap_or(true)
        {
            bail!(
                "SPEC* lists {} as corroborated but the trace does not",
                c["id"]
            );
        }
    }
    Ok(json!({"head": head, "events": ev.len(), "statuses": counts}))
}
