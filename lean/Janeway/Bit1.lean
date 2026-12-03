import Janeway.Git1
/-! bit/1 (wetwareorg/catalog `systems/bit-1.md`): Hashcash stamps that admit a git/1 edge
without entering the graph core. -/
namespace Janeway.Bit1
open Janeway.Git1 (b3 lp u64be tag)

def validScope (s : String) : Bool :=
  1 ≤ s.length && s.length ≤ 64 && s.all fun (c : Char) => c.isLower || c.isDigit || "_.:/-".contains c

def work (scope : String) (payload challenge : ByteArray) (counter : UInt64) : ByteArray :=
  b3 (tag "bit/1" ++ lp scope.toUTF8 ++ payload ++ challenge ++ u64be counter)

def leadingZeroBits (h : ByteArray) : Nat := Id.run do
  let mut n := 0
  for b in h.toList do
    if b == 0 then n := n + 8
    else
      let mut k := 0
      while k < 8 && (b >>> (7 - k).toUInt8) &&& 1 == 0 do k := k + 1
      return n + k
  return n

/-- The first counter from zero whose work meets `bits`, searching at most `limit` counters. -/
def mint (scope : String) (payload challenge : ByteArray) (bits limit : Nat) : Option UInt64 :=
  (List.range limit).find? (fun c => leadingZeroBits (work scope payload challenge c.toUInt64) ≥ bits)
    |>.map (·.toUInt64)

/-- Strength, freshness, then work; `none` admits and the caller consumes the challenge. -/
def verify (scope : String) (payload challenge : ByteArray) (counter : UInt64) (bits minimum : Nat)
    (fresh : Bool) : Option String :=
  if !validScope scope || payload.size != 32 || challenge.size != 32 || bits > 255 then some "bad_stamp"
  else if bits < minimum then some "weak_stamp"
  else if !fresh then some "stale_challenge"
  else if leadingZeroBits (work scope payload challenge counter) < bits then some "stamp_mismatch"
  else none

end Janeway.Bit1
