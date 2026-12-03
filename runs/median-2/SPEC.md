# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `5172e2aee1060286b06088c4fa768818c933834e11ede21c5d473f624b95bdc2` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

median.c exits 0 with empty stderr exactly when scanf("%d") converts at least one integer, and otherwise writes nothing to stdout, writes "median: no input" plus a newline to stderr, and exits 1. A single accepted integer is printed as the 32-bit value scanf stored, not necessarily the token text, so out-of-range values such as 2147483648 are not echoed unchanged; a leading plus or leading zeros do not change that printed value, and negative zero prints as 0. The documented cases "1 3 2", "1 2", and "-3 -2" print 2, 1, and -2. Scanning stops at the first token that is not an integer, so "10 20 xyz 30" is only 10 and 20 and "xyz" is no input, but a glued plus or minus starts another integer ("5+100" averages to 52) while a non-sign suffix such as "5abc" leaves only 5. Odd counts print a qsort middle under a subtracting comparator, which is the true middle on small lists but prints -2000000000 for "2000000000 -2000000000 0"; even counts print the toward-zero 32-bit quotient of the two central slots, matching small averages but printing -147483648 for "2000000000 2000000000". Because that comparator overflows, the same multiset in different orders can print different lines. Claims that every fully consumed integer is echoed unchanged, that odd and even medians are always the mathematical middle or toward-zero average, that order and extra whitespace never matter, and that any glued non-numeric suffix stops after one integer were refuted.

## Corroborated (10)

- **no_integer_error**: If scanf cannot convert any integer, the program writes nothing to stdout, writes "median: no input" plus a newline to stderr, and exits 1.  
  `forall x0. (no_integer(x0) -> ((stdout(x0) = "" & stderr(x0) = "median: no input\n") & exit_status(x0) = 1))`  
  checks: no_integer_error__check_no_int_inputs, no_integer_error__formula
- **success_iff_read**: The program exits 0 exactly when at least one scanf("%d") conversion succeeds, and then stderr is empty.  
  `forall x0. ((exit_status(x0) = 0 <-> ~no_integer(x0)) & (exit_status(x0) = 0 -> stderr(x0) = ""))`  
  checks: success_iff_read__check_exit_and_stderr, success_iff_read__formula
- **examples**: The inputs "1 3 2", "1 2", and "-3 -2" print 2, 1, and -2 respectively, each followed by a newline.  
  `(stdout("1 3 2") = "2\n" & stdout("1 2") = "1\n") & stdout("-3 -2") = "-2\n"`  
  checks: examples__check_concrete_examples, examples__formula
- **stop_at_junk**: Conversion stops at the first token scanf cannot read as an integer, so "10 20 xyz 30" is treated as just 10 and 20, while "xyz" is no input.  
  `(stdout("10 20 xyz 30") = "15\n" & exit_status("10 20 xyz 30") = 0) & exit_status("xyz") = 1`  
  checks: stop_at_junk__check_stop_at_junk, stop_at_junk__formula
- **plus_and_zeros**: A leading plus and leading zeros do not change the value printed for a single integer, and negative zero prints as 0.  
  `(stdout("+5") = "5\n" & stdout("007") = "7\n") & stdout("-0") = "0\n"`  
  checks: plus_and_zeros__check_plus_and_zeros, plus_and_zeros__formula
- **single_stores_int32**: An input scanf accepts as one integer exits 0, but the printed line is the 32-bit value stored by scanf, so an out-of-range token such as 2147483648 is not echoed unchanged.  
  `forall x0. ((((single_int_input(x0) -> exit_status(x0) = 0) & stdout("2147483648") = "-2147483648\n") & stdout("42") = "42\n") & stdout("2147483648") != with_newline(the_int("2147483648")))`  
  refines single_echo  
  checks: single_stores_int32__check_single_int_behavior, single_stores_int32__formula
- **odd_cmp_overflow**: An odd-length list is printed after qsort with a subtracting comparator, so a small list yields the true middle while 2000000000 -2000000000 0 prints -2147483648's neighbor -2000000000 rather than the mathematical middle.  
  `(stdout("1 3 2") = "2\n" & stdout("2000000000 -2000000000 0") = "-2000000000\n") & stdout("2000000000 -2000000000 0") != middle_sorted_line("2000000000 -2000000000 0")`  
  refines odd_middle  
  checks: odd_cmp_overflow__check_odd_cmp_and_small_lists, odd_cmp_overflow__formula
- **even_sum_overflow**: An even-length list prints the toward-zero 32-bit quotient of the sum of the two central qsort slots, so small lists match the mathematical average but 2000000000 2000000000 prints -147483648.  
  `((stdout("1 2 3 4") = "2\n" & stdout("2000000000 2000000000") = "-147483648\n") & stdout("-2000000000 -2000000000") = "147483648\n") & stdout("2000000000 2000000000") != trunc_avg_central_line("2000000000 2000000000")`  
  refines even_trunc_avg  
  checks: even_sum_overflow__check_even_overflow_and_small_lists, even_sum_overflow__formula
- **order_can_change_output**: Because the comparator subtracts 32-bit ints, two complete inputs with the same integer multiset can print different lines and qsort is not order-independent.  
  `exists x0. (exists x1. ((((same_int_multiset(x0, x1) & complete_int_list(x0)) & complete_int_list(x1)) & stdout(x0) != stdout(x1)) & stdout("2000000000 -2000000000 0") != stdout("-2000000000 2000000000 0")))`  
  refines order_irrelevant  
  checks: order_can_change_output__check_order_dependence, order_can_change_output__formula
- **sign_starts_next_int**: A plus or minus glued after an integer starts another scanf integer, so 5+100 is the two-element list whose printed average is 52, whereas a non-sign suffix such as 5abc leaves only 5.  
  `((stdout("5+100") = "52\n" & exit_status("5+100") = 0) & stdout("5abc") = "5\n") & stdout("5+100") != first_int_line("5+100")`  
  refines glued_suffix  
  checks: sign_starts_next_int__check_glued_signs_and_suffixes, sign_starts_next_int__formula

## Refuted (6)

- **single_echo**: An input that scanf fully consumes as exactly one integer is printed unchanged as a decimal line and exits 0.  
  `forall x0. (single_int_input(x0) -> (exit_status(x0) = 0 & stdout(x0) = with_newline(the_int(x0))))`  
  counterexample (single_echo__check_single_int_overflow_and_bounds): `{"input":"2147483648","rc":0,"stdout":"-2147483648\n"}`  
  counterexample (single_echo__formula): `{"assignment":["'99999999999999999999'"]}`  
  refined by single_stores_int32
- **odd_middle**: When the whole input is an odd-length list of integers, stdout is the middle value after sorting, followed by a newline.  
  `forall x0. (odd_complete_int_list(x0) -> stdout(x0) = middle_sorted_line(x0))`  
  counterexample (odd_middle__check_odd_cmp_overflow): `{"expected":"0\n","got":"-2000000000\n","input":[2000000000,-2000000000,0]}`  
  counterexample (odd_middle__formula): `{"assignment":["'2000000000 -2000000000 0'"]}`  
  refined by odd_cmp_overflow
- **even_trunc_avg**: When the whole input is an even-length list of integers, stdout is the toward-zero integer average of the two central sorted values, followed by a newline.  
  `forall x0. (even_complete_int_list(x0) -> stdout(x0) = trunc_avg_central_line(x0))`  
  counterexample (even_trunc_avg__check_even_sum_and_cmp_overflow): `{"expected":"2000000000\n","got":"-147483648\n","input":[2000000000,2000000000]}`  
  counterexample (even_trunc_avg__formula): `{"assignment":["'2000000000 2000000000'"]}`  
  refined by even_sum_overflow
- **order_irrelevant**: Any two inputs that scanf fully reads as the same multiset of integers produce the same stdout and the same exit status.  
  `forall x0. (forall x1. (((same_int_multiset(x0, x1) & complete_int_list(x0)) & complete_int_list(x1)) -> (stdout(x0) = stdout(x1) & exit_status(x0) = exit_status(x1))))`  
  counterexample (order_irrelevant__check_permutation_invariance): `{"in0":"2000000000 -2000000000 0","in1":"-2000000000 2000000000 0","res0":["-2000000000\n",0],"res1":["0\n",0]}`  
  counterexample (order_irrelevant__formula): `{"assignment":["'2000000000 -2000000000 0'","'0 2000000000 -2000000000'"]}`  
  refined by order_can_change_output
- **glued_suffix**: If an integer is immediately followed by non-numeric characters, that integer is accepted and nothing after it is read as another integer.  
  `forall x0. (int_then_junk(x0) -> (exit_status(x0) = 0 & stdout(x0) = first_int_line(x0)))`  
  counterexample (glued_suffix__check_glued_suffix_cases): `{"expected":"5\n","got":"52\n","input":"5+100","rc":0}`  
  counterexample (glued_suffix__formula): `{"assignment":["'5+10'"]}`  
  refined by sign_starts_next_int
- **whitespace_same**: Extra whitespace around a complete integer list does not change the printed median or the exit status.  
  `forall x0. (forall x1. (((same_int_multiset(x0, x1) & complete_int_list(x0)) & complete_int_list(x1)) -> stdout(x0) = stdout(x1)))`  
  counterexample (whitespace_same__check_whitespace_and_multiset): `{"o0":"-2000000000\n","o1":"2000000000\n","s0":"2000000000 -2000000000 0","s1":"  0\n2000000000\t-2000000000  "}`  
  counterexample (whitespace_same__formula): `{"assignment":["'2000000000 -2000000000 0'","'  0\\n\\t2000000000   -2000000000  '"]}`  
  refined by whitespace_same_order_only

## Inconclusive (1)

- **whitespace_same_order_only**: Extra C whitespace around the same integer token sequence does not change stdout, but same-multiset inputs in different orders need not agree.  
  `stdout("1 3 2") = stdout("  1\n\t3   2  ") & (exists x0. (exists x1. (((same_int_multiset(x0, x1) & complete_int_list(x0)) & complete_int_list(x1)) & stdout(x0) != stdout(x1))))`  
  whitespace_same_order_only__check_c_whitespace_invariance_and_multiset_diff insensitive, whitespace_same_order_only__formula insensitive

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
