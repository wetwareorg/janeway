import Lean.Data.Json
import Janeway.Git1
import Janeway.Bit1
/-! Recomputes wetwareorg/catalog's git-1 and bit-1 vectors (`vectors/ref/gen.py`) in Lean. -/
namespace Janeway.Vectors
open Lean (Json)
open Janeway.Git1
open Janeway.Blake3 (hex)

def unhex (s : String) : ByteArray := Id.run do
  let d (c : Char) : UInt8 := if c.isDigit then (c.toNat - '0'.toNat).toUInt8 else (c.toNat - 'a'.toNat + 10).toUInt8
  let cs := s.toList.toArray
  let mut o := ByteArray.empty
  for i in [0:cs.size / 2] do
    o := o.push (d cs[2*i]! * 16 + d cs[2*i+1]!)
  return o

def get (j : Json) (path : List String) : Json := path.foldl (fun j k => j.getObjValD k) j
def gs (j : Json) (path : List String) : String := (get j path).getStr?.toOption.getD "?"

def sortRefs (rs : Array Ref) : Array Ref := rs.qsort fun a b => lt a.vid b.vid

/-- Each mismatch, as `what: lean ≠ catalog`. -/
def git (v : Json) : Array String := Id.run do
  let vs : Array Vertex := #[⟨"alpha:1", 0, rep 0x00⟩, ⟨"beta:2", 1, rep 0x11⟩, ⟨"gamma:3", 2, rep 0x22⟩,
    ⟨"delta:4", 3, rep 0x33⟩, ⟨"epsilon:5", 4, rep 0x44⟩]
  let rs := vs.map fun x => (⟨x.vid, x.rank⟩ : Ref)
  let es : Array Edge := #[⟨"links", #[rs[0]!], #[rs[1]!], zero32⟩, ⟨"supports", #[rs[1]!], #[rs[2]!], rep 1⟩,
    ⟨"supports", #[rs[2]!], #[rs[3]!], rep 2⟩, ⟨"supports", #[rs[3]!], #[rs[4]!], rep 3⟩]
  let full : Graph := ⟨vs, es⟩
  let prev : Graph := ⟨vs.extract 0 2, es.extract 0 1⟩
  let delta : Graph := ⟨vs.extract 2 5, es.extract 1 4⟩
  let mut bad := #[]
  let mut checks : Array (String × String × String) := #[
    ("vid", hex vs[0]!.vid, gs v ["vid"]), ("eid", hex es[0]!.eid, gs v ["eid"]),
    ("root", hex full.root, gs v ["root"]), ("step", hex (step prev delta), gs v ["step", "hex"]),
    ("next_root", hex (prev.join delta).root, gs v ["step", "next_root"])]
  let tries := (get v ["trie_roots"]).getArr?.toOption.getD #[]
  for (n, t) in [0, 1, 2, 5].zip tries.toList do
    checks := checks.push (s!"trie {n}", hex (trie ((rs.extract 0 n).map (·.vid))), gs t ["root"])
  let deltas := (get v ["join_laws", "delta_roots"]).getArr?.toOption.getD #[]
  for (i, d) in [2, 3, 4].zip deltas.toList do
    checks := checks.push (s!"delta {i}", hex (Graph.root ⟨#[vs[i]!], #[]⟩), d.getStr?.toOption.getD "?")
  let d1 : Array Vertex := #[⟨"rank:a", 1, rep 0xa1⟩, ⟨"rank:b", 1, rep 0xb1⟩]
  let r (x : Vertex) : Ref := ⟨x.vid, x.rank⟩
  let refusals : List (String × Graph) := [
    ("rank_violation", ⟨d1, #[⟨"equal", #[r d1[0]!], #[r d1[1]!], zero32⟩]⟩),
    ("empty_sources", ⟨#[vs[0]!], #[⟨"empty", #[], #[rs[0]!], zero32⟩]⟩),
    ("empty_targets", ⟨#[vs[0]!], #[⟨"empty", #[rs[0]!], #[], zero32⟩]⟩),
    ("unknown_vertex", ⟨#[vs[1]!], #[⟨"unknown", #[⟨rep 0x77, 0⟩], #[rs[1]!], zero32⟩]⟩),
    ("unsorted_or_dup", ⟨vs.extract 0 3, #[⟨"unsorted", (sortRefs #[rs[0]!, rs[1]!]).reverse, #[rs[2]!], zero32⟩]⟩),
    ("rank_mismatch", ⟨vs.extract 0 2, #[⟨"wrong-rank", #[rs[0]!], #[⟨rs[1]!.vid, 7⟩], zero32⟩]⟩)]
  for (code, g) in refusals do
    checks := checks.push (s!"refusal {code}", g.validate.getD "accepted", code)
  checks := checks.push ("valid", full.validate.getD "accepted", "accepted")
  for (what, mine, theirs) in checks do
    if mine != theirs then bad := bad.push s!"git-1 {what}: {mine} ≠ {theirs}"
  return bad

def bit (v : Json) : Array String := Id.run do
  let payload := unhex (gs v ["payload"])
  let challenge := unhex (gs v ["challenge"])
  let mut bad := #[]
  for m in (get v ["minted"]).getArr?.toOption.getD #[] do
    let bits := (get m ["bits"]).getNat?.toOption.getD 0
    let counter := (get m ["stamp", "counter"]).getNat?.toOption.getD 0
    let mine := Bit1.mint "edge.demo" payload challenge bits 1000000
    if mine != some counter.toUInt64 then bad := bad.push s!"bit-1 counter {bits}: {mine} ≠ {counter}"
    let w := hex (Bit1.work "edge.demo" payload challenge counter.toUInt64)
    if w != gs m ["work"] then bad := bad.push s!"bit-1 work {bits}: {w} ≠ {gs m ["work"]}"
    if (Bit1.verify "edge.demo" payload challenge counter.toUInt64 bits bits true).isSome then
      bad := bad.push s!"bit-1 stamp {bits} refused"
  let c12 := (Bit1.mint "edge.demo" payload challenge 12 1000000).getD 0
  let next := ((List.range 100000).map (c12 + 1 + ·.toUInt64)).find? fun c =>
    Bit1.leadingZeroBits (Bit1.work "edge.demo" payload challenge c) < 12
  let c8 := (Bit1.mint "edge.demo" payload challenge 8 1000000).getD 0
  let cases := [("weak_stamp", Bit1.verify "edge.demo" payload challenge c8 8 9 true),
    ("stamp_mismatch", Bit1.verify "edge.demo" payload challenge (next.getD 0) 12 12 true),
    ("stale_challenge", Bit1.verify "edge.demo" payload (rep 0xee) 0 0 0 false),
    ("bad_stamp", Bit1.verify "EDGE" payload challenge 0 0 0 true)]
  for (code, got) in cases do
    if got != some code then bad := bad.push s!"bit-1 refusal {code}: {got}"
  return bad

end Janeway.Vectors
