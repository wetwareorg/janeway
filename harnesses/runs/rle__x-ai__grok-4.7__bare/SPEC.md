# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `5890cd94ffcf633dde2b8d54d4290fcce578e3f91b37e522437b2ea4e8bed6e6`

> Summary written by the generator from the results; only the claims below were tested.

rle.py encodes a string by emitting each maximal run of identical characters as a decimal count immediately followed by that character: the empty string encodes to empty, a single character c encodes as "1" plus c, "aaab" encodes as "3a1b", and "ab" encodes as "1a1b". Decode scans left to right, accumulating digits into a count and, on each non-digit, appending that character repeated int(count) times; the empty string decodes to empty, "10a" decodes to ten a's, "0a" decodes to empty, and a trailing digit run with no following non-digit is dropped so "2a3" decodes to "aa". Decoding the encoding of a string recovers it when none of its characters is a digit, but a digit does not round-trip: encoding "1" yields "11", which decodes to empty. Decode raises ValueError if a non-digit appears before any digit has been accumulated. The claim that the CLI encodes stdin iff the mode argument is exactly "encode" (and otherwise decodes, without stripping stdin) was not corroborated; it was ill-formed, not refuted by a counterexample.

## Corroborated (11)

- **encode_empty**: Encoding the empty string yields the empty string.  
  `encode("") = ""`
- **decode_empty**: Decoding the empty string yields the empty string.  
  `decode("") = ""`
- **encode_aaab**: Encoding "aaab" yields "3a1b".  
  `encode("aaab") = "3a1b"`
- **encode_singleton**: A one-character string encodes as the digit 1 followed by that character.  
  `forall x0. (len(x0) = 1 -> encode(x0) = concat("1", x0))`
- **encode_split_runs**: Adjacent different characters become separate runs, so "ab" encodes as "1a1b".  
  `encode("ab") = "1a1b"`
- **roundtrip_no_digits**: Decoding the encoding of a string recovers that string whenever none of its characters is a digit.  
  `forall x0. (~has_digit_char(x0) -> decode(encode(x0)) = x0)`
- **digit_char_not_roundtrip**: A digit character does not round-trip: encoding "1" yields "11", which decodes to the empty string.  
  `encode("1") = "11" & decode("11") = ""`
- **trailing_digits_dropped**: Decode ignores a final run of digits that is never followed by a non-digit, so "2a3" decodes to "aa".  
  `decode("2a3") = "aa"`
- **zero_repeat**: A count of zero emits nothing for that character, so "0a" decodes to the empty string.  
  `decode("0a") = ""`
- **multidigit_count**: Counts may span multiple digits: "10a" decodes to ten a's.  
  `decode("10a") = "aaaaaaaaaa"`
- **decode_missing_count_raises**: Decode raises ValueError if a non-digit appears before any digit has been accumulated.  
  `decode_raises_value_error("a")`

## Ill-formed (1)

- **cli_mode**: The program writes encode(stdin) when the mode argument is exactly "encode", and decode(stdin) for every other mode, without stripping stdin.  
  `forall text. (cli_out("encode", text) = encode(text)) & forall mode, text. (mode != "encode" -> cli_out(mode, text) = decode(text))`: variable text is bound twice
