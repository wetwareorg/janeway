# janeway

A neural immune system for code. janeway takes any program (SRC: a file or a directory) and returns
SPEC*, a description of it in which every surviving claim has been attacked by executable checks
in network-blocked sandboxes and not broken.

```
FORMULATE MODE Critical-Skeptical <immunological_computing>( SRC ) {
  1. describe     parse SRC to a natural-language SPEC, each claim also as first-order logic
  2. falsify      a critic rejects untestable premises and writes attacks as Python programs
  3. verify       every attack runs in a sandbox against SRC and against an empty sham
  4. redescribe   rewrite SPEC from the survivors only
} Return ( SPEC* )
```

## Use

```
cargo build --release
export OPENROUTER_KEY=...           # an OpenRouter inference key
target/release/janeway run path/to/program --out runs/program
target/release/janeway audit runs/program
(cd lean && lake build && .lake/build/bin/janeway-audit ../runs/program)
```

`run` writes into `--out`:

| file | |
|---|---|
| `SPEC.md`, `spec.json` | SPEC*: corroborated, refuted (with counterexamples), inconclusive, unfalsifiable and ill-formed claims |
| `trace.txt` | the hash chain of every event: `<sha256(prev + " " + payload)> <prev> <payload>` |
| `src/` | the frozen copy of SRC that was tested; its manifest hash is the run's `src` |
| `checks/*.py` | every attack, pinned by hash in the trace |
| `minds/*.json` | every model request and reply, named by the sha256 of the request |
| `charter-*.md` | the generator and critic instructions, pinned by hash |

`janeway fol 'forall s. decode(encode(s)) = s'` parses a formula and prints its canonical form
(bound variables renamed by depth) and its assembly index (distinct compound sub-formulas and terms).

## The rule

A check prints `{"verdict": "pass" | "fail", "witness": ...}` as its last line. Each runs against
SRC, against an empty sham, and against SRC again if it failed.

| SRC | SRC again | sham | outcome |
|---|---|---|---|
| fail | fail | any | refutes |
| pass | | pass | vacuous (the check does not depend on SRC) |
| pass | | fail or error | corroborates |
| otherwise | | | inconclusive |

A claim is **corroborated** only if its formula parses, the critic accepted it as falsifiable, no
check refutes it and at least one corroborates it. One refutation decides the claim.
`lean/Janeway/Rule.lean` proves these properties and `janeway-audit` re-derives every outcome and
status, every file hash and the whole chain with its own SHA-256, without the Rust code.

## The formulas, in Bend

`bend/` proves the layer between what the generator writes and what janeway shows: the canonical
text of a claim's formula. `fol.bend` models `src/fol.rs`'s formulas, its printer (`canon`) and a
fuel-bounded reader; `LAWS.bend` states and `PROOF.bend` proves, checked by Bend and by the
Lean-proven BendTT kernel:

- `canon_read`: with enough fuel, reading `canon(f)` gives back `f`.
- `canon_inj`: two formulas with the same canonical text are the same formula.

`bend/link.mjs` ties the proof to recorded AI I/O: for every claim in a run's trace it lexes Rust's
canonical text, reads it with the compiled Bend model and requires the Bend printer to give the
same text back.

```sh
sh bend/install.sh                              # the release in bend/bend.pin, sha256-checked
(cd bend && bend PROOF.bend --verdict)          # needs Lean v4.34.0
bend bend/fol.bend -o /tmp/fol.mjs && node bend/link.mjs /tmp/fol.mjs runs/*/ harnesses/runs/*/
```

CI proves with the pinned release. Each week `bend-release.yml` reads the latest release from
bend-lang.com, proves and links under it, and opens an issue with the new pin and the result.

## Sandboxes and minds

- `--sandbox docker` (default): `container/Dockerfile` (Python 3, numpy, gcc, node) run with
  `--network none`, read-only root and SRC, no capabilities, uid 65534, 1 GB, 256 pids, a timeout.
  Pass `--dockerfile` for programs that need another toolchain.
- `--sandbox local` runs checks on the host with no isolation. Use it only for reviewed checks.
- Generator `~x-ai/grok-latest`, critic `~google/gemini-pro-latest` (change with `--generator`,
  `--critic`). Each is pinned by the hash of its model, parameters and charter.
- Any OpenAI-compatible endpoint: `--api-base http://localhost:8000/v1` with `--api-key-env VAR`
  (no key is sent if `VAR` is unset). A reply without the expected JSON gets one repair turn.
- Model-agnostic by default: both charters wear the persona harnesses in `harnesses/`, distilled
  from a frontier-model panel (see `harnesses/DISTILL.md`). `--harness DIR` swaps them,
  `--harness none` runs the bare charters.
- `janeway run runs/x/src --out OUT --minds runs/x/minds --charters runs/x --replay` reruns a
  pipeline from its frozen SRC, archived charters and stored model calls, with no model access.
  CI does this for every run in `runs/` in fresh sandboxes and requires the same `spec.json`.

## Limits

Corroborated means "survived these attacks", not proved. The Lean checker verifies the record and
the rule, not SRC itself. The formulas are the generator's reading of SRC; the checks, not the
formulas, are what touch SRC. The Bend proofs cover formulas and their text, not whether a formula
says what its natural-language claim says; the character lexer and the `x`/`x_` binder prefix are
checked by `link.mjs`, not proved.
