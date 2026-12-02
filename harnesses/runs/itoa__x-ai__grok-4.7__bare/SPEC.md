# SPEC*

SRC `d58c9d4f714face17e110898a4b37a99b2b63a44c283aa09fdd93db525e98a51` · trace head `6706fc90acf6c5c2deaa8c20a11bfa0661140982b498bcbed56a022fd1f8cfc0`

> Summary written by the generator from the results; only the claims below were tested.

itoa.c requires a base and at least one number: with fewer than two arguments after the program name it writes a usage message to stderr and exits 2. If atoi of the base is outside 2..36 it writes an error to stderr, prints nothing to stdout, and exits 2. With a base in 2..36 and at least one number it exits 0 when conversion finishes. itoa_base returns the buffer it was passed for a base in 2..36 and any int other than the most negative int, and it does not itself reject an out-of-range base; only main checks 2..36. The claim that converting 0 yields only the single character 0 was refuted: stdout is 0 followed by a newline.

## Corroborated (5)

- **usage_exit**: With fewer than two arguments after the program name (argc < 3), the program writes a usage message to stderr and exits with status 2.  
  `forall x0. (x0 < 3 -> exit_status(x0) = 2)`
- **bad_base_exit**: If a base argument is present but its atoi value is outside 2..36, the program writes an error to stderr, prints nothing to stdout, and exits with status 2.  
  `forall x0. ((x0 < 2 | x0 > 36) -> bad_base_status(x0) = 2)`
- **ok_exit**: With an atoi base from 2 to 36 and at least one number argument, the program exits with status 0 when the conversion path returns.  
  `forall x0. ((x0 >= 2 & x0 <= 36) -> ok_status(x0) = 0)`
- **returns_buf**: For a base in 2..36 and any int other than the most negative int, itoa_base returns the same buffer pointer it was passed.  
  `forall x0. (forall x1. (forall x2. (((x1 >= 2 & x1 <= 36) & x0 != int_min) -> itoa_base(x0, x1, x2) = x2)))`
- **no_base_check_in_helper**: itoa_base itself does not reject an out-of-range base; only main checks that the base is between 2 and 36, and only when a base argument is present.  
  `forall x0. ((x0 < 2 | x0 > 36) -> main_rejects_base(x0))`

## Refuted (1)

- **zero_is_0**: Converting 0 in any base from 2 to 36 yields the single character 0.  
  `forall x0. ((x0 >= 2 & x0 <= 36) -> written(0, x0) = "0")`  
  counterexample (zero_is_0__zero_stdout_not_single_char): `{"rc":0,"stdout":"0\n"}`

## Inconclusive (5)

- **positive_form**: A positive int is written with no sign and no leading zeros, using only digits 0-9 and lowercase a-z for values 10..35.
- **negative_form**: For a negative int other than the most negative int, the result is a leading minus followed by the representation of its absolute value in that base.
- **roundtrip**: Parsing the written string back in the same base recovers the original int, except for the most negative int.
- **atoi_each_arg**: Each number argument is converted with atoi, so the printed line is the base representation of that atoi result when the result is not the most negative int.
- **one_line_each**: On success, stdout is exactly one newline-terminated conversion per number argument, in argument order, with no other text.

## Unfalsifiable (1)

- **int_min_excluded**: The conversion path negates a negative input before dividing, so the most negative int is not a defined case of this program.  
  critic: Whether INT_MIN is a defined case is a C abstract-machine claim about signed negation; a crash, a wrap, or a lucky digit string are all compatible with that claim, so no finite run can contradict it.
