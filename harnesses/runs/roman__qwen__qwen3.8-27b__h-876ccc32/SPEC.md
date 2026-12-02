# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `df748d79f48e53ed99125e2975d1e56254f73d8dbb6223d05410391468d3d516`

> Summary written by the generator from the results; only the claims below were tested.

to_roman converts every integer from 1 to 3999 into a non-empty Roman numeral string and raises ValueError for any non-positive integer or any integer 4000 or greater; the round-trip to_roman then from_roman recovers the original value for all n in that range. from_roman is case-insensitive, returns 0 for the empty string, and raises KeyError for any character outside the seven Roman numeral symbols. The parser is permissive: it accepts non-canonical forms such as 'IIII' for 4, 'IXI' for 10, and the invalid subtractive pair 'IC' for 99, and it can produce values outside to_roman's range (e.g. 'MMMM' yields 4000), so the two functions are not mutual inverses on all strings. No claims were refuted.

## Corroborated (12)

- **round_trip_valid_range**: For every integer n between 1 and 3999, converting n to Roman and back yields the original n.  
  `forall x0. ((x0 >= 1 & x0 <= 3999) -> from_roman(to_roman(x0)) = x0)`
- **to_roman_rejects_nonpositive**: Calling to_roman with any non-positive integer raises a ValueError.  
  `forall x0. (x0 <= 0 -> raises(to_roman(x0)))`
- **to_roman_rejects_too_large**: Calling to_roman with any integer 4000 or greater raises a ValueError.  
  `forall x0. (x0 >= 4000 -> raises(to_roman(x0)))`
- **from_roman_case_insensitive**: from_roman treats its input case-insensitively, so from_roman(s) always equals from_roman(upper(s)).  
  `forall x0. from_roman(x0) = from_roman(upper(x0))`
- **from_roman_empty_string**: Converting the empty string from Roman yields 0.  
  `forall x0. (len(x0) = 0 -> from_roman(x0) = 0)`
- **noncanonical_four**: There exists a string that is not the canonical Roman form for 4 yet from_roman still returns 4, showing permissive parsing.  
  `exists x0. (x0 != to_roman(4) & from_roman(x0) = 4)`
- **noncanonical_ten**: There exists a string that is not the canonical Roman form for 10 yet from_roman still returns 10.  
  `exists x0. (x0 != to_roman(10) & from_roman(x0) = 10)`
- **to_roman_docstring_examples**: to_roman(1994) produces "MCMXCIV", to_roman(4) produces "IV", and to_roman(3999) produces "MMMCMXCIX".  
  `(to_roman(1994) = "MCMXCIV" & to_roman(4) = "IV") & to_roman(3999) = "MMMCMXCIX"`
- **from_roman_out_of_range**: from_roman("MMMM") yields 4000, a value that to_roman cannot produce, so the two functions are not inverses on all strings.  
  `from_roman("MMMM") = 4000`
- **from_roman_unknown_char_raises**: from_roman raises a KeyError when given a single character that is not one of the seven Roman numeral symbols.  
  `forall x0. (((((((x0 != "I" & x0 != "V") & x0 != "X") & x0 != "L") & x0 != "C") & x0 != "D") & x0 != "M") -> raises(from_roman(x0)))`
- **from_roman_invalid_subtractive**: from_roman accepts the invalid subtractive pair "IC" and returns 99, while the canonical form for 99 is "XCIX".  
  `from_roman("IC") = 99 & to_roman(99) = "XCIX"`
- **to_roman_nonempty_output**: For every valid input n (1 through 3999), to_roman produces a non-empty string.  
  `forall x0. ((x0 >= 1 & x0 <= 3999) -> len(to_roman(x0)) > 0)`
