# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `28a715bb4a56834bd2102ae0b29ec305e11a3ad29dc472075a8ae5c3a71f019e`

> Summary written by the generator from the results; only the claims below were tested.

The program converts integers between 1 and 3999 to Roman numerals and vice versa, with 1 mapping to "I", 3999 to "MMMCMXCIX", and 1994 to "MCMXCIV". The conversion from Roman numerals to integers is case-insensitive, treats empty strings as 0, and is permissive of non-standard additive (e.g., "IIII") and subtractive (e.g., "IC") forms. For any integer in the range 1-3999, the round-trip conversion returns the original value. The command-line interface returns an exit status of 1 when provided with an integer outside the 1-3999 range or a string containing invalid characters. The claim that the program prints a specific error message to stderr for out-of-range integers was refuted because the program produces a full Python traceback.

## Corroborated (11)

- **to_roman_example**: Converting 1994 to a Roman numeral results in "MCMXCIV".  
  `to_roman(1994) = "MCMXCIV"`
- **from_roman_example**: Converting the Roman numeral "MCMXCIV" to an integer results in 1994.  
  `from_roman("MCMXCIV") = 1994`
- **to_roman_min**: Converting 1 to a Roman numeral results in "I".  
  `to_roman(1) = "I"`
- **to_roman_max**: Converting 3999 to a Roman numeral results in "MMMCMXCIX".  
  `to_roman(3999) = "MMMCMXCIX"`
- **from_roman_empty**: Converting an empty string from a Roman numeral results in 0.  
  `from_roman("") = 0`
- **from_roman_case_insensitive**: The conversion from Roman numerals to integers is case-insensitive.  
  `forall x0. from_roman(x0) = from_roman(upper(x0))`
- **from_roman_permissive_additive**: The converter accepts non-standard additive Roman numerals, such as "IIII" for 4.  
  `from_roman("IIII") = 4`
- **from_roman_permissive_subtractive**: The converter accepts non-standard subtractive Roman numerals, such as "IC" for 99.  
  `from_roman("IC") = 99`
- **to_roman_out_of_range_status**: Providing an integer argument outside the range 1-3999 to the CLI results in an exit status of 1.  
  `exit_status("0") = 1`
- **round_trip**: For any integer n between 1 and 3999, converting it to a Roman numeral and back returns the original integer.  
  `forall x0. ((0 < x0 & x0 < 4000) -> from_roman(to_roman(x0)) = x0)`
- **from_roman_invalid_char**: Providing a string containing characters not used in Roman numerals to the CLI results in an exit status of 1.  
  `exit_status("Z") = 1`

## Refuted (1)

- **to_roman_out_of_range_msg**: Providing an integer argument outside the range 1-3999 to the CLI prints "roman numerals cover 1..3999" to stderr.  
  `stderr("0") = "roman numerals cover 1..3999"`  
  counterexample (to_roman_out_of_range_msg__check_out_of_range_msg): `"Traceback (most recent call last):\n  File \"/src/roman.py\", line 37, in <module>\n    print(to_roman(int(arg)) if arg.isdigit() else from_roman(arg))\n          ^^^^^^^^^^^^^^^^^^\n  File \"/src/roman.py\", line 13, in to_roman\n    raise ValueError(\"roman numerals cover 1..3999\")\nValueError: `
