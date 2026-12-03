//! bit/1: Hashcash edge stamps of wetwareorg/catalog `systems/bit-1.md`, byte for byte.
//! A stamp rides beside a git/1 edge, never inside the graph core: it admits, it does not join.

use crate::git1::{H, b3, hex, lp, unhex32};
use serde::{Deserialize, Serialize};
use serde_json::Value;
use std::collections::BTreeSet;

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct Stamp {
    pub bits: u8,
    pub challenge: String,
    pub counter: u64,
    pub payload: String,
    pub scope: String,
}

pub fn valid_scope(s: &str) -> bool {
    (1..=64).contains(&s.len())
        && s.bytes()
            .all(|b| b.is_ascii_lowercase() || b.is_ascii_digit() || b"_.:/-".contains(&b))
}

pub fn work(scope: &str, payload: &H, challenge: &H, counter: u64) -> H {
    assert!(valid_scope(scope), "invalid scope {scope:?}");
    let mut v = b"bit/1\0".to_vec();
    v.extend(lp(scope.as_bytes()));
    v.extend(payload);
    v.extend(challenge);
    v.extend(counter.to_be_bytes());
    b3(&v)
}

pub fn leading_zero_bits(h: &H) -> u32 {
    let mut n = 0;
    for b in h {
        if *b == 0 {
            n += 8;
        } else {
            return n + b.leading_zeros();
        }
    }
    n
}

pub fn mint(scope: &str, payload: &H, challenge: &H, bits: u8) -> Stamp {
    let counter = (0..=u64::MAX)
        .find(|&c| leading_zero_bits(&work(scope, payload, challenge, c)) >= bits as u32)
        .expect("no u64 counter satisfies the requested work");
    Stamp {
        scope: scope.into(),
        payload: hex(payload),
        challenge: hex(challenge),
        counter,
        bits,
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Refusal {
    BadStamp,
    WeakStamp,
    StampMismatch,
    StaleChallenge,
}

impl Refusal {
    pub fn code(self) -> &'static str {
        match self {
            Refusal::BadStamp => "bad_stamp",
            Refusal::WeakStamp => "weak_stamp",
            Refusal::StampMismatch => "stamp_mismatch",
            Refusal::StaleChallenge => "stale_challenge",
        }
    }
}

impl std::fmt::Display for Refusal {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str(self.code())
    }
}
impl std::error::Error for Refusal {}

/// Exactly the five fields, each well-shaped; anything else is `bad_stamp`.
pub fn shape(v: &Value) -> Option<Stamp> {
    let o = v.as_object()?;
    let keys: BTreeSet<&str> = o.keys().map(String::as_str).collect();
    if keys != BTreeSet::from(["bits", "challenge", "counter", "payload", "scope"]) {
        return None;
    }
    let s: Stamp = serde_json::from_value(v.clone()).ok()?;
    (valid_scope(&s.scope) && unhex32(&s.payload).is_some() && unhex32(&s.challenge).is_some())
        .then_some(s)
}

/// Checks shape, strength, freshness, then work; consumes the challenge only on success.
pub fn verify(
    stamp: &Value,
    minimum: u8,
    known: &BTreeSet<H>,
    used: &mut BTreeSet<H>,
) -> Result<Stamp, Refusal> {
    let s = shape(stamp).ok_or(Refusal::BadStamp)?;
    if s.bits < minimum {
        return Err(Refusal::WeakStamp);
    }
    let (p, c) = (unhex32(&s.payload).unwrap(), unhex32(&s.challenge).unwrap());
    if !known.contains(&c) || used.contains(&c) {
        return Err(Refusal::StaleChallenge);
    }
    if leading_zero_bits(&work(&s.scope, &p, &c, s.counter)) < s.bits as u32 {
        return Err(Refusal::StampMismatch);
    }
    used.insert(c);
    Ok(s)
}

#[cfg(test)]
pub(crate) mod tests {
    use super::*;
    use serde_json::json;

    pub const VECTORS: &str = include_str!("../vectors/bit-1/vectors.json");

    /// `vectors/ref/gen.py::bit_vectors`, rendered as `json.dumps(indent=2, sort_keys=True)`.
    pub fn render() -> String {
        let payload = unhex32(&"0123456789abcdef".repeat(4)).unwrap();
        let challenge = [0xf0; 32];
        let known = BTreeSet::from([challenge]);
        let minted: Vec<Stamp> = [0, 8, 12]
            .iter()
            .map(|&b| mint("edge.demo", &payload, &challenge, b))
            .collect();
        let works: Vec<String> = minted
            .iter()
            .map(|s| hex(&work(&s.scope, &payload, &challenge, s.counter)))
            .collect();
        let ok: Vec<bool> = minted
            .iter()
            .map(|s| verify(&json!(s), s.bits, &known, &mut BTreeSet::new()).is_ok())
            .collect();
        assert!(ok.iter().all(|x| *x));
        let mut mismatch = minted[2].clone();
        mismatch.counter += 1;
        while leading_zero_bits(&work("edge.demo", &payload, &challenge, mismatch.counter))
            >= mismatch.bits as u32
        {
            mismatch.counter += 1;
        }
        let mut stale = minted[0].clone();
        stale.challenge = hex(&[0xee; 32]);
        let cases = [
            ("bad_stamp", json!({"scope": "edge.demo"}), 0),
            ("weak_stamp", json!(minted[1]), 9),
            ("stamp_mismatch", json!(mismatch), 12),
            ("stale_challenge", json!(stale), 0),
        ];
        let refusals: Vec<Value> = cases
            .iter()
            .map(|(code, s, min)| {
                let r = verify(s, *min, &known, &mut BTreeSet::new());
                assert_eq!(r.map_err(Refusal::code), Err(*code));
                json!({"case": code, "code": code})
            })
            .collect();
        let v = json!({
            "format": "bit/1",
            "payload": hex(&payload),
            "challenge": hex(&challenge),
            "minted": minted.iter().enumerate().map(|(i, s)| json!({"bits": s.bits, "stamp": s, "work": works[i], "ok": ok[i]})).collect::<Vec<_>>(),
            "refusals": refusals,
        });
        serde_json::to_string_pretty(&v).unwrap() + "\n"
    }

    #[test]
    fn reproduces_bit1_vectors_byte_for_byte() {
        assert_eq!(render(), VECTORS);
    }

    #[test]
    fn challenge_is_consumed_once_and_only_on_success() {
        let (p, c) = ([1; 32], [2; 32]);
        let known = BTreeSet::from([c]);
        let mut used = BTreeSet::new();
        let s = mint("janeway.admit", &p, &c, 4);
        let mut bad = s.clone();
        bad.bits = 40;
        assert_eq!(
            verify(&json!(bad), 4, &known, &mut used),
            Err(Refusal::StampMismatch)
        );
        assert!(used.is_empty());
        assert!(verify(&json!(s), 4, &known, &mut used).is_ok());
        assert_eq!(
            verify(&json!(s), 4, &known, &mut used),
            Err(Refusal::StaleChallenge)
        );
    }
}
