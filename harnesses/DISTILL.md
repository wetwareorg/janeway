# Persona harnesses

janeway's generator and critic are whatever model you name. `generator.md` and `critic.md` are
persona harnesses: the behaviour of a panel of frontier models, written down as text that is
appended to the built-in charters, so that any model behind any OpenAI-compatible endpoint
describes and attacks programs the way the panel does. They are behavioural (black-box): no
weights or logits, only the runs.

`janeway run` wears them by default. `--harness DIR` wears `DIR/generator.md` and
`DIR/critic.md` instead, `--harness none` the bare charters. The harness is part of the archived
`charter-*.md`, so it is pinned and replayed like any charter.

## Method

`distill.py` runs janeway with the same model as generator and critic on two disjoint splits:

| split | programs |
|---|---|
| train | `examples/rle` (Python), `examples/median` (C), `examples/roman` (Python) |
| holdout | `examples/intervals` (JavaScript), `examples/wrap` (Python), `examples/itoa` (C) |

Each configuration (model, harness) gets a profile pooled over its split: completion rate, claims
per run, well-formed and quantified shares, mean assembly index, claims decided (corroborated or
refuted) per run, falsifiable share, checks per claim, checks that load SRC, checks with a fixed
seed, median check length, and the outcome shares. The teacher panel is the centroid of the bare
profiles of x-ai/grok-4.7, google/gemini-4-carbon and openai/gpt-6.2-sol; the teacher spread is the
largest distance of one teacher from the other two. Distance is the mean of the generator,
critic and completion distances (shares by absolute difference, counts by relative difference).

The harness was written from the train runs only: what the teachers do that the students
(qwen/qwen3.8-27b, google/gemma-4-31b-it, mistralai/mistral-small-2603) do not. The students'
failures were ill-formed formulas (infix `+ / % *`, method calls, arity clashes, unparenthesised
implications), few or unquantified claims, and inconclusive checks that never loaded SRC
(`sys.getenv`, `importlib.import_module` on a path, missing imports). The first draft
(`h-e7af2890`) fixed those but flattened the teachers into example claims and short unseeded
checks; the second (`h-876ccc32`, the committed one) asks for quantified claims and seeded random
inputs. It was frozen before any holdout run.

```
python3 harnesses/distill.py run --split train|holdout [--harness none|DIR] MODEL...
python3 harnesses/distill.py verify --split train|holdout     # writes verify.<split>.json
python3 harnesses/distill.py profile                          # writes profiles.json
```

Every run is in `runs/` and is audited by CI (Rust and Lean); `runs/failures.jsonl` lists the one
run that failed (gemma, `rle`, harness: the critic hit its 32000-token limit with no content).

## Results (holdout)

Teacher spread 0.168. "decided" is claims corroborated or refuted per run.

| model | harness | distance | within spread | decided | well-formed | inconclusive |
|---|---|---|---|---|---|---|
| x-ai/grok-4.7 | bare | 0.131 | yes | 8.7 | 1.00 | 0.18 |
| x-ai/grok-4.7 | h-876ccc32 | 0.103 | yes | 11.3 | 1.00 | 0.00 |
| google/gemini-4-carbon | bare | 0.129 | yes | 10.3 | 0.97 | 0.00 |
| google/gemini-4-carbon | h-876ccc32 | 0.108 | yes | 11.0 | 0.97 | 0.00 |
| openai/gpt-6.2-sol | bare | 0.168 | yes | 8.3 | 1.00 | 0.00 |
| openai/gpt-6.2-sol | h-876ccc32 | 0.166 | yes | 11.7 | 1.00 | 0.00 |
| qwen/qwen3.8-27b | bare | 0.205 | no | 5.3 | 0.59 | 0.00 |
| qwen/qwen3.8-27b | h-876ccc32 | 0.273 | no | 7.0 | 0.66 | 0.00 |
| google/gemma-4-31b-it | bare | 0.243 | no | 3.0 | 0.43 | 0.00 |
| google/gemma-4-31b-it | h-876ccc32 | 0.190 | no | 7.3 | 0.69 | 0.00 |
| mistralai/mistral-small-2603 | bare | 0.342 | no | 0.3 | 0.06 | 0.50 |
| mistralai/mistral-small-2603 | h-876ccc32 | 0.279 | no | 2.7 | 0.39 | 0.11 |

On the train split the harness brings qwen within the teacher spread (0.215 to 0.151); see
`verify.train.json`.

## What this shows and what it does not

- The harness raised claims decided per run for all six models on unseen programs, and moved five
  of six closer to the bare panel. It moved qwen further away on holdout (its critic wrote
  critic distance rose from 0.28 to 0.44), so it does not transfer for every model.
- No student is within the teacher spread on holdout. The harness narrows the gap and does not
  close it; a model too weak for the grammar (mistral) stays far from the panel.
- The teachers themselves change when they wear it (seeded checks rise from about 0.2 to 0.85),
  so distances to the bare panel understate how much the teachers and students now agree.
- The profile measures behaviour, not truth: decided claims can still be wrong readings of SRC,
  and corroborated means survived these attacks. Three programs per split is a small sample.
