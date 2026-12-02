# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `de4d7455af9a7157830d1eed71a72ab2c27cf6601bcb0be6ef76a100de40a088`

> Summary written by the generator from the results; only the claims below were tested.

No claims survived the verification pipeline; every proposed property was either refuted by a counterexample or rejected as ill-formed by the sandbox.

## Inconclusive (6)

- **empty_encode**: Encoding an empty string returns an empty string.
- **empty_decode**: Decoding an empty string returns an empty string.
- **identity**: Decoding an encoded string returns the original string.
- **main_encode_mode**: When run with 'encode' as the first argument, the program encodes the input.
- **main_decode_mode**: When run with 'decode' as the first argument, the program decodes the input.
- **main_default_decode**: When run with any argument other than 'encode', the program decodes the input.

## Ill-formed (6)

- **single_char_encode**: Encoding a single-character string returns that character prefixed with '1'.  
  `forall c. len(c) = 1 -> encode(c) = "1" + c`: unexpected character '+'
- **run_encode**: Encoding a run of n identical characters returns the count followed by the character.  
  `forall c. forall n. n > 0 -> encode(string(c) * n) = str(n) + c`: unexpected character '*'
- **run_decode**: Decoding a count-character pair returns n copies of the character.  
  `forall c. forall n. n > 0 -> decode(str(n) + c) = string(c) * n`: unexpected character '+'
- **leading_zeros**: Decoding a string with leading zeros produces the same result as the string without them.  
  `forall s. decode("0" + s) = decode(s)`: unexpected character '+'
- **trailing_digits**: Decoding a string with trailing digits produces the same result as the string without them.  
  `forall s. forall t. (forall ch. (ch in t) -> digit(ch)) -> decode(s + t) = decode(s)`: unexpected character '+'
- **multi_digit**: Decoding correctly handles multi-digit counts of 10 or more.  
  `forall n. n >= 10 -> forall c. decode(str(n) + c) = string(c) * n`: unexpected character '+'
