# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `321445b8703893d38870c4f43c168e795b8c92c081cde4869a0c38b95a620bde`

> Summary written by the generator from the results; only the claims below were tested.

encode(s) compresses consecutive identical characters into a count followed by the character (e.g. 'aaab' → '3a1b', a single character → '1' + that character, ten 'a's → '10a', empty string → empty string). decode(s) expands digit-prefixed characters back into repeated characters (e.g. '3a1b' → 'aaab', '10a' → ten 'a's, empty string → empty string). When run as a script, mode 'encode' encodes stdin to stdout; any other mode decodes stdin to stdout. Two important limitations were confirmed by the critic: (1) the roundtrip decode(encode(s)) = s does NOT hold for any string containing a digit character, because encode produces ambiguous digit sequences that decode misinterprets (e.g. encode('a1b') = '1a11b' which decodes to a long run of 'b's, not 'a1b'); and (2) decode silently discards a trailing digit character rather than raising an error. Additionally, decode raises a ValueError on any input string that contains no digit characters at all.

## Corroborated (10)

- **encode_basic**: Encoding 'aaab' produces '3a1b'.  
  `encode("aaab") = "3a1b"`
- **encode_empty**: Encoding the empty string produces the empty string.  
  `encode("") = ""`
- **decode_basic**: Decoding '3a1b' produces 'aaab'.  
  `decode("3a1b") = "aaab"`
- **decode_empty**: Decoding the empty string produces the empty string.  
  `decode("") = ""`
- **encode_single_char**: Encoding a single character produces '1' followed by that character.  
  `forall x0. (len(x0) = 1 -> encode(x0) = concat("1", x0))`
- **decode_no_digit_prefix**: Decoding a string that contains no digit characters raises a ValueError.  
  `forall x0. ((~has_digit(x0) & len(x0) > 0) -> raises(decode(x0)))`
- **decode_multi_digit**: Decoding '10a' produces ten 'a' characters.  
  `decode("10a") = "aaaaaaaaaa"`
- **encode_multi_digit_run**: Encoding a run of ten 'a' characters produces '10a'.  
  `encode("aaaaaaaaaa") = "10a"`
- **decode_trailing_digit**: Decoding a string that ends with a digit character silently discards that trailing digit and its count.  
  `forall x0. ((is_digit(last(x0)) & len(x0) > 0) -> decode(x0) = decode(strip_trailing_digits(x0)))`
- **cli_mode_dispatch**: When run as a script with mode 'encode', stdout is the encoding of stdin; for any other mode, stdout is the decoding of stdin.  
  `forall x0. (forall x1. ((x0 = "encode" -> stdout(x0, x1) = encode(x1)) & (x0 != "encode" -> stdout(x0, x1) = decode(x1))))`

## Refuted (2)

- **roundtrip_no_consecutive**: For any string with no two consecutive identical characters, decoding the encoding returns the original string.  
  `forall x0. (no_consecutive_dup(x0) -> decode(encode(x0)) = x0)`  
  counterexample (roundtrip_no_consecutive__roundtrip_no_consecutive_digit_counterexample): `{"decoded":"abbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb","encoded":"1a111b","input":"a1b"}`  
  counterexample (roundtrip_no_consecutive__roundtrip_no_consecutive_random): `{"decoded":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc`
- **roundtrip_general**: For any string, decoding the encoding returns the original string.  
  `forall x0. decode(encode(x0)) = x0`  
  counterexample (roundtrip_general__roundtrip_general_digit_counterexample): `{"decoded":"abbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb","encoded":"1a111b","input":"a1b"}`  
  counterexample (roundtrip_general__roundtrip_general_random): `{"decoded":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc`
