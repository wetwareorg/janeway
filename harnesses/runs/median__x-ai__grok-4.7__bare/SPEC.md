# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `857227519b8da519fd466ad38944365b6418da7cfa36534a3cbd77734ce1a939`

> Summary written by the generator from the results; only the claims below were tested.

median.c reads a leading prefix of scanf %d decimal integers from stdin; the first non-integer token ends input and is ignored, while any scanf whitespace (including newlines) may separate those integers without changing the median of the same sequence. Negative integers are accepted and can be the printed median. A single successfully read integer is printed unchanged, followed by a newline, with exit status 0. On success the program prints exactly one decimal integer and a newline and exits 0, and permuting an input whose values sort safely does not change that printed median. If stdin yields no integers, it writes exactly "median: no input\n" to stderr, writes nothing to stdout, and exits 1. The even-count toward-zero average of the two mathematical middle values was refuted: a wrapping comparator can select the wrong pair (2147483647, -2147483648, 0, 1 printed -1073741824 instead of 0). The claim that malloc/realloc results are unchecked was also refuted.

## Corroborated (7)

- **empty_input_error**: If stdin yields no integers, the program writes exactly "median: no input\n" to stderr, writes nothing to stdout, and exits with status 1.  
  `forall x0. (~has_int(x0) -> ((exit_status(x0) = 1 & stderr(x0) = "median: no input\n") & stdout(x0) = ""))`
- **reads_scanf_ints**: Only a leading prefix of scanf %d integers is used; the first non-integer token ends input and is ignored.  
  `forall x0. used_count(x0) = int_prefix_count(x0)`
- **whitespace_irrelevant**: Any scanf whitespace, including newlines, may separate integers without changing the median of the same sequence.  
  `forall x0. (forall x1. (same_int_sequence(x0, x1) -> printed_int(x0) = printed_int(x1)))`
- **single_value_is_median**: A single successfully read integer is printed unchanged, followed by a newline, with exit status 0.  
  `forall x0. (count(x0) = 1 -> (printed_int(x0) = only_value(x0) & exit_status(x0) = 0))`
- **success_one_line**: On success the program prints exactly one decimal integer and a newline and exits with status 0.  
  `forall x0. ((count(x0) > 0 & alloc_ok(x0)) -> (exit_status(x0) = 0 & one_int_line(stdout(x0))))`
- **order_independent_when_safe**: Permuting an input whose values sort safely does not change the printed median.  
  `forall x0. (forall x1. ((permutation(x0, x1) & diffs_fit(x0)) -> printed_int(x0) = printed_int(x1)))`
- **negatives_accepted**: Negative integers are read and can be the printed median.  
  `exists x0. ((has_negative(x0) & printed_int(x0) < 0) & exit_status(x0) = 0)`

## Refuted (2)

- **even_trunc_avg**: For a positive even count, if the two central sorted values and their sum fit in int, the printed value is their sum divided by 2 toward zero.  
  `forall x0. (((even_count(x0) & count(x0) > 0) & middles_sum_fits(x0)) -> printed_int(x0) = trunc_div(two_middle_sum(x0), 2))`  
  counterexample (even_trunc_avg__overflow_cmp_wrong_middles): `{"code":0,"expected":0,"input":[2147483647,-2147483648,0,1],"stdout":"-1073741824\n"}`
- **alloc_unchecked**: malloc and realloc results are not checked, so an allocation failure is not reported as the no-input error and need not exit 1 cleanly.  
  `forall x0. (alloc_fails(x0) -> ~handled_as_no_input(x0))`  
  counterexample (alloc_unchecked__rlimit_and_no_null_check): `{"code":0,"null_check":true,"stderr":"","stdout":"1\n"}`

## Unfalsifiable (1)

- **cmp_overflow_unsafe**: The comparator subtracts ints, so inputs where a difference overflows signed int are not guaranteed to sort or to yield the mathematical median.  
  critic: Not guaranteed is a claim about every execution of signed-overflow undefined behavior, so one finite run cannot contradict it.

## Ill-formed (2)

- **odd_middle**: For an odd count of integers whose pairwise differences fit in int, the printed value is the middle element after nondecreasing sort.  
  `forall i. ((odd_count(i) & diffs_fit(i)) -> printed_int(i) = sorted_at(i, count(i) / 2))`: unexpected character '/'
- **no_rounding**: The even-case result is not rounded to nearest; a pair such as 1 and 2 prints 1, and a pair such as -3 and -2 prints -2.  
  `forall a, b. ((pair_sum_fits(a, b)) -> pair_median(a, b) = trunc_div(a + b, 2))`: unexpected character '+'
