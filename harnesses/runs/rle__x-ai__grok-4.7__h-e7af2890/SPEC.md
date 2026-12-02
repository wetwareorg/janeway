# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `65cd41bccb49f42ebf566fe948881c5ede709bca8471d2813442cd87fd62c306`

> Summary written by the generator from the results; only the claims below were tested.

rle.py run-length encodes a string by replacing each maximal run of the same character with a decimal count and that character (aaab becomes 3a1b; the empty string stays empty; ten identical letters become a two-digit count plus that letter), and decodes by reading digit runs as integer repeat counts for the following non-digit (empty and 3a1b decode to empty and aaab). A zero count emits nothing and a leading zero does not change the integer count; trailing or all-digit leftovers are dropped. A non-digit before any count raises ValueError and the CLI exits 1. If the input has no digit characters, decode(encode(s)) restores s; a single digit does not round-trip. The CLI reads text-mode stdin: mode exactly encode writes encode(stdin) and exits 0; every other mode decodes when decode does not raise. No corroborated claim was refuted.

## Corroborated (12)

- **doc_example**: Encoding the string aaab yields 3a1b.  
  `encode("aaab") = "3a1b"`
- **empty_encode**: Encoding the empty string yields the empty string.  
  `encode("") = ""`
- **empty_decode**: Decoding the empty string yields the empty string.  
  `decode("") = ""`
- **doc_decode**: Decoding the documented encoding 3a1b restores aaab.  
  `decode("3a1b") = "aaab"`
- **ten_run**: A run of ten identical letters encodes as a two-digit count followed by that letter, and decode honors that count.  
  `encode("aaaaaaaaaa") = "10a" & decode("10a") = "aaaaaaaaaa"`
- **roundtrip_no_digits**: If no character in the input is a digit, decoding its encoding restores the input.  
  `forall x0. (no_digit(x0) -> decode(encode(x0)) = x0)`
- **digit_not_inverse**: There exist strings, including a single digit character, that are not restored by decoding their encoding.  
  `exists x0. decode(encode(x0)) != x0`
- **trailing_digits_dropped**: Decode ignores digits that are not followed by a non-digit, so an all-digit string and a count after a finished run produce no extra characters.  
  `decode("12") = "" & decode("1a2") = "a"`
- **zero_and_leading_zero**: A zero count emits nothing, and a leading zero in a count is accepted and does not change the integer count.  
  `decode("0a") = "" & decode("01a") = "a"`
- **missing_count_errors**: Decode raises ValueError when a non-digit appears before any count digits, and the CLI then exits with status 1.  
  `value_error("a") & exit_status("decode", "a") = 1`
- **cli_encode**: With mode encode, the program writes exactly encode of stdin and exits 0.  
  `forall x0. (stdout("encode", x0) = encode(x0) & exit_status("encode", x0) = 0)`
- **non_encode_decodes**: Any mode other than the exact string encode decodes stdin whenever decode does not raise.  
  `forall x0. (forall x1. ((x0 != "encode" & ~value_error(x1)) -> stdout(x0, x1) = decode(x1)))`
