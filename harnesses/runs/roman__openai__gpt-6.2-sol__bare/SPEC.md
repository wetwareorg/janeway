# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `abc37d0470f96cbc92d56e4c1ec241eba0d90298ba426a965394452bcfaa0275`

> Summary written by the generator from the results; only the claims below were tested.

The encoder returns standard uppercase Roman numerals for integers from 1 through 3999, and parsing any of those outputs returns the original integer. The encoder raises ValueError for integers outside that range. For strings containing only ASCII Roman numeral letters, the parser is case-insensitive and sums the letter values, subtracting a value exactly when the next letter has a greater value. The claim that IIV parses to 3 was refuted. The parser returns 0 for the empty string and 4000 for MMMM, even though the encoder rejects 4000. Parsing " I" or "ß" raises KeyError. Passing "²" as the sole command-line argument raises ValueError during integer conversion.

## Corroborated (10)

- **integer_range**: An integer outside 1 through 3999 causes to_roman to raise ValueError.  
  `forall x0. ((Integer(x0) & (x0 < 1 | x0 > 3999)) -> RaisesValueErrorToRoman(x0))`
- **canonical_output**: For each integer from 1 through 3999, to_roman returns its standard uppercase Roman numeral.  
  `forall x0. (((Integer(x0) & x0 >= 1) & x0 <= 3999) -> to_roman(x0) = standard_roman(x0))`
- **integer_round_trip**: Parsing the output of to_roman for any integer from 1 through 3999 returns the original integer.  
  `forall x0. (((Integer(x0) & x0 >= 1) & x0 <= 3999) -> from_roman(to_roman(x0)) = x0)`
- **empty_input**: Parsing the empty string returns zero.  
  `from_roman("") = 0`
- **ascii_case_insensitive**: For strings containing only ASCII Roman numeral letters in either case, uppercasing the entire string does not change the parsed value.  
  `forall x0. (AsciiRomanLettersOnly(x0) -> from_roman(x0) = from_roman(upper(x0)))`
- **adjacent_subtraction**: For strings containing only ASCII Roman numeral letters in either case, the parser sums their values, negating a letter's value exactly when the next letter has a greater value.  
  `forall x0. (AsciiRomanLettersOnly(x0) -> from_roman(x0) = adjacent_signed_roman_value_sum(x0))`
- **no_parser_upper_bound**: The parser returns 4000 for MMMM even though to_roman rejects 4000.  
  `from_roman("MMMM") = 4000 & RaisesValueErrorToRoman(4000)`
- **no_whitespace_stripping**: Parsing the string " I", with a leading space, raises KeyError.  
  `RaisesKeyErrorFromRoman(" I")`
- **unicode_expansion**: Parsing the single character "ß" raises KeyError.  
  `RaisesKeyErrorFromRoman("ß")`
- **unicode_digit_conversion**: Passing "²" as the sole command-line argument raises ValueError during integer conversion.  
  `RaisesCliIntValueError("²")`

## Refuted (1)

- **noncanonical_input**: The parser accepts the noncanonical string IIV and returns 3.  
  `from_roman("IIV") = 3`  
  counterexample (noncanonical_input__parse_noncanonical_iiv): `{"actual":"5","expected":3,"input":"IIV"}`
