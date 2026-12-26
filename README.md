# janeway

> **Resurrected legacy engine.** Unarchived 2026-12-26 for integration into the wetware Discord fleet, [`wetwarehq/disco-`](https://github.com/wetwarehq/disco-) ([WET-198](https://linear.app/wetwarehq/issue/WET-198/osdisco)).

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
| `trace.txt` | every event as a vertex of a git/1 graph: `<vid> <rank> <parents> <payload>` (protocols 1-2: a SHA-256 chain, `<sha256(prev + " " + payload)> <prev> <payload>`) |
| `src/` | the frozen copy of SRC that was tested; its manifest hash is the run's `src` |
| `checks/*.py` | every attack, pinned by hash in the trace |
| `minds/*.json` | every model request and reply, named by the sha256 of the request |
| `charter-*.md` | the generator and critic instructions, pinned by hash |
| `profile.json` | compilers, flags, runtimes and the undefined-behaviour policy checks run under, pinned by hash |
| `telemetry.json` | timings and the sandbox image id; not in the trace, so a replay can reproduce the trace head |

`janeway fol 'forall s. decode(encode(s)) = s'` parses a formula and prints its canonical form
(bound variables renamed by depth) and its assembly index (distinct compound sub-formulas and terms).

## The rule

A check prints `{"verdict": "pass" | "fail", "witness": ...}` as its last line. Under protocols 2
and 3 (the default) each check runs on SRC, on SRC again, on an empty sham, and on the mutants of SRC the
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
status, every file hash, every stored model call and the whole trace with its own SHA-256 and
BLAKE3, without the Rust code. `janeway audit` also rebuilds `spec.json` and `SPEC.md` from the trace byte for byte.
Runs made before protocol 2 keep their own rule (`outcome`, rerun only on failure) and still audit
and replay.

## Protocol 3

New runs follow protocol 3 (`--protocol 2` and `1` remain for reproducing older runs, which keep
their own trace format and still audit and replay). It implements the formats of
[wetwareorg/catalog](https://github.com/wetwareorg/catalog) at
`3606bcf1c4b527dbc6f1261fe45f3a6692b38bd7` (`systems/git-1.md`, `systems/bit-1.md`,
`lean/Catalog/Membrane.lean`); `vectors/` is that commit's `vectors/git-1` and `vectors/bit-1`,
reproduced byte for byte by `cargo test` (`src/git1.rs`, `src/bit1.rs`) and by
`lean/.lake/build/bin/janeway-vectors vectors` (`lean/Janeway/{Blake3,Git1,Bit1}.lean`).

- **Trace.** Each event is a git/1 vertex (id: its `e`, rank: 1 + its parents' highest, payload:
  BLAKE3 of the JSON) joined to the events it depends on by an edge labelled `e`: files hang off the
  run, a claim off its describe, a critique off its claim, a check off its critique and mutants, an
  exec off its check, an outcome off its execs, a status off its outcomes. The trace head is the
  graph's Merkle root, independent of the order siblings were written in, so two observers' traces
  join as a CRDT (the auditors still check the recorded file, in its recorded order). Only the run has no parent and only the end has no child.
- **Fresh entropy.** The run records 32 bytes from the OS; a check that holds `seed` gets
  `JANEWAY_SEED = b3("janeway-seed/1\0" ‖ entropy ‖ lp(check))`: new every run, so SRC cannot
  precompute the inputs it will be tested on, and the same in every universe, so a retry repeats a
  counterexample and a mutant differs from SRC only by its edit. Replay reuses it.
- **Membranes.** A check may name the capabilities it needs (`src`, `tmp`, `seed`,
  `tool:<name>`; all of the first three if it names none). It gets their meet with the profile's
  `membrane` (default `src`, `tmp`, `seed`) and nothing else: no SRC mount without `src`, a
  read-only 1 MB `/tmp` without `tmp`, a tool's Unix socket (profile `tools`) only with its
  `tool:` capability; Docker also runs with `--ipc none`. Both audits recompute every grant and
  seed.
- **A non-communicating critic.** The critic is shown SRC and the mutation-site table with
  comments stripped and prose files emptied (string literals are code and stay), so text in SRC
  cannot address its verifier. The run pins the stripped view's manifest as `critic_view` and its
  mutation sites as `sites`; both audits rebuild every critic prompt from that view and the round's
  claims and require it byte for byte in the stored request.
- **Pinned model calls.** Every model event records `minds`, the BLAKE3 of its stored call
  `minds/<request>.json` (request and reply), and both audits check it against the stored bytes,
  and that every check's code (or formula adapter) is what the critic's stored reply returned.
- **Joins.** `janeway join A B ...` merges protocol 3 runs of one SRC: the union of their graphs
  (with a git/1 step per run) and each claim, by canonical formula, decided by `status2` over every
  observer's outcomes. `Rule.lean` proves a join never corroborates a refuted claim and never
  undoes a formula refutation.
- **Hashcash admission.** `janeway challenge --queue Q` issues a challenge;
  `janeway mint RUN --challenge C --bits N` stamps the run's trace root (bit/1, scope
  `janeway.submit`); `janeway admit RUN --queue Q --stamp S --bits N` audits the run and admits it
  once per challenge, consuming the challenge only on success. Stamps live in the queue, never in a
  trace graph.

`e2e/run.sh OUT` runs protocol 3 end to end against deterministic stub minds (`e2e/stub_mind.py`,
which refuses any critic request carrying SRC's comments) and checks both audits, replay, a join,
admission and tampering (including an edited reply, and an edited critic prompt whose hashes
`e2e/retrace.py` re-derives); `runs/add-3` is such a run.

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
