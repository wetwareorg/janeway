# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `e460b0204823db6971eadaeaa9893acb779d490ec2b393f0ad694a7bfa3303e9`

> Summary written by the generator from the results; only the claims below were tested.

A Roman numeral conversion module providing to_roman (integer to canonical Roman numeral string, valid for 1–3999) and from_roman (Roman numeral string to integer, case-insensitive, but no input validation). to_roman uses standard subtractive notation (IV, IX, CD, CM) and raises ValueError for 0 or any value ≥ 4000. For every integer in 1..3999, the round trip to_roman then from_roman recovers the original value. from_roman is case-insensitive, returns 0 for an empty string, and does not reject malformed or non-canonical Roman numeral strings—it will happily compute values for inputs like 'IIII' (returns 4) or 'VV' (returns 10) that to_roman would never produce. A non-canonical string accepted by from_roman will not be reproduced by to_roman of its value. The __main__ block acts as a CLI: numeric arguments are converted to Roman, non-numeric arguments are converted from Roman. The refuted claim was that from_roman raises a KeyError for any character not in the set {I,V,X,L,C,D,M}; in practice, lowercase characters are accepted (uppercased before lookup) and the function processes input character-by-character, so multi-character valid numerals like 'II' are handled correctly without error.

## Corroborated (11)

- **to_roman_range_error**: to_roman raises a ValueError when given 0 or any value ≥ 4000.  
  `raises_ValueError(to_roman(0)) & raises_ValueError(to_roman(4000))`
- **to_roman_subtractive**: to_roman uses subtractive notation for 4, 9, 400, and 900.  
  `((to_roman(4) = "IV" & to_roman(9) = "IX") & to_roman(400) = "CD") & to_roman(900) = "CM"`
- **round_trip**: For every integer n in 1..3999, converting to Roman and back yields the original value.  
  `forall x0. ((1 <= x0 & x0 <= 3999) -> from_roman(to_roman(x0)) = x0)`
- **case_insensitive**: from_roman accepts lowercase Roman numeral strings and produces the same result as uppercase.  
  `from_roman("mcmxciv") = from_roman("MCMXCIV")`
- **no_validation_iiii**: from_roman accepts the non-canonical string 'IIII' and returns 4 rather than raising an error.  
  `from_roman("IIII") = 4`
- **no_validation_vv**: from_roman accepts the non-canonical string 'VV' and returns 10 rather than raising an error.  
  `from_roman("VV") = 10`
- **non_canonical_not_reversible**: A non-canonical Roman string that from_roman accepts will not be reproduced by to_roman of its value.  
  `to_roman(from_roman("IIII")) != "IIII"`
- **main_digit_arg**: When run as a script, a purely numeric argument is converted to its Roman numeral.  
  `main_output("1994") = "MCMXCIV"`
- **main_roman_arg**: When run as a script, a non-numeric argument is converted from Roman to its integer value.  
  `main_output("MCMXCIV") = "1994"`
- **to_roman_1994**: to_roman(1994) produces the standard form MCMXCIV.  
  `to_roman(1994) = "MCMXCIV"`
- **from_roman_empty**: from_roman on an empty string returns 0.  
  `from_roman("") = 0`

## Refuted (1)

- **key_error_invalid_char**: from_roman raises a KeyError when the input contains a character not in {I,V,X,L,C,D,M}.  
  `forall x0. (((((((x0 != "I" & x0 != "V") & x0 != "X") & x0 != "L") & x0 != "C") & x0 != "D") & x0 != "M") -> raises_KeyError(from_roman(x0)))`  
  counterexample (key_error_invalid_char__test_lowercase_i): `{"expected":"KeyError","got":1,"input":"i"}`  
  counterexample (key_error_invalid_char__test_multi_char_valid): `{"expected":"KeyError","got":2,"input":"II"}`
