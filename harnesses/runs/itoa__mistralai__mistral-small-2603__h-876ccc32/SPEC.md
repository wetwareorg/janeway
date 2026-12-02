# SPEC*

SRC `d58c9d4f714face17e110898a4b37a99b2b63a44c283aa09fdd93db525e98a51` · trace head `56107e9d3fe31af3d5c9525cde22e6cebb2cb33578bb32be6c0e50326ae48b1c`

> Summary written by the generator from the results; only the claims below were tested.

The program converts integers to strings in bases 2–36, printing each result on a separate line. It converts zero to the string '0' in any valid base, prefixes negative numbers with a minus sign, and converts 255 to base 16 as 'ff' and -42 to base 10 as '-42'. For INT_MAX (2147483647) in base 10 it yields '2147483647', and it never outputs a string longer than 33 characters for any valid base and integer.

## Corroborated (6)

- **core_buffer_limit**: The program never outputs a string longer than 33 characters for any valid base and integer.  
  `forall x0. (forall x1. ((x1 >= 2 & x1 <= 36) -> len(itoa_base(x0, x1)) <= 33))`
- **zero_conversion**: Converting zero yields the string '0' in any valid base.  
  `forall x0. ((x0 >= 2 & x0 <= 36) -> itoa_base(0, x0) = "0")`
- **negative_prefix**: Negative numbers are prefixed with a minus sign.  
  `forall x0. (forall x1. (((x1 >= 2 & x1 <= 36) & x0 < 0) -> (exists x2. itoa_base(x0, x1) = concat("-", x2))))`
- **example_255_16**: Converting 255 to base 16 yields 'ff'.  
  `itoa_base(255, 16) = "ff"`
- **example_neg42_10**: Converting -42 to base 10 yields '-42'.  
  `itoa_base(-42, 10) = "-42"`
- **int_max_base10**: Converting INT_MAX (2147483647) to base 10 yields '2147483647'.  
  `itoa_base(2147483647, 10) = "2147483647"`

## Refuted (1)

- **int_min_base2**: Converting INT_MIN (-2147483648) to base 2 yields the 33-character string '-10000000000000000000000000000000'.  
  `itoa_base(-2147483648, 2) = "-10000000000000000000000000000000"`  
  counterexample (int_min_base2__int_min_base2_overflow): `{"actual":"-0","base":2,"expected":"-10000000000000000000000000000000","input":-2147483648}`

## Unfalsifiable (1)

- **example_0_2**: Converting 0 to base 2 yields '0'.  
  critic: The claim is a single concrete example that matches the documented behavior; no finite run can contradict it.

## Ill-formed (4)

- **base_too_low**: When the base is less than 2, the program exits with status 2 and prints the base error message.  
  `forall b. (b < 2 -> exit_status() = 2 & stderr() = "itoa: base must be 2..36\n")`: expected a formula at token 3
- **base_too_high**: When the base is greater than 36, the program exits with status 2 and prints the base error message.  
  `forall b. (b > 36 -> exit_status() = 2 & stderr() = "itoa: base must be 2..36\n")`: expected a formula at token 3
- **insufficient_args**: When fewer than 3 arguments are provided, the program exits with status 2 and prints the usage message.  
  `(argc < 3 -> exit_status() = 2 & stderr() = "usage: itoa BASE N...\n")`: expected a formula at token 0
- **no_overflow_check**: The program does not check whether the input number can be represented in the chosen base without truncation.  
  `exists n, b. ((b >= 2 & b <= 36) & (n < 0 -> -n >= pow(2, 31)) & (n >= 0 -> n >= pow(2, 31)) & len(itoa_base(n, b)) <= 33)`: unexpected character '-'
