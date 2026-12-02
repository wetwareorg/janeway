# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `6c2a937988ffd6728c118dacfb1cbd2d204fb3c8da36df87d875fde49dbea591` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

Nothing in the tested claims was refuted. On empty or whitespace-only input, or when no token converts as an integer, the program exits 1 with empty stdout and the exact stderr line median: no input. Otherwise, for integers in [-1000000, 1000000], it exits 0 with silent stderr and one decimal line: a lone value is echoed; an odd count prints the middle value after sorting; an even count prints the toward-zero integer quotient of the two central sorted values (so -3 -2 yields -2, not a rounded or fractional average). Order does not matter among permutations of the same values. Scanning stops at the first non-%d token, including a decimal point, so a later token such as the 9 in 1.5 9 is ignored and only the converted prefix is used.

## Corroborated (10)

- **no_int_exits_1**: If stdin contains no value scanf can convert with %d, the program writes nothing to stdout, writes exactly "median: no input\n" to stderr, and exits with status 1.  
  `forall x0. (~has_scanned_int(x0) -> ((exit_status(x0) = 1 & stdout(x0) = "") & stderr(x0) = "median: no input\n"))`  
  checks: no_int_exits_1__unconvertible_strings_and_signs, no_int_exits_1__formula
- **success_silent_stderr**: For any non-empty sequence of integers in [-1000000, 1000000], the program exits 0 and writes nothing to stderr.  
  `forall x0. ((len(x0) > 0 & all_in_range(x0)) -> (exit_status(x0) = 0 & stderr(x0) = ""))`  
  checks: success_silent_stderr__lengths_and_realloc_boundaries, success_silent_stderr__formula
- **odd_prints_middle**: For a non-empty odd-length sequence of integers in [-1000000, 1000000], stdout is the middle value after ascending sort, printed as a decimal with a trailing newline and no other text.  
  `forall x0. (((len(x0) > 0 & odd_len(x0)) & all_in_range(x0)) -> stdout(x0) = dec_line(sorted_at(x0, div(len(x0), 2))))`  
  checks: odd_prints_middle__odd_random_and_extremes, odd_prints_middle__formula
- **even_trunc_toward_zero**: For a non-empty even-length sequence of integers in [-1000000, 1000000], stdout is the C toward-zero quotient of the sum of the two central values after ascending sort, as a decimal line, not a rounded or floating-point average.  
  `forall x0. (((len(x0) > 0 & even_len(x0)) & all_in_range(x0)) -> stdout(x0) = dec_line(trunc_div(add(sorted_at(x0, sub(div(len(x0), 2), 1)), sorted_at(x0, div(len(x0), 2))), 2)))`  
  checks: even_trunc_toward_zero__even_negative_and_positive_sums, even_trunc_toward_zero__formula
- **permutation_same_output**: Two non-empty sequences of integers in [-1000000, 1000000] that are permutations of each other produce the same stdout and the same exit status.  
  `forall x0. (forall x1. (((len(x0) > 0 & perm(x0, x1)) & all_in_range(x0)) -> (stdout(x0) = stdout(x1) & exit_status(x0) = exit_status(x1))))`  
  checks: permutation_same_output__shuffled_permutations, permutation_same_output__formula
- **stops_when_scan_fails**: After a prefix of in-range integers, a suffix that scanf cannot convert as another %d integer is ignored, so stdout and exit status match those of the prefix alone (including the no-input failure when the prefix is empty).  
  `forall x0. (forall x1. ((all_in_range(x0) & scan_fails(x1)) -> (stdout(concat(x0, x1)) = stdout(x0) & exit_status(concat(x0, x1)) = exit_status(x0))))`  
  checks: stops_when_scan_fails__concat_without_whitespace_and_hex_or_sign, stops_when_scan_fails__formula
- **decimal_point_stops**: Input "1.5 9" is treated as the single integer 1 because conversion stops at the dot, so the program prints 1 and exits 0 rather than using 1.5 or 9.  
  `stdout(one_dot_five_nine()) = "1\n" & exit_status(one_dot_five_nine()) = 0`  
  checks: decimal_point_stops__check_one_dot_five_nine, decimal_point_stops__formula
- **neg_even_example**: On input "-3 -2" the even-case average truncates toward zero, so the program prints -2 and exits 0, not -3 or -2.5.  
  `stdout(neg3_neg2()) = "-2\n" & exit_status(neg3_neg2()) = 0`  
  checks: neg_even_example__check_neg3_neg2, neg_even_example__formula
- **whitespace_only_fails**: Input that is empty or only whitespace is treated as no integers: status 1, the stderr message, and empty stdout.  
  `forall x0. (whitespace_only(x0) -> ((exit_status(x0) = 1 & stderr(x0) = "median: no input\n") & stdout(x0) = ""))`  
  checks: whitespace_only_fails__ascii_and_unicode_whitespace, whitespace_only_fails__formula
- **single_int_echo**: A single integer in [-1000000, 1000000], with optional surrounding whitespace, is printed unchanged as a decimal line and the process exits 0.  
  `forall x0. (in_range(x0) -> (stdout(only(x0)) = dec_line(x0) & exit_status(only(x0)) = 0))`  
  checks: single_int_echo__single_ints_with_whitespace_and_formatting, single_int_echo__formula

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
