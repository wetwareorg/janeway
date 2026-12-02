# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `773438e7866c3b6a1343a87268ba8a44d189558e1ed25d4595db3e7d6c41350e`

> Summary written by the generator from the results; only the claims below were tested.

median.c reads whitespace-separated integers from stdin via scanf('%d'), stops at the first non-integer token, and computes the median of the integers read so far. For an odd count it prints the middle element after sorting; for an even count it prints the integer-division average of the two middle elements (truncating toward zero). If no integers are read it writes 'median: no input\n' to stderr and exits with status 1; otherwise it exits with status 0 and writes nothing to stderr. Two known weaknesses survive: the subtraction-based qsort comparator overflows for extreme int values producing a wrong sort order, and the sum of the two middle values overflows a 32-bit signed int when both are near INT_MAX. No claims were refuted.

## Corroborated (12)

- **odd_three**: Given the input '3 1 2', the program prints '2' followed by a newline.  
  `output("3 1 2") = "2\n"`
- **even_two_truncation**: Given the input '1 2', the program prints '1' because integer division of (1+2)/2 truncates to 1.  
  `output("1 2") = "1\n"`
- **even_four**: Given the input '4 1 3 2', the program prints '2' (the average of the two middle values 2 and 3, truncated).  
  `output("4 1 3 2") = "2\n"`
- **empty_input_error**: When no integers are present in the input, the program writes 'median: no input\n' to stderr and exits with status 1.  
  `err("") = "median: no input\n" & code("") = 1`
- **exit_zero_on_success**: For any input containing at least one integer, the program exits with status 0.  
  `forall x0. (count(x0) > 0 -> code(x0) = 0)`
- **even_truncation_example**: Given the input '1 4', the program prints '2' because (1+4)/2 = 5/2 = 2 in C integer division.  
  `output("1 4") = "2\n"`
- **comparator_overflow**: There exist inputs for which the program's output differs from the true median due to integer overflow in the subtraction-based sort comparator.  
  `exists x0. (count(x0) > 0 & output(x0) != str(true_median(x0)))`
- **even_median_sum_overflow**: For the input '2147483647 2147483647', the program does not print the correct median because the sum of the two middle values overflows a 32-bit signed integer.  
  `output("2147483647 2147483647") != "2147483647\n"`
- **stops_at_non_integer**: When the input contains a non-integer token, the program stops reading at that token and computes the median of only the integers read before it.  
  `output("1 2 abc 3") = "1\n"`
- **single_element**: For any input containing exactly one integer, the program prints that integer as the median.  
  `forall x0. (count(x0) = 1 -> output(x0) = str(first_int(x0)))`
- **all_equal_even**: Given the input '5 5 5 5', the program prints '5'.  
  `output("5 5 5 5") = "5\n"`
- **no_stderr_on_success**: For any input containing at least one integer, the program writes nothing to stderr.  
  `forall x0. (count(x0) > 0 -> err(x0) = "")`
