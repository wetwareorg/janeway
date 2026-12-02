# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `8d356ed197f0de480c6b442c201fe517c16fc5300267efb16e270f2283b85d79`

> Summary written by the generator from the results; only the claims below were tested.

For any integer n from 1 to 3999 inclusive, to_roman maps n injectively to a non-empty uppercase string composed exclusively of I, V, X, L, C, D, and M, where for n from 1001 to 3999, to_roman(n) equals 'M' concatenated with to_roman(n - 1000), and passing to_roman(n) to from_roman returns n. Furthermore, from_roman returns 0 for an empty string, is case-insensitive for ASCII Roman numeral characters (returning the exact same integer for s, s.lower(), and s.upper()), and accepts non-canonical sequences without validation such as evaluating "IIII" to 4 and "IC" to 99. Previous claims that non-integer floats >= 1 passed to to_roman produce an extra 'I' beyond the integer floor, and that non-canonical Roman strings in from_roman can evaluate to zero or negative integers (or that "IIX" and "IIIX" evaluate to 8 and 6 rather than 10 and 11), were refuted.

## Corroborated (7)

- **roundtrip_valid_int**: For any integer n from 1 to 3999 inclusive, converting n with to_roman and passing the result to from_roman returns n.  
  `forall x0. (((is_int(x0) & x0 >= 1) & x0 <= 3999) -> from_roman(to_roman(x0)) = x0)`
- **to_roman_valid_range_chars**: For any integer from 1 to 3999, to_roman returns a non-empty uppercase string composed exclusively of the characters I, V, X, L, C, D, and M.  
  `forall x0. (((is_int(x0) & x0 >= 1) & x0 <= 3999) -> (len(to_roman(x0)) >= 1 & only_valid_roman_upper(to_roman(x0))))`
- **from_roman_empty_string**: Passing an empty string to from_roman returns 0.  
  `from_roman("") = 0`
- **from_roman_case_insensitive**: from_roman is case-insensitive for ASCII Roman numeral characters, returning the exact same integer for s, s.lower(), and s.upper().  
  `forall x0. (valid_roman_chars(x0) -> (from_roman(x0) = from_roman(lower(x0)) & from_roman(x0) = from_roman(upper(x0))))`
- **from_roman_accepts_non_canonical**: from_roman accepts non-canonical sequences without validation, such as evaluating "IIII" to 4 and "IC" to 99.  
  `from_roman("IIII") = 4 & from_roman("IC") = 99`
- **to_roman_additive_split_thousands**: For any integer n from 1001 to 3999, to_roman(n) equals 'M' concatenated with to_roman(n - 1000).  
  `forall x0. (((is_int(x0) & x0 >= 1001) & x0 <= 3999) -> to_roman(x0) = concat("M", to_roman(sub(x0, 1000))))`
- **to_roman_injective_on_valid_ints**: to_roman maps distinct integers in the range 1..3999 to distinct strings.  
  `forall x0. (forall x1. (((((((is_int(x0) & is_int(x1)) & x0 >= 1) & x0 <= 3999) & x1 >= 1) & x1 <= 3999) & x0 != x1) -> to_roman(x0) != to_roman(x1)))`

## Refuted (2)

- **to_roman_float_truncation**: Passing a non-integer float strictly between 0 and 4000 to to_roman does not raise an error; for floats >= 1 it produces one extra 'I' beyond the integer floor because the loop runs while n >= 1, and for floats strictly between 0 and 1 it returns an empty string.  
  `forall x0. (((is_float(x0) & x0 > 0) & x0 < 1) -> to_roman(x0) = "")`  
  counterexample (to_roman_float_truncation__float_ge_1_extra_i_claim): `{"floor_plus_I":"II","to_roman(x)":"I","x":1.5}`
- **from_roman_can_return_negative_or_zero**: Because from_roman only compares adjacent pairs, non-canonical strings like "IIX" can evaluate to 0 or negative integers such as "IIIX" evaluating to 6 or "IIV" evaluating to 5, and "IVX" evaluating to 4 while "IXC" evaluates to 89.  
  `from_roman("IXC") = 89 & from_roman("IIX") = 8`  
  counterexample (from_roman_can_return_negative_or_zero__check_iix_and_explicit_examples): `{"IIIX":11,"IIX":10,"IXC":89}`  
  counterexample (from_roman_can_return_negative_or_zero__search_for_zero_or_negative_non_empty): `"No non-empty string of length 1..6 evaluates to <= 0 (minimum is 1); strictly increasing chain sum is always < peak"`

## Ill-formed (2)

- **to_roman_out_of_bounds**: to_roman raises a ValueError for any integer less than or equal to 0 or greater than or equal to 4000.  
  `forall n. (is_int(n) & (n <= 0 | n >= 4000)) -> raises_value_error(to_roman, n)`: symbol to_roman used as fun/1 and as fun/0
- **from_roman_invalid_char_keyerror**: from_roman raises a KeyError if the input string contains any character whose uppercase form is not one of I, V, X, L, C, D, or M (including spaces).  
  `forall s. (is_str(s) & ~valid_roman_chars(s)) -> raises_key_error(from_roman, s)`: symbol from_roman used as fun/1 and as fun/0
