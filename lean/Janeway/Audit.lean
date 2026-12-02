import Lean.Data.Json
import Janeway.Sha256
import Janeway.Rule
/-! Re-checks a janeway run independently of the Rust code that wrote it. -/
namespace Janeway
open Lean (Json)

def genesis : String := String.ofList (List.replicate 64 '0')

def str (j : Json) (k : String) : String := (j.getObjValD k).getStr?.toOption.getD ""
def bool (j : Json) (k : String) : Bool := (j.getObjValD k).getBool?.toOption.getD false

def verdict : String → Verdict
  | "pass" => .pass
  | "fail" => .fail
  | _ => .error

def Outcome.name : Outcome → String
  | .refutes => "refutes" | .corroborates => "corroborates"
  | .vacuous => "vacuous" | .inconclusive => "inconclusive"
  | .insensitive => "insensitive" | .flaky => "flaky"

def Status.name : Status → String
  | .corroborated => "corroborated" | .refuted => "refuted" | .inconclusive => "inconclusive"
  | .unfalsifiable => "unfalsifiable" | .illFormed => "ill-formed" | .flaky => "flaky"

/-- Splits `<hash> <prev> <payload>` and checks every link. -/
def chain (text : String) : Except String (String × Array Json) := do
  let mut head := genesis
  let mut evs := #[]
  let mut n := 0
  for line in text.splitOn "\n" do
    n := n + 1
    if line.isEmpty then continue
    let h := (line.take 64).toString
    let p := ((line.drop 65).take 64).toString
    let payload := (line.drop 130).toString
    if p != head then throw s!"line {n}: prev does not match head"
    if Sha256.hashString (p ++ " " ++ payload) != h then throw s!"line {n}: hash mismatch"
    evs := evs.push (← Json.parse payload)
    head := h
  return (head, evs)

def fileHash (p : System.FilePath) : IO String := do
  return Sha256.digest (← IO.FS.readBinFile p)

/-- A trace path must stay inside the run bundle. -/
def contained (p : String) : Bool :=
  !p.isEmpty && !p.startsWith "/" && (p.splitOn "/").all (fun s => s != "" && s != "." && s != "..")

def audit (dir : System.FilePath) : IO (String × Nat × List (String × Nat)) := do
  let (head, evs) ← IO.ofExcept (chain (← IO.FS.readFile (dir / "trace.txt")))
  let of (e : String) := evs.filter (str · "e" == e)
  let fail {α} (m : String) : IO α := throw (IO.userError m)
  let some run := (of "run")[0]? | fail "no run event"
  for (role, f) in [("generator", "charter-generator.md"), ("critic", "charter-critic.md")] do
    if str (run.getObjValD role) "charter" != (← fileHash (dir / f)) then fail s!"{role} charter does not match its pin"
  let mut manifest := ""
  for f in of "file" do
    let p := str f "path"
    if !contained p then fail s!"path {p} leaves the run"
    if (← fileHash (dir / "src" / p)) != str f "sha256" then fail s!"src/{p} does not match the trace"
    manifest := manifest ++ s!"{str f "sha256"}  {p}\n"
  if Sha256.hashString manifest != str run "src" then fail "SRC manifest does not match the trace"
  let srcDir := dir / "src"
  let pre := srcDir.toString ++ "/"
  let mut onDisk : Array String := #[]
  for p in ← srcDir.walkDir do
    if !(← p.isDir) then onDisk := onDisk.push (p.toString.drop pre.length).toString
  let listed := (of "file").map (str · "path")
  if onDisk.qsort (· < ·) != listed.qsort (· < ·) then fail "src/ holds files the trace does not list"
  let mut outs : List (String × Outcome) := []
  for k in of "check" do
    let id := str k "id"
    if !contained id || id.contains '/' then fail s!"check id {id} is not a file name"
    if (← fileHash (dir / "checks" / s!"{id}.py")) != str k "code_sha256" then fail s!"check {id} does not match the trace"
    let v (u : String) : Option Verdict :=
      ((of "exec").find? fun x => str x "check" == id && str x "universe" == u).map
        fun x => verdict (str (x.getObjValD "run") "verdict")
    let (some r, some s) := (v "src", v "sham") | fail s!"check {id}: missing runs"
    let o := outcome r (v "src-again") s
    let some rec := (of "outcome").find? (str · "check" == id) | fail s!"check {id}: no outcome"
    if str rec "outcome" != o.name then fail s!"check {id}: recorded {str rec "outcome"}, rule gives {o.name}"
    outs := outs ++ [(str k "claim", o)]
  let mut counts : List (String × Nat) := []
  for c in of "claim" do
    let id := str c "id"
    let fz := ((of "critique").find? (str · "claim" == id)).map (bool · "falsifiable") |>.getD false
    let s := status (bool c "well_formed") fz (outs.filter (·.1 == id) |>.map (·.2))
    let some rec := (of "status").find? (str · "claim" == id) | fail s!"claim {id}: no status"
    if str rec "status" != s.name then fail s!"claim {id}: recorded {str rec "status"}, rule gives {s.name}"
    counts := match counts.lookup s.name with
      | some n => (s.name, n + 1) :: counts.filter (·.1 != s.name)
      | none => (s.name, 1) :: counts
  let some rd := (of "redescribe")[0]? | fail "no redescribe event"
  if (← fileHash (dir / "spec.json")) != str rd "spec_sha256" then fail "spec.json does not match the trace"
  return (head, evs.size, counts)

end Janeway
