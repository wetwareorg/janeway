# janeway

**Interactive falsification boundary and neural immune system for the wetware Reactor Networking Protocol (`P == NP`, HOTL — Human Out of the Loop).**

> Part of the 7-repo wetware Reactor Networking Protocol: [`catalog`](https://github.com/wetwareorg/catalog) · [`web`](https://github.com/wetwareorg/web) · [`helix`](https://github.com/wetwareorg/helix) · [`janeway`](https://github.com/wetwareorg/janeway) · [`popper`](https://github.com/wetwareorg/popper) · [`procedure`](https://github.com/wetwareorg/procedure) · [`research`](https://github.com/wetwareorg/research).

janeway takes any program (SRC: a file or a directory) and returns
SPEC*, a description of it in which every surviving claim has been attacked by executable checks
in network-blocked sandboxes and not broken.

```
FORMULATE MODE Critical-Skeptical <immunological_computing>( SRC ) {
  1. describe     parse SRC to a natural-language SPEC, each claim also as first-order logic
  2. falsify      a critic rejects untestable premises and writes attacks as Python programs
  3. verify       every attack runs in a sandbox on SRC twice, an empty sham and named mutants of SRC
  4. redescribe   summarise the survivors; claims are reported exactly as tested
} Return ( SPEC* )
```

## Use

```
cargo build --release
export OPENROUTER_KEY=...           # an OpenRouter inference key
target/release/janeway run path/to/program --out runs/program
target/release/janeway audit runs/program
target/release/janeway replay runs/program --out /tmp/again   # offline; must reproduce SPEC* (--exact: the trace head)
(cd lean && lake build && .lake/build/bin/janeway-audit ../runs/program)
```

`run` writes into `--out`:

| file | |
|---|---|
| `SPEC.md`, `spec.json` | SPEC*: corroborated, refuted (with counterexamples), contested, flaky, inconclusive, unfalsifiable and ill-formed claims |
| `trace.txt` | the hash chain of every event: `<sha256(prev + " " + payload)> <prev> <payload>` |
| `src/` | the frozen copy of SRC that was tested; its manifest hash is the run's `src` |
| `checks/*.py` | every attack, pinned by hash in the trace |
| `minds/*.json` | every model request and reply, named by the sha256 of the request |
| `charter-*.md` | the generator and critic instructions, pinned by hash |
| `profile.json` | compilers, flags, runtimes and the undefined-behaviour policy checks run under, pinned by hash |
| `telemetry.json` | timings and the sandbox image id; not in the trace, so a replay can reproduce the trace head |

`janeway fol 'forall s. decode(encode(s)) = s'` parses a formula and prints its canonical form
(bound variables renamed by depth) and its assembly index (distinct compound sub-formulas and terms).

## The rule

A check prints `{"verdict": "pass" | "fail", "witness": ...}` as its last line. Under protocol 2
(the default) each check runs on SRC, on SRC again, on an empty sham, and on the mutants of SRC the
critic named for it: single-operator edits (`<` → `<=`, `and` → `or`, `1` → `2`, ...) at sites janeway
lists, which a check of the claim ought to notice.

| SRC | SRC again | sham | mutants | outcome |
|---|---|---|---|---|
| any | any | pass or fail | | vacuous (the check does not need SRC) |
| fail | fail | error | | refutes |
| pass | pass | error | at least one not pass | corroborates |
| pass | pass | error | all pass | insensitive (the check cannot tell SRC from a broken SRC) |
| pass or fail | the other | error | | flaky |
| otherwise | | | | inconclusive |

A claim is **corroborated** only if its formula parses closed, the critic accepted it as
falsifiable, no check refutes it or is flaky, and at least one corroborates it. When the critic binds
a claim's symbols to SRC in an adapter, janeway also generates a check that evaluates the formula
itself over the adapter's sample domain, so the formula, not only the critic's reading of it, is
tested. That formula check outranks the critic's attacks: if it refutes, the claim is refuted; if
an attack refutes but the formula check corroborates, the claim is **contested**, listed with both
sides and not refined. Otherwise one refutation decides the claim. `--rounds N` reruns describe → verify up to N times, feeding
each refuted claim and its counterexample back to the generator, which may restate it as a new
claim (`refines`); the refuted one stays refuted.

`lean/Janeway/Rule.lean` proves these properties and `janeway-audit` re-derives every outcome and
status, every file hash, every stored model call and the whole chain with its own SHA-256, without
the Rust code. `janeway audit` also rebuilds `spec.json` and `SPEC.md` from the trace byte for byte.
Runs made before protocol 2 keep their own rule (`outcome`, rerun only on failure) and still audit
and replay.

## Formulas

Claims are closed first-order formulas: every bare name is a quantified variable, constants are
written `c()`, and each claim is parsed with its own signature, so one claim cannot make another
ill-formed. `janeway fol 'forall s. decode(encode(s)) = s'` prints the canonical form (bound
variables renamed by depth) and the assembly index (distinct compound sub-formulas and terms),
which SPEC* reports per claim.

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
- Each mind event records the model and provider that actually answered. Requests retry with
  backoff on 408/429/5xx and give up on other errors; replies are read as the first balanced JSON
  object that has the expected field.
- Any OpenAI-compatible endpoint: `--api-base http://localhost:8000/v1` with `--api-key-env VAR`
  (no key is sent if `VAR` is unset). A reply without the expected JSON gets one repair turn.
- Model-agnostic by default: both charters wear the persona harnesses in `harnesses/`, distilled
  from a frontier-model panel (see `harnesses/DISTILL.md`). `--harness DIR` swaps them,
  `--harness none` runs the bare charters.
- `janeway replay runs/x --out OUT` reruns a pipeline from its frozen SRC, archived charters,
  profile and stored model calls, with no model access. CI does this for every run in `runs/` in
  fresh sandboxes and requires the same `spec.json`. On the recording host a protocol-2 replay also
  reproduces the trace head; elsewhere a check (typically on a mutant with undefined behaviour) may
  end differently without changing any outcome, so replay lists those executions and `--exact`
  makes the head mandatory.

## SRC is data

SRC reaches the models between fence lines named after its hash, with an instruction that nothing
inside is addressed to them. What the models did not see is recorded: `coverage` in `spec.json` lists
files shown, cut, omitted, unreadable or skipped (symlinks, credentials, output directories), and
`SPEC.md` warns when coverage is partial. janeway refuses SRC that holds what look like live
credentials (private keys, AWS, GitHub, OpenRouter, Anthropic, Slack or Google tokens) unless
`--allow-secrets` is given.

## Limits

Corroborated means "survived these attacks", not proved. The Lean checker verifies the record and
the rule, not SRC itself, and it does not reparse formulas or re-render `SPEC.md` (the Rust auditor
does). A formula check is only as faithful as its adapter and only covers its sample domain; for that
reason it can refute a claim only through a counterexample, never for want of an existential witness.
An assignment that reaches a value the adapter leaves undefined (None) is skipped, not evaluated.
Mutants are single-token edits; a check that kills one is sensitive to SRC, not necessarily to the
claim. The Bend proofs cover formulas and their text, not whether a formula says what its
natural-language claim says; the character lexer and the `x`/`x_` binder prefix are checked by
`link.mjs`, not proved.
