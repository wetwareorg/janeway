# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `5d76ed3c070dc89c8265bd12513b1d13ba1afd3abe35b953611598efb9db1fd6`

> Summary written by the generator from the results; only the claims below were tested.

The utility provides functions for converting between integers and Roman numerals. The `to_roman` function converts integers in the range [1, 3999] to strings and raises a ValueError for any input outside this range. For any integer n in this range, `from_roman(to_roman(n))` returns n. The `from_roman` function is case-insensitive and supports both standard subtractive pairs (e.g., 'IV' as 4) and non-standard additive sequences (e.g., 'IIII' as 4).

## Corroborated (6)

- **to_roman_range**: to_roman(n) returns a string if and only if 1 <= n <= 3999.  
  `forall x0. ((0 < x0 & x0 < 4000) -> (exists x1. to_roman(x0) = x1))`
- **round_trip**: For any integer n in the range 1 to 3999, from_roman(to_roman(n)) equals n.  
  `forall x0. ((0 < x0 & x0 < 4000) -> from_roman(to_roman(x0)) = x0)`
- **to_roman_error**: to_roman(n) raises a ValueError if n is less than or equal to 0 or greater than or equal to 4000.  
  `forall x0. ((x0 <= 0 | x0 >= 4000) -> ~(exists x1. to_roman(x0) = x1))`
- **case_insensitive**: from_roman is case-insensitive regarding its input string.  
  `forall x0. from_roman(x0) = from_roman(upper(x0))`
- **from_roman_additive**: from_roman correctly parses non-standard additive sequences, such as 'IIII' as 4.  
  `from_roman("IIII") = 4`
- **from_roman_subtractive**: from_roman correctly parses subtractive pairs, such as 'IV' as 4.  
  `from_roman("IV") = 4`
