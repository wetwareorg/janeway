# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `c354768ae8c532681b0ae562329a959ada8bf8ab36a0161915e4b8c6fbfff2de`

> Summary written by the generator from the results; only the claims below were tested.

rle.py run-length encodes by emitting each run of equal characters as a decimal count immediately followed by that character: encode("aaab") is "3a1b", encode("a") is "1a", encode("") is "", every one-character string encodes as "1" plus that character, and every non-empty encoding is at least two characters. decode("3a1b") is "aaab", decode("10a") is ten a's, and decode("0a") is empty; leading zeros are accepted, a trailing digit run and a digit-only or empty string decode to empty with no error, and a one-character non-digit raises ValueError: invalid literal for int() with base 10: ''. Strings with no str.isdigit() character round-trip under decode(encode(s)). The CLI encodes stdin and exits 0 only when argv[1] is exactly "encode"; any other argv[1] decodes stdin and writes the result when decode succeeds, or exits 1 when decode raises. The claim that any string containing a str.isdigit() character fails to round-trip because decode never emits a digit was refuted: a superscript digit makes decode(encode(s)) raise ValueError instead of returning a different string.

## Corroborated (11)

- **encode_examples**: encode("aaab") is "3a1b", encode("a") is "1a", and encode("") is "".  
  `(encode("aaab") = "3a1b" & encode("a") = "1a") & encode("") = ""`
- **decode_examples**: decode("3a1b") is "aaab", decode("10a") is ten a's, and decode("0a") is the empty string.  
  `(decode("3a1b") = "aaab" & decode("10a") = "aaaaaaaaaa") & decode("0a") = ""`
- **permissive_decode**: decode accepts leading zeros, drops a trailing digit run, and treats a digit-only string as empty.  
  `(decode("01a") = "a" & decode("3a12") = "aaa") & decode("12") = ""`
- **roundtrip_without_digits**: For every string that contains no character for which str.isdigit() is true, decode(encode(s)) equals s.  
  `forall x0. (~contains_digit(x0) -> decode(encode(x0)) = x0)`
- **digit_only_decodes_empty**: A string that is empty or made only of str.isdigit() characters decodes to the empty string, with no error.  
  `forall x0. (all_digits(x0) -> decode(x0) = "")`
- **empty_count_raises**: Decoding a one-character string that is not a digit raises ValueError: invalid literal for int() with base 10: ''.  
  `forall x0. ((len(x0) = 1 & ~contains_digit(x0)) -> ~decode_ok(x0))`
- **encode_length_bounds**: encode of the empty string is empty, and encode of every non-empty string is at least two characters.  
  `forall x0. ((len(x0) = 0 -> encode(x0) = "") & (len(x0) > 0 -> len(encode(x0)) >= 2))`
- **single_char_encode**: Every one-character string encodes as the digit 1 followed by that character.  
  `forall x0. (len(x0) = 1 -> encode(x0) = concat("1", x0))`
- **cli_encode_mode**: When argv[1] is exactly "encode", the program writes encode of stdin and exits 0.  
  `forall x0. (forall x1. (x0 = "encode" -> (stdout(x0, x1) = encode(x1) & exit_status(x0, x1) = 0)))`
- **cli_other_mode_decodes**: Any argv[1] other than exactly "encode" is treated as decode and, when decode succeeds, that result is written to stdout.  
  `forall x0. (forall x1. ((x0 != "encode" & decode_ok(x1)) -> stdout(x0, x1) = decode(x1)))`
- **cli_decode_failure_exit**: If argv[1] is not "encode" and decode raises, the process exits with status 1.  
  `forall x0. (forall x1. ((x0 != "encode" & ~decode_ok(x1)) -> exit_status(x0, x1) = 1))`

## Refuted (1)

- **digits_break_roundtrip**: If s contains any str.isdigit() character, decode(encode(s)) is not s, because decode never emits a digit character.  
  `forall x0. (contains_digit(x0) -> decode(encode(x0)) != x0)`  
  counterexample (digits_break_roundtrip__unicode_digit_then_letter): `{"enc":"1²1a","err":"ValueError","msg":"invalid literal for int() with base 10: '1²1'","s":"²a"}`
