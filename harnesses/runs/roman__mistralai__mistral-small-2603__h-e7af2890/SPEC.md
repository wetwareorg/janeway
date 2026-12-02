# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `5ef424b0d6dfbcc515f80ae7bbfb525b12d759f7685ca8fb1edb6d2d63cee194`

> Summary written by the generator from the results; only the claims below were tested.

The library provides reversible conversion between integers in the range 1–3999 and their canonical Roman-numeral representations: for every integer n between 1 and 3999 inclusive, converting to Roman and back yields the original number.

## Corroborated (1)

- **reversible_conversion**: For every integer n between 1 and 3999 inclusive, converting to Roman and back yields the original number.  
  `forall x0. ((1 <= x0 & x0 <= 3999) -> from_roman(to_roman(x0)) = x0)`

## Refuted (1)

- **empty_string_from_roman**: from_roman('') returns the integer 0.  
  `from_roman("") = 0`  
  counterexample (empty_string_from_roman__empty_string_from_roman_1): `"no exception raised"`

## Inconclusive (3)

- **cli_zero_error**: Running the CLI with argument '0' exits with a non-zero status due to ValueError.
- **cli_4000_error**: Running the CLI with argument '4000' exits with a non-zero status due to ValueError.
- **cli_invalid_char_error**: Running the CLI with argument 'XZ' exits with a non-zero status due to KeyError from invalid character 'Z'.

## Unfalsifiable (7)

- **to_roman_1994**: to_roman(1994) returns the string 'MCMXCIV'.  
  critic: The claim is a single concrete example that matches the documented behavior; no finite run can contradict it.
- **from_roman_mcmxciv**: from_roman('MCMXCIV') returns the integer 1994.  
  critic: The claim is a single concrete example that matches the documented behavior; no finite run can contradict it.
- **case_insensitive_from_roman**: from_roman is case-insensitive: processing a string and its uppercase version yields the same result.  
  critic: The claim is about intent and the implementation explicitly uppercases the input; no finite run can contradict it.
- **boundary_values**: to_roman(1) returns 'I' and to_roman(3999) returns 'MMMCMXCIX'.  
  critic: The claim is two concrete examples that match the documented behavior; no finite run can contradict it.
- **nonstandard_iiii**: from_roman('IIII') returns 4, accepting the non-standard subtractive form.  
  critic: The claim asserts a non-standard form is accepted; the implementation does accept it, so no finite run can contradict it.
- **nonstandard_vv**: from_roman('VV') returns 10, accepting the non-standard repeated form.  
  critic: The claim asserts a non-standard form is accepted; the implementation does accept it, so no finite run can contradict it.
- **nonstandard_ic**: from_roman('IC') returns 99, accepting the invalid subtractive pair 'IC' (100−1).  
  critic: The claim asserts an invalid subtractive pair is accepted; the implementation does accept it, so no finite run can contradict it.
