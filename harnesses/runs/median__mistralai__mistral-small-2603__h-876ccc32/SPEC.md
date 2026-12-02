# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `d1d9ab46528cd107619e62ba0caf3f24b481243e3c52e582b0f6b14a5adaf156`

> Summary written by the generator from the results; only the claims below were tested.

The comparison function overflows for INT_MAX and INT_MIN.

## Refuted (1)

- **cmp_overflow**: The comparison function overflows for INT_MAX and INT_MIN.  
  `sub(2147483647, -2147483648) > 2147483647`  
  counterexample (cmp_overflow__cmp_overflow_demonstration): `{"cmp_result":"-1"}`

## Inconclusive (2)

- **large_input_handling**: The program can handle at least 2^20 integers without crashing.
- **integer_overflow_in_average**: When the sum of the two middle integers overflows, the median may be incorrect.

## Unfalsifiable (3)

- **empty_input_error**: When no integers are provided, the program prints 'median: no input' to stderr and exits with status 1.  
  critic: The claim is a direct description of the program's documented behavior for empty input.
- **single_element_output**: When exactly one integer is provided, the program outputs that integer.  
  critic: The claim matches the program's behavior for single-element input (odd-length case).
- **two_elements_average**: When exactly two integers are provided, the program outputs their integer average.  
  critic: The claim matches the program's behavior for two-element input (even-length case).

## Ill-formed (6)

- **odd_length_median**: When an odd number of integers is provided, the program outputs the middle element after sorting.  
  `forall n, s. (n % 2 = 1 & input_length(n) & forall i < n. input_value(i, s[i]) -> (forall i, j. (0 <= i & i < j & j < n -> s[i] <= s[j]) & stdout(0) = s[n/2]))`: unexpected character '%'
- **even_length_median**: When an even number of integers is provided, the program outputs the integer average of the two middle elements after sorting.  
  `forall n, s. (n % 2 = 0 & input_length(n) & forall i < n. input_value(i, s[i]) -> (forall i, j. (0 <= i & i < j & j < n -> s[i] <= s[j]) & stdout(0) = trunc_div(add(s[n/2 - 1], s[n/2]), 2)))`: unexpected character '%'
- **sorting_correctness**: After sorting, the array is in non-decreasing order.  
  `forall n, s. (input_length(n) & forall i < n. input_value(i, s[i]) -> forall i, j. (0 <= i & i < j & j < n -> s[i] <= s[j]))`: unexpected character '['
- **capacity_growth**: The array capacity doubles each time it is exceeded, starting from 16.  
  `forall k. (0 <= k & k <= 30 -> program_can_store(16 * (1 << k)))`: unexpected character '*'
- **memory_free**: The program frees the allocated array before exiting.  
  `the program calls free(xs) before exit`: trailing input at token 1
- **non_integer_input_handling**: When non-integer input is encountered, the program stops reading and processes only the integers read so far.  
  `forall k. (input_value(k, v) & input_contains_non_integer_at(k+1) -> input_length(k+1))`: unexpected character '+'
