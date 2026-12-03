import Janeway.Vectors

/-- `janeway-vectors DIR` recomputes DIR/git-1/vectors.json and DIR/bit-1/vectors.json. -/
def main (args : List String) : IO UInt32 := do
  let dir : System.FilePath := args.head?.getD "../vectors"
  let read (p : System.FilePath) : IO Lean.Json := do IO.ofExcept (Lean.Json.parse (← IO.FS.readFile p))
  let bad := Janeway.Vectors.git (← read (dir / "git-1" / "vectors.json")) ++
    Janeway.Vectors.bit (← read (dir / "bit-1" / "vectors.json"))
  for b in bad do IO.eprintln s!"FAIL {b}"
  if bad.isEmpty then IO.println s!"ok {dir}: git-1 and bit-1 vectors reproduce"
  return if bad.isEmpty then 0 else 1
