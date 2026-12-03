# Aeneas extraction: evaluation

Closes the "evaluate Aeneas extraction" item of #14. It builds on catalog's
[`docs/aeneas-spike.md`](https://github.com/wetwareorg/catalog/blob/cebd9f8fd0174d368ae644d744f639f025dad0d6/docs/aeneas-spike.md)
(catalog `main` at `cebd9f8`). That note picked pure-function candidates but ran nothing. This one ran Charon and Aeneas on janeway's code.

**Verdict: no-go** for replacing any hand-written Lean mirror (`lean/Janeway/{Bit1,Git1,...}.lean`) with extracted code for now. One loop over a fixed-size array (`bit1::leading_zero_bits`) extracts, type-checks and evaluates correctly. Everything that uses `str`, iterator adapters, closures or `BTreeSet` either becomes an axiom or fails to extract. Revisit when Aeneas's Lean library models `Iterator::{all, any, find, position, collect}` and `str`.

## Setup (about 5 minutes, all prebuilt)

| Piece | Version |
|---|---|
| Charon | `0.1.332` (`c15e066`), from the AeneasVerif/aeneas release `nightly-2026.12.03-bdd300b` tarball |
| Aeneas | `nightly-2026.12.03-bdd300b`, `aeneas-linux-x86_64.tar.gz` |
| Rust for Charon | `nightly-2026-11-25` with `rustc-dev,llvm-tools,rust-src` (janeway builds on stable) |
| Aeneas Lean library | `lean-build-aeneas-x86_64-unknown-linux-gnu.tar.gz`, Lean `v4.36.0` with Mathlib `fc4f59e` |

```sh
gh release download nightly-2026.12.03-bdd300b -R AeneasVerif/aeneas \
  -p aeneas-linux-x86_64.tar.gz -p lean-build-aeneas-x86_64-unknown-linux-gnu.tar.gz
rustup toolchain install nightly-2026-11-25 -c rustc-dev,llvm-tools,rust-src --profile minimal
# in a copy of this repo:
charon cargo --preset=aeneas --start-from crate::bit1::leading_zero_bits \
  --start-from crate::bit1::valid_scope --start-from crate::git1::trie   # 8 s
aeneas -backend lean -dest out janeway.llbc                               # <1 s
# a lake project requiring backends/lean, with the prebuilt .olean files copied
# into its .lake/build and `lake exe cache get` for Mathlib:
lake env lean Janeway.lean
```

Installing everything worked. Charon ran on the real crate, `blake3` dependency included, with no changes to the source.

## Results

| Function | Extracted | Type-checks | Evaluates |
|---|---|---|---|
| `bit1::leading_zero_bits` | yes: a `loop` over `core.slice.iter.Iter` | yes | `[0; 32]` gives 256, `[1; 32]` gives 7, matching Rust |
| `bit1::valid_scope` | yes, but `str::len`, `str::bytes`, `Bytes::all` and `u8::is_ascii_{lowercase,digit}` are `axiom`s | no (see below) | no: an axiom has no value to compute |
| `git1::tree` (trie root) | no. The body is `sorry` because of "Unimplemented: lifetime constraint" in `slice::Iter::find`/`any` with a borrowing closure, plus an "Inconsistent projection" on slice pointer metadata | — | — |
| `git1::trie` | the outline only: `BTreeSet` collect, then calls `tree` | no | — |
| `git1::b3` | wraps `blake3::hash`, which becomes an `axiom` | — | — |

The generated file as a whole does not type-check against the Aeneas library from the same release. It declares `Iterator` instances with fields `collect`, `all`, `any`, `find` and `position` that the library's `Iterator` structure does not have (Aeneas warns "the model defined in the Lean library seems to be missing the corresponding field"). Only the definitions that avoid those adapters elaborate.

## What blocks adoption

- **Coverage.** The mirrored code (`bit1`, `git1`, `membrane`, `strip_comments`, `rule`) is mostly iterator chains, closures, `String`/`&str` and `BTree*`. Today these extract to axioms or `sorry`, so an extracted mirror would prove less than the hand-written one, which evaluates the catalog vectors byte for byte.
- **Hashing.** BLAKE3 stays opaque. Every root and stamp check would rest on an axiom, while `lean/Janeway/Blake3.lean` today computes real digests.
- **Toolchains.** Charon pins a nightly `rustc`, and the Aeneas library needs Lean `v4.36.0` plus Mathlib. The janeway auditor uses Lean `v4.35.0` and no Mathlib, so adopting Aeneas means bumping Lean, adding Mathlib to CI, and following Aeneas's nightly releases.
- **Decidability.** `Result` equations are not `Decidable`, so `native_decide` cannot check extracted functions on concrete inputs. Proofs need Aeneas's `progress`/`step` tactics or `#eval`.

## When to revisit

Revisit if Aeneas adds the iterator adapters above, `str` and `BTreeSet` models, and supports borrowing closures in `find`/`any`. Then re-run the commands above on `bit1::valid_scope` and `git1::tree`. If both elaborate without axioms or `sorry` (other than `blake3::hash`), an extracted `git1::tree` could be proved equal to `Janeway.Git1`'s trie root and replace the hand-written mirror.
