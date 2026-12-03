import Janeway.Blake3
/-! git/1 (wetwareorg/catalog `systems/git-1.md`): vertex and edge identities, the compressed
binary Merkle trie, graph roots, validation and the 108-byte step. -/
namespace Janeway.Git1
open Janeway.Blake3 (hash hex)

def b3 := hash

def lp (b : ByteArray) : ByteArray :=
  let n := b.size.toUInt32
  ⟨#[(n >>> 24).toUInt8, (n >>> 16).toUInt8, (n >>> 8).toUInt8, n.toUInt8]⟩ ++ b

def u64be (x : UInt64) : ByteArray :=
  ⟨(List.range 8).toArray.map fun i => (x >>> (8 * (7 - i)).toUInt64).toUInt8⟩

def u32be (x : Nat) : ByteArray :=
  let n := x.toUInt32
  ⟨#[(n >>> 24).toUInt8, (n >>> 16).toUInt8, (n >>> 8).toUInt8, n.toUInt8]⟩

def tag (s : String) : ByteArray := s.toUTF8.push 0

def validId (id : String) : Bool :=
  1 ≤ id.length && id.length ≤ 128 && id.all fun (c : Char) => c.isAlphanum || "_.:/-".contains c

structure Vertex where
  id : String
  rank : UInt64
  payload : ByteArray
deriving Inhabited

structure Ref where
  vid : ByteArray
  rank : UInt64
deriving Inhabited

structure Edge where
  label : String
  src : Array Ref
  tgt : Array Ref
  proof : ByteArray
deriving Inhabited

def Vertex.vid (v : Vertex) : ByteArray :=
  b3 (tag "git-v/1" ++ lp v.id.toUTF8 ++ u64be v.rank ++ v.payload)

def lt (a b : ByteArray) : Bool := hex a < hex b

def refs (rs : Array Ref) : ByteArray :=
  (rs.qsort (fun a b => lt a.vid b.vid)).foldl (fun acc r => acc ++ r.vid ++ u64be r.rank) (u32be rs.size)

def Edge.eid (e : Edge) : ByteArray :=
  b3 (tag "git-e/1" ++ lp e.label.toUTF8 ++ refs e.src ++ refs e.tgt ++ e.proof)

def bit (k : ByteArray) (d : Nat) : Bool := (k[d / 8]! >>> (7 - d % 8).toUInt8) &&& 1 == 1

def zero32 : ByteArray := ⟨Array.replicate 32 0⟩

/-- Sorted, distinct keys; `fuel` bounds the depth (257 covers 32-byte keys). -/
def tree (ks : Array ByteArray) (depth : Nat) : Nat → ByteArray
  | 0 => zero32
  | fuel + 1 =>
    if ks.size == 0 then zero32
    else if ks.size == 1 then b3 (tag "git-leaf/1" ++ ks[0]!)
    else
      let d := ((List.range 256).drop depth).find? (fun d => ks.any fun k => bit k d != bit ks[0]! d) |>.getD 255
      let l := ks.filter (!bit · d)
      let r := ks.filter (bit · d)
      b3 (tag "git-node/1" ++ tree l (d + 1) fuel ++ tree r (d + 1) fuel)

def dedup (ks : Array ByteArray) : Array ByteArray :=
  (ks.qsort lt).foldl (fun acc k => if acc.back?.map (·.toList) == some k.toList then acc else acc.push k) #[]

def trie (ks : Array ByteArray) : ByteArray := tree (dedup ks) 0 257

structure Graph where
  vertices : Array Vertex
  edges : Array Edge

def Graph.root (g : Graph) : ByteArray :=
  b3 (tag "git-root/1" ++ trie (g.vertices.map (·.vid)) ++ trie (g.edges.map (·.eid)))

def Graph.maxRank (g : Graph) : UInt64 := g.vertices.foldl (fun m v => max m v.rank) 0

def Graph.join (a b : Graph) : Graph := ⟨a.vertices ++ b.vertices, a.edges ++ b.edges⟩

def same (a b : ByteArray) : Bool := a.toList == b.toList

/-- The first refusal, in the reference implementation's order, or `none`. -/
def Graph.validate (g : Graph) : Option String := Id.run do
  let vids := g.vertices.map fun v => (v.vid, v)
  for (k, v) in vids do
    if vids.any fun (k', v') => same k k' && (v'.id != v.id || v'.rank != v.rank || !same v'.payload v.payload) then
      return some "collision"
  let rankOf (r : Ref) : Option UInt64 := (vids.find? fun (k, _) => same k r.vid).map (·.2.rank)
  for e in g.edges do
    if e.src.isEmpty then return some "empty_sources"
    if e.tgt.isEmpty then return some "empty_targets"
    for rs in [e.src, e.tgt] do
      for i in [1:rs.size] do
        if !lt rs[i-1]!.vid rs[i]!.vid then return some "unsorted_or_dup"
    let all := e.src ++ e.tgt
    if all.any fun r => (rankOf r).isNone then return some "unknown_vertex"
    if all.any fun r => rankOf r != some r.rank then return some "rank_mismatch"
    if e.src.any fun s => e.tgt.any fun t => s.rank ≥ t.rank then return some "rank_violation"
  return none

/-- `"git1" || root(G) || root(Δ) || root(G ⊔ Δ) || u64_be(max_rank(G ⊔ Δ))`. -/
def step (prev delta : Graph) : ByteArray :=
  let next := prev.join delta
  "git1".toUTF8 ++ prev.root ++ delta.root ++ next.root ++ u64be next.maxRank

def rep (b : UInt8) : ByteArray := ⟨Array.replicate 32 b⟩

example : hex (Vertex.vid ⟨"alpha:1", 0, rep 0⟩) =
    "84ba6f82195e3af8a7bcdaa33cbb39c02a9e8cb54d5ab7a70753a1ff686e7000" := by native_decide

end Janeway.Git1
