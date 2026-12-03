# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `8feac92f816b79e013b0d92987d3519b5f0be8a7b3b75db8c1b9647d267de33b` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

encode and decode agree on the documented letter runs (empty stays empty, a becomes 1a, ab becomes 1a1b, aaab becomes 3a1b and back), encode is empty only for the empty input, and re-encoding a non-empty encoding is not a no-op (encode(encode("a")) is 111a). decode reads a decimal count, including multi-digit counts such as 10a, emits nothing for a zero count or a bare digit string, and raises ValueError with message "invalid literal for int() with base 10: ''" when a non-digit appears with no count, as in "a" or "2ab". A digit run does not round-trip: encode("111") is "31" and decode("31") is empty. As a script, mode encode writes the encoding of stdin; other modes call decode and therefore fail the same way on inputs such as "a". Claims that every string, every digit-free string, or Unicode digits round-trip, that a leading 0 or a trailing 9 can be added to an encoding without changing the decode, and that every non-encode argv mode successfully writes a decode of stdin, were refuted.

## Corroborated (9)

- **encode_examples**: encode maps the empty string to empty, a single a to 1a, ab to 1a1b, and aaab to 3a1b.  
  `((encode("") = "" & encode("a") = "1a") & encode("ab") = "1a1b") & encode("aaab") = "3a1b"`  
  checks: encode_examples__check_encode_examples, encode_examples__formula
- **decode_examples**: decode maps empty to empty, 1a to a, and 3a1b to aaab.  
  `(decode("") = "" & decode("1a") = "a") & decode("3a1b") = "aaab"`  
  checks: decode_examples__check_decode_examples, decode_examples__formula
- **encode_empty_iff**: encode returns the empty string exactly when its input is empty.  
  `forall x0. (encode(x0) = "" <-> x0 = "")`  
  checks: encode_empty_iff__check_encode_empty_iff, encode_empty_iff__formula
- **multi_digit_count**: decode treats a multi-digit count as a decimal integer, so 10a is ten a characters.  
  `decode("10a") = "aaaaaaaaaa"`  
  checks: multi_digit_count__check_multi_digit_count, multi_digit_count__formula
- **zero_count_erases**: A count of zero emits nothing, so 0a and a bare digit string both decode to empty.  
  `(decode("0a") = "" & decode("5") = "") & decode("00a") = ""`  
  checks: zero_count_erases__check_zero_count_erases, zero_count_erases__formula
- **encode_not_idempotent**: Encoding an already encoded non-empty string is not a no-op; encode(encode("a")) is 111a.  
  `encode(encode("a")) = "111a" & encode(encode("a")) != encode("a")`  
  checks: encode_not_idempotent__check_encode_not_idempotent, encode_not_idempotent__formula
- **missing_count_raises**: decode raises ValueError with message "invalid literal for int() with base 10: ''" when a non-digit appears before any count, as in "a" or "2ab".  
  `raises_value_error(decode("a")) & raises_value_error(decode("2ab"))`  
  checks: missing_count_raises__check_missing_count_raises, missing_count_raises__formula
- **digit_run_does_not_roundtrip**: Encoding 111 yields 31, but decoding 31 yields the empty string because every character is a digit and nothing is flushed.  
  `encode("111") = "31" & decode("31") = ""`  
  refines digit_char_roundtrip  
  checks: digit_run_does_not_roundtrip__check_111_and_31, digit_run_does_not_roundtrip__formula
- **cli_encode_uses_stdin**: In script mode, argv mode encode writes the encoding of stdin; other modes call decode and therefore do not match decode on inputs such as a, which raise ValueError.  
  `forall x0. stdout(cli("encode", x0)) = encode(x0)`  
  refines cli_non_encode_decodes  
  checks: cli_encode_uses_stdin__cli_carriage_return_and_random, cli_encode_uses_stdin__formula

## Refuted (8)

- **roundtrip**: Decoding the encoding of any string returns that string.  
  `forall x0. decode(encode(x0)) = x0`  
  counterexample (roundtrip__roundtrip_digits_and_random): `{"decoded":"","encoded":"11","input":"1"}`  
  counterexample (roundtrip__formula): `{"assignment":["'1'"]}`  
  refined by roundtrip_without_digits
- **digit_char_roundtrip**: A run of digit characters is encoded with a count and still round-trips, as with 111 becoming 31.  
  `encode("111") = "31" & decode("31") = "111"`  
  counterexample (digit_char_roundtrip__check_digit_char_roundtrip): `{"decode_31":"","encode_111":"31"}`  
  counterexample (digit_char_roundtrip__formula): `{"assignment":[]}`  
  refined by digit_run_does_not_roundtrip
- **leading_zero_on_encoding**: Prefixing a single 0 onto a well-formed encoding still decodes to the original string because int accepts leading zeros.  
  `forall x0. decode(concat("0", encode(x0))) = x0`  
  counterexample (leading_zero_on_encoding__check_leading_zero_on_encoding): `{"encoded":"11","got":"","input":"1"}`  
  counterexample (leading_zero_on_encoding__formula): `{"assignment":["'0'"]}`  
  refined by leading_zero_if_no_digits
- **trailing_digits_ignored**: Digits left over at the end of a decode input are ignored, so appending 9 to an encoding does not change the decoded string.  
  `forall x0. decode(concat(encode(x0), "9")) = x0`  
  counterexample (trailing_digits_ignored__check_trailing_digits_ignored): `{"encoded_plus_9":"119","got":"","input":"1"}`  
  counterexample (trailing_digits_ignored__formula): `{"assignment":["'9'"]}`  
  refined by trailing_digit_if_no_digits
- **cli_non_encode_decodes**: When run as a script, argv mode "encode" writes the encoding of stdin, and every other mode string writes the decoding of stdin.  
  `forall x0. ((stdout(cli("encode", x0)) = encode(x0) & stdout(cli("decode", x0)) = decode(x0)) & stdout(cli("other", x0)) = decode(x0))`  
  counterexample (cli_non_encode_decodes__formula): `{"assignment":["'a'"]}`  
  refined by cli_encode_uses_stdin
- **roundtrip_without_digits**: Decoding an encoding returns the original string exactly when no character in it is a digit, because a digit payload is swallowed as part of a count.  
  `forall x0. (~contains_digit(x0) -> decode(encode(x0)) = x0)`  
  refines roundtrip  
  counterexample (roundtrip_without_digits__roundtrip_unicode_and_random): `{"got":"","input":"²"}`  
  counterexample (roundtrip_without_digits__formula): `{"assignment":["'²'"]}`
- **leading_zero_if_no_digits**: Prefixing 0 onto an encoding still decodes to the original string when that string contains no digits, since int accepts the leading zero and a trailing count is not flushed only when the payload is a digit.  
  `forall x0. (~contains_digit(x0) -> decode(concat("0", encode(x0))) = x0)`  
  refines leading_zero_on_encoding  
  counterexample (leading_zero_if_no_digits__leading_zero_boundaries_and_unicode): `{"got":"","input":"²"}`  
  counterexample (leading_zero_if_no_digits__formula): `{"assignment":["'²'"]}`
- **trailing_digit_if_no_digits**: Appending 9 to an encoding does not change the decoded result when the original string contains no digits, because a leftover count with no following non-digit is ignored.  
  `forall x0. (~contains_digit(x0) -> decode(concat(encode(x0), "9")) = x0)`  
  refines trailing_digits_ignored  
  counterexample (trailing_digit_if_no_digits__trailing_nine_boundaries_and_unicode): `{"got":"","input":"²"}`  
  counterexample (trailing_digit_if_no_digits__formula): `{"assignment":["'²'"]}`

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
