# SPEC*

SRC `dabc4d116974d3ba30ac60c64ffabcafcb20efb7da5baaecc930692c0fc539cd` · trace head `2368b35d3f94f4232932672bfcfa07750427c69a66ffc593a2d948e985a0ff3d` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

add returns the sum of its arguments.

## Corroborated (1)

- **add_sums**: add(a, b) returns a + b for all integers.  
  `forall x0. returned_sum(x0) = true_sum(x0)`  
  checks: add_sums__random_pairs, add_sums__no_seed

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
