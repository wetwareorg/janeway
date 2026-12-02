# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `fe375cba3618d51adbf1b928b5afda24230835c6b3b4736b1fbcf3f4d275c1f2`

> Summary written by the generator from the results; only the claims below were tested.

roman.py converts integers in 1..3999 to Roman numerals with a greedy table (to_roman) and parses Roman text back to an int with a subtractive scan (from_roman). Documented values and endpoints match the usual greedy spellings, and from_roman reads MCMXCIV as 1994. from_roman of the empty string is 0 and it accepts non-canonical spellings such as IIII, MMMM and IC. For every integer from 1 through 3999, from_roman(to_roman(n)) returns n, and to_roman returns a non-empty string using only I, V, X, L, C, D and M. Integers outside 1..3999 make to_roman raise ValueError with message exactly 'roman numerals cover 1..3999'. For strings of Roman letters (or empty), from_roman ignores case and does not raise KeyError. As a script, one argv token of ASCII digits in range prints to_roman of that integer; out of range it exits non-zero with that message on stderr; a non-digit Roman-letter token prints the decimal from from_roman. The claim that every string with a non-Roman character raises KeyError was refuted: some characters that are not Roman letters uppercase to a Roman letter and are accepted (dotless i yields 1).

## Corroborated (10)

- **documented_values**: to_roman maps the usual examples and the range endpoints to the standard greedy spellings, and from_roman reads MCMXCIV as 1994.  
  `((((((((to_roman(1994) = "MCMXCIV" & from_roman("MCMXCIV") = 1994) & to_roman(1) = "I") & to_roman(4) = "IV") & to_roman(9) = "IX") & to_roman(40) = "XL") & to_roman(90) = "XC") & to_roman(400) = "CD") & to_roman(900) = "CM") & to_roman(3999) = "MMMCMXCIX"`
- **empty_and_loose_parse**: from_roman of the empty string is 0, and it accepts non-canonical spellings such as IIII, MMMM and IC instead of rejecting them.  
  `((from_roman("") = 0 & from_roman("IIII") = 4) & from_roman("MMMM") = 4000) & from_roman("IC") = 99`
- **roundtrip_in_range**: For every integer from 1 through 3999, from_roman of to_roman returns that same integer.  
  `forall x0. (in_range(x0) -> from_roman(to_roman(x0)) = x0)`
- **range_value_error**: For every integer outside 1..3999, to_roman raises ValueError whose message is exactly roman numerals cover 1..3999.  
  `forall x0. (out_of_range_int(x0) -> err_msg(x0) = "roman numerals cover 1..3999")`
- **to_roman_alphabet**: For every integer from 1 through 3999, to_roman returns a non-empty string whose letters are only I, V, X, L, C, D and M.  
  `forall x0. (in_range(x0) -> roman_alpha(to_roman(x0)))`
- **from_roman_casefold**: For every string of Roman letters (or empty), from_roman ignores case: the lowercased and uppercased forms yield the same integer.  
  `forall x0. (roman_alpha(x0) -> from_roman(lower(x0)) = from_roman(upper(x0)))`
- **roman_letters_no_keyerror**: For every string whose characters are only Roman letters, ignoring case, including the empty string, from_roman does not raise KeyError.  
  `forall x0. (roman_alpha(x0) -> ~key_error_from_roman(x0))`
- **cli_ascii_digits_in_range**: With one argv token of ASCII digits whose integer value is in 1..3999, the script prints exactly to_roman of that integer.  
  `forall x0. ((ascii_digits(x0) & in_range(int_of(x0))) -> printed_text(x0) = to_roman(int_of(x0)))`
- **cli_ascii_digits_out_of_range**: With one argv token of ASCII digits whose integer value is outside 1..3999, the script exits non-zero and its stderr contains roman numerals cover 1..3999.  
  `forall x0. ((ascii_digits(x0) & out_of_range_int(int_of(x0))) -> fails_range(x0))`
- **cli_roman_token**: With one non-empty argv token that is not all ASCII digits but is only Roman letters, the script prints the decimal form of from_roman of that token.  
  `forall x0. (((~ascii_digits(x0) & roman_alpha(x0)) & x0 != "") -> printed_int(x0) = from_roman(x0))`

## Refuted (1)

- **bad_char_keyerror**: For every string that contains a character other than I, V, X, L, C, D or M (ignoring case), from_roman raises KeyError.  
  `forall x0. (has_bad_char(x0) -> key_error_from_roman(x0))`  
  counterexample (bad_char_keyerror__dotless_i_and_bad_chars): `{"got":1,"s":"ı"}`

## Unfalsifiable (1)

- **noncanonical_not_rewritten**: Some Roman-letter string is accepted and denotes an in-range value, yet to_roman of that value is a different spelling.  
  critic: An existence claim over an infinite set of Roman strings cannot be contradicted by any finite run.
