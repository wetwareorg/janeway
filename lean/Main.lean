import Janeway

def main (args : List String) : IO UInt32 := do
  let mut bad := 0
  for d in args do
    try
      let (head, n, counts) ← Janeway.audit d
      IO.println s!"ok {d}: {n} events, head {head}, {counts}"
    catch e =>
      IO.eprintln s!"FAIL {d}: {e}"
      bad := bad + 1
  return if bad == 0 then 0 else 1
