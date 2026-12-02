# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `ea7bdbd8fb49cf15e11b96cddf5665f96c681c60bce0b62c9c3367ffe6a0351f`

> Summary written by the generator from the results; only the claims below were tested.

The program reads integers from standard input until it encounters a non-integer character. If the input is empty or starts with a non-integer, it prints 'median: no input' to stderr and exits with status 1; otherwise, it exits with status 0. For a single integer input x, it prints x followed by a newline. While it correctly calculates the median for some small sets, it is vulnerable to integer overflow in the sorting comparator for inputs with three or more elements and in the summation step when averaging two large positive integers. The claim that the program correctly calculates the median for any odd number of integers was refuted due to comparator overflow.

## Corroborated (8)

- **empty_input**: If no integers are provided in the input, the program prints 'median: no input' to stderr and exits with status 1.  
  `forall x0. (len(L(x0)) = 0 -> (stderr(x0) = "median: no input\n" & exit_status(x0) = 1))`
- **single_element**: For a single integer input x, the program prints x followed by a newline and exits with status 0.  
  `forall x0. (stdout(string(x0)) = concat(string(x0), "\n") & exit_status(string(x0)) = 0)`
- **concrete_examples**: The program correctly calculates the median for several small sets of integers.  
  `(stdout("1 2 3") = "2\n" & stdout("1 2 3 4") = "2\n") & stdout("10 20") = "15\n"`
- **non_digit_start**: If the input starts with a character that cannot be parsed as an integer, the program treats it as empty input.  
  `forall x0. (startsWithNonDigit(x0) -> (stderr(x0) = "median: no input\n" & exit_status(x0) = 1))`
- **mixed_input**: The program stops reading integers as soon as it encounters a non-integer character.  
  `forall x0. (forall x1. (startsWithNonDigit(x1) -> stdout(concat(x0, x1)) = stdout(x0)))`
- **sum_overflow**: Calculating the median of two large positive integers can result in an integer overflow during the summation step.  
  `exists x0. (((len(L(x0)) = 2 & at(L(x0), 0) = 2000000000) & at(L(x0), 1) = 2000000000) & stdout(x0) = "-147483648\n")`
- **success_status**: The program exits with status 0 as long as at least one integer is successfully read.  
  `forall x0. (len(L(x0)) > 0 -> exit_status(x0) = 0)`
- **comparator_overflow**: The sorting comparator can overflow, potentially leading to an incorrectly sorted array and an incorrect median for three or more elements.  
  `exists x0. ((((len(L(x0)) = 3 & at(L(x0), 0) = 2147483647) & at(L(x0), 1) = 0) & at(L(x0), 2) = -1) & stdout(x0) != "0\n")`

## Refuted (1)

- **odd_count**: For an odd number of integers, the program prints the middle element of the sorted sequence.  
  `forall x0. (isOdd(len(L(x0))) -> stdout(x0) = concat(string(at(sort(L(x0)), trunc_div(len(L(x0)), 2))), "\n"))`  
  counterexample (odd_count__check_odd_overflow): `"2147483647 -2147483648 0"`

## Ill-formed (1)

- **even_count**: For an even number of integers, the program prints the integer average of the two middle elements of the sorted sequence.  
  `forall i. (isEven(len(L(i))) & len(L(i)) > 0 -> stdout(i) = concat(string(trunc_div(add(at(sort(L(i)), sub(trunc_div(len(L(i)), 2), 1)), at(sort(L(i)), trunc_div(len(L(i)), 2)))), 2), "\n"))`: symbol string used as fun/1 and as fun/2
