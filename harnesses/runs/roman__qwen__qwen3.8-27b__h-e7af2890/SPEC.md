# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `8b0fc9aacdf2bbcf0445e878e84851e0a4cfec2f2f8f981ac6723fb46c5978d9`

> Summary written by the generator from the results; only the claims below were tested.

roman.py is a small library and CLI for converting between integers and Roman numerals. to_roman(n) converts integers in the range 1–3999 to canonical Roman numeral strings (e.g., to_roman(1994) = "MCMXCIV", to_roman(3999) = "MMMCMXCIX") and raises ValueError for any n ≤ 0 or n ≥ 4000. from_roman(s) parses a case-insensitive string of Roman numeral characters using the standard subtractive rule (e.g., from_roman("MCMXCIV") = 1994, from_roman("mcmxciv") = 1994); it returns 0 on the empty string, raises KeyError on any character outside {I,V,X,L,C,D,M}, and is permissive in that it accepts non-canonical inputs such as "IIII" (→ 4) and "VV" (→ 10) without rejection. For every integer n in 1..3999, the round-trip from_roman(to_roman(n)) = n holds. The CLI dispatches digit-only arguments to to_roman and all other arguments to from_roman, printing the result to stdout. No claims were refuted.

## Corroborated (12)

- **to_roman_1994**: to_roman(1994) returns the string "MCMXCIV".  
  `to_roman(1994) = "MCMXCIV"`
- **from_roman_mcmxciv**: from_roman("MCMXCIV") returns 1994.  
  `from_roman("MCMXCIV") = 1994`
- **round_trip_valid**: For every integer n in 1..3999, converting to Roman and back yields the original n.  
  `forall x0. ((1 <= x0 & x0 <= 3999) -> from_roman(to_roman(x0)) = x0)`
- **range_error**: to_roman raises ValueError for any n ≤ 0 or n ≥ 4000.  
  `forall x0. ((x0 <= 0 | x0 >= 4000) -> value_error(x0))`
- **empty_string_returns_zero**: from_roman on the empty string returns 0 without error.  
  `from_roman("") = 0`
- **permissive_iiii**: from_roman accepts the non-canonical string "IIII" and returns 4.  
  `from_roman("IIII") = 4`
- **invalid_char_key_error**: from_roman raises KeyError if the input contains any character outside {I,V,X,L,C,D,M} (case-insensitive).  
  `forall x0. (has_invalid_char(x0) -> key_error(x0))`
- **case_insensitive**: from_roman treats its input as case-insensitive, so "mcmxciv" also yields 1994.  
  `from_roman("mcmxciv") = 1994`
- **to_roman_3999**: to_roman(3999) returns "MMMCMXCIX", the longest canonical Roman numeral.  
  `to_roman(3999) = "MMMCMXCIX"`
- **permissive_vv**: from_roman accepts the invalid string "VV" and returns 10 rather than rejecting it.  
  `from_roman("VV") = 10`
- **cli_numeric_arg**: Running the script with a single numeric argument prints the corresponding Roman numeral to stdout.  
  `stdout("1994") = "MCMXCIV"`
- **cli_roman_arg**: Running the script with a single Roman-numeral argument prints the corresponding integer to stdout.  
  `stdout("MCMXCIV") = "1994"`
