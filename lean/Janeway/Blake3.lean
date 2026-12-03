/-! BLAKE3-256 (unkeyed hash mode), used to re-check git/1 traces and bit/1 stamps. -/
namespace Janeway.Blake3

def IV : Array UInt32 := #[
  0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]

def perm : Array Nat := #[2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8]

def chunkStart : UInt32 := 1
def chunkEnd : UInt32 := 2
def parent : UInt32 := 4
def root : UInt32 := 8

@[inline] def rotr (x : UInt32) (n : UInt32) : UInt32 := (x >>> n) ||| (x <<< (32 - n))

def g (s : Array UInt32) (a b c d : Nat) (x y : UInt32) : Array UInt32 := Id.run do
  let mut s := s
  s := s.set! a (s[a]! + s[b]! + x)
  s := s.set! d (rotr (s[d]! ^^^ s[a]!) 16)
  s := s.set! c (s[c]! + s[d]!)
  s := s.set! b (rotr (s[b]! ^^^ s[c]!) 12)
  s := s.set! a (s[a]! + s[b]! + y)
  s := s.set! d (rotr (s[d]! ^^^ s[a]!) 8)
  s := s.set! c (s[c]! + s[d]!)
  s := s.set! b (rotr (s[b]! ^^^ s[c]!) 7)
  return s

def round (s : Array UInt32) (m : Array UInt32) : Array UInt32 :=
  let s := g s 0 4 8 12 m[0]! m[1]!
  let s := g s 1 5 9 13 m[2]! m[3]!
  let s := g s 2 6 10 14 m[4]! m[5]!
  let s := g s 3 7 11 15 m[6]! m[7]!
  let s := g s 0 5 10 15 m[8]! m[9]!
  let s := g s 1 6 11 12 m[10]! m[11]!
  let s := g s 2 7 8 13 m[12]! m[13]!
  g s 3 4 9 14 m[14]! m[15]!

/-- The first eight output words of the compression function. -/
def compress (cv : Array UInt32) (m : Array UInt32) (counter : UInt64) (len flags : UInt32) :
    Array UInt32 := Id.run do
  let mut s := cv ++ IV.extract 0 4 ++ #[counter.toUInt32, (counter >>> 32).toUInt32, len, flags]
  let mut m := m
  for r in [0:7] do
    s := round s m
    if r < 6 then m := perm.map (m[·]!)
  return (List.range 8).toArray.map fun i => s[i]! ^^^ s[i+8]!

def words (b : ByteArray) (off len : Nat) : Array UInt32 :=
  (List.range 16).toArray.map fun w => Id.run do
    let mut x : UInt32 := 0
    for i in [0:4] do
      let j := 4 * w + i
      if j < len then x := x ||| (b[off + j]!.toUInt32 <<< (8 * i).toUInt32)
    return x

def chunkCV (b : ByteArray) (idx : Nat) (isRoot : Bool) : Array UInt32 := Id.run do
  let off := 1024 * idx
  let len := min 1024 (b.size - off)
  let nb := max 1 ((len + 63) / 64)
  let mut cv := IV
  for k in [0:nb] do
    let bl := min 64 (len - 64 * k)
    let f := (if k == 0 then chunkStart else 0) ||| (if k + 1 == nb then chunkEnd else 0) |||
      (if k + 1 == nb && isRoot then root else 0)
    cv := compress cv (words b (off + 64 * k) bl) idx.toUInt64 bl.toUInt32 f
  return cv

def pow2Below (n : Nat) : Nat := Id.run do
  let mut p := 1
  for _ in [0:64] do
    if 2 * p < n then p := 2 * p
  return p

/-- The chunk tree over `n` chunks from `lo`; `fuel` bounds the depth (64 covers any input). -/
def tree (b : ByteArray) (lo n : Nat) (isRoot : Bool) : Nat → Array UInt32
  | 0 => chunkCV b lo isRoot
  | fuel + 1 =>
    if n ≤ 1 then chunkCV b lo isRoot
    else
      let l := pow2Below n
      compress IV (tree b lo l false fuel ++ tree b (lo + l) (n - l) false fuel) 0 64
        (parent ||| if isRoot then root else 0)

def hash (b : ByteArray) : ByteArray := Id.run do
  let h := tree b 0 (max 1 ((b.size + 1023) / 1024)) true 64
  let mut o := ByteArray.empty
  for w in h do
    for i in [0:4] do
      o := o.push (w >>> (8 * i).toUInt32).toUInt8
  return o

def hexChar (n : UInt8) : Char := "0123456789abcdef".toList[n.toNat]!

def hex (b : ByteArray) : String :=
  String.ofList (b.toList.flatMap fun (x : UInt8) => [hexChar (x >>> 4), hexChar (x &&& 0xf)])

def hexString (s : String) : String := hex (hash s.toUTF8)

def iota (n : Nat) : ByteArray := ⟨(List.range n).toArray.map fun i => (i % 251).toUInt8⟩

example : hexString "" = "af1349b9f5f9a1a6a0404dea36dcc9499bcb25c9adc112b7cc9a93cae41f3262" := by native_decide
example : hex (hash (iota 1)) = "2d3adedff11b61f14c886e35afa036736dcd87a74d27b5c1510225d0f592e213" := by native_decide
example : hex (hash (iota 1023)) = "10108970eeda3eb932baac1428c7a2163b0e924c9a9e25b35bba72b28f70bd11" := by native_decide
example : hex (hash (iota 1025)) = "d00278ae47eb27b34faecf67b4fe263f82d5412916c1ffd97c8cb7fb814b8444" := by native_decide
example : hex (hash (iota 3073)) = "7124b49501012f81cc7f11ca069ec9226cecb8a2c850cfe644e327d22d3e1cd3" := by native_decide

end Janeway.Blake3
