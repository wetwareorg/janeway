# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `8f946b917eb5a8d7a0d1d67cc912aa7d0350714a96c844f9ae85b317ff10f5a3`

> Summary written by the generator from the results; only the claims below were tested.

rle.py is a run-length encoding/decoding utility. encode(s) compresses consecutive identical characters into a count followed by the character, and decode(s) reverses this by reading digit sequences as counts and the following non-digit character as the repeated character. For any string containing no digit characters, the round-trip decode(encode(s)) returns the original string. However, encoding a string that contains digits does not round-trip correctly: for example, encode("a1") produces "1a11" but decoding that yields only "a", losing the trailing digit. The CLI in encode mode with stdin "aaab" writes "3a1b" to stdout. Decoding handles multi-digit counts (e.g. "10a" gives ten a's) and zero counts (e.g. "0a" gives the empty string). Two further claims—that decode crashes on any input starting with a non-digit, and that every string containing a digit fails to round-trip—were not fully verified by the critic and are therefore not asserted here.

## Corroborated (10)

- **encode_basic_example**: Encoding the string "aaab" produces "3a1b".  
  `encode("aaab") = "3a1b"`
- **decode_basic_example**: Decoding the string "3a1b" produces "aaab".  
  `decode("3a1b") = "aaab"`
- **encode_empty**: Encoding the empty string returns the empty string.  
  `encode("") = ""`
- **decode_empty**: Decoding the empty string returns the empty string.  
  `decode("") = ""`
- **roundtrip_no_digits**: For any string containing no digit characters, decoding the encoding of that string returns the original string.  
  `forall x0. (~contains_digit(x0) -> decode(encode(x0)) = x0)`
- **roundtrip_fails_with_digit**: Encoding "a1" and then decoding the result does not yield the original string "a1".  
  `encode("a1") = "1a11" & decode("1a11") = "a"`
- **decode_zero_count**: Decoding "0a" produces the empty string because zero repetitions of 'a' is nothing.  
  `decode("0a") = ""`
- **encode_single_char**: Encoding any single-character string always produces "1" followed by that character.  
  `forall x0. (len(x0) = 1 -> encode(x0) = concat("1", x0))`
- **cli_encode_stdout**: Running the CLI with mode "encode" and stdin "aaab" writes "3a1b" to stdout.  
  `stdout_cli("encode", "aaab") = "3a1b"`
- **decode_multi_digit_count**: Decoding "10a" produces ten copies of the character 'a'.  
  `decode("10a") = "aaaaaaaaaa"`

## Inconclusive (2)

- **decode_crash_non_digit_start**: Running the CLI in decode mode on any input whose first character is not a digit causes a non-zero exit (ValueError from int of empty string).
- **roundtrip_always_fails_with_digit**: For any non-empty string that contains at least one digit character, the round-trip decode(encode(s)) does not equal s.
