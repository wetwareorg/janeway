# SPEC*

SRC `d58c9d4f714face17e110898a4b37a99b2b63a44c283aa09fdd93db525e98a51` · trace head `6d9e77c16b8bb6f34fc44e160ff6a4d4f7b2581e3aa757b9484051340a32d92b`

> Summary written by the generator from the results; only the claims below were tested.

The program converts integers to a specified base, returning 2 if fewer than two arguments are provided. It correctly converts 0, positive integers, and negative integers, except for the minimum 32-bit signed integer, which it fails to convert. The claim that the program returns 2 for any base outside the 2-36 range was refuted.

## Corroborated (5)

- **arg_count**: The program returns 2 if fewer than two arguments (base and at least one number) are provided.  
  `forall x0. (x0 < 3 -> exit_code(x0) = 2)`
- **zero_case**: The integer 0 is converted to the string '0' for any valid base.  
  `forall x0. (forall x1. ((x0 >= 2 & x0 <= 36) -> itoa_base(0, x0, x1) = "0"))`
- **positive_case**: Positive integers are correctly converted to the specified base.  
  `forall x0. (forall x1. (forall x2. (((x0 > 0 & x1 >= 2) & x1 <= 36) -> itoa_base(x0, x1, x2) = conv(x0, x1))))`
- **negative_case**: Negative integers, excluding the minimum 32-bit signed integer, are correctly converted to the specified base.  
  `forall x0. (forall x1. (forall x2. ((((x0 < 0 & x0 != -2147483648) & x1 >= 2) & x1 <= 36) -> itoa_base(x0, x1, x2) = conv(x0, x1))))`
- **int_min_fail**: The program fails to correctly convert the minimum 32-bit signed integer.  
  `forall x0. (forall x1. ((x0 >= 2 & x0 <= 36) -> itoa_base(-2147483648, x0, x1) != conv(-2147483648, x0)))`

## Refuted (1)

- **base_range**: The program returns 2 if the base is not between 2 and 36.  
  `forall x0. ((x0 < 2 | x0 > 36) -> exit_code(x0) = 2)`  
  counterexample (base_range__overflow_base): `"4294967298"`
