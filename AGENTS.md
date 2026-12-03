# AGENTS

- Before every commit: `cargo fmt && cargo test`, `(cd lean && lake build)`, then `target/release/janeway audit runs/<r>` and `lean/.lake/build/bin/janeway-audit runs/*/`. CI runs the same and replays every run in `runs/` offline.
- `src/rule.rs` and `lean/Janeway/Rule.lean` are one rule written twice. Change both, and keep the theorems proving.
- A committed run is immutable: never edit files under `runs/<r>/` by hand; rerun into a new directory. Editing a charter changes its pin, so old runs keep their own copy.
- Model calls only happen in `src/mind.rs`; everything else is deterministic. Check code is untrusted: run it with `--sandbox docker` unless it has been reviewed.
- `OPENROUTER_KEY` must be an inference key; never write it to disk.
- `bend/fol.bend` models `canon` in `src/fol.rs`: change both, keep `(cd bend && bend PROOF.bend --verdict)` printing `ALL PROOFS CHECK` and `node bend/link.mjs` agreeing on every run.
- `src/git1.rs`, `src/bit1.rs`, `src/membrane.rs` and the protocol 3 audit in `src/protocol2.rs` are mirrored in `lean/Janeway/{Git1,Bit1,Membrane,Protocol3}.lean`: change both, keep `cargo test` and `lean/.lake/build/bin/janeway-vectors vectors` reproducing `vectors/` (catalog `3606bcf1c4b527dbc6f1261fe45f3a6692b38bd7`), and `e2e/run.sh /tmp/e2e3` passing.
