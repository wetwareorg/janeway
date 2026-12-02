# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `6071aacb6d165be4d4689c91e8514b924ffefd7a47b9428cbe646c74db27ba5e`

> Summary written by the generator from the results; only the claims below were tested.

The program reads whitespace-separated integers from standard input, stopping at the first non-integer character. If no integers are provided, it prints 'median: no input' to stderr and exits with status 1; otherwise, it exits with status 0. It correctly computes the median for small inputs, such as '1 2 3' resulting in '2', '1 2 3 4' resulting in '2', '10' resulting in '10', and '10 20' resulting in '15'. However, the program is susceptible to integer overflow during the sorting comparison and when calculating the average for an even number of elements, which can lead to incorrect results. The claims that the program always correctly computes the median for odd or even counts were refuted due to these overflows.

## Corroborated (9)

- **empty_input**: If no integers are provided, the program prints 'median: no input' to stderr and exits with status 1.  
  `forall x0. (count(x0) = 0 -> (stderr(x0) = "median: no input\n" & exit_status(x0) = 1))`
- **example_odd**: The median of '1 2 3' is '2'.  
  `stdout("1 2 3") = "2\n"`
- **example_even**: The median of '1 2 3 4' is '2'.  
  `stdout("1 2 3 4") = "2\n"`
- **example_single**: The median of a single integer '10' is '10'.  
  `stdout("10") = "10\n"`
- **example_two**: The median of '10 20' is '15'.  
  `stdout("10 20") = "15\n"`
- **non_integer_input**: Input containing non-integers stops the reading process at the first non-integer character.  
  `stdout("10 a 20") = "10\n"`
- **cmp_overflow**: The sorting comparison can overflow, causing large positive integers to be sorted as smaller than negative integers.  
  `exists x0. ((count(x0) = 2 & get(sorted(x0), 0) = 2147483647) & get(sorted(x0), 1) = -1)`
- **sum_overflow**: The average calculation for an even number of elements can overflow, resulting in an incorrect median.  
  `exists x0. (((count(x0) = 2 & get(sorted(x0), 0) = 2147483647) & get(sorted(x0), 1) = 2147483647) & stdout(x0) = "-1\n")`
- **exit_status_success**: The program exits with status 0 if at least one integer is read.  
  `forall x0. (count(x0) > 0 -> exit_status(x0) = 0)`

## Refuted (2)

- **odd_count**: For a non-empty input with an odd number of integers, the program prints the middle element of the sorted sequence and exits with status 0.  
  `forall x0. ((count(x0) > 0 & mod(count(x0), 2) = 1) -> (stdout(x0) = concat(get(sorted(x0), trunc_div(count(x0), 2)), "\n") & exit_status(x0) = 0))`  
  counterexample (odd_count__check_odd_overflow): `"2147483647 -1 0"`
- **even_count**: For a non-empty input with an even number of integers, the program prints the truncated average of the two middle elements of the sorted sequence and exits with status 0.  
  `forall x0. ((count(x0) > 0 & mod(count(x0), 2) = 0) -> (stdout(x0) = concat(trunc_div(add(get(sorted(x0), sub(trunc_div(count(x0), 2), 1)), get(sorted(x0), trunc_div(count(x0), 2))), 2), "\n") & exit_status(x0) = 0))`  
  counterexample (even_count__check_even_overflow): `"2147483647 2147483647"`
