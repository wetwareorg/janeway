# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `ac9a90ff63f4eb5bc3ebf1a0a2608ffbb698458f713ecf48023f420a89b65df7`

> Summary written by the generator from the results; only the claims below were tested.

median.c reads whitespace-separated integers from stdin via scanf(%d), sorts them with qsort, and prints the median to stdout. For an odd count it prints the middle element; for an even count it prints the integer-division (truncation toward zero) of the sum of the two middle elements divided by 2. With no input it prints an error to stderr and exits 1. For any non-empty list of in-range integers the program exits 0 and produces no stderr output. A single element is returned as-is. Trailing non-integer tokens are ignored (the program uses whatever integers were read so far). Notably, the program does NOT treat a leading non-integer token as empty input: scanf(%d) on '3.14' successfully reads 3, so '3.14 1 2' yields median 3, not an error. The comparator overflow, even-median sum overflow, and out-of-range literal claims were all refuted: on this platform the program produces deterministic (though potentially incorrect) results rather than truly undefined behavior, so those are implementation-specific artifacts rather than guaranteed properties.

## Corroborated (7)

- **nonempty_int_list_exits_zero**: For any non-empty whitespace-separated list of in-range integers, the program exits with status 0.  
  `forall x0. ((is_int_list(x0) & len(x0) > 0) -> exit_status(x0) = 0)`
- **empty_input_error**: With no input the program writes an error message to stderr, writes nothing to stdout, and exits with status 1.  
  `(exit_status("") = 1 & stderr("") = "median: no input\n") & stdout("") = ""`
- **single_element_is_identity**: The median of a single in-range integer is that integer itself.  
  `forall x0. (is_single_int(x0) -> stdout(x0) = concat(x0, "\n"))`
- **odd_and_even_examples**: The median of {1,2,3} is 2 and the median of {1,2,3,4} is 2.  
  `stdout("1 2 3") = "2\n" & stdout("1 2 3 4") = "2\n"`
- **even_median_truncation**: Even-count medians use integer division truncating toward zero: (1+2)/2=1, (2+3)/2=2, (-1+0)/2=0.  
  `(stdout("1 2") = "1\n" & stdout("2 3") = "2\n") & stdout("-1 0") = "0\n"`
- **no_stderr_on_valid_input**: No diagnostic output is produced on stderr for any valid non-empty in-range integer input.  
  `forall x0. ((is_int_list(x0) & len(x0) > 0) -> stderr(x0) = "")`
- **trailing_non_int_ignored**: If some integers are followed by a non-integer token, the program computes the median of the integers read so far and exits 0.  
  `forall x0. (has_int_prefix_then_non_int(x0) -> exit_status(x0) = 0)`

## Refuted (4)

- **leading_non_int_treated_as_empty**: If the first token is not a valid integer, the program behaves identically to empty input.  
  `forall x0. (starts_with_non_int(x0) -> (exit_status(x0) = 1 & stderr(x0) = "median: no input\n"))`  
  counterexample (leading_non_int_treated_as_empty__test_leading_non_int): `"input='3.14 1 2', exit=0, stdout='3\\n', stderr=''"`
- **comparator_overflow**: The comparator x-y overflows when the input contains both INT_MAX and INT_MIN, making the sort order undefined.  
  `forall x0. ((contains(x0, "2147483647") & contains(x0, "-2147483648")) -> ~is_well_defined(x0))`  
  counterexample (comparator_overflow__test_comparator_overflow_correctness): `"input=2147483647 -2147483648 0, expected=0, got=-2147483648"`
- **even_median_sum_overflow**: For even-count input where the two middle elements' sum exceeds INT_MAX, the result is undefined due to integer overflow.  
  `forall x0. ((is_even_count_int_list(x0) & middle_sum_overflows(x0)) -> ~is_well_defined(x0))`  
  counterexample (even_median_sum_overflow__test_even_median_sum_overflow): `"input='1073741824 1073741824', expected=1073741824, got=-1073741824"`
- **out_of_range_int_undefined**: If the input contains a numeric literal outside the range of int, scanf behaviour is undefined and the program may produce incorrect results.  
  `forall x0. (contains_out_of_range_int(x0) -> ~is_well_defined(x0))`  
  counterexample (out_of_range_int_undefined__test_out_of_range_int): `"input='99999999999', got=1215752191 (not the true value)"`
