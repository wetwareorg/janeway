# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `c8d2b437d1a8bc215e8ac62762a69d2a935afc2cc2c6f8d1e53ad29aefd5145f` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

median.c scans whitespace-separated integers from stdin and, when none convert, exits 1 with exactly the stderr line "median: no input\n" and empty stdout; any successful conversion exits 0 with silent stderr. A lone value is echoed, and when the subtraction comparator cannot overflow a signed 32-bit int an odd-length list prints the true middle after sorting and permutations of the same multiset agree. Equal values print that value when the count is odd or when twice the value still fits in a signed 32-bit int. Parsing is permissive: an integer prefix is kept, and once one integer has been read later junk is ignored rather than failing. Small cases match that picture ("1 3 2" and "1 2 3 4" print 2, "9" prints 9 and exits 0, "-3 0" prints -1, "1 2" prints 1, "42abc" and "5 x 9" become 42 and 5, "foo" is no input). Claims that the printed value is always the sorted middle, that even medians are always the toward-zero half of the two central values, that order never matters, and that equal values always print themselves were refuted: signed subtraction in the comparator and signed addition of the two central values wrap, so large opposite or large equal inputs can print a wrong median.

## Corroborated (10)

- **no_input_error**: If scanf converts no integers, the program writes nothing to stdout, writes exactly "median: no input\n" to stderr, and exits 1.  
  `forall x0. (int_count(x0) = 0 -> ((stdout(x0) = "" & stderr(x0) = "median: no input\n") & exit_status(x0) = 1))`  
  checks: no_input_error__check_no_input_error, no_input_error__formula
- **success_silent_stderr**: If at least one integer is converted, the program exits 0 and writes nothing to stderr.  
  `forall x0. (int_count(x0) > 0 -> (exit_status(x0) = 0 & stderr(x0) = ""))`  
  checks: success_silent_stderr__check_success_silent_stderr, success_silent_stderr__formula
- **singleton_identity**: A single converted integer is printed unchanged as the median.  
  `forall x0. (int_count(x0) = 1 -> printed_value(x0) = only_int(x0))`  
  checks: singleton_identity__check_singleton_identity, singleton_identity__formula
- **trailing_junk_still_succeeds**: Once at least one integer has been read, a later non-integer token does not cause a non-zero exit; the rest of the input is ignored.  
  `forall x0. ((int_count(x0) > 0 & has_trailing_non_int(x0)) -> exit_status(x0) = 0)`  
  checks: trailing_junk_still_succeeds__check_trailing_junk_still_succeeds, trailing_junk_still_succeeds__formula
- **integer_prefix_accepted**: A token that starts with an integer and then junk is accepted as that integer rather than rejected.  
  `exists x0. ((has_int_prefix_junk(x0) & printed_value(x0) = int_prefix(x0)) & exit_status(x0) = 0)`  
  checks: integer_prefix_accepted__check_integer_prefix_accepted, integer_prefix_accepted__formula
- **basic_examples**: The inputs "1 3 2", "1 2 3 4", and "9" print 2, 2, and 9 respectively, and "9" exits 0.  
  `((stdout("1 3 2") = "2\n" & stdout("1 2 3 4") = "2\n") & stdout("9") = "9\n") & exit_status("9") = 0`  
  checks: basic_examples__check_basic_examples, basic_examples__formula
- **truncation_and_permissive_examples**: Even medians truncate toward zero, so "-3 0" prints -1 and "1 2" prints 1; "42abc" and "5 x 9" are accepted as 42 and 5, while "foo" is no input.  
  `((((stdout("-3 0") = "-1\n" & stdout("1 2") = "1\n") & stdout("42abc") = "42\n") & stdout("5 x 9") = "5\n") & exit_status("foo") = 1) & stderr("foo") = "median: no input\n"`  
  checks: truncation_and_permissive_examples__check_truncation_and_permissive_examples, truncation_and_permissive_examples__formula
- **odd_median_when_cmp_safe**: For an odd positive count whose values never make the subtraction comparator overflow a signed 32-bit int, the printed value is the middle element after a correct sort.  
  `forall x0. ((odd_count(x0) & subtraction_cmp_safe(x0)) -> printed_value(x0) = middle_sorted(x0))`  
  refines odd_median_is_middle  
  checks: odd_median_when_cmp_safe__check_odd_median_boundaries_and_random, odd_median_when_cmp_safe__formula
- **order_independent_when_cmp_safe**: Two nonempty inputs that scan to the same multiset print the same value when every pair in that multiset subtracts without signed 32-bit overflow.  
  `forall x0. (forall x1. ((((same_scanned_multiset(x0, x1) & int_count(x0) > 0) & subtraction_cmp_safe(x0)) & subtraction_cmp_safe(x1)) -> printed_value(x0) = printed_value(x1)))`  
  refines order_independent  
  checks: order_independent_when_cmp_safe__check_order_independence_permutations_and_format, order_independent_when_cmp_safe__formula
- **all_equal_unless_double_overflows**: If every converted integer is the same value and the count is odd, or even but twice that value fits in a signed 32-bit int, that value is printed.  
  `forall x0. (((all_equal_ints(x0) & int_count(x0) > 0) & (odd_count(x0) | doubled_value_fits_int32(x0))) -> printed_value(x0) = only_value(x0))`  
  refines all_equal_median  
  checks: all_equal_unless_double_overflows__check_all_equal_extreme_odd_and_safe_even, all_equal_unless_double_overflows__formula

## Refuted (4)

- **odd_median_is_middle**: For an odd positive count, the printed value is the middle element of the converted integers after sorting.  
  `forall x0. (odd_count(x0) -> printed_value(x0) = middle_sorted(x0))`  
  counterexample (odd_median_is_middle__check_odd_median_overflow): `{"input":"0 -1500000000 1500000000","stdout":"1500000000\n","want":0}`  
  counterexample (odd_median_is_middle__formula): `{"assignment":["'0 -1500000000 1500000000'"]}`  
  refined by odd_median_when_cmp_safe
- **even_median_trunc_div**: For an even count whose two central sorted values sum without signed overflow, the printed median is their toward-zero integer quotient by 2.  
  `forall x0. ((even_positive_count(x0) & no_mid_sum_overflow(x0)) -> printed_value(x0) = trunc_div(add(lower_mid(x0), upper_mid(x0)), 2))`  
  counterexample (even_median_trunc_div__check_even_median_overflow): `{"input":"-1500000000 1500000000 0 10","stdout":"750000005\n","want":5}`  
  counterexample (even_median_trunc_div__formula): `{"assignment":["'-1500000000 1500000000 0 10'"]}`  
  refined by even_median_when_cmp_and_sum_safe
- **order_independent**: Two inputs that scan to the same multiset of integers print the same median.  
  `forall x0. (forall x1. ((same_scanned_multiset(x0, x1) & int_count(x0) > 0) -> printed_value(x0) = printed_value(x1)))`  
  counterexample (order_independent__check_order_independent): `{"out0":"0\n","out1":"1500000000\n","x0":"-1500000000 0 1500000000","x1":"0 -1500000000 1500000000"}`  
  counterexample (order_independent__formula): `{"assignment":["'-1500000000 0 1500000000'","'0 -1500000000 1500000000'"]}`  
  refined by order_independent_when_cmp_safe
- **all_equal_median**: If every converted integer is the same value, that value is the printed median.  
  `forall x0. ((all_equal_ints(x0) & int_count(x0) > 0) -> printed_value(x0) = only_value(x0))`  
  counterexample (all_equal_median__check_all_equal_even_overflow): `{"input":"1073741824 1073741824","stdout":"-1073741824\n","want":1073741824}`  
  counterexample (all_equal_median__formula): `{"assignment":["'1073741824 1073741824'"]}`  
  refined by all_equal_unless_double_overflows

## Contested (1)

- **even_median_when_cmp_and_sum_safe**: For an even positive count that both sorts correctly under the subtraction comparator and whose two central values sum without signed overflow, the printed median is their toward-zero quotient by 2.  
  `forall x0. (((even_positive_count(x0) & subtraction_cmp_safe(x0)) & no_mid_sum_overflow(x0)) -> printed_value(x0) = trunc_div(add(lower_mid(x0), upper_mid(x0)), 2))`  
  refines even_median_trunc_div  
  attack counterexample (even_median_when_cmp_and_sum_safe__check_even_median_truncation_and_realloc): `{"arr":[1081797849,1239187418,1294913399,1013733227],"exp":1160492633,"out":"-986991014\n","rc":0}`  
  the formula itself holds: even_median_when_cmp_and_sum_safe__formula

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
