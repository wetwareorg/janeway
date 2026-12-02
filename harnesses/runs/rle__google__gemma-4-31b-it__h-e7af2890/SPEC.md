# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `fb7af547115a17a475407c856b45d589e113295627f2e2f3f03d79d910d1cf61`

> Summary written by the generator from the results; only the claims below were tested.

The program implements run-length encoding and decoding. The encode function converts strings into sequences of counts followed by characters, such as "aaab" to "3a1b" and "a" to "1a", while returning an empty string for empty input. The decode function reverses this process, handling multi-digit counts (e.g., "10a" to ten 'a's) and empty strings. Decoding a non-empty string that starts with a non-digit character raises a ValueError, while strings consisting only of digits or strings with trailing digits result in the digits being ignored or an empty string returned. The command-line interface uses the first argument to select the mode, where "encode" triggers encoding and any other string triggers decoding of the standard input.

## Corroborated (12)

- **encode_basic**: Encoding "aaab" results in "3a1b".  
  `encode("aaab") = "3a1b"`
- **decode_basic**: Decoding "3a1b" results in "aaab".  
  `decode("3a1b") = "aaab"`
- **encode_empty**: Encoding an empty string results in an empty string.  
  `encode("") = ""`
- **decode_empty**: Decoding an empty string results in an empty string.  
  `decode("") = ""`
- **encode_single**: Encoding a single character "a" results in "1a".  
  `encode("a") = "1a"`
- **decode_single**: Decoding "1a" results in "a".  
  `decode("1a") = "a"`
- **decode_large_count**: Decoding "10a" results in ten 'a' characters.  
  `decode("10a") = "aaaaaaaaaa"`
- **decode_error**: Decoding a non-empty string that starts with a non-digit character causes a ValueError.  
  `forall x0. ((len(x0) > 0 & ~digit(first(x0))) -> error(x0))`
- **decode_trailing_mixed**: Trailing digits in a mixed string are ignored during decoding.  
  `decode("10a20") = "aaaaaaaaaa"`
- **decode_only_digits**: Decoding a string consisting only of digits results in an empty string.  
  `decode("123") = ""`
- **cli_encode**: When the mode is "encode", the program outputs the encoded version of the input text.  
  `forall x0. (forall x1. (x0 = "encode" -> stdout(x0, x1) = encode(x1)))`
- **cli_decode**: When the mode is not "encode", the program outputs the decoded version of the input text.  
  `forall x0. (forall x1. (x0 != "encode" -> stdout(x0, x1) = decode(x1)))`
