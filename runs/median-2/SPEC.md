# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `ac5a122c2f3bfbad6c57be73787eec62a2c751cb240569009aa4666f6b1846c5` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

median.c converts a leading run of whitespace-separated integers from stdin and, when that run is empty, writes exactly "median: no input" plus a newline to stderr, writes nothing to stdout, and exits 1. When at least one integer converts, it exits 0 with empty stderr and prints one integer followed by a newline: a single value is unchanged; two values whose sum and difference stay in range print the toward-zero quotient of their sum divided by 2; three already nondecreasing in-range values whose extremes subtract safely print the middle one; and seventeen identical in-range values still print that value after growth past the initial capacity. Inputs that scan to the same multiset and sort without overflowing the subtract comparator produce the same stdout, so order does not matter when sorting is defined. Trailing non-numeric junk after a successful integer is ignored and is not treated as no input; a decimal point or comma ends the scan so later numbers are dropped, and even averages truncate toward zero rather than to nearest or to a float. The concrete cases 1 3 2, 1 2 3 4, and 9 print 2, 2, and 9. Nothing in the corroborated set was refuted.

## Corroborated (11)

- **no_input_failure**: If stdin yields no integer, the program writes exactly "median: no input" plus a newline to stderr, writes nothing to stdout, and exits 1.  
  `forall x0. (no_integers(x0) -> ((stderr(x0) = "median: no input\n" & stdout(x0) = "") & exit_status(x0) = 1))`  
  checks: no_input_failure__check_no_input_failure, no_input_failure__formula
- **success_status_and_stderr**: If at least one integer is converted, the program exits 0 and leaves stderr empty.  
  `forall x0. (~no_integers(x0) -> (exit_status(x0) = 0 & stderr(x0) = ""))`  
  checks: success_status_and_stderr__check_success_status_and_stderr, success_status_and_stderr__formula
- **singleton_median**: A single in-range integer is printed unchanged, followed by a newline, with exit status 0.  
  `forall x0. (is_c_int(x0) -> (stdout(dec(x0)) = concat(dec(x0), "\n") & exit_status(dec(x0)) = 0))`  
  checks: singleton_median__check_singleton_median, singleton_median__formula
- **two_element_trunc_div**: For two in-range integers whose subtraction and sum do not overflow, the program prints the toward-zero quotient of their sum divided by 2.  
  `forall x0. (forall x1. ((((is_c_int(x0) & is_c_int(x1)) & safe_sub(x0, x1)) & no_add_overflow(x0, x1)) -> stdout(two_ints(x0, x1)) = concat(dec(trunc_div(add(x0, x1), 2)), "\n")))`  
  checks: two_element_trunc_div__check_two_element_trunc_div, two_element_trunc_div__check_two_element_asymmetric_sub, two_element_trunc_div__formula
- **three_element_middle**: Three already nondecreasing in-range integers whose extreme values can be subtracted safely have median equal to the middle value.  
  `forall x0. (forall x1. (forall x2. ((((((is_c_int(x0) & is_c_int(x1)) & is_c_int(x2)) & x0 <= x1) & x1 <= x2) & safe_sub(x0, x2)) -> stdout(three_ints(x0, x1, x2)) = concat(dec(x1), "\n"))))`  
  checks: three_element_middle__check_three_element_middle, three_element_middle__formula
- **seventeen_realloc**: Seventeen copies of the same in-range integer still print that integer, so growth past the initial capacity of 16 succeeds for this input.  
  `forall x0. (is_c_int(x0) -> (stdout(repeat_int(x0, 17)) = concat(dec(x0), "\n") & exit_status(repeat_int(x0, 17)) = 0))`  
  checks: seventeen_realloc__check_seventeen_realloc, seventeen_realloc__formula
- **scan_prefix_only**: Only the leading run of successful integer conversions is used; stdout matches the median of that prefix alone.  
  `forall x0. (has_integer_prefix(x0) -> stdout(x0) = stdout(integer_prefix(x0)))`  
  checks: scan_prefix_only__check_scan_prefix_only
- **multiset_order**: When two inputs scan to the same multiset of integers and sorting those values does not overflow the subtract comparator, they produce the same stdout.  
  `forall x0. (forall x1. (((same_int_multiset(x0, x1) & safe_sort(x0)) & safe_sort(x1)) -> stdout(x0) = stdout(x1)))`  
  checks: multiset_order__check_multiset_order, multiset_order__formula
- **trailing_junk_accepted**: Trailing non-numeric junk after one integer is ignored and does not cause the no-input error.  
  `forall x0. (is_c_int(x0) -> (stdout(concat(dec(x0), "xyz")) = concat(dec(x0), "\n") & exit_status(concat(dec(x0), "xyz")) = 0))`  
  checks: trailing_junk_accepted__check_trailing_junk_accepted, trailing_junk_accepted__formula
- **core_examples**: The inputs 1 3 2, 1 2 3 4, and 9 print 2, 2, and 9 respectively, each on its own line.  
  `(stdout("1 3 2") = "2\n" & stdout("1 2 3 4") = "2\n") & stdout("9") = "9\n"`  
  checks: core_examples__check_core_examples, core_examples__formula
- **truncation_and_stop_examples**: Even averages truncate toward zero rather than to nearest or to a float, and a decimal point or comma stops scanning so later numbers are dropped.  
  `((stdout("-4 -1") = "-2\n" & stdout("1 2") = "1\n") & stdout("2.9 100") = "2\n") & stdout("1,2") = "1\n"`  
  checks: truncation_and_stop_examples__check_truncation_and_stop_examples, truncation_and_stop_examples__formula

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
