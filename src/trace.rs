//! Run traces. One event per line; payload is compact JSON with sorted keys.
//! Protocol 3 writes a git/1 graph (BLAKE3 Merkle-CRDT): `<vid> <rank> <parents> <payload>`, the
//! vertex `<e>` of rank 1 + max(parent ranks) over b3(payload), joined to its parents by an
//! edge labelled `<e>`; parents are `-` or sorted comma-separated vids of earlier lines, and the
//! head is the graph's root. Protocols 1-2 wrote `<hash> <prev> <payload>`, hash =
//! sha256(prev + " " + payload), the first prev 64 zeros.

use crate::git1::{self, Edge, Graph, Ref, Vertex};
use anyhow::{Context, Result, bail};
use serde_json::Value;
use sha2::{Digest, Sha256};
use std::io::Write;
use std::path::Path;

pub const GENESIS: &str = "0000000000000000000000000000000000000000000000000000000000000000";

pub fn sha256_hex(b: &[u8]) -> String {
    Sha256::digest(b)
        .iter()
        .map(|x| format!("{x:02x}"))
        .collect()
}

pub fn link(prev: &str, payload: &str) -> String {
    sha256_hex(format!("{prev} {payload}").as_bytes())
}

pub struct Tracer {
    file: std::fs::File,
    pub head: String,
    /// Every event emitted so far, in order.
    pub events: Vec<Value>,
    /// The git/1 graph (protocol 3), its vertices in line order, and those not yet a parent.
    dag: Option<(Graph, Vec<Ref>, Vec<Ref>)>,
}

/// The git/1 vertex and parent edge of one line.
pub fn line_graph(payload: &str, parents: &[Ref]) -> (Vertex, Option<Edge>) {
    let kind: String = serde_json::from_str::<Value>(payload)
        .ok()
        .and_then(|v| v["e"].as_str().map(String::from))
        .filter(|k| git1::valid_id(k))
        .unwrap_or_else(|| "event".into());
    let rank = parents.iter().map(|r| r.rank + 1).max().unwrap_or(0);
    let v = Vertex::new(&kind, rank, git1::b3(payload.as_bytes()));
    let e =
        (!parents.is_empty()).then(|| Edge::new(&kind, parents.to_vec(), vec![v.r#ref()], [0; 32]));
    (v, e)
}

impl Tracer {
    pub fn create(path: &Path) -> Result<Self> {
        Ok(Tracer {
            file: std::fs::File::create(path)?,
            head: GENESIS.to_string(),
            events: Vec::new(),
            dag: None,
        })
    }

    /// A protocol 3 trace: a git/1 graph rather than a chain.
    pub fn create_git1(path: &Path) -> Result<Self> {
        let mut t = Self::create(path)?;
        t.dag = Some((Graph::default(), vec![], vec![]));
        t.head = git1::hex(&Graph::default().root());
        Ok(t)
    }

    /// The vertex of the last event (none for a chain or an empty trace).
    pub fn last(&self) -> Option<Ref> {
        self.dag.as_ref().and_then(|d| d.1.last().copied())
    }

    /// The vertices nothing yet descends from.
    pub fn frontier(&self) -> Vec<Ref> {
        self.dag.as_ref().map(|d| d.2.clone()).unwrap_or_default()
    }

    /// The chain head, or the graph's root.
    pub fn head(&self) -> String {
        match &self.dag {
            Some((g, ..)) => git1::hex(&g.root()),
            None => self.head.clone(),
        }
    }

    /// After the previous event.
    pub fn emit(&mut self, event: Value) -> Result<String> {
        let p: Vec<Ref> = self.last().into_iter().collect();
        self.emit_after(event, &p)?;
        Ok(self.head())
    }

    /// After `parents` (a chain ignores them); returns the event's vertex.
    pub fn emit_after(&mut self, event: Value, parents: &[Ref]) -> Result<Option<Ref>> {
        let payload = serde_json::to_string(&event)?;
        let r = match &mut self.dag {
            None => {
                let h = link(&self.head, &payload);
                writeln!(self.file, "{h} {} {payload}", self.head)?;
                self.head = h;
                None
            }
            Some((g, lines, frontier)) => {
                let mut ps = parents.to_vec();
                ps.sort_by_key(|r| r.vid);
                ps.dedup();
                let (v, e) = line_graph(&payload, &ps);
                if lines.contains(&v.r#ref()) {
                    bail!("the trace already holds this event");
                }
                let r = v.r#ref();
                // Only the new edge needs checking: the graph already was valid, and line_graph
                // ranks the vertex above its parents.
                if ps
                    .iter()
                    .any(|p| g.vertices.get(&p.vid).map(|v| v.rank) != Some(p.rank))
                {
                    bail!("an event's parent is not in the trace");
                }
                g.add_vertex(v)?;
                if let Some(e) = e {
                    g.add_edge(e);
                }
                let cs: Vec<String> = ps.iter().map(|p| git1::hex(&p.vid)).collect();
                let cs = if cs.is_empty() {
                    "-".into()
                } else {
                    cs.join(",")
                };
                writeln!(self.file, "{} {} {cs} {payload}", git1::hex(&r.vid), r.rank)?;
                frontier.retain(|f| !ps.contains(f));
                frontier.push(r);
                lines.push(r);
                Some(r)
            }
        };
        self.file.flush()?;
        self.events.push(event);
        Ok(r)
    }
}

/// A git/1 trace's second field is a decimal rank; a chain's is a 64-hex hash.
pub fn is_git1(text: &str) -> bool {
    let second = text.split(' ').nth(1).unwrap_or("");
    (1..=20).contains(&second.len()) && second.bytes().all(|b| b.is_ascii_digit())
}

/// Checks every link and returns the head and the events in order.
pub fn read(path: &Path) -> Result<(String, Vec<Value>)> {
    let text =
        std::fs::read_to_string(path).with_context(|| format!("reading {}", path.display()))?;
    if is_git1(&text) {
        return read_git1(&text);
    }
    let mut head = GENESIS.to_string();
    let mut events = Vec::new();
    // As the Lean auditor reads it: every line ends in '\n', none is blank.
    if !text.is_empty() && !text.ends_with('\n') {
        bail!("the trace does not end in a newline");
    }
    for (n, line) in text.split_terminator('\n').enumerate() {
        let mut it = line.splitn(3, ' ');
        let hex =
            |s: &str| s.len() == 64 && s.bytes().all(|b| matches!(b, b'0'..=b'9' | b'a'..=b'f'));
        let (h, p, payload) = match (it.next(), it.next(), it.next()) {
            (Some(h), Some(p), Some(x)) if hex(h) && hex(p) => (h, p, x),
            _ => bail!("line {}: malformed", n + 1),
        };
        if p != head {
            bail!("line {}: prev {p} does not match head {head}", n + 1);
        }
        if link(p, payload) != h {
            bail!("line {}: hash mismatch", n + 1);
        }
        events.push(
            serde_json::from_str(payload).with_context(|| format!("line {}: payload", n + 1))?,
        );
        head = h.to_string();
    }
    Ok((head, events))
}

/// A git/1 trace: each line's vertex recomputes from its payload and parents, parents are earlier
/// lines, only the first line has none, and only the last line has no child.
pub fn read_git1(text: &str) -> Result<(String, Vec<Value>)> {
    let (g, events) = parse_git1(text)?;
    Ok((git1::hex(&g.root()), events))
}

/// A git/1 trace's graph and its events in line order.
pub fn parse_git1(text: &str) -> Result<(Graph, Vec<Value>)> {
    if !text.is_empty() && !text.ends_with('\n') {
        bail!("the trace does not end in a newline");
    }
    let mut g = Graph::default();
    let mut lines: Vec<Ref> = vec![];
    let mut childless: Vec<Ref> = vec![];
    let mut events = Vec::new();
    for (i, line) in text.split_terminator('\n').enumerate() {
        let n = i + 1;
        let mut it = line.splitn(4, ' ');
        let (Some(vid), Some(rank), Some(ps), Some(payload)) =
            (it.next(), it.next(), it.next(), it.next())
        else {
            bail!("line {n}: not <vid> <rank> <parents> <payload>");
        };
        let parents: Vec<Ref> = if ps == "-" {
            vec![]
        } else {
            ps.split(',')
                .map(|p| {
                    let h = git1::unhex32(p).context("parent is not a vid")?;
                    lines
                        .iter()
                        .find(|r| r.vid == h)
                        .copied()
                        .context("parent is not an earlier line")
                })
                .collect::<Result<_>>()
                .with_context(|| format!("line {n}"))?
        };
        if parents.windows(2).any(|w| w[0].vid >= w[1].vid) {
            bail!("line {n}: parents are not sorted and distinct");
        }
        if parents.is_empty() != (n == 1) {
            bail!("line {n}: only the first event may have no parent");
        }
        let (v, e) = line_graph(payload, &parents);
        if git1::hex(&v.vid()) != vid || v.rank.to_string() != rank {
            bail!("line {n}: vertex mismatch");
        }
        let r = v.r#ref();
        if lines.contains(&r) {
            bail!("line {n}: repeats an earlier event");
        }
        let mut delta = Graph::default();
        delta.add_vertex(v)?;
        if let Some(e) = e {
            delta.add_edge(e);
        }
        g = g
            .join_validated(&delta)
            .map_err(|e| anyhow::anyhow!("line {n}: git/1 refuses it: {e}"))?;
        childless.retain(|c| !parents.contains(c));
        childless.push(r);
        lines.push(r);
        events.push(serde_json::from_str(payload).with_context(|| format!("line {n}: payload"))?);
    }
    if childless.len() > 1 {
        bail!(
            "the trace has {} events nothing descends from",
            childless.len()
        );
    }
    Ok((g, events))
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    #[test]
    fn chain_round_trips_and_detects_edits() {
        let d = std::env::temp_dir().join(format!("janeway-trace-{}", std::process::id()));
        std::fs::create_dir_all(&d).unwrap();
        let p = d.join("trace.txt");
        let mut t = Tracer::create(&p).unwrap();
        t.emit(json!({"e": "run", "b": 1, "a": "x\ny"})).unwrap();
        let h = t.emit(json!({"e": "claim", "id": "c1"})).unwrap();
        let (head, ev) = read(&p).unwrap();
        assert_eq!(head, h);
        assert_eq!(ev.len(), 2);
        let s = std::fs::read_to_string(&p).unwrap().replace("c1", "c2");
        std::fs::write(&p, s).unwrap();
        assert!(read(&p).is_err());
        let good = std::fs::read_to_string(&p).unwrap().replace("c2", "c1");
        for bad in [format!("\n{good}"), good.replacen(' ', "  ", 1)] {
            std::fs::write(&p, bad).unwrap();
            assert!(read(&p).is_err());
        }
    }

    #[test]
    fn git1_trace_round_trips_and_detects_edits() {
        let d = std::env::temp_dir().join(format!("janeway-trace3-{}", std::process::id()));
        std::fs::create_dir_all(&d).unwrap();
        let p = d.join("trace.txt");
        let mut t = Tracer::create_git1(&p).unwrap();
        let run = t.emit_after(json!({"e": "run"}), &[]).unwrap().unwrap();
        let a = t
            .emit_after(json!({"e": "claim", "id": "a"}), &[run])
            .unwrap()
            .unwrap();
        let b = t
            .emit_after(json!({"e": "claim", "id": "b"}), &[run])
            .unwrap()
            .unwrap();
        assert_eq!((a.rank, b.rank), (1, 1));
        let f = t.frontier();
        let h = t.emit_after(json!({"e": "end"}), &f).unwrap();
        assert_eq!(h.unwrap().rank, 2);
        let (head, ev) = read(&p).unwrap();
        assert_eq!((head, ev.len()), (t.head(), 4));
        let good = std::fs::read_to_string(&p).unwrap();
        let lines: Vec<&str> = good.lines().collect();
        let dangling = format!("{}\n{}\n{}\n", lines[0], lines[1], lines[2]);
        let swapped = format!("{}\n{}\n{}\n{}\n", lines[0], lines[2], lines[1], lines[3]);
        for bad in [
            good.replace("\"a\"", "\"c\""),
            dangling,
            good.replacen(" 1 ", " 2 ", 1),
            format!("{}\n{good}", lines[3]),
        ] {
            std::fs::write(&p, bad).unwrap();
            assert!(read(&p).is_err());
        }
        // Siblings may be serialised in either order: the graph, and so the head, is the same.
        std::fs::write(&p, swapped).unwrap();
        assert_eq!(read(&p).unwrap().0, t.head());
    }

    #[test]
    fn sha256_vector() {
        assert_eq!(
            sha256_hex(b"abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
        );
    }
}
