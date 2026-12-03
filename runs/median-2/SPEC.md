# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `7e2ff272bd6fe16977920fd3408b2430ae60b2c7ac95dd9682804535ea15f5a7` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

median reads whitespace-separated integers (spaces and newlines are equivalent; a leading plus is accepted) and, when at least one integer is read, exits 0 with nothing on stderr. With no integer at all—empty input, whitespace only, or a non-numeric token—it writes exactly "median: no input" plus a newline to stderr, writes nothing to stdout, and exits 1. A single integer in the safe range is echoed unchanged. Three safe integers print the middle value after sorting, independent of input order. Two safe integers print the toward-zero truncating quotient of their sum divided by 2; four print that same quotient of the second and third values in sorted order. After one or more integers, a token scanf cannot start (letters, or the remainder of a token such as the dot in 1.5) is ignored. On the integer examples, 1 3 2 prints 2, 1 and 2 print 1, and -4 and -1 print -2; 1.5 is read only as 1, so the printed median is 1, not 5. The claim that 1.5 together with 9 yields 5 was refuted.

## Corroborated (12)

- **no_int_exits_1**: If stdin has no scanf %d integer, the program writes exactly "median: no input" plus a newline to stderr, writes nothing to stdout, and exits 1.  
  `forall x0. (no_decimal_int(x0) -> ((exit_status(x0) = 1 & stderr(x0) = "median: no input\n") & stdout(x0) = ""))`  
  checks: no_int_exits_1__check_no_int_inputs, no_int_exits_1__formula
- **some_int_exits_0**: If scanf reads at least one integer, the program exits 0 and writes nothing to stderr.  
  `forall x0. (has_decimal_int(x0) -> (exit_status(x0) = 0 & stderr(x0) = ""))`  
  checks: some_int_exits_0__check_some_int_exits_0, some_int_exits_0__formula
- **single_safe_echo**: A lone integer between -1000000 and 1000000 is printed unchanged followed by a newline.  
  `forall x0. ((x0 >= -1000000 & x0 <= 1000000) -> stdout(decimal(x0)) = concat(decimal(x0), "\n"))`  
  checks: single_safe_echo__check_single_safe_echo, single_safe_echo__formula
- **three_order_invariant**: For any three integers in that safe range, every input order prints the same median line.  
  `forall x0. (forall x1. (forall x2. (((safe(x0) & safe(x1)) & safe(x2)) -> (stdout(triple(x0, x1, x2)) = stdout(triple(x2, x0, x1)) & stdout(triple(x0, x1, x2)) = stdout(triple(x1, x2, x0))))))`  
  checks: three_order_invariant__check_three_order_invariant, three_order_invariant__formula
- **three_is_middle**: For three safe integers the printed value is the middle one after sorting.  
  `forall x0. (forall x1. (forall x2. (((safe(x0) & safe(x1)) & safe(x2)) -> stdout(triple(x0, x1, x2)) = concat(decimal(median3(x0, x1, x2)), "\n"))))`  
  checks: three_is_middle__check_three_is_middle, three_is_middle__formula
- **pair_trunc_div**: For two safe integers the program prints the toward-zero integer quotient of their sum divided by 2, not a rounded or fractional median.  
  `forall x0. (forall x1. ((safe(x0) & safe(x1)) -> stdout(pair(x0, x1)) = concat(decimal(trunc_div(add(x0, x1), 2)), "\n")))`  
  checks: pair_trunc_div__check_pair_trunc_div, pair_trunc_div__formula
- **four_two_central**: For four safe integers the program prints the toward-zero quotient of the sum of the second and third values in sorted order, divided by 2.  
  `forall x0. (forall x1. (forall x2. (forall x3. ((((safe(x0) & safe(x1)) & safe(x2)) & safe(x3)) -> stdout(quad(x0, x1, x2, x3)) = concat(decimal(trunc_div(add(second_sorted(x0, x1, x2, x3), third_sorted(x0, x1, x2, x3)), 2)), "\n")))))`  
  checks: four_two_central__check_four_two_central, four_two_central__formula
- **newline_same_as_space**: A newline between two safe integers yields the same stdout as a single space between them.  
  `forall x0. (forall x1. ((safe(x0) & safe(x1)) -> stdout(pair_nl(x0, x1)) = stdout(pair(x0, x1))))`  
  checks: newline_same_as_space__check_newline_same_as_space
- **plus_sign_ok**: A leading plus on a positive safe integer is accepted and does not change the printed median.  
  `forall x0. ((x0 >= 1 & x0 <= 1000000) -> stdout(concat("+", decimal(x0))) = concat(decimal(x0), "\n"))`  
  checks: plus_sign_ok__check_plus_sign_ok, plus_sign_ok__formula
- **stop_at_non_int**: After one or more integer tokens, a following token that scanf %d cannot start (such as letters) is ignored and does not change stdout or the success exit.  
  `forall x0. (forall x1. ((has_only_ints(x0) & starts_non_int(x1)) -> (stdout(concat(concat(x0, " "), x1)) = stdout(x0) & exit_status(concat(concat(x0, " "), x1)) = 0)))`  
  checks: stop_at_non_int__check_stop_at_non_int, stop_at_non_int__formula
- **empty_and_ws_examples**: Empty stdin and whitespace-only stdin both fail with the no-input message and status 1, and a non-numeric token alone does the same.  
  `((((exit_status("") = 1 & stderr("") = "median: no input\n") & exit_status("  \n\t") = 1) & stderr("  \n\t") = "median: no input\n") & exit_status("abc") = 1) & stderr("abc") = "median: no input\n"`  
  checks: empty_and_ws_examples__check_empty_and_ws_examples, empty_and_ws_examples__formula
- **examples_trunc_and_prefix_2**: On the integer examples, sorted middle of 1 3 2 is 2, truncating average of 1 and 2 is 1, and of -4 and -1 is -2; scanf stops at the dot in 1.5 so only 1 is read and the median printed is 1.  
  `((stdout("1 3 2") = "2\n" & stdout("1 2") = "1\n") & stdout("-4 -1") = "-2\n") & stdout("1.5 9") = "1\n"`  
  refines examples_trunc_and_prefix  
  checks: examples_trunc_and_prefix_2__check_exact_four_examples, examples_trunc_and_prefix_2__formula

## Refuted (1)

- **examples_trunc_and_prefix**: Documented runs: sorted middle of 1 3 2 is 2; 1 and 2 truncate to 1; -4 and -1 truncate to -2; a token like 1.5 contributes only the leading integer 1 so with 9 the median is 5.  
  `((stdout("1 3 2") = "2\n" & stdout("1 2") = "1\n") & stdout("-4 -1") = "-2\n") & stdout("1.5 9") = "5\n"`  
  counterexample (examples_trunc_and_prefix__check_examples_trunc_and_prefix): `{"expected":"5\n","got":"1\n","input":"1.5 9"}`  
  counterexample (examples_trunc_and_prefix__formula): `{"assignment":[]}`  
  refined by examples_trunc_and_prefix_2

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
