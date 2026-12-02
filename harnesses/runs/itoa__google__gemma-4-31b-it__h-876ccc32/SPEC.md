# SPEC*

SRC `d58c9d4f714face17e110898a4b37a99b2b63a44c283aa09fdd93db525e98a51` · trace head `57adcb405ad901c04df6fde19725c42a8b77a12bc73e76067ae8dc8eded3dea9`

> Summary written by the generator from the results; only the claims below were tested.

The program converts one or more integers into a base between 2 and 36, printing each result on a new line and exiting with status 0 upon success. If the base is outside the 2-36 range, it prints an error to stderr and exits with status 2. It correctly handles 0, negative numbers, and the maximum 32-bit integer, but it fails or produces incorrect output when processing the minimum 32-bit integer (-2147483648). Non-numeric input arguments are parsed as 0. The claim that providing fewer than three arguments always results in a specific usage message and exit status 2 was refuted.

## Corroborated (11)

- **base_range_error**: If the base argument is outside the range 2 to 36, the program prints an error message to stderr and exits with status 2.  
  `forall x0. ((len(x0) >= 3 & (atoi(get_arg(x0, 1)) < 2 | atoi(get_arg(x0, 1)) > 36)) -> (stderr(x0) = "itoa: base must be 2..36\n" & exit_status(x0) = 2))`
- **zero_conversion**: Converting the integer 0 in base 10 results in the output '0'.  
  `forall x0. (((len(x0) >= 3 & atoi(get_arg(x0, 1)) = 10) & get_arg(x0, 2) = "0") -> stdout(x0) = "0\n")`
- **hex_conversion**: Converting the integer 255 in base 16 results in the output 'ff'.  
  `forall x0. (((len(x0) >= 3 & atoi(get_arg(x0, 1)) = 16) & get_arg(x0, 2) = "255") -> stdout(x0) = "ff\n")`
- **negative_conversion**: Converting the integer -123 in base 10 results in the output '-123'.  
  `forall x0. (((len(x0) >= 3 & atoi(get_arg(x0, 1)) = 10) & get_arg(x0, 2) = "-123") -> stdout(x0) = "-123\n")`
- **binary_conversion**: Converting the integer 5 in base 2 results in the output '101'.  
  `forall x0. (((len(x0) >= 3 & atoi(get_arg(x0, 1)) = 2) & get_arg(x0, 2) = "5") -> stdout(x0) = "101\n")`
- **base36_conversion**: Converting the integer 35 in base 36 results in the output 'z'.  
  `forall x0. (((len(x0) >= 3 & atoi(get_arg(x0, 1)) = 36) & get_arg(x0, 2) = "35") -> stdout(x0) = "z\n")`
- **multiple_inputs**: Providing multiple integers results in each being converted and printed on a new line.  
  `forall x0. ((((len(x0) = 4 & atoi(get_arg(x0, 1)) = 10) & get_arg(x0, 2) = "1") & get_arg(x0, 3) = "2") -> stdout(x0) = "1\n2\n")`
- **permissive_parsing**: If an input argument is not a valid number, the program prints '0' because atoi returns 0.  
  `forall x0. (((len(x0) >= 3 & atoi(get_arg(x0, 1)) = 10) & get_arg(x0, 2) = "abc") -> stdout(x0) = "0\n")`
- **int_min_overflow**: Providing the minimum 32-bit integer -2147483648 causes an overflow and incorrect output or a crash.  
  `exists x0. (((len(x0) >= 3 & atoi(get_arg(x0, 1)) = 10) & atoi(get_arg(x0, 2)) = -2147483648) & stdout(x0) != "-2147483648\n")`
- **success_exit**: The program exits with status 0 if the base is valid and the argument count is sufficient, provided it does not crash on specific inputs.  
  `forall x0. ((len(x0) >= 3 & (atoi(get_arg(x0, 1)) >= 2 & atoi(get_arg(x0, 1)) <= 36)) -> exit_status(x0) = 0)`
- **max_int_conversion**: Converting the maximum 32-bit integer 2147483647 in base 10 results in the output '2147483647'.  
  `forall x0. (((len(x0) >= 3 & atoi(get_arg(x0, 1)) = 10) & get_arg(x0, 2) = "2147483647") -> stdout(x0) = "2147483647\n")`

## Refuted (1)

- **usage_error**: If fewer than three arguments are provided, the program prints a usage message to stderr and exits with status 2.  
  `forall x0. (len(x0) < 3 -> (stderr(x0) = "usage: itoa BASE N...\n" & exit_status(x0) = 2))`  
  counterexample (usage_error__check_usage_error): `[]`
