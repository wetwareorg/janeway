# SPEC*

SRC `d58c9d4f714face17e110898a4b37a99b2b63a44c283aa09fdd93db525e98a51` · trace head `18b2d3ebd5bc40b4a4fbeadb15484100a2d44efd503f5729855ba934497c2d01`

> Summary written by the generator from the results; only the claims below were tested.

itoa converts integer arguments into a string representation in a user-specified base (2 through 36). Zero is always the single character '0' regardless of base. Non-negative integers never produce a minus sign. Any non-negative integer smaller than the base yields exactly one character, and the representation of any non-negative integer in a valid base is at least one character long. Arguments that atoi parses to zero print '0' followed by a newline, and arguments that atoi parses to a positive integer print that integer in base 10 followed by a newline. Concrete verified outputs include 255 in base 16 as 'ff', 5 in base 2 as '101', 35 in base 36 as 'z', -5 in base 10 as '-5', and -1 in base 2 as '-1'. When invoked with only a base and no numbers, the program prints a usage message to stderr and exits with status 2. For any base string that atoi parses to a value outside 2..36, the program prints a base-range error to stderr and exits with status 2. The program does not detect integer overflow in atoi, so an argument with too many digits still produces output and exits successfully. The claim that negative integers (above INT_MIN) produce a minus sign followed by the representation of their absolute value was ill-formed and is not asserted here.

## Corroborated (11)

- **zero_in_any_base**: Zero is represented as the single character '0' in every valid base.  
  `forall x0. ((2 <= x0 & x0 <= 36) -> itoa_base(0, x0) = "0")`
- **no_minus_for_nonnegative**: Non-negative integers never produce a minus sign in their representation.  
  `forall x0. (forall x1. (((x0 >= 0 & 2 <= x1) & x1 <= 36) -> ~contains(itoa_base(x0, x1), "-")))`
- **single_digit_when_less_than_base**: Any non-negative integer smaller than the base is represented by exactly one character.  
  `forall x0. (forall x1. ((((x0 >= 0 & 2 <= x1) & x1 <= 36) & x0 < x1) -> len(itoa_base(x0, x1)) = 1))`
- **output_never_empty**: The representation of any non-negative integer in a valid base is at least one character long.  
  `forall x0. (forall x1. (((x0 >= 0 & 2 <= x1) & x1 <= 36) -> len(itoa_base(x0, x1)) >= 1))`
- **atoi_zero_fallback**: Any argument string that atoi parses to zero causes the program to print '0' followed by a newline.  
  `forall x0. (atoi(x0) = 0 -> stdout(concat("itoa 10 ", x0)) = "0\n")`
- **positive_arg_roundtrip**: For any argument string that atoi parses to a positive integer, the program prints that integer in base 10 followed by a newline.  
  `forall x0. (atoi(x0) > 0 -> stdout(concat("itoa 10 ", x0)) = concat(itoa_base(atoi(x0), 10), "\n"))`
- **concrete_examples**: 255 in base 16 is 'ff', 5 in base 2 is '101', and 35 in base 36 is 'z'.  
  `(itoa_base(255, 16) = "ff" & itoa_base(5, 2) = "101") & itoa_base(35, 36) = "z"`
- **negative_examples**: -5 in base 10 is '-5' and -1 in base 2 is '-1'.  
  `itoa_base(-5, 10) = "-5" & itoa_base(-1, 2) = "-1"`
- **usage_error**: When invoked with only a base and no numbers, the program prints a usage message to stderr and exits with status 2.  
  `exit_status("itoa 10") = 2 & stderr("itoa 10") = "usage: itoa BASE N...\n"`
- **base_range_error**: For any base string that atoi parses to a value outside 2..36, the program prints a base-range error to stderr and exits with status 2.  
  `forall x0. ((atoi(x0) < 2 | atoi(x0) > 36) -> (exit_status(concat("itoa ", concat(x0, " 5"))) = 2 & stderr(concat("itoa ", concat(x0, " 5"))) = "itoa: base must be 2..36\n"))`
- **no_overflow_detection**: The program does not detect integer overflow in atoi, so an argument with too many digits still produces output and exits successfully.  
  `exit_status("itoa 10 99999999999999999999") = 0`

## Ill-formed (1)

- **negative_sign_prefix**: For every negative integer above INT_MIN and every valid base, the output is a minus sign followed by the representation of its absolute value.  
  `forall n, b. (n < 0 & n > -2147483648 & 2 <= b & b <= 36 -> itoa_base(n, b) = concat("-", itoa_base(-n, b)))`: unexpected character '-'
