# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `05be07dde77ad600457f1b94e37e37f08861e2e2e416c2f2c4c757b220b55fef`

> Summary written by the generator from the results; only the claims below were tested.

roman.py converts integers in 1..3999 to Roman numerals with a greedy subtractive table (to_roman) and parses letter strings back to ints (from_roman) by adding each symbol unless the next symbol is strictly larger, in which case it subtracts. to_roman raises ValueError outside 1..3999 and returns a string on every integer in that range; from_roman(to_roman(n)) recovers n for each such n. Endpoints are I and MMMCMXCIX, and the table’s subtractive forms include IV, IX, XL, XC, CD, and CM; to_roman(1994) is MCMXCIV and from_roman of that string is 1994. from_roman is case-insensitive on Roman-letter strings, returns 0 on the empty string, accepts non-canonical spellings such as IIII and IC, subtracts exactly when the next symbol is larger (IV is 4), and raises KeyError on characters other than I, V, X, L, C, D, or M. A small CLI uses to_roman after int() for all-digit args and from_roman otherwise. The claim that from_roman is not inverted by to_roman on every accepted string was not corroborated (unfalsifiable), so it is dropped rather than asserted.

## Corroborated (11)

- **range_error**: to_roman raises ValueError for every integer outside 1..3999.  
  `forall x0. ((Int(x0) & (x0 <= 0 | x0 >= 4000)) -> raises_value_error(to_roman(x0)))`
- **in_range_ok**: to_roman returns a string for every integer from 1 through 3999.  
  `forall x0. (((Int(x0) & x0 > 0) & x0 < 4000) -> is_str(to_roman(x0)))`
- **roundtrip**: Parsing the numeral produced by to_roman recovers the original integer for every integer from 1 through 3999.  
  `forall x0. (((Int(x0) & x0 > 0) & x0 < 4000) -> from_roman(to_roman(x0)) = x0)`
- **example_1994**: to_roman(1994) is MCMXCIV and from_roman of that string is 1994.  
  `to_roman(1994) = "MCMXCIV" & from_roman("MCMXCIV") = 1994`
- **bounds_examples**: The endpoints are I and MMMCMXCIX, and the subtractive fours and nines used by the table include IV, IX, XL, XC, CD, and CM.  
  `((((((to_roman(1) = "I" & to_roman(4) = "IV") & to_roman(9) = "IX") & to_roman(40) = "XL") & to_roman(90) = "XC") & to_roman(400) = "CD") & to_roman(900) = "CM") & to_roman(3999) = "MMMCMXCIX"`
- **casefold**: from_roman treats ASCII letter case as insignificant on strings whose letters are Roman digits.  
  `forall x0. (roman_letter_string(x0) -> from_roman(x0) = from_roman(upper(x0)))`
- **empty_zero**: from_roman of the empty string is 0.  
  `from_roman("") = 0`
- **permissive_parse**: from_roman accepts non-canonical spellings such as IIII and IC rather than requiring the form to_roman would emit.  
  `(from_roman("IIII") = 4 & from_roman("IC") = 99) & to_roman(4) != "IIII"`
- **unknown_char**: from_roman raises KeyError when a character is not one of I, V, X, L, C, D, or M.  
  `raises_key_error(from_roman("A")) & raises_key_error(from_roman("M1"))`
- **next_greater_subtracts**: from_roman subtracts a symbol exactly when the immediately following symbol has a larger value, as in IV equaling 4.  
  `((from_roman("IV") = 4 & from_roman("VI") = 6) & from_roman("IX") = 9) & from_roman("XI") = 11`
- **cli_digit_vs_letters**: On the command line, an all-digit argument is converted with to_roman after int(), and any other argument is passed to from_roman.  
  `forall x0. ((isdigit(x0) -> cli_prints(x0, to_roman(int(x0)))) & (~isdigit(x0) -> cli_prints(x0, from_roman(x0))))`

## Unfalsifiable (1)

- **no_canonical_inverse**: from_roman is not inverted by to_roman on every string it accepts.  
  critic: An existential over infinitely many Roman-letter strings cannot be contradicted by any finite run, which can at best exhibit a witness or fail to find one.
