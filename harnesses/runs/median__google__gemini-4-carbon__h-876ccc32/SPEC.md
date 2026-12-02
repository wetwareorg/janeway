# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `789e2d94c32b18a24e65366f8f728a276302413ad1ecdb6f9bdfa11a52fbae45`

> Summary written by the generator from the results; only the claims below were tested.

median.c is a C command-line utility that reads decimal 32-bit integers from stdin using scanf("%d"), dynamically growing its buffer beyond the initial capacity of 16 elements, and prints their integer median to stdout followed by a newline with exit status 0. When stdin is empty, contains only whitespace, or begins (after optional whitespace) with text unparseable by scanf("%d"), it writes nothing to stdout, prints "median: no input\n" to stderr, and exits with status 1. It accepts explicit leading plus signs and leading zeros as decimal integers, echoes any single 32-bit signed integer, and for safe even-length inputs divides the sum of the two middle sorted elements by 2 using C integer division that truncates toward zero (including negative odd sums). However, signed 32-bit overflow occurs both when averaging two large integers whose sum exceeds INT_MAX and in the x - y qsort comparator on inputs spanning extreme negative and positive values, which can mis-sort the array and produce the wrong median. Earlier broader claims about odd-count inputs and arbitrary trailing non-numeric text were refuted because integers outside 32-bit signed int range (such as 3000000000 repeated three times) overflow scanf("%d") even when pairwise differences are zero, and trailing tokens beginning with '+' or '-' followed by digits (such as "+999") are parsed as additional integers rather than stopping scanf.

## Corroborated (10)

- **empty_or_whitespace_input**: When stdin is empty or contains only whitespace, the program writes nothing to stdout, writes "median: no input\n" to stderr, and exits with status 1.  
  `forall x0. (is_whitespace_only(x0) -> ((stdout(x0) = "" & stderr(x0) = "median: no input\n") & exit_status(x0) = 1))`
- **leading_invalid_input**: When stdin begins (after optional whitespace) with text that cannot be parsed by scanf("%d"), the program treats it as having zero inputs, writing "median: no input\n" to stderr and exiting with status 1.  
  `forall x0. ((~is_whitespace_only(x0) & parsed_count(x0) = 0) -> ((stdout(x0) = "" & stderr(x0) = "median: no input\n") & exit_status(x0) = 1))`
- **single_integer_echo**: For any single 32-bit signed integer on stdin, the program prints that integer followed by a newline to stdout, writes nothing to stderr, and exits with status 0.  
  `forall x0. (in_int32(x0) -> ((stdout(int_to_str(x0)) = concat(int_to_str(x0), "\n") & stderr(int_to_str(x0)) = "") & exit_status(int_to_str(x0)) = 0))`
- **even_count_truncating_median**: For an even number of whitespace-separated 32-bit signed integers whose pairwise differences and middle-pair sum do not overflow 32-bit signed int, the program prints the sum of the two middle sorted elements divided by 2 using C integer division (truncating toward zero).  
  `forall x0. ((((parsed_count(x0) > 0 & mod(parsed_count(x0), 2) = 0) & no_diff_overflow(x0)) & no_mid_sum_overflow(x0)) -> ((stdout(x0) = concat(int_to_str(trunc_div(add(sorted_elem(x0, sub(trunc_div(parsed_count(x0), 2), 1)), sorted_elem(x0, trunc_div(parsed_count(x0), 2))), 2)), "\n") & stderr(x0) = "") & exit_status(x0) = 0))`
- **plus_sign_and_leading_zeros**: Inputs formatted with explicit leading plus signs or leading zeros are accepted as standard decimal integers by scanf("%d") and produce the same output as their canonical decimal forms.  
  `forall x0. ((in_int32(x0) & x0 >= 0) -> (stdout(concat("+00", int_to_str(x0))) = concat(int_to_str(x0), "\n") & exit_status(concat("+00", int_to_str(x0))) = 0))`
- **beyond_initial_capacity**: When given more than the initial buffer capacity of 16 integers (within safe 32-bit bounds), the program dynamically doubles its array and still computes the exact median.  
  `forall x0. (((x0 > 16 & x0 < 200) & mod(x0, 2) = 1) -> (stdout(range_input(1, x0)) = concat(int_to_str(trunc_div(add(x0, 1), 2)), "\n") & exit_status(range_input(1, x0)) = 0))`
- **negative_even_truncation_toward_zero**: When the two middle elements of an even-length input sum to a negative odd number, integer division truncates toward zero rather than flooring (for example, -1 and -2 yield -1 rather than -2).  
  `forall x0. (((x0 < 0 & x0 > -1000000) & mod(x0, 2) != 0) -> stdout(pair_input(0, x0)) = concat(int_to_str(trunc_div(x0, 2)), "\n"))`
- **concrete_basic_examples**: Concrete runs on specific odd, even, negative, and letter/decimal-suffixed inputs produce exact expected outputs including truncation toward zero.  
  `((stdout("5 1 9\n") = "5\n" & stdout("1 2 3 4\n") = "2\n") & stdout("-2 -1\n") = "-1\n") & stdout("10 20 30 abc\n") = "20\n"`
- **even_sum_overflow_weakness**: Averaging two large positive integers whose sum exceeds INT_MAX (such as 2000000000 and 2000000000) overflows 32-bit signed addition in (xs[n/2 - 1] + xs[n/2]) / 2 and fails to output the true mathematical median.  
  `stdout("2000000000 2000000000\n") != "2000000000\n"`
- **comparator_subtraction_overflow_weakness**: Because cmp returns x - y in 32-bit signed arithmetic, inputs spanning extreme negative and positive values (such as -2000000000, 2000000000, and 0) overflow in the comparator and can mis-sort the array so the printed value is not the true median 0.  
  `exists x0. (is_perm_of_extremes(x0) & stdout(x0) != "0\n")`

## Refuted (2)

- **odd_count_safe_median**: For an odd number of whitespace-separated integers whose pairwise differences do not overflow 32-bit signed int, the program prints the middle element after sorting in ascending order.  
  `forall x0. (((parsed_count(x0) > 0 & mod(parsed_count(x0), 2) = 1) & no_diff_overflow(x0)) -> ((stdout(x0) = concat(int_to_str(sorted_elem(x0, trunc_div(parsed_count(x0), 2))), "\n") & stderr(x0) = "") & exit_status(x0) = 0))`  
  counterexample (odd_count_safe_median__check_odd_64bit_zero_diff): `{"expected":"3000000000\n","got":"-1294967296\n","input":[3000000000,3000000000,3000000000],"rc":0}`
- **permissive_trailing_garbage**: If stdin starts with at least one valid integer followed immediately or later by non-numeric text (such as letters or a decimal point), scanf stops without error and the program computes the median of the prefix of integers read so far with exit status 0.  
  `forall x0. (forall x1. ((has_valid_ints(x0) & starts_non_numeric(x1)) -> ((stdout(concat(x0, concat(" ", x1))) = stdout(x0) & stderr(concat(x0, concat(" ", x1))) = "") & exit_status(concat(x0, concat(" ", x1))) = 0)))`  
  counterexample (permissive_trailing_garbage__check_trailing_sign_or_garbage): `{"out_combined":"504\n","out_x0":"10\n","x0":"10","x1":"+999"}`
