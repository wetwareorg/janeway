# SPEC*

SRC `d58c9d4f714face17e110898a4b37a99b2b63a44c283aa09fdd93db525e98a51` · trace head `01f8879bb4f33838cfc6dda41312e7e2794118b3e6562b3700be1bb0b8c75e7e`

> Summary written by the generator from the results; only the claims below were tested.

No claims were refuted; all 11 claims were corroborated. SRC is a C command-line utility and function `itoa_base` that parses command-line base and number arguments via `atoi` (ignoring trailing non-digits and treating strings without leading numeric characters as 0) and converts integers strictly greater than `INT_MIN` into lowercase alphanumeric representations in bases 2 through 36. When given fewer than two arguments after the program name or a base outside 2..36, it writes an error message to stderr and exits with code 2; when given a valid base and one or more number arguments above `INT_MIN`, it prints each converted value on its own newline-terminated line to stdout, writes nothing to stderr, and exits with code 0. For valid inputs (`n > INT_MIN` and base in 2..36), `itoa_base` formats 0 as `"0"`, formats positive integers without leading zeros using lowercase ASCII digits and letters, formats negative integers as `'-'` followed by the representation of `-n`, writes at most 32 characters (33 bytes with the null terminator), and returns the exact buffer pointer passed to it.

## Corroborated (11)

- **too_few_args_exit_2**: Running the program with fewer than two command-line arguments after the program name prints usage to stderr and exits with code 2.  
  `forall x0. (arg_count(x0) < 2 -> ((exit_code(run(x0)) = 2 & stderr(run(x0)) = "usage: itoa BASE N...\n") & stdout(run(x0)) = ""))`
- **invalid_base_exit_2**: If the first argument converts via atoi to an integer less than 2 or greater than 36, the program prints a base range error to stderr and exits with code 2.  
  `forall x0. ((arg_count(x0) >= 2 & (c_atoi(arg_at(x0, 1)) < 2 | c_atoi(arg_at(x0, 1)) > 36)) -> ((exit_code(run(x0)) = 2 & stderr(run(x0)) = "itoa: base must be 2..36\n") & stdout(run(x0)) = ""))`
- **valid_args_exit_0**: When given a valid base (atoi between 2 and 36) and at least one number argument that does not evaluate to INT_MIN, the program exits with status 0 and writes nothing to stderr.  
  `forall x0. ((((arg_count(x0) >= 2 & c_atoi(arg_at(x0, 1)) >= 2) & c_atoi(arg_at(x0, 1)) <= 36) & (forall x1. ((x1 >= 2 & x1 <= arg_count(x0)) -> c_atoi(arg_at(x0, x1)) > INT_MIN))) -> (exit_code(run(x0)) = 0 & stderr(run(x0)) = ""))`
- **zero_formatting**: For every valid base from 2 to 36, itoa_base formats 0 as the string "0".  
  `forall x0. ((x0 >= 2 & x0 <= 36) -> itoa_base_str(0, x0) = "0")`
- **positive_roundtrip**: For any positive 32-bit signed integer n and base between 2 and 36, parsing the output of itoa_base in that base yields n, using only lowercase ASCII digits and letters without leading zeros.  
  `forall x0. (forall x1. ((((x0 > 0 & x0 <= INT_MAX) & x1 >= 2) & x1 <= 36) -> ((parse_base(itoa_base_str(x0, x1), x1) = x0 & no_leading_zero(itoa_base_str(x0, x1))) & is_lowercase_alnum(itoa_base_str(x0, x1)))))`
- **negative_above_int_min_symmetry**: For any negative integer strictly greater than INT_MIN and any base between 2 and 36, itoa_base produces '-' followed by the exact representation of -n in that base.  
  `forall x0. (forall x1. ((((x0 < 0 & x0 > INT_MIN) & x1 >= 2) & x1 <= 36) -> itoa_base_str(x0, x1) = concat("-", itoa_base_str(neg(x0), x1))))`
- **itoa_base_returns_buf**: For all inputs where behavior is defined (n > INT_MIN and base in 2..36), itoa_base returns the exact buffer pointer passed to it.  
  `forall x0. (forall x1. (forall x2. (((((x0 > INT_MIN & x0 <= INT_MAX) & x1 >= 2) & x1 <= 36) & buf_len(x2) >= 34) -> itoa_base_ptr(x0, x1, x2) = x2)))`
- **max_output_length_fits_buffer**: For any integer strictly greater than INT_MIN and base from 2 to 36, the string written by itoa_base is at most 32 characters long (33 bytes including the null terminator).  
  `forall x0. (forall x1. ((((x0 > INT_MIN & x0 <= INT_MAX) & x1 >= 2) & x1 <= 36) -> str_len(itoa_base_str(x0, x1)) <= 32))`
- **non_numeric_value_becomes_zero**: Because arguments are parsed with atoi, any number argument with no leading numeric characters (such as "abc") is formatted as "0".  
  `forall x0. (forall x1. (((x0 >= 2 & x0 <= 36) & c_atoi(x1) = 0) -> stdout(run2(int_to_str(x0), x1)) = "0\n"))`
- **atoi_prefix_parsing**: Trailing non-digit characters in base or number arguments are ignored according to atoi, so e.g. "16xyz" is treated as 16.  
  `forall x0. (forall x1. ((((c_atoi(x0) >= 2 & c_atoi(x0) <= 36) & c_atoi(x1) > INT_MIN) & c_atoi(x1) <= INT_MAX) -> stdout(run2(x0, x1)) = concat(itoa_base_str(c_atoi(x1), c_atoi(x0)), "\n")))`
- **multiple_args_output_lines**: When multiple number arguments (greater than INT_MIN) are provided, stdout consists of each converted argument in order, each terminated by a newline.  
  `forall x0. (forall x1. (forall x2. ((((x0 >= 2 & x0 <= 36) & c_atoi(x1) > INT_MIN) & c_atoi(x2) > INT_MIN) -> stdout(run3(int_to_str(x0), x1, x2)) = concat(concat(itoa_base_str(c_atoi(x1), x0), "\n"), concat(itoa_base_str(c_atoi(x2), x0), "\n")))))`
