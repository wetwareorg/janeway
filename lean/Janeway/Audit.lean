import Lean.Data.Json
import Std.Data.HashSet
import Janeway.Sha256
import Janeway.Git1
import Janeway.Vectors
import Janeway.Protocol3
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
  | .unfalsifiable => "unfalsifiable" | .illFormed => "ill-formed" | .flaky => "flaky" | .contested => "contested"

def isHash (h : String) : Bool :=
  h.length == 64 && h.all fun c => c.isDigit || ('a' ≤ c && c ≤ 'f')

/-- Splits `<hash> <prev> <payload>` and checks every link. Every line, the last included, ends in
a newline, and there are no blank lines. -/
def chain (text : String) : Except String (String × Array Json) := do
  let mut head := genesis
  let mut evs := #[]
  let mut n := 0
  let lines := text.splitOn "\n"
  if lines.getLast? != some "" then throw "the trace does not end in a newline"
  for line in lines.dropLast do
    n := n + 1
    let h := (line.take 64).toString
    let sp1 := ((line.drop 64).take 1).toString
    let p := ((line.drop 65).take 64).toString
    let sp2 := ((line.drop 129).take 1).toString
    let payload := (line.drop 130).toString
    if !isHash h || !isHash p || sp1 != " " || sp2 != " " || payload.isEmpty then
      throw s!"line {n}: not <hash> <prev> <payload>"
    if p != head then throw s!"line {n}: prev does not match head"
    if Sha256.hashString (p ++ " " ++ payload) != h then throw s!"line {n}: hash mismatch"
    evs := evs.push (← Json.parse payload)
    head := h
  return (head, evs)

/-- A protocol 3 trace, as `src/trace.rs` reads it: each line `<vid> <rank> <parents> <payload>`
is the git/1 vertex `<e>` of rank 1 + max(parent ranks) over b3(payload), joined to its parents
by an edge labelled `<e>`; parents are earlier lines, sorted; only the first line has none, only
the last has no child, and no event repeats. The head is the graph's root. -/
def chainGit1 (text : String) : Except String (String × Array Json) := do
  let lines := text.splitOn "\n"
  if lines.getLast? != some "" then throw "the trace does not end in a newline"
  let mut vs : Array Git1.Vertex := #[]
  let mut es : Array Git1.Edge := #[]
  let mut refs : Array Git1.Ref := #[]
  let mut parented : Std.HashSet String := {}
  let mut evs := #[]
  let mut n := 0
  for line in lines.dropLast do
    n := n + 1
    let some (vid, rest) := (line.splitOn " ").head?.map (fun v => (v, (line.drop (v.length + 1)).toString)) | throw s!"line {n}: empty"
    let rank := (rest.splitOn " ").headD ""
    let rest := (rest.drop (rank.length + 1)).toString
    let ps := (rest.splitOn " ").headD ""
    let payload := (rest.drop (ps.length + 1)).toString
    if payload.isEmpty || rank.isEmpty || !rank.all Char.isDigit then throw s!"line {n}: not <vid> <rank> <parents> <payload>"
    let pids := if ps == "-" then [] else ps.splitOn ","
    let mut parents : Array Git1.Ref := #[]
    for p in pids do
      let some r := refs.find? (Blake3.hex ·.vid == p) | throw s!"line {n}: parent is not an earlier line"
      parents := parents.push r
    for i in [1:parents.size] do
      if !Git1.lt parents[i-1]!.vid parents[i]!.vid then throw s!"line {n}: parents are not sorted and distinct"
    if parents.isEmpty != (n == 1) then throw s!"line {n}: only the first event may have no parent"
    let ev ← Json.parse payload
    let k := str ev "e"
    let kind := if Git1.validId k then k else "event"
    let r := parents.foldl (fun m p => max m (p.rank + 1)) 0
    let v : Git1.Vertex := ⟨kind, r, Git1.b3 payload.toUTF8⟩
    if Blake3.hex v.vid != vid || toString r != rank then throw s!"line {n}: vertex mismatch"
    if refs.any (Blake3.hex ·.vid == vid) then throw s!"line {n}: repeats an earlier event"
    vs := vs.push v
    if !parents.isEmpty then es := es.push ⟨kind, parents, #[⟨v.vid, r⟩], Git1.zero32⟩
    for p in parents do parented := parented.insert (Blake3.hex p.vid)
    refs := refs.push ⟨v.vid, r⟩
    evs := evs.push ev
  let g : Git1.Graph := ⟨vs, es⟩
  if let some e := g.validate then throw s!"git/1 refuses the trace: {e}"
  if (refs.filter fun r => !parented.contains (Blake3.hex r.vid)).size > 1 then
    throw "the trace has more than one event nothing descends from"
  return (Blake3.hex g.root, evs)

/-- A git/1 trace's second field is a decimal rank; a chain's is a 64-hex hash. -/
def isGit1 (text : String) : Bool :=
  let second := ((text.splitOn "\n").headD "").splitOn " " |>.getD 1 ""
  1 ≤ second.length && second.length ≤ 20 && second.all Char.isDigit

/-- Protocol 3 traces are git/1 graphs, older ones SHA-256 chains. -/
def readTrace (text : String) : Except String (String × Array Json) :=
  if isGit1 text then chainGit1 text else chain text

def fileHash (p : System.FilePath) : IO String := do
  return Sha256.digest (← IO.FS.readBinFile p)

/-- A trace path must stay inside the run bundle. -/
def contained (p : String) : Bool :=
  !p.isEmpty && !p.startsWith "/" && (p.splitOn "/").all (fun s => s != "" && s != "." && s != "..")

def nat (j : Json) (k : String) : Option Nat := (j.getObjValD k).getNat?.toOption

def strs (j : Json) (k : String) : List String :=
  match (j.getObjValD k).getArr? with
  | .ok a => a.toList.filterMap (·.getStr?.toOption)
  | .error _ => []

/-- The files under `d`, relative to it and sorted; none if `d` does not exist. -/
def filesUnder (d : System.FilePath) : IO (Array String) := do
  if !(← d.pathExists) then return #[]
  let pre := d.toString ++ "/"
  let mut out := #[]
  for p in ← d.walkDir do
    if (← p.symlinkMetadata).type == .symlink then
      throw (IO.userError s!"{p} is a symlink; a bundle must hold its own files")
    if !(← p.isDir) then out := out.push (p.toString.drop pre.length).toString
  return out.qsort (· < ·)

def sorted (a : Array String) : Array String := a.qsort (· < ·)

/-- The charters and frozen SRC match their pins and the trace lists exactly the files in src/. -/
def checkSrc (dir : System.FilePath) (run : Json) (files : Array Json) : IO Unit := do
  let fail {α} (m : String) : IO α := throw (IO.userError m)
  for (role, f) in [("generator", "charter-generator.md"), ("critic", "charter-critic.md")] do
    if str (run.getObjValD role) "charter" != (← fileHash (dir / f)) then fail s!"{role} charter does not match its pin"
  let mut manifest := ""
  for f in files do
    let p := str f "path"
    if !contained p then fail s!"path {p} leaves the run"
    if (← fileHash (dir / "src" / p)) != str f "sha256" then fail s!"src/{p} does not match the trace"
    manifest := manifest ++ s!"{str f "sha256"}  {p}\n"
  if Sha256.hashString manifest != str run "src" then fail "SRC manifest does not match the trace"
  if (← filesUnder (dir / "src")) != sorted (files.map (str · "path")) then
    fail "src/ holds files the trace does not list"

/-- The mutation edits `src/mutate.rs` may make; keep the two in step. -/
def swaps : List (String × String) :=
  [("<=", "<"), (">=", ">"), ("==", "!="), ("!=", "=="), ("&&", "||"), ("||", "&&"), ("<", "<="),
   (">", ">="), ("+", "-"), ("-", "+"), ("and", "or"), ("or", "and"), ("True", "False"),
   ("False", "True"), ("true", "false"), ("false", "true")]

def allowedEdit (f t : String) : Bool :=
  swaps.contains (f, t) ||
    (!f.isEmpty && f.length ≤ 18 && f.all Char.isDigit && toString (f.toNat! + 1) == t)

/-- `extract_object`: the first balanced `{...}` in `s` that parses with a `list` array. -/
def extractObject (s list : String) : Option Json := Id.run do
  let b := s.toUTF8
  for a in [0:b.size] do
    if b[a]! != 123 then continue
    let mut depth := 0
    let mut inStr := false
    let mut esc := false
    let mut fin : Option Nat := none
    for j in [a:b.size] do
      let c := b[j]!
      if inStr then
        if esc then esc := false
        else if c == 92 then esc := true
        else if c == 34 then inStr := false
        continue
      if c == 34 then inStr := true
      else if c == 123 then depth := depth + 1
      else if c == 125 then
        depth := depth - 1
        if depth == 0 then
          fin := some j
          break
    let some e := fin | continue
    let some t := String.fromUTF8? (b.extract a (e + 1)) | continue
    if let .ok v := Json.parse t then
      if (v.getObjValD list).getArr?.toOption.isSome then return some v
  return none

#guard (extractObject "say {x} then {\"l\": [1], \"s\": \"}\"}" "l").map (·.compress) == some "{\"l\":[1],\"s\":\"}\"}"

/-- Protocol 3: the critic's critique of `claim`, read back from its stored reply. -/
def critiqueFor (dir : System.FilePath) (evs : Array Json) (claim : String) : IO Json := do
  let some k := evs.find? (fun e => str e "e" == "critique" && str e "claim" == claim) | return Json.null
  let stored ← IO.ofExcept (Json.parse (← IO.FS.readFile (dir / "minds" / s!"{str k "request"}.json")))
  let choice := (((stored.getObjValD "response").getObjValD "choices").getArrVal? 0).toOption.getD Json.null
  let some v := extractObject (str (choice.getObjValD "message") "content") "critiques" | return Json.null
  let cs := (v.getObjValD "critiques").getArr?.toOption.getD #[]
  return ((cs.filter fun c => Protocol3.rustTrim (str c "id") == claim).back?).getD Json.null

/-- The key under which an event kind may appear at most once; `none` for unknown kinds. -/
def eventKey (e : Json) : Option String :=
  let k := str e "e"
  let kf (f : String) := some s!"{k} {(e.getObjValD f).compress}"
  match k with
  | "run" | "describe" | "redescribe" | "end" => some k
  | "file" => kf "path" | "refine" => kf "round" | "claim" => kf "id"
  | "critique" => kf "claim" | "mutant" => kf "id" | "check" => kf "id"
  | "outcome" => kf "check" | "status" => kf "claim"
  | "exec" => some s!"exec {(e.getObjValD "check").compress} {(e.getObjValD "universe").compress}"
  | _ => none

/-- Protocol 2: shape, pins, stored model calls, the rule over SRC, SRC again, the sham and the
named mutants, every status, and the SPEC* hash. -/
def audit2 (dir : System.FilePath) (head : String) (evs : Array Json) :
    IO (String × Nat × List (String × Nat)) := do
  let of (e : String) := evs.filter (str · "e" == e)
  let fail {α} (m : String) : IO α := throw (IO.userError m)
  let some run := evs[0]? | fail "empty trace"
  let some fin := evs.back? | fail "empty trace"
  if str run "e" != "run" || str fin "e" != "end" then fail "the trace does not run from a run event to an end event"
  let mut keys : Std.HashSet String := {}
  for e in evs do
    let some k := eventKey e | fail s!"unknown event {str e "e"}"
    if keys.contains k then fail s!"repeated event {k}"
    keys := keys.insert k
  checkSrc dir run (of "file")
  if str run "profile" != (← fileHash (dir / "profile.json")) then fail "profile.json does not match its pin"
  let p3 := nat run "protocol" == some 3
  let entropy := str run "entropy"
  let profile ← IO.ofExcept (Json.parse (← IO.FS.readFile (dir / "profile.json")))
  let policy := Protocol3.capsOf profile "membrane"
  if p3 then
    if entropy.length != 64 || !entropy.all (fun (c : Char) => c.isDigit || ('a' ≤ c && c ≤ 'f')) then
      fail "the run has no 32-byte entropy"
    if strs run "membrane" != policy || !(run.getObjValD "membrane").getArr?.toOption.isSome then
      fail "the run's membrane is not the profile's"
    if str run "critic_view" != (← Protocol3.criticManifest (dir / "src") ((of "file").map (str · "path"))) then
      fail "critic_view is not SRC with its comments stripped"
  -- protocol 3: the critic prompts, rebuilt from the critic's view of SRC
  let sites := if p3 then (run.getObjValD "sites").getArr?.toOption.getD #[] else #[]
  let mut prompts : Std.HashMap String String := {}
  if p3 then
    let f := Protocol3.fence (str run "src")
    let paths := (of "file").map (str · "path")
    let view ← Protocol3.renderSrc (dir / "src") paths f
    let table ← Protocol3.siteTable (dir / "src") sites
    let profileText ← IO.FS.readFile (dir / "profile.json")
    let caps := Protocol3.capsNote (run.getObjValD "membrane")
    let claims := of "claim"
    for k in of "critique" do
      let some c := claims.find? (str · "id" == str k "claim") | continue
      let cs := (claims.filter fun d => nat d "round" == nat c "round" && (d.getObjValD "canon").getStr?.toOption.isSome).map
        fun d => (str d "id", str d "nl", str d "canon", strs d "symbols")
      prompts := prompts.insert (str k "request")
        (Protocol3.criticPrompt (Protocol3.listing cs) f table profileText caps view)
  -- stored model calls
  let mut reqs : Array String := #[]
  for e in evs do
    let some r := (e.getObjValD "request").getStr?.toOption | continue
    let role := if str e "e" == "critique" then "critic" else "generator"
    if !contained r || r.contains '/' then fail s!"request {r} is not a file name"
    if p3 && str e "minds" != Blake3.hex (Blake3.hash (← IO.FS.readBinFile (dir / "minds" / s!"{r}.json"))) then
      fail s!"minds/{r}.json is not the call the trace pins"
    if reqs.contains r then
      if str e "e" == "critique" then continue
      fail s!"request {r} is used twice"
    reqs := reqs.push r
    let stored ← IO.ofExcept (Json.parse (← IO.FS.readFile (dir / "minds" / s!"{r}.json")))
    let body := stored.getObjValD "request"
    if Sha256.hashString body.compress != r then fail s!"minds/{r}.json does not hash to its name"
    let msgs := (body.getObjValD "messages").getArr?.toOption.getD #[]
    match prompts.get? r with
    | some want =>
      if msgs.size != 2 || ((msgs[1]!).getObjValD "content").getStr?.toOption != some want then
        fail s!"minds/{r}.json is not the critic prompt built from the critic's view of SRC"
    | none => if p3 && str e "e" == "critique" then fail s!"critique {r} answers no round's claims"
    let system := ((body.getObjValD "messages").getArrVal? 0).toOption.getD Json.null
    let charter ← IO.FS.readFile (dir / s!"charter-{role}.md")
    if str body "model" != str (run.getObjValD role) "model" || (system.getObjValD "content").getStr?.toOption != some charter then
      fail s!"minds/{r}.json was not asked of the pinned {role}"
    if str e "model" != str (stored.getObjValD "response") "model" then fail s!"{str e "e"} event misnames the model that answered {r}"
  if (← filesUnder (dir / "minds")) != sorted (reqs.map (· ++ ".json")) then
    fail "minds/ does not hold exactly the calls the trace makes"
  -- checks and the rule
  let checks := of "check"
  if (← filesUnder (dir / "checks")) != sorted (checks.map (str · "id" ++ ".py")) then
    fail "checks/ does not hold exactly the checks the trace lists"
  let mutants := (of "mutant").map (str · "id")
  let listed := (of "file").map (str · "path")
  if nat run "files" != some listed.size then
    fail "run.files does not match the number of listed SRC files"
  for m in of "mutant" ++ sites do
    let (id, p, fr) := (str m "id", str m "path", str m "from")
    let (some off, some ln) := (nat m "offset", nat m "line") | fail s!"mutant {id} has no offset or line"
    if !listed.contains p then fail s!"mutant {id} edits a file not in SRC"
    let text := (← IO.FS.readBinFile (dir / "src" / p)).toList
    let fb := fr.toUTF8.toList
    if (text.drop off).take fb.length != fb || fb.length + off > text.length || !allowedEdit fr (str m "to") then
      fail s!"mutant {id} is not an allowed edit of SRC"
    if 1 + ((text.take off).filter (· == 10)).length != ln then fail s!"mutant {id} names the wrong line"
  let formulaMark := "\n# --- generated by janeway from the claim's formula; the adapter is above ---\n"
  let mut outs : List (String × Bool × Outcome) := []
  let mut nexec := 0
  for k in checks do
    let id := str k "id"
    if !contained id || id.contains '/' then fail s!"check id {id} is not a file name"
    let checkPath := dir / "checks" / s!"{id}.py"
    if (← fileHash checkPath) != str k "code_sha256" then fail s!"check {id} does not match the trace"
    let kind := str k "kind"
    let code ← IO.FS.readFile checkPath
    if kind == "formula" then
      match code.splitOn formulaMark with
      | adapter :: _ :: _ =>
        if Sha256.hashString adapter != str k "adapter_sha256" then
          fail s!"formula check {id} adapter does not hash to adapter_sha256"
      | _ => fail s!"formula check {id} lacks the generated formula evaluator marker"
    else if kind != "attack" then
      fail s!"check {id} has unknown kind {kind}"
    if p3 then
      let said ← critiqueFor dir evs (str k "claim")
      let asked := strs k "caps"
      let adapter := String.ofList ((str said "adapter").toList.reverse.dropWhile Protocol3.rustWs).reverse
      let ok := if kind == "formula" then
          Sha256.hashString adapter == str k "adapter_sha256"
            && asked == Protocol3.capsOf Json.null "caps"
        else (((said.getObjValD "checks").getArr?.toOption.getD #[]).toList.take 3).any
          fun c => str c "code" == code
            && Protocol3.rustTrim (str c "attack") == str k "attack"
            && Protocol3.capsOf c "caps" == asked
      if !ok then fail s!"check {id} is not what the critic returned"
    let granted := strs k "granted"
    if p3 && (Protocol3.capsOf k "caps" != strs k "caps" || granted != Protocol3.attenuate (strs k "caps") policy) then
      fail s!"check {id}: its grant is not its request through the membrane"
    let ms := strs k "mutants"
    for m in ms do
      if !mutants.contains m then fail s!"check {id} names unknown mutant {m}"
    let us := ["src", "src-again", "sham"] ++ ms.map ("mutant:" ++ ·)
    let runs := (of "exec").filter (str · "check" == id)
    nexec := nexec + runs.size
    if sorted (runs.map (str · "universe")) != sorted us.toArray then
      fail s!"check {id} was not run on exactly SRC, SRC again, the sham and its mutants"
    for x in runs do
      if !(["pass", "fail", "error"].contains (str (x.getObjValD "run") "verdict")) then
        fail s!"check {id}: the {str x "universe"} run has no valid verdict"
      let want := if p3 && granted.contains "seed" then some (Protocol3.seed entropy id) else none
      if (x.getObjValD "seed").getStr?.toOption != want then
        fail s!"check {id}: the {str x "universe"} run's seed is not derived from the run's entropy"
    let v (u : String) : Verdict :=
      (runs.find? (str · "universe" == u)).map (fun x => verdict (str (x.getObjValD "run") "verdict")) |>.getD .error
    let o := outcome2 (v "src") (v "src-again") (v "sham") (ms.map (v <| "mutant:" ++ ·))
    let some rec := (of "outcome").find? (str · "check" == id) | fail s!"check {id}: no outcome"
    if str rec "outcome" != o.name || str rec "claim" != str k "claim" then
      fail s!"check {id}: recorded {str rec "outcome"}, rule gives {o.name}"
    outs := outs ++ [(str k "claim", (kind == "formula", o))]
  if nexec != (of "exec").size || (of "outcome").size != checks.size then
    fail "the trace runs or decides checks it does not list"
  let claims := (of "claim").map (str · "id")
  for e in of "status" ++ of "critique" ++ checks do
    if !claims.contains (str e "claim") then fail s!"{str e "e"} event names unknown claim {str e "claim"}"
  if (of "status").size != claims.size then fail "some claim has no status"
  let mut counts : List (String × Nat) := []
  for c in of "claim" do
    let id := str c "id"
    let fz := ((of "critique").find? (str · "claim" == id)).map (bool · "falsifiable") |>.getD false
    let mine := outs.filter (·.1 == id) |>.map (·.2)
    let s := status2 (bool c "well_formed") fz (mine.filter (!·.1) |>.map (·.2)) (mine.filter (·.1) |>.map (·.2))
    let some rec := (of "status").find? (str · "claim" == id) | fail s!"claim {id}: no status"
    if str rec "status" != s.name then fail s!"claim {id}: recorded {str rec "status"}, rule gives {s.name}"
    counts := match counts.lookup s.name with
      | some n => (s.name, n + 1) :: counts.filter (·.1 != s.name)
      | none => (s.name, 1) :: counts
  let corr := counts.lookup "corroborated" |>.getD 0
  if (← fileHash (dir / "spec.json")) != str fin "spec_sha256" then fail "spec.json does not match the trace"
  -- SPEC* lists every claim exactly as tested, under the status the rule gave it
  let spec ← IO.ofExcept (Json.parse (← IO.FS.readFile (dir / "spec.json")))
  let fld (j : Json) (k : String) := (j.getObjValD k).compress
  if str spec "src" != str run "src" || nat spec "protocol" != some 2 then fail "SPEC* names another SRC or protocol"
  let some rd := (of "redescribe")[0]? | fail "no redescribe event"
  let summary := if (strs rd "dropped").isEmpty then fld rd "summary" else "null"
  if fld spec "summary" != summary then fail "SPEC* summary is not the redescribed one"
  let statusOf (id : String) := ((of "status").find? (str · "claim" == id)).map (str · "status") |>.getD ""
  for u in strs rd "uses" do
    if statusOf u != "corroborated" then fail s!"the summary relies on {u}, which was not corroborated"
  for (key, st) in [("corroborated", "corroborated"), ("refuted", "refuted"), ("inconclusive", "inconclusive"),
      ("unfalsifiable", "unfalsifiable"), ("ill_formed", "ill-formed"), ("flaky", "flaky"), ("contested", "contested")] do
    let want := (of "claim").filter fun c => statusOf (str c "id") == st
    let got := match (spec.getObjValD key).getArr? with | .ok a => a | .error _ => #[]
    if got.map (fld · "id") != want.map (fld · "id") then fail s!"SPEC* section {key} does not list exactly the {st} claims"
    for (g, w) in got.zip want do
      let tested := match w.getObjValD "canon" with | .null => fld w "fol" | c => c.compress
      if fld g "nl" != fld w "nl" || fld g "fol" != tested then fail s!"SPEC* changes claim {str w "id"} from what was tested"
  if nat fin "claims" != some claims.size || nat fin "checks" != some checks.size || nat fin "corroborated" != some corr then
    fail "the end event miscounts"
  return (head, evs.size, counts)

def audit (dir : System.FilePath) : IO (String × Nat × List (String × Nat)) := do
  let text ← IO.FS.readFile (dir / "trace.txt")
  let (head, evs) ← IO.ofExcept (readTrace text)
  let of (e : String) := evs.filter (str · "e" == e)
  let fail {α} (m : String) : IO α := throw (IO.userError m)
  if isGit1 text != (nat (evs.getD 0 Json.null) "protocol" == some 3) then
    fail "the trace's encoding is not its protocol's (protocol 3 is a git/1 graph)"
  let some run := (of "run")[0]? | fail "no run event"
  match nat run "protocol" with
  | some 2 | some 3 => return ← audit2 dir head evs
  | none | some 1 => pure ()
  | some p => fail s!"unknown protocol {p}"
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
