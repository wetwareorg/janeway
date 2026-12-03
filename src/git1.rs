//! git/1: the BLAKE3 Merkle-CRDT graph of wetwareorg/catalog `systems/git-1.md`, byte for byte.
//! A graph is a vertex map and an edge set; joins are unions, validated on the union.

use std::collections::{BTreeMap, BTreeSet};

pub type H = [u8; 32];

pub fn b3(data: &[u8]) -> H {
    *blake3::hash(data).as_bytes()
}

pub fn hex(h: &[u8]) -> String {
    h.iter().map(|b| format!("{b:02x}")).collect()
}

pub fn unhex32(s: &str) -> Option<H> {
    if s.len() != 64 || !s.bytes().all(|b| matches!(b, b'0'..=b'9' | b'a'..=b'f')) {
        return None;
    }
    let mut h = [0u8; 32];
    for (i, b) in h.iter_mut().enumerate() {
        *b = u8::from_str_radix(&s[2 * i..2 * i + 2], 16).ok()?;
    }
    Some(h)
}

pub fn lp(data: &[u8]) -> Vec<u8> {
    let mut v = (data.len() as u32).to_be_bytes().to_vec();
    v.extend_from_slice(data);
    v
}

pub fn valid_id(id: &str) -> bool {
    (1..=128).contains(&id.len())
        && id
            .bytes()
            .all(|b| b.is_ascii_alphanumeric() || b"_.:/-".contains(&b))
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Vertex {
    pub id: String,
    pub rank: u64,
    pub payload: H,
}

impl Vertex {
    pub fn new(id: &str, rank: u64, payload: H) -> Self {
        assert!(valid_id(id), "invalid vertex id {id:?}");
        Vertex {
            id: id.into(),
            rank,
            payload,
        }
    }
    pub fn preimage(&self) -> Vec<u8> {
        let mut v = b"git-v/1\0".to_vec();
        v.extend(lp(self.id.as_bytes()));
        v.extend(self.rank.to_be_bytes());
        v.extend(self.payload);
        v
    }
    pub fn vid(&self) -> H {
        b3(&self.preimage())
    }
    pub fn r#ref(&self) -> Ref {
        Ref {
            vid: self.vid(),
            rank: self.rank,
        }
    }
}

#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord)]
pub struct Ref {
    pub vid: H,
    pub rank: u64,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Edge {
    pub label: String,
    pub src: Vec<Ref>,
    pub tgt: Vec<Ref>,
    pub proof: H,
}

fn refs(rs: &[Ref]) -> Vec<u8> {
    let mut o = rs.to_vec();
    o.sort_by_key(|r| r.vid);
    let mut v = (o.len() as u32).to_be_bytes().to_vec();
    for r in o {
        v.extend(r.vid);
        v.extend(r.rank.to_be_bytes());
    }
    v
}

impl Edge {
    /// An edge with its references sorted by vid, as validation requires.
    pub fn new(label: &str, mut src: Vec<Ref>, mut tgt: Vec<Ref>, proof: H) -> Self {
        src.sort_by_key(|r| r.vid);
        tgt.sort_by_key(|r| r.vid);
        Edge {
            label: label.into(),
            src,
            tgt,
            proof,
        }
    }
    pub fn preimage(&self) -> Vec<u8> {
        let mut v = b"git-e/1\0".to_vec();
        v.extend(lp(self.label.as_bytes()));
        v.extend(refs(&self.src));
        v.extend(refs(&self.tgt));
        v.extend(self.proof);
        v
    }
    pub fn eid(&self) -> H {
        b3(&self.preimage())
    }
}

/// Vertices keyed by vid, edges by eid. `digest` is swappable so a collision can be exercised.
#[derive(Clone, Debug, Default, PartialEq, Eq)]
pub struct Graph {
    pub vertices: BTreeMap<H, Vertex>,
    pub edges: BTreeMap<H, Edge>,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Refusal {
    RankViolation,
    EmptySources,
    EmptyTargets,
    UnknownVertex,
    UnsortedOrDup,
    RankMismatch,
    Collision,
}

impl Refusal {
    pub fn code(self) -> &'static str {
        match self {
            Refusal::RankViolation => "rank_violation",
            Refusal::EmptySources => "empty_sources",
            Refusal::EmptyTargets => "empty_targets",
            Refusal::UnknownVertex => "unknown_vertex",
            Refusal::UnsortedOrDup => "unsorted_or_dup",
            Refusal::RankMismatch => "rank_mismatch",
            Refusal::Collision => "collision",
        }
    }
}

impl std::fmt::Display for Refusal {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str(self.code())
    }
}
impl std::error::Error for Refusal {}

type Digest = fn(&[u8]) -> H;

impl Graph {
    pub fn add_vertex(&mut self, v: Vertex) -> Result<H, Refusal> {
        self.add_vertex_with(v, b3)
    }
    fn add_vertex_with(&mut self, v: Vertex, d: Digest) -> Result<H, Refusal> {
        let k = d(&v.preimage());
        match self.vertices.get(&k) {
            Some(p) if *p != v => Err(Refusal::Collision),
            _ => {
                self.vertices.insert(k, v);
                Ok(k)
            }
        }
    }
    pub fn add_edge(&mut self, e: Edge) -> H {
        let k = e.eid();
        self.edges.insert(k, e);
        k
    }
    #[allow(dead_code)] // catalog API, exercised by the vector tests
    pub fn from_parts(vs: Vec<Vertex>, es: Vec<Edge>) -> Result<Self, Refusal> {
        Self::from_parts_with(vs, es, b3)
    }
    fn from_parts_with(vs: Vec<Vertex>, es: Vec<Edge>, d: Digest) -> Result<Self, Refusal> {
        let mut g = Graph::default();
        for v in vs {
            g.add_vertex_with(v, d)?;
        }
        for e in es {
            g.edges.insert(d(&e.preimage()), e);
        }
        Ok(g)
    }

    /// Vertex-map union and edge-set union; one vid naming two vertex tuples is a collision.
    pub fn join(&self, other: &Graph) -> Result<Graph, Refusal> {
        let mut g = self.clone();
        for (k, v) in &other.vertices {
            match g.vertices.get(k) {
                Some(p) if p != v => return Err(Refusal::Collision),
                _ => {
                    g.vertices.insert(*k, v.clone());
                }
            }
        }
        for (k, e) in &other.edges {
            g.edges.insert(*k, e.clone());
        }
        Ok(g)
    }

    /// D2, D4, D3, D5, D1 per edge, in the reference implementation's order.
    pub fn validate(&self) -> Result<(), Refusal> {
        for e in self.edges.values() {
            if e.src.is_empty() {
                return Err(Refusal::EmptySources);
            }
            if e.tgt.is_empty() {
                return Err(Refusal::EmptyTargets);
            }
            for rs in [&e.src, &e.tgt] {
                if rs.windows(2).any(|w| w[0].vid >= w[1].vid) {
                    return Err(Refusal::UnsortedOrDup);
                }
            }
            let all = || e.src.iter().chain(&e.tgt);
            if all().any(|r| !self.vertices.contains_key(&r.vid)) {
                return Err(Refusal::UnknownVertex);
            }
            if all().any(|r| self.vertices[&r.vid].rank != r.rank) {
                return Err(Refusal::RankMismatch);
            }
            if e.src.iter().any(|s| e.tgt.iter().any(|t| s.rank >= t.rank)) {
                return Err(Refusal::RankViolation);
            }
        }
        Ok(())
    }

    pub fn join_validated(&self, delta: &Graph) -> Result<Graph, Refusal> {
        let g = self.join(delta)?;
        g.validate()?;
        Ok(g)
    }

    pub fn root(&self) -> H {
        let mut v = b"git-root/1\0".to_vec();
        v.extend(trie(self.vertices.keys().copied()));
        v.extend(trie(self.edges.keys().copied()));
        b3(&v)
    }

    pub fn max_rank(&self) -> u64 {
        self.vertices.values().map(|v| v.rank).max().unwrap_or(0)
    }
}

/// `"git1" || root(G) || root(Δ) || root(G ⊔ Δ) || u64_be(max_rank)`: 108 bytes.
pub fn step(prev: &Graph, delta: &Graph) -> Result<Vec<u8>, Refusal> {
    let next = prev.join_validated(delta)?;
    prev.validate()?;
    let mut v = b"git1".to_vec();
    v.extend(prev.root());
    v.extend(delta.root());
    v.extend(next.root());
    v.extend(next.max_rank().to_be_bytes());
    Ok(v)
}

fn bit(k: &H, d: usize) -> u8 {
    (k[d / 8] >> (7 - d % 8)) & 1
}

/// The compressed binary trie of a key set, split at the first differing bit, MSB first.
pub fn trie(keys: impl IntoIterator<Item = H>) -> H {
    let ks: Vec<H> = keys
        .into_iter()
        .collect::<BTreeSet<_>>()
        .into_iter()
        .collect();
    tree(&ks, 0)
}

fn tree(ks: &[H], depth: usize) -> H {
    match ks {
        [] => [0; 32],
        [k] => {
            let mut v = b"git-leaf/1\0".to_vec();
            v.extend(k);
            b3(&v)
        }
        _ => {
            let d = (depth..256)
                .find(|&d| ks.iter().any(|k| bit(k, d) != bit(&ks[0], d)))
                .unwrap();
            // Sorted keys sharing bits before d split into a 0-run then a 1-run.
            let cut = ks.iter().position(|k| bit(k, d) == 1).unwrap();
            let mut v = b"git-node/1\0".to_vec();
            v.extend(tree(&ks[..cut], d + 1));
            v.extend(tree(&ks[cut..], d + 1));
            b3(&v)
        }
    }
}

/// One sibling per split from the root down to `key`'s leaf: `(depth, sibling subtree hash)`.
#[allow(dead_code)] // catalog API, exercised by the vector tests
pub fn proof(keys: &BTreeSet<H>, key: &H) -> Option<Vec<(u16, H)>> {
    let ks: Vec<H> = keys.iter().copied().collect();
    if !keys.contains(key) {
        return None;
    }
    let (mut lo, mut hi, mut depth, mut path) = (0, ks.len(), 0usize, vec![]);
    while hi - lo > 1 {
        let s = &ks[lo..hi];
        let d = (depth..256)
            .find(|&d| s.iter().any(|k| bit(k, d) != bit(&s[0], d)))
            .unwrap();
        let cut = lo + s.iter().position(|k| bit(k, d) == 1).unwrap();
        if bit(key, d) == 0 {
            path.push((d as u16, tree(&ks[cut..hi], d + 1)));
            hi = cut;
        } else {
            path.push((d as u16, tree(&ks[lo..cut], d + 1)));
            lo = cut;
        }
        depth = d + 1;
    }
    Some(path)
}

/// Recomputes a trie root from a key and its sibling path.
#[allow(dead_code)] // catalog API, exercised by the vector tests
pub fn verify_proof(key: &H, path: &[(u16, H)], root: &H) -> bool {
    let mut v = b"git-leaf/1\0".to_vec();
    v.extend(key);
    let mut h = b3(&v);
    let mut last = 256usize;
    for (d, sib) in path.iter().rev() {
        let d = *d as usize;
        if d >= last {
            return false;
        }
        last = d;
        let mut v = b"git-node/1\0".to_vec();
        if bit(key, d) == 0 {
            v.extend(h);
            v.extend(sib);
        } else {
            v.extend(sib);
            v.extend(h);
        }
        h = b3(&v);
    }
    h == *root
}

#[cfg(test)]
pub(crate) mod tests {
    use super::*;
    use serde_json::{Value, json};

    pub const VECTORS: &str = include_str!("../vectors/git-1/vectors.json");

    fn rep(b: u8) -> H {
        [b; 32]
    }

    fn refusal(code: &str, r: Result<(), Refusal>) -> Value {
        assert_eq!(r.map_err(Refusal::code), Err(code));
        json!({"code": code})
    }

    /// `vectors/ref/gen.py::git_vectors`, rendered as `json.dumps(indent=2, sort_keys=True)`.
    pub fn render() -> String {
        let zero = [0u8; 32];
        let vs = vec![
            Vertex::new("alpha:1", 0, rep(0x00)),
            Vertex::new("beta:2", 1, rep(0x11)),
            Vertex::new("gamma:3", 2, rep(0x22)),
            Vertex::new("delta:4", 3, rep(0x33)),
            Vertex::new("epsilon:5", 4, rep(0x44)),
        ];
        let rs: Vec<Ref> = vs.iter().map(Vertex::r#ref).collect();
        let es = vec![
            Edge::new("links", vec![rs[0]], vec![rs[1]], zero),
            Edge::new("supports", vec![rs[1]], vec![rs[2]], rep(0x01)),
            Edge::new("supports", vec![rs[2]], vec![rs[3]], rep(0x02)),
            Edge::new("supports", vec![rs[3]], vec![rs[4]], rep(0x03)),
        ];
        let full = Graph::from_parts(vs.clone(), es.clone()).unwrap();
        full.validate().unwrap();
        let prev = Graph::from_parts(vs[..2].to_vec(), es[..1].to_vec()).unwrap();
        let delta = Graph::from_parts(vs[2..].to_vec(), es[1..].to_vec()).unwrap();
        let joined = prev.join_validated(&delta).unwrap();
        let st = step(&prev, &delta).unwrap();
        let laws: Vec<Graph> = (2..5)
            .map(|i| Graph::from_parts(vec![vs[i].clone()], vec![]).unwrap())
            .collect();
        let j = |a: &Graph, b: &Graph| a.join(b).unwrap();
        let assoc = j(&j(&laws[0], &laws[1]), &laws[2]) == j(&laws[0], &j(&laws[1], &laws[2]));
        let comm = j(&laws[0], &laws[1]) == j(&laws[1], &laws[0]);
        let idem = j(&laws[0], &laws[0]) == laws[0];

        let g = |v: Vec<Vertex>, e: Vec<Edge>| Graph::from_parts(v, e).unwrap().validate();
        let raw = |label: &str, src: Vec<Ref>, tgt: Vec<Ref>| Edge {
            label: label.into(),
            src,
            tgt,
            proof: zero,
        };
        let mut sorted = vec![rs[0], rs[1]];
        sorted.sort_by_key(|r| r.vid);
        let unsorted: Vec<Ref> = sorted.iter().rev().copied().collect();
        let d1 = [
            Vertex::new("rank:a", 1, rep(0xa1)),
            Vertex::new("rank:b", 1, rep(0xb1)),
        ];
        let collide = Graph::from_parts_with(
            vec![vs[0].clone(), Vertex::new("collision:other", 9, rep(0x99))],
            vec![],
            |_| [0xcc; 32],
        )
        .and_then(|g| g.validate());
        let refusals = vec![
            (
                "D1_rank_violation",
                "rank_violation",
                g(
                    d1.to_vec(),
                    vec![raw("equal", vec![d1[0].r#ref()], vec![d1[1].r#ref()])],
                ),
            ),
            (
                "D2_empty_sources",
                "empty_sources",
                g(vec![vs[0].clone()], vec![raw("empty", vec![], vec![rs[0]])]),
            ),
            (
                "D2_empty_targets",
                "empty_targets",
                g(vec![vs[0].clone()], vec![raw("empty", vec![rs[0]], vec![])]),
            ),
            (
                "D3_unknown_vertex",
                "unknown_vertex",
                g(
                    vec![vs[1].clone()],
                    vec![raw(
                        "unknown",
                        vec![Ref {
                            vid: rep(0x77),
                            rank: 0,
                        }],
                        vec![rs[1]],
                    )],
                ),
            ),
            (
                "D4_unsorted_or_dup",
                "unsorted_or_dup",
                g(
                    vs[..3].to_vec(),
                    vec![raw("unsorted", unsorted, vec![rs[2]])],
                ),
            ),
            (
                "D5_rank_mismatch",
                "rank_mismatch",
                g(
                    vs[..2].to_vec(),
                    vec![raw(
                        "wrong-rank",
                        vec![rs[0]],
                        vec![Ref {
                            vid: rs[1].vid,
                            rank: 7,
                        }],
                    )],
                ),
            ),
            ("D6_collision", "collision", collide),
        ];
        let refusals: Vec<Value> = refusals
            .into_iter()
            .map(|(case, code, r)| {
                let mut v = refusal(code, r);
                v["case"] = json!(case);
                v
            })
            .collect();
        let tries: Vec<Value> = [0usize, 1, 2, 5]
            .iter()
            .map(|&n| json!({"key_count": n, "root": hex(&trie(rs[..n].iter().map(|r| r.vid)))}))
            .collect();
        let deltas: Vec<String> = laws.iter().map(|g| hex(&g.root())).collect();
        let v = json!({
            "format": "git/1",
            "vid": hex(&vs[0].vid()),
            "eid": hex(&es[0].eid()),
            "trie_roots": tries,
            "root": hex(&full.root()),
            "step": {
                "length": st.len(),
                "hex": hex(&st),
                "previous_root": hex(&prev.root()),
                "delta_root": hex(&delta.root()),
                "next_root": hex(&joined.root()),
            },
            "join_laws": {
                "delta_roots": deltas,
                "associative": assoc, "commutative": comm, "idempotent": idem,
            },
            "delta_prev_reference": {
                "previous_vid": hex(&rs[1].vid),
                "delta_contains_previous_vertex": delta.vertices.contains_key(&rs[1].vid),
                "joined_root": hex(&joined.root()),
            },
            "refusals": refusals,
        });
        serde_json::to_string_pretty(&v).unwrap() + "\n"
    }

    #[test]
    fn reproduces_git1_vectors_byte_for_byte() {
        assert_eq!(render(), VECTORS);
    }

    #[test]
    fn step_is_108_bytes_and_proofs_verify() {
        let vs: Vec<Vertex> = (0..9u8)
            .map(|i| Vertex::new(&format!("v:{i}"), i as u64, [i; 32]))
            .collect();
        let keys: BTreeSet<H> = vs.iter().map(Vertex::vid).collect();
        let root = trie(keys.iter().copied());
        for k in &keys {
            let p = proof(&keys, k).unwrap();
            assert!(verify_proof(k, &p, &root));
            assert!(!verify_proof(&[0x55; 32], &p, &root));
        }
        let a = Graph::from_parts(vs[..4].to_vec(), vec![]).unwrap();
        let b = Graph::from_parts(vs[3..].to_vec(), vec![]).unwrap();
        assert_eq!(step(&a, &b).unwrap().len(), 108);
        assert_eq!(a.join(&b).unwrap().root(), b.join(&a).unwrap().root());
    }
}
