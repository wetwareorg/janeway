# SPEC*

SRC `d58c9d4f714face17e110898a4b37a99b2b63a44c283aa09fdd93db525e98a51` · trace head `824200e232582df080eccbcd25c41677eed39af5d705056b662f20e2fdf912c7`

> Summary written by the generator from the results; only the claims below were tested.

itoa is a command-line utility that converts each integer argument to a string in a user-specified base (2–36) and prints one result per line. It validates the base, exiting with code 2 when the base is less than 2 or greater than 36. For valid inputs, zero is always printed as the single character "0" regardless of base, negative one is always printed as "-1", and positive integers never produce a leading minus sign while negative integers (greater than INT_MIN) always do. The digit set uses 0-9 followed by lowercase a-z, so 10 in base 16 is "a", 35 in base 36 is "z", 255 in base 16 is "ff", -255 in base 16 is "-ff", 36 in base 36 is "10", and 100 in base 10 is "100". No claims were refuted by the critic.

## Corroborated (11)

- **zero_in_any_base**: Zero is always printed as the single character "0" regardless of the base.  
  `forall x0. ((x0 >= 2 & x0 <= 36) -> itoa_base(0, x0) = "0")`
- **minus_one_in_any_base**: Negative one is always printed as "-1" regardless of the base.  
  `forall x0. ((x0 >= 2 & x0 <= 36) -> itoa_base(-1, x0) = "-1")`
- **255_in_base_16**: 255 in base 16 is printed as "ff".  
  `itoa_base(255, 16) = "ff"`
- **10_in_base_16**: 10 in base 16 is printed as the single lowercase letter "a".  
  `itoa_base(10, 16) = "a"`
- **35_in_base_36**: 35 in base 36 is printed as the single lowercase letter "z".  
  `itoa_base(35, 36) = "z"`
- **36_in_base_36**: 36 in base 36 is printed as "10".  
  `itoa_base(36, 36) = "10"`
- **invalid_base_exit_2**: The program exits with code 2 when the base argument is less than 2 or greater than 36.  
  `forall x0. ((x0 < 2 | x0 > 36) -> exit_code(x0, 0) = 2)`
- **positive_no_minus**: For any positive integer and valid base, the output string does not start with a minus sign.  
  `forall x0. (forall x1. (((x0 >= 2 & x0 <= 36) & x1 > 0) -> ~starts_with(itoa_base(x1, x0), "-")))`
- **negative_has_minus**: For any negative integer greater than INT_MIN and valid base, the output string starts with a minus sign.  
  `forall x0. (forall x1. ((((x0 >= 2 & x0 <= 36) & x1 < 0) & x1 > -2147483648) -> starts_with(itoa_base(x1, x0), "-")))`
- **neg_255_base_16**: Negative 255 in base 16 is printed as "-ff".  
  `itoa_base(-255, 16) = "-ff"`
- **100_in_base_10**: 100 in base 10 is printed as "100".  
  `itoa_base(100, 10) = "100"`
