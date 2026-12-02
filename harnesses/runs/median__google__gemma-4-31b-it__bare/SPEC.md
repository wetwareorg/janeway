# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `7734fa204b0d91939958e44a498a82aa83c3951d62b655c4d927db80bbb22fb2`

> Summary written by the generator from the results; only the claims below were tested.

The program returns 1 if no integers are read from standard input. The claim that the program returns 0 whenever at least one integer is read was refuted, as memory exhaustion or capacity overflow can lead to a crash or non-zero exit code.

## Corroborated (1)

- **no_input**: If no integers are read from stdin, the program returns 1.  
  `forall x0. (len(x0) = 0 -> exit_code(x0) = 1)`

## Refuted (1)

- **success_exit**: If at least one integer is read from stdin, the program returns 0.  
  `forall x0. (len(x0) > 0 -> exit_code(x0) = 0)`  
  counterexample (success_exit__memory_exhaustion): `"exit_code -9 with huge input"`

## Ill-formed (3)

- **odd_median**: If an odd number of integers are read, the program prints the middle element of the array after it is processed by qsort.  
  `forall S. (len(S) > 0 & mod(len(S), 2) != 0 -> output(S) = get(qsort_result(S), len(S) / 2))`: unexpected character '/'
- **even_median**: If an even number of integers are read, the program prints the result of the integer division of the sum of the two middle elements of the qsort-processed array by 2.  
  `forall S. (len(S) > 0 & mod(len(S), 2) = 0 -> output(S) = (get(qsort_result(S), len(S) / 2 - 1) + get(qsort_result(S), len(S) / 2)) / 2)`: unexpected character '/'
- **cmp_logic**: The sorting comparator returns the result of subtracting the second integer from the first.  
  `forall x, y. cmp(x, y) = x - y`: unexpected character '-'
