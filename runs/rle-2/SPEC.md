# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `b7274146d7a24ffb7461624234dd693b0f636dcd7e59490e323a72d247c9f34e` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

rle.py run-length encodes by writing a decimal count then the character for each maximal run, so documented cases such as "aaab", a single non-digit, and the empty string encode as expected, and two digit-free strings that share a boundary character do not encode as the concatenation of their encodings because the touching run merges. Decoding accumulates digit characters into a count parsed with int (so leading zeros are accepted) and repeats the next non-digit that many times; leftover digits, including an all-digit or empty input, are discarded, and appending trailing digits to a digit-free encoding does not change the result. Strings with no digit characters round-trip, but an ASCII digit in the payload does not, and encoding a superscript digit such as in "²a" produces a string whose decode raises ValueError because that character is folded into the count. A lone non-digit likewise raises ValueError with the message invalid literal for int() with base 10: ''. The claim that any non-encode CLI mode always writes a successful decode of stdin was refuted: an unrecognized mode still attempts decode and can exit non-zero when that decode raises.

## Corroborated (11)

- **documented_examples**: Encoding "aaab" produces "3a1b", encoding "a" produces "1a", and encoding the empty string produces the empty string.  
  `(encode("aaab") = "3a1b" & encode("a") = "1a") & encode("") = ""`  
  checks: documented_examples__check_documented_examples, documented_examples__formula
- **single_nondigit**: Encoding a one-character string that is not a digit (str.isdigit is false) yields the character 1 followed by that character.  
  `forall x0. ((len(x0) = 1 & nondigit(x0)) -> encode(x0) = concat("1", x0))`  
  checks: single_nondigit__check_single_nondigit
- **roundtrip_without_digits**: If no character in the string has str.isdigit true, decoding its encoding returns the original string.  
  `forall x0. (no_digit(x0) -> decode(encode(x0)) = x0)`  
  checks: roundtrip_without_digits__check_roundtrip_nondigits, roundtrip_without_digits__formula
- **ascii_digit_breaks_roundtrip**: If the string contains an ASCII digit from 0 to 9, decoding its encoding returns a different string rather than the original.  
  `forall x0. (has_ascii_digit(x0) -> decode(encode(x0)) != x0)`  
  checks: ascii_digit_breaks_roundtrip__formula
- **digits_only_decode_empty**: Decoding a string whose every character is a digit, including the empty string, yields the empty string because leftover digits are discarded.  
  `forall x0. (digits_only(x0) -> decode(x0) = "")`  
  checks: digits_only_decode_empty__check_digits_only_decode, digits_only_decode_empty__formula
- **trailing_digits_ignored**: Appending the digits 42 to the encoding of a string with no digit characters does not change what decode returns.  
  `forall x0. (no_digit(x0) -> decode(concat(encode(x0), "42")) = x0)`  
  checks: trailing_digits_ignored__check_trailing_digits_ignored, trailing_digits_ignored__formula
- **leading_zeros_accepted**: Prepending 00 to the encoding of a string with no digit characters does not change the decoded result, because the count is parsed with int which accepts leading zeros.  
  `forall x0. (no_digit(x0) -> decode(concat("00", encode(x0))) = x0)`  
  checks: leading_zeros_accepted__check_leading_zeros_accepted, leading_zeros_accepted__formula
- **missing_count_message**: Decoding a one-character non-digit string raises ValueError whose message is exactly invalid literal for int() with base 10: ''.  
  `forall x0. ((len(x0) = 1 & nondigit(x0)) -> error_message(x0) = "invalid literal for int() with base 10: ''")`  
  checks: missing_count_message__check_missing_count_message
- **adjacent_runs_merge**: Encoding the concatenation of two non-empty digit-free strings that share a boundary character is not the concatenation of the two encodings, because the touching run is merged.  
  `forall x0. (forall x1. (((((no_digit(x0) & no_digit(x1)) & x0 != "") & x1 != "") & last(x0) = first(x1)) -> encode(concat(x0, x1)) != concat(encode(x0), encode(x1))))`  
  checks: adjacent_runs_merge__check_adjacent_runs_merge, adjacent_runs_merge__formula
- **decode_examples**: Decoding "3a1b" yields "aaab", decoding "0a3b" yields "bbb", and decoding "003a" yields "aaa".  
  `(decode("3a1b") = "aaab" & decode("0a3b") = "bbb") & decode("003a") = "aaa"`  
  checks: decode_examples__check_decode_examples, decode_examples__formula
- **unicode_digit_poisons_count**: Encoding "²a" produces "1²1a", and decoding that result raises ValueError because the superscript digit is accumulated into the count and int cannot parse it.  
  `encode("²a") = "1²1a" & raises_value_error(encode("²a"))`  
  checks: unicode_digit_poisons_count__check_unicode_digit_poisons_count, unicode_digit_poisons_count__formula

## Contested (1)

- **cli_mode_dispatch**: When run as a script, mode encode writes the encoding of stdin, while any other mode string writes the decoding of stdin and adds no extra newline.  
  `forall x0. (stdout("encode", x0) = encode(x0) & stdout("xyz", x0) = decode(x0))`  
  attack counterexample (cli_mode_dispatch__check_cli_invalid_rle_input): `{"cli_rc":1,"decode_error":"ValueError","input":"aaab","mode":"xyz"}`  
  the formula itself holds: cli_mode_dispatch__formula

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
