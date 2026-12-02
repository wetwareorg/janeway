# SPEC*

SRC `d58c9d4f714face17e110898a4b37a99b2b63a44c283aa09fdd93db525e98a51` · trace head `820e8d3a5c56d07d041dc3e16ccac50eb4f8a0b9c8b793fc5c591451cc4d1f40`

> Summary written by the generator from the results; only the claims below were tested.

The program converts integers to strings in bases 2–36, validates the base range, handles negative numbers with a minus prefix, converts zero to "0", processes all number arguments, exits with code 0 on success for valid input, and exits with code 2 for invalid base or missing arguments. However, converting INT_MIN (e.g., -2147483648) triggers undefined behavior due to signed integer overflow when negating, showing the 34-byte buffer is insufficient for all 32-bit integers.

## Refuted (1)

- **buffer_size_sufficient_for_32bit**: The 34-byte buffer is sufficient for all 32-bit integers in bases 2-36.  
  `forall x0. (forall x1. ((((-2147483648 <= x0 & x0 <= 2147483647) & 2 <= x1) & x1 <= 36) -> strlen(itoa_base(x0, x1, buf)) <= 33))`  
  counterexample (buffer_size_sufficient_for_32bit__negate_int_min_undefined): `-2147483648`

## Ill-formed (9)

- **invalid_base_exits_with_code_2**: When the base is outside the range [2,36], the program exits with code 2.  
  `forall base. (base < 2 | base > 36) -> exit_code() = 2`: expected a term, found Some(Op(")"))
- **invalid_base_shows_range_error**: When the base is outside the range [2,36], the program prints an error message about the valid range.  
  `forall base. (base < 2 | base > 36) -> stderr_contains('base must be 2..36')`: unexpected character '\''
- **missing_args_exits_with_code_2**: When fewer than 2 arguments are provided, the program exits with code 2.  
  `forall argc. (argc < 3) -> exit_code() = 2`: expected a term, found Some(Op(")"))
- **missing_args_shows_usage**: When fewer than 2 arguments are provided, the program prints usage instructions.  
  `forall argc. (argc < 3) -> stderr_contains('usage: itoa BASE N...')`: unexpected character '\''
- **negative_numbers_have_minus_prefix**: Negative numbers are converted with a leading minus sign.  
  `forall n. n < 0 -> exists t. itoa_base(n, base, buf) = concat('-', t)`: unexpected character '\''
- **zero_converts_to_zero_string**: Zero is converted to the string '0'.  
  `itoa_base(0, base, buf) = '0'`: unexpected character '\''
- **processes_all_number_arguments**: The program processes all number arguments from index 2 to argc-1.  
  `forall k. (2 <= k & k < argc) -> output_line(k) = itoa_base(atoi(argv[k]), base, buf)`: unexpected character '['
- **success_exit_code_is_zero**: On valid input, the program exits with code 0.  
  `(argc >= 3 & 2 <= base & base <= 36) -> exit_code() = 0`: expected a term, found Some(Op(")"))
- **output_matches_input_value**: Each output line, when parsed in the given base, equals the corresponding input number.  
  `forall k. (2 <= k & k < argc) -> parse_base(output_line(k), base) = atoi(argv[k])`: unexpected character '['
