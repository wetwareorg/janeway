# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `f74bd9d902aeb56b44d2e15c91342fdb5e2a30e97b1d25ebd9779d5db7a66a1f`

> Summary written by the generator from the results; only the claims below were tested.

median reads whitespace-separated ints from stdin with scanf("%d") into a malloc'd buffer that starts at 16 slots and doubles via realloc, then qsorts and prints one integer median followed by a newline, exiting 0 with empty stderr whenever at least one integer converts. An odd count of small values (absolute value at most 1000000) prints the middle post-sort element; a positive even count of small values prints the toward-zero integer quotient of the sum of the two central post-sort elements, so {-3,-2} prints -2 rather than -3. A single converted integer is echoed unchanged; permuting small inputs does not change stdout; 1 3 2, 1 2 3 4, and 7 print 2, 2, and 7; seventeen small integers still yield the odd-count middle element. No successful conversions writes nothing to stdout, writes "median: no input" to stderr, and exits 1. Claims that trailing junk is ignored, that conversion always stops at the first non-integer, and that every spelling of INT_MIN 0 INT_MAX is accepted were not established.

## Corroborated (9)

- **no_input**: If scanf converts no integers, the program writes nothing to stdout, writes "median: no input" to stderr, and exits 1.  
  `forall x0. (nints(x0) = 0 -> ((stdout(x0) = "" & stderr(x0) = "median: no input\n") & exit_status(x0) = 1))`
- **success_status**: If at least one integer is converted, stderr is empty and the exit status is 0.  
  `forall x0. (nints(x0) > 0 -> (stderr(x0) = "" & exit_status(x0) = 0))`
- **one_value**: A single converted integer is printed unchanged, followed by a newline.  
  `forall x0. (nints(x0) = 1 -> stdout(x0) = concat(itos(int_at(x0, 0)), "\n"))`
- **odd_median**: For an odd count of values whose absolute values are at most 1000000, stdout is the middle element after the program's qsort, followed by a newline.  
  `forall x0. (((nints(x0) > 0 & mod(nints(x0), 2) = 1) & all_small(x0)) -> stdout(x0) = concat(itos(sorted_at(x0, trunc_div(nints(x0), 2))), "\n"))`
- **even_median**: For a positive even count of small values, stdout is the toward-zero integer quotient of the sum of the two central post-sort elements, followed by a newline.  
  `forall x0. (((nints(x0) > 0 & mod(nints(x0), 2) = 0) & all_small(x0)) -> stdout(x0) = concat(itos(trunc_div(add(sorted_at(x0, sub(trunc_div(nints(x0), 2), 1)), sorted_at(x0, trunc_div(nints(x0), 2))), 2)), "\n"))`
- **order_irrelevant**: For small inputs, permuting the converted integers does not change stdout.  
  `forall x0. (forall x1. (((same_ints(x0, x1) & nints(x0) > 0) & all_small(x0)) -> stdout(x0) = stdout(x1)))`
- **truncates_toward_zero**: The even-case average is not rounded away from zero: the multiset {-3, -2} prints -2, not -3.  
  `forall x0. ((nints(x0) = 2 & ((int_at(x0, 0) = -3 & int_at(x0, 1) = -2) | (int_at(x0, 0) = -2 & int_at(x0, 1) = -3))) -> stdout(x0) = "-2\n")`
- **examples**: The inputs 1 3 2, 1 2 3 4, and 7 print 2, 2, and 7 respectively.  
  `(stdout("1 3 2") = "2\n" & stdout("1 2 3 4") = "2\n") & stdout("7") = "7\n"`
- **realloc_path**: Seventeen small integers still produce the odd-count middle element, so growth past the initial capacity of 16 is accepted.  
  `forall x0. ((nints(x0) = 17 & all_small(x0)) -> stdout(x0) = concat(itos(sorted_at(x0, 8)), "\n"))`

## Unfalsifiable (3)

- **permissive_tail**: Trailing non-integer text is not an error when at least one integer was converted.  
  critic: Existence over infinitely many trailing-junk strings cannot be contradicted by any finite set of failing runs.
- **stops_at_junk**: Conversion stops at the first non-integer, so later digits are ignored and only the integers already read are used.  
  critic: A finite sample that still consumes later digits cannot prove no string stops after one integer.
- **extreme_ints_accepted**: The program does not reject the full int range: INT_MIN, 0, and INT_MAX together still exit 0.  
  critic: Failing one spelling of INT_MIN 0 INT_MAX does not refute every other whitespace variant of that triple.
