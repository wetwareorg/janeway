# SPEC*

SRC `d58c9d4f714face17e110898a4b37a99b2b63a44c283aa09fdd93db525e98a51` · trace head `4ec3a6388f3ca4524938e74e5a93819fca5ef8dd39e25387005fd4721d022656`

> Summary written by the generator from the results; only the claims below were tested.

No claims were refuted; all eleven claims survived falsification. SRC is a C command-line utility and library function (`itoa_base`) that converts 32-bit signed integers into lowercase alphanumeric string representations in bases 2 through 36, printing each converted argument on a newline-terminated line to stdout and exiting with status 0, or printing usage/base error messages to stderr and exiting with status 2 when fewer than two arguments are provided or the base parses outside 2..36. It accurately converts 0 to "0", all positive 32-bit integers, and all negative 32-bit integers strictly greater than `INT_MIN` (-2147483648), while permissively parsing both base and number arguments via `atoi` (silently ignoring trailing non-digits and treating non-numeric prefixes as 0) and overflowing signed negation on `INT_MIN` so that `-n` stays negative, terminating the loop after a single iteration and producing a corrupted string of at most two characters starting with '-'.

## Corroborated (11)

- **usage_error_few_args**: Invoking the program with fewer than two command-line arguments after the program name prints the usage message to stderr, nothing to stdout, and exits with status 2.  
  `forall x0. (arg_count(x0) < 2 -> ((stderr(x0) = "usage: itoa BASE N...\n" & stdout(x0) = "") & exit_status(x0) = 2))`
- **invalid_base_error**: When at least two arguments are given and the first argument parses via atoi to an integer less than 2 or greater than 36, the program prints the base range error to stderr and exits with status 2.  
  `forall x0. ((arg_count(x0) >= 2 & (c_atoi(arg_at(x0, 0)) < 2 | c_atoi(arg_at(x0, 0)) > 36)) -> ((stderr(x0) = "itoa: base must be 2..36\n" & stdout(x0) = "") & exit_status(x0) = 2))`
- **zero_in_all_valid_bases**: Converting 0 in any valid base from 2 to 36 produces the string "0".  
  `forall x0. ((x0 >= 2 & x0 <= 36) -> itoa_base_str(0, x0) = "0")`
- **positive_roundtrip**: For any positive 32-bit signed integer and any base between 2 and 36, itoa_base produces a non-empty lowercase alphanumeric string whose base-b numerical value equals the input integer.  
  `forall x0. (forall x1. ((((x0 > 0 & x0 <= 2147483647) & x1 >= 2) & x1 <= 36) -> (uses_valid_digits(itoa_base_str(x0, x1), x1) & parse_base(itoa_base_str(x0, x1), x1) = x0)))`
- **negative_above_int_min**: For any negative 32-bit signed integer strictly greater than INT_MIN (-2147483648) and any base from 2 to 36, itoa_base prefixes '-' to the base representation of its negation.  
  `forall x0. (forall x1. ((((x0 < 0 & x0 > -2147483648) & x1 >= 2) & x1 <= 36) -> itoa_base_str(x0, x1) = concat("-", itoa_base_str(neg(x0), x1))))`
- **single_digit_step**: For any positive integer and valid base, the conversion matches either the single digit for n < b or the conversion of n / b concatenated with the digit for n % b.  
  `forall x0. (forall x1. ((((x0 > 0 & x0 <= 2147483647) & x1 >= 2) & x1 <= 36) -> ((x0 < x1 -> itoa_base_str(x0, x1) = digit_char(x0)) & (x0 >= x1 -> itoa_base_str(x0, x1) = concat(itoa_base_str(trunc_div(x0, x1), x1), digit_char(mod(x0, x1)))))))`
- **documented_and_boundary_examples**: Concrete conversions produce "ff" for 255 in base 16, "-1010" for -10 in base 2, "z" for 35 in base 36, and "1111111111111111111111111111111" for 2147483647 in base 2.  
  `((itoa_base_str(255, 16) = "ff" & itoa_base_str(-10, 2) = "-1010") & itoa_base_str(35, 36) = "z") & itoa_base_str(2147483647, 2) = "1111111111111111111111111111111"`
- **multiple_args_output_lines**: When given a valid base and two number arguments, the CLI exits with status 0 and writes both converted results separated and terminated by newlines to stdout.  
  `forall x0. (forall x1. (forall x2. ((c_atoi(x0) >= 2 & c_atoi(x0) <= 36) -> ((exit_status(make_args3(x0, x1, x2)) = 0 & stderr(make_args3(x0, x1, x2)) = "") & stdout(make_args3(x0, x1, x2)) = concat(itoa_base_str(c_atoi(x1), c_atoi(x0)), concat("\n", concat(itoa_base_str(c_atoi(x2), c_atoi(x0)), "\n")))))))`
- **permissive_non_numeric_number_arg**: Because number arguments are parsed with atoi without validation, any argument beginning with a non-numeric, non-whitespace, non-sign character silently converts as 0 and outputs "0\n" with exit status 0.  
  `forall x0. (forall x1. (((c_atoi(x0) >= 2 & c_atoi(x0) <= 36) & starts_alpha(x1)) -> (exit_status(make_args2(x0, x1)) = 0 & stdout(make_args2(x0, x1)) = "0\n")))`
- **permissive_trailing_junk_in_base_and_num**: Because both base and number arguments use atoi, trailing non-digit characters are silently ignored rather than rejected, so e.g. base "16xyz" and number "255abc" succeed and output the same result as "16" and "255".  
  `forall x0. (forall x1. ((starts_alpha(x0) & starts_alpha(x1)) -> (exit_status(make_args2(concat("16", x0), concat("255", x1))) = 0 & stdout(make_args2(concat("16", x0), concat("255", x1))) = "ff\n")))`
- **int_min_negation_bug**: Passing INT_MIN (-2147483648) to itoa_base overflows signed negation (-n remains negative), causing the loop condition (n > 0) to terminate after one iteration and producing a string of at most two characters starting with '-' rather than the multi-digit representation of 2147483648.  
  `forall x0. ((x0 >= 2 & x0 <= 36) -> (len(itoa_base_str(-2147483648, x0)) <= 2 & itoa_base_str(-2147483648, x0) != concat("-", base_str_u64(2147483648, x0))))`
