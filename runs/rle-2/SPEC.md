# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `4105324513964c1e944e86b4417142e869390eb25faf057b544f914f3ed3891b` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

rle.py’s encode and decode are inverses on the empty string and on strings whose characters are not digits: empty stays empty, a non-empty input never encodes to empty, “aaab” becomes “3a1b” and back, and a run of ten a’s is the two-digit count “10” followed by a. Decode treats a digit run as one integer count, so “10a” is ten a’s, a zero count emits nothing, and a trailing digit run such as the “12” in “3a12” is dropped; encoding then decoding the single character “1” therefore collapses to empty. Round-trip is guaranteed only when no character is a digit. The broader claim that any isdigit character merely makes decode(encode(s)) return something other than s was refuted: a non-decimal digit such as “²” followed later by a non-digit makes decode(encode(s)) raise ValueError instead of returning a different string.

## Corroborated (12)

- **encode_empty**: Encoding the empty string yields the empty string.  
  `encode("") = ""`  
  checks: encode_empty__check_encode_empty_direct_and_cli, encode_empty__formula
- **decode_empty**: Decoding the empty string yields the empty string.  
  `decode("") = ""`  
  checks: decode_empty__check_decode_empty_direct_and_cli, decode_empty__formula
- **encode_nonempty_iff**: encode returns the empty string if and only if its input is empty.  
  `forall x0. (encode(x0) = "" <-> x0 = "")`  
  checks: encode_nonempty_iff__check_encode_nonempty_strings, encode_nonempty_iff__check_encode_untyped_empty_sequence, encode_nonempty_iff__formula
- **encode_aaab**: Encoding aaab yields the string 3a1b.  
  `encode("aaab") = "3a1b"`  
  checks: encode_aaab__check_encode_aaab, encode_aaab__formula
- **decode_3a1b**: Decoding 3a1b yields aaab.  
  `decode("3a1b") = "aaab"`  
  checks: decode_3a1b__check_decode_3a1b, decode_3a1b__formula
- **encode_ten_as**: A run of ten a characters encodes as the two-digit count 10 followed by a.  
  `encode("aaaaaaaaaa") = "10a"`  
  checks: encode_ten_as__check_encode_ten_as, encode_ten_as__formula
- **decode_multidigit**: Decoding 10a yields ten a characters.  
  `decode("10a") = "aaaaaaaaaa"`  
  checks: decode_multidigit__check_decode_multidigit, decode_multidigit__formula
- **roundtrip_no_digits**: Decoding the encoding of a string recovers that string whenever none of its characters satisfy isdigit.  
  `forall x0. (~has_digit(x0) -> decode(encode(x0)) = x0)`  
  checks: roundtrip_no_digits__check_roundtrip_special_and_unicode_non_digits, roundtrip_no_digits__formula
- **digit_one_collapses**: Encoding then decoding the single character 1 yields the empty string.  
  `decode(encode("1")) = ""`  
  checks: digit_one_collapses__check_digit_one_collapses, digit_one_collapses__formula
- **trailing_digits_dropped**: Decoding 3a12 yields aaa because the trailing digit run is ignored.  
  `decode("3a12") = "aaa"`  
  checks: trailing_digits_dropped__check_trailing_digits_dropped, trailing_digits_dropped__formula
- **zero_count_emits_nothing**: Decoding 0a yields the empty string.  
  `decode("0a") = ""`  
  checks: zero_count_emits_nothing__check_zero_count_emits_nothing, zero_count_emits_nothing__formula
- **decode_raises_on_nondecimal_digit**: If a string has a character for which isdigit is true and isdecimal is false, and a strictly later character for which isdigit is false, then decode(encode(s)) raises ValueError.  
  `forall x0. (nondec_digit_then_nondigit(x0) -> raises_value_error(decode(encode(x0))))`  
  refines roundtrip_fails_on_digit  
  checks: decode_raises_on_nondecimal_digit__exhaustive_unicode_nondecimal_digits, decode_raises_on_nondecimal_digit__boundary_single_prefix_nondecimal, decode_raises_on_nondecimal_digit__formula

## Refuted (1)

- **roundtrip_fails_on_digit**: If a string contains any isdigit character, decoding its encoding does not return the original string.  
  `forall x0. (has_digit(x0) -> decode(encode(x0)) != x0)`  
  counterexample (roundtrip_fails_on_digit__attack_unicode_isdigit_crash): `{"encoded":"1²1a","exception":"ValueError: invalid literal for int() with base 10: '1²1'","input":"²a"}`  
  refined by decode_raises_on_nondecimal_digit

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
