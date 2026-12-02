# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `e3b419fd00dd4ff470fd596652bff6f94cca0279e44e8c1493e3fb5bc284b908`

> Summary written by the generator from the results; only the claims below were tested.

roman.py converts integers in the range 1–3999 to Roman numerals and back, preserving values through the round-trip. When invoked from the command line, it exits with status 0 for valid Roman numeral strings and with status 1 for invalid ones.

## Corroborated (3)

- **round_trip_1_to_3999**: For every integer n between 1 and 3999 inclusive, from_roman(to_roman(n)) equals n.  
  `forall x0. ((1 <= x0 & x0 <= 3999) -> from_roman(to_roman(x0)) = x0)`
- **main_non_digit_valid_chars**: When the script is run with a non-empty non-digit string containing only valid Roman numeral characters, the script exits with status 0.  
  `forall x0. ((x0 != "" & ~isdigit(x0)) & (forall x1. ((contains(x0, x1) -> ((((((x1 = "I" | x1 = "V") | x1 = "X") | x1 = "L") | x1 = "C") | x1 = "D") | x1 = "M")) -> exit_status(0))))`
- **main_non_digit_invalid_chars**: When the script is run with a non-empty non-digit string containing any invalid character, the script exits with status 1.  
  `forall x0. ((x0 != "" & ~isdigit(x0)) & (exists x1. ((((((((contains(x0, x1) & x1 != "I") & x1 != "V") & x1 != "X") & x1 != "L") & x1 != "C") & x1 != "D") & x1 != "M") -> exit_status(1))))`

## Refuted (1)

- **main_digit_out_of_range**: When the script is run with a non-empty digit string representing a number less than 1 or greater than 3999, the script exits with status 1 and stderr(1) contains the exact message 'roman numerals cover 1..3999'.  
  `forall x0. (((x0 != "" & isdigit(x0)) & (1 > int(x0) | int(x0) > 3999)) -> (exit_status(1) & contains(stderr(1), "roman numerals cover 1..3999")))`  
  counterexample (main_digit_out_of_range__main_out_of_range_stderr): `"Traceback (most recent call last):\n  File \"/src/roman.py\", line 37, in <module>\n    print(to_roman(int(arg)) if arg.isdigit() else from_roman(arg))\n          ^^^^^^^^^^^^^^^^^^\n  File \"/src/roman.py\", line 13, in to_roman\n    raise ValueError(\"roman numerals cover 1..3999\")\nValueError: `

## Inconclusive (1)

- **main_digit_in_range**: When the script is run with a non-empty digit string representing a number between 1 and 3999, stdout(0) contains the Roman numeral for that number.

## Unfalsifiable (7)

- **to_roman_1994**: to_roman(1994) returns the string 'MCMXCIV'.  
  critic: The claim is a specific example that matches the documented behavior of to_roman.
- **to_roman_1**: to_roman(1) returns the string 'I'.  
  critic: The claim is a specific example that matches the documented behavior of to_roman.
- **to_roman_3999**: to_roman(3999) returns the string 'MMMCMXCIX'.  
  critic: The claim is a specific example that matches the documented behavior of to_roman.
- **from_roman_mcmxciv**: from_roman('MCMXCIV') returns 1994.  
  critic: The claim is a specific example that matches the documented behavior of from_roman.
- **from_roman_i**: from_roman('I') returns 1.  
  critic: The claim is a specific example that matches the documented behavior of from_roman.
- **from_roman_empty_string**: from_roman('') returns 0.  
  critic: The empty string naturally produces 0 as the loop does not execute and total remains 0.
- **from_roman_case_insensitive**: from_roman(upper(s)) equals from_roman(s) for any string s.  
  critic: The from_roman function uppercases the input string internally, making it inherently case-insensitive.
