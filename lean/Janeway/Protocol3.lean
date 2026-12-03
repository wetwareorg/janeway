import Lean.Data.Json
import Janeway.Sha256
import Janeway.Git1
import Janeway.Membrane
import Janeway.Vectors
open Lean

/-! Protocol 3, as `src/protocol2.rs` and `src/membrane.rs` run it: capability membranes, fresh
per-check seeds, and the comment-stripped view of SRC the critic is shown. -/
namespace Janeway.Protocol3

def defaultCaps : List String := ["src", "tmp", "seed"]

def validCap (c : String) : Bool :=
  defaultCaps.contains c ||
    (c.startsWith "tool:" && let n := (c.drop 5).toString
      !n.isEmpty && n.length ≤ 32 && n.all fun (x : Char) => x.isLower || x.isDigit || x == '-')

/-- The valid, distinct capabilities `j[k]` lists, in order; `defaultCaps` when it lists none. -/
def capsOf (j : Json) (k : String) : List String :=
  match (j.getObjValD k).getArr? with
  | .ok a => a.toList.filterMap (·.getStr?.toOption) |>.filter validCap |>.foldl
      (fun acc c => if acc.contains c then acc else acc ++ [c]) []
  | .error _ => defaultCaps

/-- `src/membrane.rs` `attenuate`: `Membrane.attenuate` on lists, in the request's order. -/
def attenuate (asked policy : List String) : List String := asked.filter (policy.contains ·)

theorem attenuate_within (asked policy : List String) (c : String) (h : c ∈ attenuate asked policy) :
    c ∈ asked ∧ c ∈ policy := by
  simp [attenuate, List.mem_filter] at h
  exact h

/-- The same in every universe of a check, so universes differ only by their edit. -/
def seed (entropy check : String) : String :=
  Blake3.hex (Git1.b3 (Git1.tag "janeway-seed/1" ++ Vectors.unhex entropy ++
    Git1.lp check.toUTF8))

def ext (path : String) : String :=
  match path.splitOn "." with
  | [] | [_] => ""
  | xs => xs.getLast!

/-- `strip_comments`: comments removed, prose files emptied, line breaks kept. -/
def stripComments (path text : String) : String := Id.run do
  let e := ext path
  let (line, block) : List String × Option (String × String) :=
    if ["py", "sh", "rb", "toml", "yaml", "yml", "r", "pl"].contains e then (["#"], none)
    else if ["c", "h", "cc", "cpp", "hpp", "rs", "js", "mjs", "ts", "go", "java", "cs", "swift", "kt", "bend"].contains e then (["//"], some ("/*", "*/"))
    else if e == "lean" then (["--"], some ("/-", "-/"))
    else if e == "hs" then (["--"], some ("{-", "-}"))
    else if e == "sql" then (["--"], some ("/*", "*/"))
    else if e == "lua" then (["--"], none)
    else ([], none)
  if ["md", "txt", "rst", "adoc", "html", "org", "tex"].contains e then
    return String.ofList (text.toList.filter (· == '\n'))
  let b := text.toList.toArray
  let atS (i : Nat) (s : String) : Bool := (s.toList.zipIdx).all fun (c, k) => b[i + k]? == some c
  let mut out : Array Char := #[]
  let mut quote : Option (Char × Bool) := none
  let mut i := 0
  for _ in [0:b.size + 1] do
    if i ≥ b.size then break
    let c := b[i]!
    if let some (q, triple) := quote then
      if triple && atS i (String.ofList [q, q, q]) then
        out := out ++ #[q, q, q]
        i := i + 3
        quote := none
      else
        out := out.push c
        if c == '\\' && i + 1 < b.size then
          out := out.push b[i+1]!
          i := i + 1
        else if !triple && (c == q || (c == '\n' && q != '`')) then
          quote := none
        i := i + 1
    else if line.any (atS i) then
      while i < b.size && b[i]! != '\n' do i := i + 1
    else if let some (o, cl) := block.filter (fun (o, _) => atS i o) then
      i := i + o.length
      let nests := e == "rs" || e == "lean" || e == "hs"
      let mut depth := 1
      let mut nl := false
      while i < b.size && depth > 0 do
        if atS i cl then
          i := i + cl.length
          depth := depth - 1
        else if nests && atS i o then
          i := i + o.length
          depth := depth + 1
        else
          if b[i]! == '\n' then
            out := out.push '\n'
            nl := true
          i := i + 1
      if !nl then out := out.push ' '
    else if e == "py" && (atS i "\"\"\"" || atS i "'''") then
      out := out ++ #[c, c, c]
      i := i + 3
      quote := some (c, true)
    else
      if c == '"' || (c == '\'' && e != "rs" && e != "lean") || (c == '`' && ["js", "mjs", "ts"].contains e) then
        quote := some (c, false)
      out := out.push c
      i := i + 1
  return String.ofList out.toList

-- The same cases as `p3_tests::strip_comments_matches_lean` in src/protocol2.rs.
#guard stripComments "a.py" "x = '#no'  # yes\ny = 1 # z\n" == "x = '#no'  \ny = 1 \n"
#guard stripComments "m.c" "int a; /* one\ntwo */ int b; // c\nchar *s = \"//k\";\n" == "int a; \n int b; \nchar *s = \"//k\";\n"
#guard stripComments "README.md" "# Title\ntext\n" == "\n\n"
#guard stripComments "q.rs" "let s = \"a // b\"; // c\n" == "let s = \"a // b\"; \n"
#guard stripComments "f.lean" "def x := 1 -- c\n/- b\n-/ def y := 2\n" == "def x := 1 \n\n def y := 2\n"
#guard stripComments "t.c" "int/**/x;\n" == "int x;\n"
#guard stripComments "q.sql" "select 1 /* x */ -- y\n" == "select 1   \n"
#guard stripComments "t.js" "let u = `a // b\n// c`; // d\n" == "let u = `a // b\n// c`; \n"
#guard stripComments "n.rs" "a /* x /* y */ z */ b\n" == "a   b\n"
#guard stripComments "n.lean" "a /- x /- y -/ z -/ b\n" == "a   b\n"
#guard stripComments "n.c" "a /* x /* y */ z */ b\n" == "a   z */ b\n"
#guard stripComments "s.py" "s = \"\"\"\n# kept\n\"\"\" # gone\nt = '''it's'''\n" == "s = \"\"\"\n# kept\n\"\"\" \nt = '''it's'''\n"
#guard seed (String.join (List.replicate 32 "ab")) "c" == "ecaed17032eefc1ebe72603c7258a0865a50eb2b46284e88783c200ecae6bc7e"

/-- sha256 over `<sha256(stripped)>  <path>\n` for every SRC file, as `critic_manifest`. -/
def criticManifest (src : System.FilePath) (paths : Array String) : IO String := do
  let mut m := ""
  for p in paths do
    let bs ← IO.FS.readBinFile (src / p)
    let h := match String.fromUTF8? bs with
      | some t => Sha256.hashString (stripComments p t)
      | none => Sha256.digest bs
    m := m ++ s!"{h}  {p}\n"
  return Sha256.hashString m

end Janeway.Protocol3
