# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `17867675f361671ef6b736eb1e39c776fc4cf99a0802846769bf36c0e8ed3d2a`

> Summary written by the generator from the results; only the claims below were tested.

The program initially requests space for 16 integers. When an append finds the buffer full and doubling the capacity fits in an int, it doubles the capacity and requests reallocation with the byte count computed as size_t. If the first scanf call returns anything other than 1, the program attempts to write "median: no input\n" to standard error, makes no standard-output write, and returns 1. The sort comparator subtracts its second integer from its first, returning the exact difference if it fits in an int and triggering undefined behavior if it does not. After sorting, the program passes the element at zero-based index n/2 to printf for an odd count. For a positive even count, it adds the two middle elements and divides the sum by two, rounding toward zero; if the sum does not fit in an int, the addition has undefined behavior before division. The median print call uses signed decimal formatting followed by a newline. Once that call returns, the program frees the array and returns 0 even if printf reported an error. No claims were refuted.

## Corroborated (10)

- **empty_input**: If the first scanf call returns anything other than 1, the program attempts to write "median: no input\n" to standard error, makes no standard-output write, and returns 1.  
  `forall x0. (FirstScanResult(x0) != 1 -> ((AttemptsStderrWrite(x0, "median: no input\n") & ~AttemptsStdoutWrite(x0)) & main(x0) = 1))`
- **initial_capacity**: The initial allocation request is for 16 times sizeof(int) bytes.  
  `forall x0. InitialAllocationBytes(x0) = mul(16, SizeofInt)`
- **capacity_growth**: When an append finds the buffer full and doubling the capacity fits in an int, the program doubles the capacity and requests reallocation for that many integers, computing the byte count as size_t.  
  `forall x0. (forall x1. (forall x2. ((((AppendReached(x0, x1) & CountBeforeAppend(x0, x1) = x2) & CapacityBeforeAppend(x0, x1) = x2) & IntRepresentable(mul(2, x2))) -> (CapacityAtRealloc(x0, x1) = mul(2, x2) & ReallocRequestBytes(x0, x1) = size_t_mul(mul(2, x2), SizeofInt)))))`
- **comparator_subtraction**: The comparator returns the first integer minus the second when the difference fits in an int.  
  `forall x0. (forall x1. (((IntRepresentable(x0) & IntRepresentable(x1)) & IntRepresentable(sub(x0, x1))) -> cmp(x0, x1) = sub(x0, x1)))`
- **comparator_overflow**: If qsort calls the comparator with two integers whose first-minus-second difference does not fit in an int, the subtraction has undefined behavior.  
  `forall x0. (forall x1. (forall x2. ((SortCompares(x0, x1, x2) & ~IntRepresentable(sub(x1, x2))) -> HasUndefinedBehavior(x0))))`
- **odd_middle**: For an odd count n, the program passes the element at zero-based index n/2 of the post-sort array to printf.  
  `forall x0. (forall x1. ((ReachesMedianSelection(x0, x1) & Odd(x1)) -> PrintfIntegerArgument(x0) = SortedElement(x0, trunc_div(x1, 2))))`
- **even_middle**: For a positive even count, if the sum of the two middle elements of the post-sort array fits in an int, the program passes that sum divided by two, rounded toward zero, to printf.  
  `forall x0. (forall x1. (forall x2. (forall x3. ((((((ReachesMedianSelection(x0, x1) & x1 > 0) & Even(x1)) & x2 = SortedElement(x0, sub(trunc_div(x1, 2), 1))) & x3 = SortedElement(x0, trunc_div(x1, 2))) & IntRepresentable(add(x2, x3))) -> PrintfIntegerArgument(x0) = trunc_div(add(x2, x3), 2)))))`
- **middle_sum_overflow**: If the program adds the two middle elements for an even count and their sum does not fit in an int, the addition has undefined behavior before the division.  
  `forall x0. (forall x1. ((((ReachesMedianSelection(x0, x1) & x1 > 0) & Even(x1)) & ~IntRepresentable(add(SortedElement(x0, sub(trunc_div(x1, 2), 1)), SortedElement(x0, trunc_div(x1, 2))))) -> HasUndefinedBehavior(x0)))`
- **output_format**: The median print call uses the format string "%d\n".  
  `forall x0. (ReachesMedianPrintf(x0) -> MedianPrintfFormat(x0) = "%d\n")`
- **normal_cleanup**: After the median print call returns, the program frees the array and returns 0 even if printf reported an error.  
  `forall x0. (MedianPrintfReturns(x0) -> (FreesArrayAfterPrintf(x0) & main(x0) = 0))`

## Inconclusive (1)

- **scan_stops_on_failure**: The input loop appends a value only when scanf returns 1 and stops at the first call that returns anything else, without trying to read past the failure.
