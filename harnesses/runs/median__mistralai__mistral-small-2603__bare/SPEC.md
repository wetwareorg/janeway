# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `a26f730bb3aba45d50536eb2b1b0c9f428bca5464afdfe166eb39fe36f21b2f4`

> Summary written by the generator from the results; only the claims below were tested.

The program reads whitespace-separated integers from stdin into a dynamically resized array, sorts them with qsort, and prints the median to stdout while exiting with code 0 when integers are provided.

## Corroborated (1)

- **non_empty_success**: When integers are provided, the program prints their median to stdout and exits with code 0.  
  `n > 0 -> (Output(median(xs, n)) & Exit(0))`

## Unfalsifiable (4)

- **single_output**: The program prints exactly one integer value to stdout.  
  critic: The claim is tautological since the program always prints exactly one line with one integer.
- **exit_zero_nonempty**: The program exits with code 0 when integers are provided.  
  critic: The program explicitly returns 0 for any non-empty input, which matches the claim.
- **exit_one_empty**: The program exits with code 1 when no integers are provided.  
  critic: The program explicitly returns 1 when no input is provided, which matches the claim.
- **capacity_sufficient**: The array capacity is always at least the number of elements.  
  critic: The program's reallocation strategy ensures capacity is always at least the number of elements.

## Ill-formed (7)

- **empty_input_error**: When no integers are provided, the program prints an error message to stderr and exits with code 1.  
  `n = 0 -> (Error() & Exit(1))`: expected a formula at token 4
- **odd_median**: For an odd number of integers, the program prints the middle element as the median.  
  `n > 0 & n % 2 = 1 -> Output(xs(n / 2))`: unexpected character '%'
- **even_median**: For an even number of integers, the program prints the average of the two middle elements (using integer division) as the median.  
  `n > 0 & n % 2 = 0 -> Output((xs(n / 2 - 1) + xs(n / 2)) / 2)`: unexpected character '%'
- **array_contains_input**: The array contains exactly the integers read from input in the same order.  
  `forall i. i < n -> xs(i) = input(i)`: symbol xs used as fun/0 and as fun/1
- **array_sorted**: After sorting, the array is in non-decreasing order.  
  `forall i. i < n - 1 -> xs(i) <= xs(i + 1)`: unexpected character '-'
- **error_iff_empty**: An error message is printed to stderr if and only if no integers are provided.  
  `Error() <-> n = 0`: expected a term, found Some(Op(")"))
- **memory_freed**: The program frees the allocated memory before exiting.  
  `MemoryFreed()`: expected a term, found Some(Op(")"))
