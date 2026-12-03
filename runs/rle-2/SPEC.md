# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `6ccc0b9df71593b9d1ab9d3af71130845fca65f26d8498e46bf5e9a1e27b2fdb` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

Nothing was refuted. The encoder is a pure run-length scan: empty stays empty and only empty encodes to empty, a single character becomes a count of 1 plus that character (digits included), non-adjacent runs stay separate, and a long identical run can shrink. The decoder rebuilds text from digit spans as counts, including multi-digit counts, but is permissive: pure digit strings and trailing counts are dropped, leading zeros do not change the integer count, and distinct encodings (canonical vs leading-zero) can yield the same string. Round-trip holds only when the original has no digits; a digit in the text is later read as part of a count, so encode-then-decode need not recover it. A non-digit with no preceding count raises ValueError from int() on an empty literal.

## Corroborated (12)

- **encode_examples**: encode maps the empty string to empty, "aaab" to "3a1b", and "aaba" to "2a1b1a" (non-adjacent runs stay separate).  
  `(encode("") = "" & encode("aaab") = "3a1b") & encode("aaba") = "2a1b1a"`  
  checks: encode_examples__check_encode_examples, encode_examples__formula
- **decode_examples**: decode maps empty to empty, "3a1b" back to "aaab", and a two-digit count "10a" to ten a's.  
  `(decode("") = "" & decode("3a1b") = "aaab") & decode("10a") = "aaaaaaaaaa"`  
  checks: decode_examples__check_decode_examples, decode_examples__formula
- **permissive_decode_examples**: decode drops a pure digit string and a trailing count, and treats a leading-zero count as the same integer, so "12", "0a", and "01a" become "", "", and "a".  
  `(decode("12") = "" & decode("0a") = "") & decode("01a") = "a"`  
  checks: permissive_decode_examples__check_permissive_decode_examples, permissive_decode_examples__formula
- **encode_empty_iff**: encode returns the empty string if and only if its input is empty.  
  `forall x0. (encode(x0) = "" <-> x0 = "")`  
  checks: encode_empty_iff__check_encode_empty_iff, encode_empty_iff__formula
- **singleton_encode**: A one-character string is encoded as the digit 1 followed by that character, including when the character is a digit.  
  `forall x0. (len(x0) = 1 -> encode(x0) = concat("1", x0))`  
  checks: singleton_encode__check_singleton_encode, singleton_encode__formula
- **roundtrip_without_digits**: If the input contains no digit characters, decoding its encoding returns the original string.  
  `forall x0. (~has_digit(x0) -> decode(encode(x0)) = x0)`  
  checks: roundtrip_without_digits__check_roundtrip_unicode_and_runs, roundtrip_without_digits__formula
- **digit_roundtrip_fails**: If the input contains a digit, encoding then decoding need not return the original string, because decode treats that digit as part of a count.  
  `exists x0. (has_digit(x0) & decode(encode(x0)) != x0)`  
  checks: digit_roundtrip_fails__formula
- **all_digits_dropped**: A string of only digit characters decodes to empty, because a trailing count is never flushed.  
  `forall x0. (all_digits(x0) -> decode(x0) = "")`  
  checks: all_digits_dropped__check_all_digits_dropped, all_digits_dropped__formula
- **trailing_digits_ignored**: Appending any all-digit suffix to a finished "1x" token does not change the decode result, which stays a single x.  
  `forall x0. (all_digits(x0) -> decode(concat("1x", x0)) = "x")`  
  checks: trailing_digits_ignored__check_trailing_digits_ignored, trailing_digits_ignored__formula
- **missing_count_raises**: If the first character is not a digit, decode raises ValueError with message invalid literal for int() with base 10: ''.  
  `forall x0. (first_nondigit(x0) -> decode_raises_value_error(x0))`  
  checks: missing_count_raises__check_missing_count_raises, missing_count_raises__formula
- **encode_can_shrink**: A long run can encode to a shorter string than the input, as with three identical characters.  
  `exists x0. len(encode(x0)) < len(x0)`  
  checks: encode_can_shrink__check_encode_can_shrink, encode_can_shrink__formula
- **decode_not_injective**: Distinct strings can decode to the same result, including a canonical count and the same count with a leading zero.  
  `exists x0. (x0 != "1a" & decode(x0) = decode("1a"))`  
  checks: decode_not_injective__check_decode_not_injective, decode_not_injective__formula

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
