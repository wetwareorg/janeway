# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `294f3bb487dc3f2bbbcbbd05bdb5f90290f0797418cc41008e43b8f7936e57c7` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

The program run-length encodes by writing each maximal run as a decimal count plus the character, and decodes by treating digit characters as a count that is applied when a non-digit appears. Digit-free strings round-trip; a one-character input becomes the digit 1 plus that character, and the usual examples (aaab, a, 3a1b) match. Decode is permissive: a leading 01 still emits the following character, a zero count emits nothing, and leftover trailing digits after a canonical digit-free encoding are dropped. A non-empty digit-free payload raises ValueError because the count string is empty. As a script, mode encode writes the encoding and exits 0; any other supplied mode decodes (an all-digit stdin therefore writes nothing and exits 0, while non-empty digit-free stdin exits 1); omitting the mode exits 1. The claim that every string containing a str.isdigit character fails to round-trip by returning a different string was refuted: some Unicode digits make decode raise ValueError instead.

## Corroborated (11)

- **roundtrip_no_digits**: Decoding the encoding of a string that contains no str.isdigit character returns that string.  
  `forall x0. (~has_digit(x0) -> decode(encode(x0)) = x0)`  
  checks: roundtrip_no_digits__check_roundtrip_no_digits, roundtrip_no_digits__formula
- **trailing_digits_ignored**: Extra trailing digit characters after a canonical encoding of a digit-free string are ignored by decode.  
  `forall x0. (forall x1. ((~has_digit(x0) & all_digits(x1)) -> decode(concat(encode(x0), x1)) = x0))`  
  checks: trailing_digits_ignored__check_trailing_digits_ignored, trailing_digits_ignored__formula
- **missing_count_value_error**: Decoding a non-empty string with no digit characters raises ValueError with message invalid literal for int() with base 10: ''.  
  `forall x0. ((x0 != "" & ~has_digit(x0)) -> error_message(x0) = "invalid literal for int() with base 10: ''")`  
  checks: missing_count_value_error__check_missing_count_value_error, missing_count_value_error__formula
- **single_char_encode**: Encoding a one-character string yields the character 1 followed by that character.  
  `forall x0. (len(x0) = 1 -> encode(x0) = concat("1", x0))`  
  checks: single_char_encode__check_single_char_encode, single_char_encode__formula
- **leading_zero_permissive**: A length-1 non-digit prefixed by 01 decodes to that character even though encode does not produce that form.  
  `forall x0. ((len(x0) = 1 & ~is_digit(x0)) -> (decode(concat("01", x0)) = x0 & encode(x0) != concat("01", x0)))`  
  checks: leading_zero_permissive__check_leading_zero_permissive
- **zero_count_emits_nothing**: A count of zero before a single non-digit character decodes to the empty string.  
  `forall x0. ((len(x0) = 1 & ~is_digit(x0)) -> decode(concat("0", x0)) = "")`  
  checks: zero_count_emits_nothing__check_zero_count_emits_nothing, zero_count_emits_nothing__formula
- **documented_examples**: Encoding aaab yields 3a1b, encoding a yields 1a, and decoding 3a1b yields aaab.  
  `(encode("aaab") = "3a1b" & encode("a") = "1a") & decode("3a1b") = "aaab"`  
  checks: documented_examples__check_documented_examples, documented_examples__formula
- **cli_encode**: When argv supplies a mode and that mode is exactly encode, the program writes the encoding of stdin and exits 0.  
  `forall x0. ((has_mode(x0) & mode(x0) = "encode") -> (stdout(x0) = encode(text(x0)) & exit_status(x0) = 0))`  
  checks: cli_encode__check_cli_encode_newlines_and_extra_args, cli_encode__formula
- **cli_other_mode_decodes**: Any supplied mode other than encode decodes stdin, so an all-digit payload writes nothing and exits 0.  
  `forall x0. (((has_mode(x0) & mode(x0) != "encode") & all_digits(text(x0))) -> (stdout(x0) = "" & exit_status(x0) = 0))`  
  checks: cli_other_mode_decodes__check_cli_other_mode_decodes, cli_other_mode_decodes__formula
- **cli_bad_decode_exits_1**: A supplied mode other than encode on non-empty digit-free stdin exits with status 1.  
  `forall x0. ((((has_mode(x0) & mode(x0) != "encode") & text(x0) != "") & ~has_digit(text(x0))) -> exit_status(x0) = 1)`  
  checks: cli_bad_decode_exits_1__check_cli_bad_decode_exits_1, cli_bad_decode_exits_1__formula
- **cli_no_mode_exits_1**: Running the program with no mode argument exits with status 1.  
  `forall x0. (~has_mode(x0) -> exit_status(x0) = 1)`  
  checks: cli_no_mode_exits_1__check_cli_no_mode_exits_1, cli_no_mode_exits_1__formula

## Contested (1)

- **digits_break_roundtrip**: If a string contains any str.isdigit character, decoding its encoding does not return the original string.  
  `forall x0. (has_digit(x0) -> decode(encode(x0)) != x0)`  
  attack counterexample (digits_break_roundtrip__check_digits_unicode_and_fixed_points): `{"error":"ValueError(\"invalid literal for int() with base 10: '1²1'\")","x":"²a"}`  
  the formula itself holds: digits_break_roundtrip__formula

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
