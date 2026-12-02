# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `c3b410bbba02aeee3ab168f8ff450865c40aee9fc5722b5d751f53b1cc4ae90c`

> Summary written by the generator from the results; only the claims below were tested.

None of the initial claims were corroborated by the test results; all claims either failed verification or were deemed ill-formed.

## Inconclusive (11)

- **to_roman_range**: to_roman only accepts integers between 1 and 3999 inclusive; inputs outside this range raise ValueError.
- **round_trip**: Converting an integer to Roman and back yields the original integer for all values in 1–3999.
- **from_roman_empty_string**: Passing an empty string to from_roman raises KeyError.
- **from_roman_basic_values**: from_roman correctly maps the basic Roman symbols I, V, and X to 1, 5, and 10 respectively.
- **from_roman_subtractive_pairs**: from_roman correctly interprets subtractive pairs IV, IX, and XL as 4, 9, and 40 respectively.
- **from_roman_additive_examples**: from_roman correctly sums repeated symbols in additive notation, e.g., III→3 and VII→7.
- **to_roman_boundary_values**: to_roman maps the boundary values 1 and 3999 to the Roman numerals 'I' and 'MMMCMXCIX' respectively.
- **to_roman_zero_error**: Passing 0 to to_roman raises ValueError.
- **to_roman_large_error**: Passing 4000 to to_roman raises ValueError.
- **to_roman_negative_error**: Passing a negative integer to to_roman raises ValueError.
- **to_roman_nonempty_output**: For every valid input n in 1–3999, to_roman(n) returns a non-empty string.

## Ill-formed (1)

- **from_roman_case_insensitive**: from_roman treats its input case-insensitively; uppercasing the input does not change the result.  
  `forall s. from_roman(s) = from_roman(s.upper())`: expected ")" at token 11
