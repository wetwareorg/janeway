//! Hash-chained trace. One event per line: `<hash> <prev> <payload>`, where payload is compact
//! JSON with sorted keys and hash = sha256(prev + " " + payload). The first prev is 64 zeros.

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
}

impl Tracer {
    pub fn create(path: &Path) -> Result<Self> {
        Ok(Tracer {
            file: std::fs::File::create(path)?,
            head: GENESIS.to_string(),
            events: Vec::new(),
        })
    }

    pub fn emit(&mut self, event: Value) -> Result<String> {
        let payload = serde_json::to_string(&event)?;
        let h = link(&self.head, &payload);
        writeln!(self.file, "{h} {} {payload}", self.head)?;
        self.file.flush()?;
        self.head = h.clone();
        self.events.push(event);
        Ok(h)
    }
}

/// Checks every link and returns the head and the events in order.
pub fn read(path: &Path) -> Result<(String, Vec<Value>)> {
    let text =
        std::fs::read_to_string(path).with_context(|| format!("reading {}", path.display()))?;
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
    fn sha256_vector() {
        assert_eq!(
            sha256_hex(b"abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
        );
    }
}
