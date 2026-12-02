# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `d2a0b0938d1685b9bf0b084c8d0ddb30a8f9017e422b5e547cb89eb041ac48e7`

> Summary written by the generator from the results; only the claims below were tested.

SRC is a C command-line utility that reads ASCII-whitespace-separated signed integers from standard input via `scanf("%d")` into an initial 16-element buffer that dynamically doubles via `realloc`, stopping at EOF or the first non-integer token while ignoring any remaining input. If stdin is empty or starts with a token that `scanf("%d")` cannot parse, it prints `"median: no input\n"` to stderr, writes nothing to stdout, and exits with status 1; otherwise, for bounded safe-range integer sequences (and any single 32-bit signed integer in `[-2147483648, 2147483647]`), it exits with status 0 and an empty stderr, producing output that is invariant to input permutation and surrounding or intervening ASCII whitespace, and printing the exact middle element followed by a newline for odd-length sequences in `(-1000000000, 1000000000)`. However, its `qsort` comparator computes `x - y` in signed `int`, which overflows when pairwise differences fall outside `[INT_MIN, INT_MAX]` (such as comparing `-2000000000` and `2000000000`) and can output a non-median element. No claims were refuted by counterexamples, though two earlier claims regarding even-count division truncation toward zero and middle-pair addition overflow were dropped as ill-formed.

## Corroborated (9)

- **empty_or_non_integer_start_exits_1**: If standard input is empty or begins (after optional whitespace) with a token that `scanf("%d")` cannot parse as an integer, the program writes "median: no input\n" to stderr, writes nothing to stdout, and exits with status 1.  
  `forall x0. (parsed_int_count(x0) = 0 -> ((exit_code(x0) = 1 & stderr_of(x0) = "median: no input\n") & stdout_of(x0) = ""))`
- **stops_at_first_non_integer_token**: Reading stops at the first whitespace-delimited token that cannot be parsed by `scanf("%d")`, and if at least one integer was already read, the program ignores the remainder of stdin and exits with status 0.  
  `forall x0. (forall x1. (((valid_int_prefix(x0) & parsed_int_count(x0) >= 1) & starts_with_non_int(x1)) -> (stdout_of(concat(x0, x1)) = stdout_of(x0) & exit_code(concat(x0, x1)) = 0)))`
- **success_exit_and_empty_stderr**: For any input containing a positive, bounded number of well-formed safe-range integers, the program exits with status 0 and writes nothing to stderr.  
  `forall x0. ((safe_small_int_input(x0) & parsed_int_count(x0) >= 1) -> (exit_code(x0) = 0 & stderr_of(x0) = ""))`
- **odd_count_small_ints_exact_median**: When given an odd number of integers strictly between -1000000000 and 1000000000 (where pairwise differences do not overflow signed `int`), the program prints the middle element of the ascendingly sorted sequence followed by a newline.  
  `forall x0. ((safe_small_int_input(x0) & is_odd(parsed_int_count(x0))) -> output_int(x0) = sorted_at(x0, div_trunc(parsed_int_count(x0), 2)))`
- **permutation_invariance_safe_range**: For any finite list of integers in [-1000000000, 1000000000], permuting the order of the input integers does not change stdout, stderr, or the exit code.  
  `forall x0. (forall x1. ((safe_small_int_input(x0) & is_permutation(x0, x1)) -> ((stdout_of(x0) = stdout_of(x1) & stderr_of(x0) = stderr_of(x1)) & exit_code(x0) = exit_code(x1))))`
- **whitespace_invariance**: Leading, trailing, and arbitrary runs of ASCII whitespace characters (spaces, tabs, newlines, carriage returns, form feeds, vertical tabs) between integers do not affect the program's output.  
  `forall x0. (forall x1. (same_whitespace_separated_tokens(x0, x1) -> ((stdout_of(x0) = stdout_of(x1) & stderr_of(x0) = stderr_of(x1)) & exit_code(x0) = exit_code(x1))))`
- **dynamic_growth_beyond_initial_capacity**: The program dynamically doubles its initial 16-element buffer via `realloc`, accurately computing the median for bounded inputs with more than 16 safe-range integers.  
  `forall x0. (((safe_small_int_input(x0) & parsed_int_count(x0) > 16) & is_odd(parsed_int_count(x0))) -> (exit_code(x0) = 0 & output_int(x0) = sorted_at(x0, div_trunc(parsed_int_count(x0), 2))))`
- **single_int_identity**: When stdin contains a single signed 32-bit integer within `[-2147483648, 2147483647]`, the program prints that exact integer followed by a newline and exits with status 0.  
  `forall x0. ((-2147483648 <= x0 & x0 <= 2147483647) -> (output_int(int_to_str(x0)) = x0 & exit_code(int_to_str(x0)) = 0))`
- **comparator_subtraction_overflow_defect**: The `qsort` comparator computes `x - y` in signed `int`, which overflows when `x - y` falls outside `[INT_MIN, INT_MAX]` (for instance, comparing `-2000000000` and `2000000000`), reversing the comparison sign on two's-complement targets and potentially outputting a non-median element.  
  `exists x0. (exists x1. (((-2147483648 <= x0 & x0 < x1) & x1 <= 2147483647) & cmp_sign(x0, x1) > 0))`

## Ill-formed (2)

- **even_count_truncates_toward_zero**: When given an even number of safe-range integers whose two middle elements have an odd sum, the printed result is their sum divided by 2 using C integer division (truncated toward zero, so -1 and 0 yield 0, while -3 and 0 yield -1).  
  `forall s. (safe_small_int_input(s) & parsed_int_count(s) >= 2 & is_even(parsed_int_count(s)) -> output_int(s) = div_trunc(sorted_at(s, div_trunc(parsed_int_count(s), 2) - 1) + sorted_at(s, div_trunc(parsed_int_count(s), 2)), 2))`: unexpected character '-'
- **even_middle_sum_overflow_defect**: Because even-length medians are computed as `(xs[n / 2 - 1] + xs[n / 2]) / 2` in signed `int`, two middle values whose sum exceeds `INT_MAX` or is below `INT_MIN` (such as `2000000000 2000000000`) overflow signed addition instead of producing the mathematical average.  
  `exists s. (parsed_int_count(s) = 2 & all_in_int32(s) & output_int(s) != math_div_trunc(first_int(s) + second_int(s), 2))`: unexpected character '+'
