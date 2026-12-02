# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `cea2d193d4721539b611433d2b26f857e7814022fb7f1fcaeaf565ae406af570`

> Summary written by the generator from the results; only the claims below were tested.

The program reads integers from standard input until a conversion fails or input ends. If no conversion succeeds, as with empty input or input containing only whitespace recognized by scanf, it prints nothing to stdout, writes `median: no input` followed by a newline to stderr, and exits with status 1. With one converted value and successful allocation, it prints that value in decimal followed by a newline. For a positive even count, if allocation succeeds and neither comparisons nor the middle-pair sum overflow, it prints the sum of the two numerically sorted middle values divided by two, truncating toward zero. A letter-starting token after a valid integer prefix stops the scan without a diagnostic when processing the prefix is well-defined, and adjacent integers need not be separated by whitespace: `3-1` prints `1` when allocation succeeds. Well-defined runs with at least one conversion and successful allocation exit with status 0 and write nothing to stderr. Both the comparator's subtraction and the even-count addition can overflow signed int. The critic marked the general odd-count median claim as refuted: `0 -2147483648 -1` printed `-2147483648` rather than `-1`, although that input permits comparator overflow and therefore does not establish a failure under the claim's no-overflow condition.

## Corroborated (10)

- **no_conversions**: If no integer conversion succeeds, the program prints nothing to stdout, writes `median: no input` followed by a newline to stderr, and exits with status 1.  
  `forall x0. (len(scanned_values(x0)) = 0 -> ((stdout(x0) = "" & stderr(x0) = "median: no input\n") & exit_status(x0) = 1))`
- **empty_and_whitespace**: Empty input and input containing only whitespace recognized by scanf both produce the no-input diagnostic and exit with status 1.  
  `forall x0. (OnlyWhitespaceOrEmpty(x0) -> (stderr(x0) = "median: no input\n" & exit_status(x0) = 1))`
- **single_value**: If exactly one integer is successfully read and allocation succeeds, the program prints the converted value in decimal followed by a newline.  
  `forall x0. ((StorageOK(x0) & len(scanned_values(x0)) = 1) -> stdout(x0) = concat(decimal(at(scanned_values(x0), 0)), "\n"))`
- **even_count**: For a positive even count, if allocation succeeds and neither comparisons nor the middle-pair sum overflow, the program prints the sum of the two numerically sorted middle values divided by two with truncation toward zero.  
  `forall x0. (forall x1. (forall x2. (forall x3. (forall x4. (((((((((StorageOK(x0) & ComparisonsFitInt(x0)) & x1 = len(scanned_values(x0))) & x1 > 0) & mod(x1, 2) = 0) & x2 = trunc_div(x1, 2)) & x3 = at(sort_numeric(scanned_values(x0)), sub(x2, 1))) & x4 = at(sort_numeric(scanned_values(x0)), x2)) & FitsInt(add(x3, x4))) -> stdout(x0) = concat(decimal(trunc_div(add(x3, x4), 2)), "\n"))))))`
- **successful_status**: With at least one converted value, successful allocation, and no undefined behavior, the program exits with status 0 and writes nothing to stderr.  
  `forall x0. (((len(scanned_values(x0)) > 0 & StorageOK(x0)) & DefinedRun(x0)) -> (exit_status(x0) = 0 & stderr(x0) = ""))`
- **invalid_token_stops_scan**: After a successfully read integer prefix, a token starting with an ASCII letter stops the scan without a diagnostic or any attempt to read later integers, provided processing the prefix is well-defined.  
  `forall x0. (forall x1. ((((DelimitedNonemptyIntegerPrefix(x0) & StartsWithAsciiLetter(x1)) & StorageOK(x0)) & DefinedRun(x0)) -> ((stdout(concat(x0, x1)) = stdout(x0) & stderr(concat(x0, x1)) = "") & exit_status(concat(x0, x1)) = 0)))`
- **no_whitespace_required**: The input `3-1` is read as two integers and prints `1` followed by a newline when allocation succeeds.  
  `StorageOK("3-1") -> (stdout("3-1") = "1\n" & exit_status("3-1") = 0)`
- **negative_half_truncates**: The input `-2 -1` prints `-1` followed by a newline when allocation succeeds, rather than rounding the average down to `-2`.  
  `StorageOK("-2 -1") -> stdout("-2 -1") = "-1\n"`
- **comparator_overflow**: Calling the comparator with two representable integers in an order whose mathematical difference falls outside the int range causes signed overflow.  
  `forall x0. (forall x1. (((FitsInt(x0) & FitsInt(x1)) & ~FitsInt(sub(x0, x1))) -> CmpSignedOverflow(x0, x1)))`
- **even_sum_overflow**: If allocation succeeds, an input consisting of two copies of a representable integer whose doubled value falls outside the int range causes signed overflow in the median calculation.  
  `forall x0. (forall x1. ((((((StorageOK(x0) & FitsInt(x1)) & len(scanned_values(x0)) = 2) & at(scanned_values(x0), 0) = x1) & at(scanned_values(x0), 1) = x1) & ~FitsInt(add(x1, x1))) -> MedianSumSignedOverflow(x0)))`

## Refuted (1)

- **odd_count**: For an odd positive count with successful storage allocation and no comparator overflow, the program prints the middle value of the numerically sorted input followed by a newline.  
  `forall x0. (forall x1. ((((StorageOK(x0) & ComparisonsFitInt(x0)) & x1 = len(scanned_values(x0))) & mod(x1, 2) = 1) -> stdout(x0) = concat(decimal(at(sort_numeric(scanned_values(x0)), trunc_div(x1, 2))), "\n")))`  
  counterexample (odd_count__odd_median_sorted_oracle): `{"expected":-1,"n":3,"out":"b'-2147483648\\n'","prefix":[0,-2147483648,-1]}`
