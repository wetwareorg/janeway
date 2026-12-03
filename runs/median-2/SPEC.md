# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `32bd22a0062c8f1cc27c626556712296b1c55da03d20fb90d5810e1c39b90eb1` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

With no integer on stdin, including a lone plus, the program emits nothing on stdout, writes the no-input line to stderr, and exits 1. Otherwise a successful scan exits 0: a lone value is reprinted in canonical %d form (leading zeros and a plus dropped, -0 becoming 0) plus a newline; an even modest count prints the toward-zero half of the two central sorted values, including negatives that are not floored; order of the same multiset does not matter; lists of ones past the initial capacity of 16 still print 1; and the documented cases 1 3 2, 1 2 3 4, and 1.9 100 print 2, 2, and 1. Trailing junk is ignored only after an integer has already been converted. Refuted were the claims that any short input containing a modest integer exits 0 with empty stderr, that a single integer is echoed unchanged, and that trailing non-numeric text after a modest integer always leaves stdout unchanged and exits 0.

## Corroborated (9)

- **no_integers**: If stdin yields no integer, the program writes nothing to stdout, writes "median: no input" plus a newline to stderr, and exits 1.  
  `forall x0. (no_int(x0) -> ((stdout(x0) = "" & stderr(x0) = "median: no input\n") & exit_status(x0) = 1))`  
  checks: no_integers__check_no_integers, no_integers__formula
- **even_median**: For an even count of modest integers, stdout is the toward-zero quotient of the sum of the two central sorted values, divided by 2, followed by a newline.  
  `forall x0. ((even_count(x0) & safe_ints(x0)) -> stdout(x0) = concat(str(trunc_div(add(lower_mid(x0), upper_mid(x0)), 2)), "\n"))`  
  checks: even_median__check_even_median
- **neg_trunc_mean**: For two integers in [-1000, 0) and [-1000, 0], the printed even median is truncating-toward-zero division of their sum by 2, so negatives are not floored.  
  `forall x0. (forall x1. ((((x0 >= -1000 & x0 < 0) & x1 >= -1000) & x1 <= 0) -> stdout(concat(concat(str(x0), " "), str(x1))) = concat(str(trunc_div(add(x0, x1), 2)), "\n")))`  
  checks: neg_trunc_mean__check_neg_trunc_mean
- **order_irrelevant**: Any two modest inputs that carry the same integer multiset produce the same stdout.  
  `forall x0. (forall x1. ((same_multiset(x0, x1) & safe_ints(x0)) -> stdout(x0) = stdout(x1)))`  
  checks: order_irrelevant__check_order_irrelevant, order_irrelevant__formula
- **above_initial_cap**: Inputs of more than 16 and fewer than 64 ones are accepted and print 1, so growth past the initial capacity of 16 succeeds for small lists.  
  `forall x0. (((all_ones(x0) & int_count(x0) > 16) & int_count(x0) < 64) -> (exit_status(x0) = 0 & stdout(x0) = "1\n"))`  
  checks: above_initial_cap__check_above_initial_cap, above_initial_cap__formula
- **examples**: The inputs "1 3 2", "1 2 3 4", and "1.9 100" print 2, 2, and 1 respectively, the last because %d stops at the dot and ignores 100.  
  `(stdout("1 3 2") = "2\n" & stdout("1 2 3 4") = "2\n") & stdout("1.9 100") = "1\n"`  
  checks: examples__check_examples, examples__formula
- **permissive_signs**: A leading plus and surrounding whitespace are accepted, and a lone plus sign is treated as no input.  
  `(stdout("+7") = "7\n" & stdout("  -4") = "-4\n") & exit_status("+") = 1`  
  checks: permissive_signs__check_permissive_signs, permissive_signs__formula
- **canonical_decimal**: A single integer is printed with printf %d, so leading zeros and a leading plus are dropped and -0 becomes 0, always followed by a newline, with exit status 0.  
  `((stdout("007") = "7\n" & stdout("+5") = "5\n") & stdout("-0") = "0\n") & exit_status("007") = 0`  
  refines single_value  
  checks: canonical_decimal__check_canonical_decimal, canonical_decimal__formula
- **junk_after_success_ignored**: Trailing non-numeric text is ignored only after scanf has already converted an integer; a leading non-numeric token is a hard stop, not skippable junk.  
  `(((stdout("5 foo") = "5\n" & exit_status("5 foo") = 0) & stdout("bar 5") = "") & exit_status("bar 5") = 1) & stderr("bar 5") = "median: no input\n"`  
  refines trailing_junk  
  checks: junk_after_success_ignored__check_junk_after_and_before, junk_after_success_ignored__formula

## Refuted (3)

- **success_quiet**: On every input that contains at least one modest integer and is shorter than 500 bytes, the program exits 0 and leaves stderr empty.  
  `forall x0. (((has_int(x0) & safe_ints(x0)) & len(x0) < 500) -> (exit_status(x0) = 0 & stderr(x0) = ""))`  
  counterexample (success_quiet__check_int_after_text): `{"input":"foo 1","rc":1,"stderr":"median: no input\n"}`  
  refined by leading_non_int_is_no_input
- **single_value**: A single modest integer is printed unchanged, followed by a newline, with exit status 0.  
  `forall x0. ((int_count(x0) = 1 & safe_ints(x0)) -> (exit_status(x0) = 0 & stdout(x0) = concat(only_int(x0), "\n")))`  
  counterexample (single_value__check_single_formatting_and_values): `{"expected":"007\n","got":"7\n","input":"007","rc":0}`  
  counterexample (single_value__formula): `{"assignment":["'007'"]}`  
  refined by canonical_decimal
- **trailing_junk**: Once at least one modest integer has been read, a trailing non-numeric token does not change stdout and still exits 0.  
  `forall x0. ((has_int(x0) & safe_ints(x0)) -> (stdout(concat(x0, " foo")) = stdout(x0) & exit_status(concat(x0, " foo")) = 0))`  
  counterexample (trailing_junk__check_trailing_junk): `{"out0":"","out1":"","rc1":1,"x0":"bar 5"}`  
  counterexample (trailing_junk__formula): `{"assignment":["'bar 5'"]}`  
  refined by junk_after_success_ignored

## Contested (2)

- **odd_median**: For an odd count of modest integers, stdout is the middle value of the ascending sort followed by a newline.  
  `forall x0. ((odd_count(x0) & safe_ints(x0)) -> stdout(x0) = concat(middle_sorted(x0), "\n"))`  
  attack counterexample (odd_median__check_odd_median_overflow_and_random): `{"expected":"0\n","got":"-2147483648\n","list":[2147483647,-2147483648,0]}`  
  the formula itself holds: odd_median__formula
- **leading_non_int_is_no_input**: If the first token is not an integer, scanf stops at once, so later integers are never read, stdout is empty, stderr is "median: no input", and the exit status is 1.  
  `forall x0. ((exit_status(concat("foo ", x0)) = 1 & stderr(concat("foo ", x0)) = "median: no input\n") & stdout(concat("foo ", x0)) = "")`  
  refines success_quiet  
  attack counterexample (leading_non_int_is_no_input__check_leading_non_int): `{"err":"","input":"+5","out":"5\n","rc":0}`  
  the formula itself holds: leading_non_int_is_no_input__formula

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
