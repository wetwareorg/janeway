# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `35d1dc766f55a3bf684a5a3bad5a024e884649907a7fa47e3753ebde4fa99cf4`

> Summary written by the generator from the results; only the claims below were tested.

The program converts integers between 1 and 3999 to Roman numerals and vice versa, ensuring that for any integer in this range, the round-trip conversion returns the original value. The from_roman function is case-insensitive, returns 0 for empty strings, and permissively accepts non-standard Roman numerals such as 'IIII'. The CLI prints the Roman numeral for numeric strings in the 1-3999 range and the integer for Roman numeral strings. It was not verified that the program exits with a non-zero status for out-of-range numeric arguments or strings containing invalid characters.

## Corroborated (9)

- **round_trip**: For any integer between 1 and 3999, converting it to a Roman numeral and back yields the original integer.  
  `forall x0. ((0 < x0 & x0 < 4000) -> from_roman(to_roman(x0)) = x0)`
- **case_insensitivity**: The from_roman function is case-insensitive.  
  `forall x0. from_roman(x0) = from_roman(upper(x0))`
- **cli_to_roman**: When passed a digit string representing a number between 1 and 3999, the program prints the corresponding Roman numeral.  
  `forall x0. ((0 < x0 & x0 < 4000) -> stdout(str(x0)) = concat(to_roman(x0), "\n"))`
- **from_roman_empty**: An empty string is converted to 0 by from_roman.  
  `forall x0. (x0 = "" -> from_roman(x0) = 0)`
- **permissive_roman**: The from_roman function accepts non-standard Roman numerals like 'IIII' and evaluates them as 4.  
  `forall x0. (x0 = "IIII" -> from_roman(x0) = 4)`
- **cli_from_roman**: When passed a valid Roman numeral string (case-insensitive), the program prints the corresponding integer.  
  `forall x0. ((x0 = "mcmxciv" | x0 = "MCMXCIV") -> stdout(x0) = "1994\n")`
- **to_roman_examples**: Specific integers are converted to their correct Roman numeral representations.  
  `(to_roman(1994) = "MCMXCIV" & to_roman(1) = "I") & to_roman(3999) = "MMMCMXCIX"`
- **from_roman_examples**: Specific Roman numeral strings are converted to their correct integer values.  
  `(from_roman("MCMXCIV") = 1994 & from_roman("IV") = 4) & from_roman("IX") = 9`
- **cli_mixed_examples**: The CLI correctly handles a mix of Roman numeral strings and out-of-range numeric strings.  
  `stdout("iv") = "4\n" & exit_status("0") != 0`

## Inconclusive (2)

- **cli_out_of_range**: The program exits with a non-zero status if a numeric argument is outside the range 1..3999.
- **invalid_char_error**: The program exits with a non-zero status if a Roman numeral string contains characters not in the Roman alphabet.
