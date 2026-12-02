# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `bd60b4b3b2fa4bf3d1bca25dedd400ca2fa1ea9e8cc2ea214a8f8f6b879dbc7c`

> Summary written by the generator from the results; only the claims below were tested.

median.c reads whitespace-separated integers from stdin into a dynamically resized array, sorts them with qsort, and prints the median. For odd-length sequences it outputs the middle element of the sorted sequence. On empty input it prints 'median: no input' to stderr and exits with status 1. For a single integer it outputs that integer followed by a newline and exits with status 0. For sequences containing duplicate values it outputs the correct median. It stops reading on non-integer input. After sorting, the array is in non-decreasing order. For any non-empty input, it never exits with status 1.

## Corroborated (7)

- **odd_length_median**: For any odd-length sequence of integers, the program outputs the middle element of the sorted sequence.  
  `forall x0. (exists x1. (len(x0) = add(mul(2, x1), 1) -> stdout(x0) = get(sort(x0), x1)))`
- **empty_input_error**: When given empty input, the program prints 'median: no input' to stderr and exits with status 1.  
  `stderr("") = "median: no input\n" & exit_status("") = 1`
- **single_element_example**: When given a single integer '5', the program outputs '5' followed by a newline and exits with status 0.  
  `stdout("5") = "5\n" & exit_status("5") = 0`
- **duplicate_values_example**: When given the sequence '1 1 2 3', the program outputs '1' followed by a newline and exits with status 0.  
  `stdout("1 1 2 3") = "1\n" & exit_status("1 1 2 3") = 0`
- **non_integer_stops_reading**: When given a valid integer sequence followed by a non-integer, the program outputs the median of the valid integers only.  
  `stdout("1 2 3 a 4") = stdout("1 2 3")`
- **sorting_produces_non_decreasing**: After sorting, the array is in non-decreasing order.  
  `forall x0. (len(x0) > 0 -> (forall x1. (x1 < sub(len(x0), 1) -> get(sort(x0), x1) <= get(sort(x0), add(x1, 1)))))`
- **non_empty_never_no_input_error**: For any non-empty input, the program never exits with status 1 (the 'no input' error code).  
  `forall x0. (len(x0) > 0 -> exit_status(x0) != 1)`

## Refuted (4)

- **even_length_median**: For any even-length sequence of integers, the program outputs the integer average of the two middle elements of the sorted sequence.  
  `forall x0. (exists x1. (len(x0) = mul(2, x1) -> stdout(x0) = trunc_div(add(get(sort(x0), sub(x1, 1)), get(sort(x0), x1)), 2)))`  
  counterexample (even_length_median__even_length_negative_odd_sum): `"-1 0"`
- **two_elements_example**: When given two integers '1 3', the program outputs '2' followed by a newline and exits with status 0.  
  `stdout("1 3") = "2\n" & exit_status("1 3") = 0`  
  counterexample (two_elements_example__two_elements_overflow): `"2000000000 2000000000"`
- **negative_numbers_example**: When given the sequence '-2 -1 0 1 2', the program outputs '0' followed by a newline and exits with status 0.  
  `stdout("-2 -1 0 1 2") = "0\n" & exit_status("-2 -1 0 1 2") = 0`  
  counterexample (negative_numbers_example__negative_odd_sum_even_length): `"-3 -2 -1 0"`
- **integer_overflow_risk**: For two INT_MAX values, the program may not output the correct median due to integer overflow in the average calculation.  
  `exists x0. (exists x1. ((x0 = 2147483647 & x1 = 2147483647) & stdout(concat(to_string(x0), " ", to_string(x1))) != "2147483647\n"))`  
  counterexample (integer_overflow_risk__int_max_sum_overflow): `"2147483647 2147483647"`

## Ill-formed (1)

- **initial_allocation_size**: The program initially allocates space for 16 integers.  
  `initial_allocation() = 16`: expected a term, found Some(Op(")"))
