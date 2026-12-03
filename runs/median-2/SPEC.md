# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `273cfb2a9713e030da9d7f33bb23738dc30384499cb495026c771a66785859dc` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

On success the program emits exactly one newline-terminated decimal line, exits 0, and leaves stderr empty; with no parseable integer it reports the no-input error on stderr, writes nothing to stdout, and exits 1. Two in-range integers whose sum fits a signed int have a median equal to their toward-zero average regardless of order. Documented small cases match (1 3 2 → 2, 1 2 3 4 → 2, 5 → 5), negative even averages truncate toward zero, trailing non-numeric text and fractional tails are ignored after a successful parse, and plus signs, extra whitespace, and duplicates are accepted. Claims that a singleton is always echoed unchanged, that odd counts always print the true sorted middle, that even counts always print the true toward-zero average of the two central values, and that order never matters, were refuted: out-of-range literals wrap, and signed overflow in the subtraction comparator and in the even-case sum yields wrong medians that can depend on input order.

## Corroborated (8)

- **no_int_errors**: If scanf cannot parse any integer, the program writes exactly "median: no input" to stderr, writes nothing to stdout, and exits 1.  
  `forall x0. (no_parsed_int(x0) -> ((exit_status(x0) = 1 & stderr(x0) = "median: no input\n") & stdout(x0) = ""))`  
  checks: no_int_errors__check_no_int_errors, no_int_errors__formula
- **success_quiet**: If at least one integer is parsed, the program exits 0 and leaves stderr empty.  
  `forall x0. (~no_parsed_int(x0) -> (exit_status(x0) = 0 & stderr(x0) = ""))`  
  checks: success_quiet__check_success_quiet, success_quiet__formula
- **pair_average**: Any two in-range integers whose sum fits in a signed int have median equal to their toward-zero average, independent of input order.  
  `forall x0. (forall x1. (((in_int(x0) & in_int(x1)) & sum_in_int(x0, x1)) -> stdout(two(x0, x1)) = line(trunc_div(add(x0, x1), 2))))`  
  checks: pair_average__check_pair_average, pair_average__formula
- **one_stdout_line**: Every successful run prints exactly one newline-terminated decimal line and no other stdout text.  
  `forall x0. (~no_parsed_int(x0) -> single_line(stdout(x0)))`  
  checks: one_stdout_line__check_one_stdout_line, one_stdout_line__formula
- **trailing_junk_still_ok**: There exist inputs with non-integer trailing text that still parse at least one int, exit 0, and write nothing to stderr.  
  `exists x0. (((has_trailing_junk(x0) & ~no_parsed_int(x0)) & exit_status(x0) = 0) & stderr(x0) = "")`  
  checks: trailing_junk_still_ok__check_trailing_junk_exists, trailing_junk_still_ok__formula
- **examples_basic**: The inputs 1 3 2, 1 2 3 4, and 5 print 2, 2, and 5 respectively.  
  `(stdout("1 3 2\n") = "2\n" & stdout("1 2 3 4\n") = "2\n") & stdout("5\n") = "5\n"`  
  checks: examples_basic__check_examples_basic, examples_basic__formula
- **examples_trunc_and_permissive**: Negative even averages truncate toward zero, trailing non-numeric text is ignored, and a fractional token contributes only its integer prefix.  
  `(stdout("-4 -1\n") = "-2\n" & stdout("1 2 foo\n") = "1\n") & stdout("1.9 2.8\n") = "1\n"`  
  checks: examples_trunc_and_permissive__check_examples_trunc_and_permissive, examples_trunc_and_permissive__formula
- **examples_signs_ws_dups**: Optional plus signs, extra whitespace, and duplicate values are accepted, and a non-numeric-only input is the no-input error.  
  `((stdout("+4 +6\n") = "5\n" & stdout("  7  \n") = "7\n") & stdout("2 2 2\n") = "2\n") & exit_status("foo\n") = 1`  
  checks: examples_signs_ws_dups__check_examples_signs_ws_dups, examples_signs_ws_dups__formula

## Contested (4)

- **singleton_median**: A single parsed integer is printed back unchanged, followed by a newline.  
  `forall x0. (forall x1. ((parsed_count(x0) = 1 & sole(x0) = x1) -> stdout(x0) = line(x1)))`  
  attack counterexample (singleton_median__check_singleton_overflow_and_bounds): `{"expected":"2147483648\n","got":"-2147483648\n","input":"2147483648\n","rc":0}`  
  the formula itself holds: singleton_median__formula
- **odd_middle**: For a positive odd count of safely ranged integers, stdout is the 0-based middle element of the ascending sort, as a decimal line.  
  `forall x0. ((odd(parsed_count(x0)) & safe_values(x0)) -> stdout(x0) = line(sorted_at(x0, trunc_div(parsed_count(x0), 2))))`  
  attack counterexample (odd_middle__check_odd_cmp_overflow_and_random): `{"expected":"0\n","got":"-2147483648\n","xs":[2147483647,-2147483648,0]}`  
  the formula itself holds: odd_middle__formula
- **even_trunc_average**: For a positive even count of safely ranged integers, stdout is the toward-zero integer division of the sum of the two central sorted elements.  
  `forall x0. (((even(parsed_count(x0)) & parsed_count(x0) > 0) & safe_values(x0)) -> stdout(x0) = line(trunc_div(add(low_mid(x0), high_mid(x0)), 2)))`  
  attack counterexample (even_trunc_average__check_even_overflow_and_trunc): `{"expected":"1500000000\n","got":"-647483648\n","xs":[1500000000,1500000000]}`  
  the formula itself holds: even_trunc_average__formula
- **order_irrelevant_safe**: Two inputs that parse to the same multiset of safely ranged integers produce the same stdout.  
  `forall x0. (forall x1. (((same_ints(x0, x1) & safe_values(x0)) & safe_values(x1)) -> stdout(x0) = stdout(x1)))`  
  attack counterexample (order_irrelevant_safe__check_order_irrelevant_overflow_and_perms): `{"a":[[2147483647,-2147483648,0],"-2147483648\n"],"b":[[0,-2147483648,2147483647],"2147483647\n"],"c":[[-2147483648,2147483647,0],"0\n"]}`  
  the formula itself holds: order_irrelevant_safe__formula

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
