# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `cb5dbd230c4e81c76e57e19048d5d338083109a17dfa9e0fe637d0ceddcbaae4`

Nothing in the stated description was refuted: every attack returned no counterexample. rle.py run-length encodes a string by replacing each maximal run of identical characters with the decimal length of that run immediately followed by the character, and decodes by accumulating digit characters into a count and, on each non-digit, repeating that character int(count) times. Encoding the empty string and decoding the empty string both return the empty string. Encoding n copies of one character, n at least 1, yields the decimal of n followed by that character, including for null bytes, newlines, digits, and astral-plane characters; "aaab" encodes to "3a1b" and "aabba" to "2a2b1a". Decoding the encoding returns the original string when no character satisfies str.isdigit, including characters that are numeric but not digits; decode(encode("1")) is not "1". A string of only str.isdigit characters, including thousands of digits and non-ASCII digits, decodes to empty because a count is applied only when a non-digit follows it, and appending only digit characters to an already accepted decode input does not change the result. Decoding raises ValueError when a non-digit appears with no accumulated count, as with "a", "1ab", or "-1a", and when a count is str.isdigit characters that int cannot parse, such as a superscript two before a letter. An ASCII digit run is one integer count, so "0a" is empty, "01a" is one "a", and "10a" is ten "a"s. With a first argument present, the CLI writes the encoding of stdin if that argument is exactly "encode" and otherwise writes the decoding of stdin.

## Corroborated (12)

- **encode_empty**: Encoding the empty string returns the empty string.  
  `encode("") = ""`
- **decode_empty**: Decoding the empty string returns the empty string.  
  `decode("") = ""`
- **encode_uniform_run**: Encoding n copies of a single character, for n at least 1, yields the decimal representation of n immediately followed by that character, including null bytes, newlines, digits, and astral-plane characters.  
  `forall x0. (forall x1. ((len(x0) = 1 & x1 >= 1) -> encode(repeat(x0, x1)) = concat(decimal(x1), x0)))`
- **encode_examples**: Encoding "aaab" produces "3a1b" and encoding "aabba" produces "2a2b1a".  
  `encode("aaab") = "3a1b" & encode("aabba") = "2a2b1a"`
- **roundtrip_no_isdigit**: If no character in a string satisfies str.isdigit, decoding its encoding returns the original string, including for characters that are numeric but not digits and for control characters.  
  `forall x0. (no_isdigit(x0) -> decode(encode(x0)) = x0)`
- **digit_not_roundtrip**: Decoding the encoding of the one-character string "1" does not return "1".  
  `decode(encode("1")) != "1"`
- **digits_only_empty**: Decoding a string whose every character satisfies str.isdigit returns the empty string, including long digit strings and non-ASCII digits, because a count is never applied without a following non-digit.  
  `forall x0. (only_isdigit(x0) -> decode(x0) = "")`
- **trailing_digits_ignored**: Appending only digit characters to a string that decode already accepts does not change the decoded result.  
  `forall x0. (forall x1. ((decodable(x0) & only_isdigit(x1)) -> decode(concat(x0, x1)) = decode(x0)))`
- **empty_count_raises**: Decoding raises ValueError when a non-digit appears while no count digits have been accumulated for it, as with "a", "1ab", or "-1a".  
  `raises_value_error(decode("a"))`
- **nondecimal_isdigit_raises**: Decoding raises ValueError when a count consists of str.isdigit characters that int cannot parse, such as a superscript two before a letter.  
  `raises_value_error(decode("²a"))`
- **count_is_int**: An ASCII digit run is one integer count, so "0a" decodes to empty, "01a" decodes to one "a", and "10a" decodes to ten "a"s.  
  `(decode("0a") = "" & decode("01a") = "a") & decode("10a") = "aaaaaaaaaa"`
- **cli_mode**: With a first argument present, the program writes the encoding of stdin if that argument is exactly "encode" and otherwise writes the decoding of stdin.  
  `forall x0. (forall x1. ((x0 = "encode" -> cli(x0, x1) = encode(x1)) & (x0 != "encode" -> cli(x0, x1) = decode(x1))))`
