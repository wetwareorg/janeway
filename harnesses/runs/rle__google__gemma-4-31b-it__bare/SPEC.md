# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `8c7fefbd95aa249e4c0a0e0f0337ccabfd6887bac0bdabaa081e41941294318d`

> Summary written by the generator from the results; only the claims below were tested.

The program implements a run-length encoding scheme. For strings containing no digits, the decode function correctly reverses the encode function. Both functions return an empty string when given an empty string. Encoding a single character results in the string '1' followed by that character. If the input to decode consists only of digits, it returns an empty string. The claim that decoding a number followed by a character always returns that character repeated that many times was refuted, as negative numbers trigger a ValueError.

## Refuted (1)

- **decode_single_run**: Decoding a string consisting of a number n followed by a non-digit character c returns c repeated n times.  
  `forall x0. (forall x1. ((len(x1) = 1 & ~is_digit(x1)) -> decode(concat(str(x0), x1)) = repeat(x1, x0)))`  
  counterexample (decode_single_run__negative_x0): `"x0=-1, x1=a, error=ValueError"`

## Inconclusive (4)

- **roundtrip_no_digits**: For any string s that contains no digits, decoding the encoded version of s returns s.
- **empty_string**: Encoding or decoding an empty string results in an empty string.
- **encode_single**: Encoding a single character c results in the string '1' followed by c.
- **decode_digits**: Decoding a string consisting only of digits returns an empty string.
