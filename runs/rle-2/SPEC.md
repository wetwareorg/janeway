# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `e5831b2cb1352db2f88f28fd9201fb8e75363606265a26ca1b682b20152c494e` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

Nothing was refuted. Encode writes each maximal run as a decimal count with no leading zeros plus the run character, matching the documented cases and prefixing any single character with 1; both functions return empty on empty input, and encode-then-decode restores a string only when no character is a digit. Decode accumulates isdigit characters into a count and, on a non-digit, repeats that character that many times, including multi-digit counts such as ten and counts with leading zeros, while a zero count emits nothing and a trailing digit-only suffix is dropped. A digit payload does not round-trip because both the count and the character are consumed as digits. Decode raises ValueError when a non-digit has an empty count (including a leading non-digit or two non-digits in a row) and when a Unicode digit that int rejects, such as superscript two, is used as a count.

## Corroborated (12)

- **doc_examples**: Encoding "aaab" yields "3a1b", encoding "a" yields "1a", and decoding "3a1b" yields "aaab".  
  `(encode("aaab") = "3a1b" & encode("a") = "1a") & decode("3a1b") = "aaab"`  
  checks: doc_examples__check_doc_examples, doc_examples__formula
- **empty_round**: Both encode and decode return the empty string on the empty string.  
  `forall x0. (len(x0) = 0 -> (encode(x0) = "" & decode(x0) = ""))`  
  checks: empty_round__check_empty_round, empty_round__formula
- **single_char_encode**: Encoding any one-character string prefixes that character with the digit 1.  
  `forall x0. (len(x0) = 1 -> encode(x0) = concat("1", x0))`  
  checks: single_char_encode__check_single_char_encode, single_char_encode__formula
- **roundtrip_no_isdigit**: If no character in the string satisfies str.isdigit, decoding its encoding returns the original string.  
  `forall x0. (~has_isdigit(x0) -> decode(encode(x0)) = x0)`  
  checks: roundtrip_no_isdigit__check_roundtrip_no_isdigit, roundtrip_no_isdigit__formula
- **digit_payload_not_roundtrip**: A one-character string that str.isdigit accepts does not survive encode-then-decode; the result is empty because both the count and the payload are consumed as digits.  
  `forall x0. ((len(x0) = 1 & has_isdigit(x0)) -> decode(encode(x0)) = "")`  
  checks: digit_payload_not_roundtrip__check_digit_payload_not_roundtrip, digit_payload_not_roundtrip__formula
- **ten_run_length**: A count of ten is written and read as two digits, so decoding "10" plus one non-digit yields a string of length 10.  
  `forall x0. ((len(x0) = 1 & ~has_isdigit(x0)) -> len(decode(concat("10", x0))) = 10)`  
  checks: ten_run_length__check_ten_run_length, ten_run_length__formula
- **trailing_digits_dropped**: Digits that are never followed by a non-digit are ignored, including a suffix of Unicode digits, so appending only isdigit characters does not change a successful decode.  
  `forall x0. (forall x1. ((all_digits(x1) & decode_succeeds(x0)) -> decode(concat(x0, x1)) = decode(x0)))`  
  checks: trailing_digits_dropped__check_trailing_digits_dropped, trailing_digits_dropped__formula
- **zero_count_emits_nothing**: A count of zero is accepted and contributes no characters for the following non-digit.  
  `forall x0. ((len(x0) = 1 & ~has_isdigit(x0)) -> decode(concat("0", x0)) = "")`  
  checks: zero_count_emits_nothing__check_zero_count_emits_nothing, zero_count_emits_nothing__formula
- **leading_zeros_accepted**: Leading zeros in a count are accepted, so "02" followed by a non-digit repeats that character twice.  
  `forall x0. ((len(x0) = 1 & ~has_isdigit(x0)) -> decode(concat("02", x0)) = concat(x0, x0))`  
  checks: leading_zeros_accepted__check_leading_zeros_accepted, leading_zeros_accepted__formula
- **missing_count_value_error**: If the first character is not a digit, decode raises ValueError with message invalid literal for int() with base 10: ''.  
  `forall x0. ((len(x0) > 0 & ~has_isdigit(head(x0))) -> decode_raises_value_error(x0))`  
  checks: missing_count_value_error__check_missing_count_value_error, missing_count_value_error__formula
- **adjacent_nondigits_raise**: Two non-digits in a row make decode raise ValueError because the second is repeated with an empty count.  
  `forall x0. (forall x1. ((((len(x0) = 1 & len(x1) = 1) & ~has_isdigit(x0)) & ~has_isdigit(x1)) -> decode_raises_value_error(concat(x0, x1))))`  
  checks: adjacent_nondigits_raise__check_adjacent_nondigits_raise, adjacent_nondigits_raise__formula
- **unicode_digit_int_fails**: A superscript two is treated as a digit by str.isdigit but rejected by int, so "²" followed by a non-digit raises ValueError.  
  `forall x0. ((len(x0) = 1 & ~has_isdigit(x0)) -> decode_raises_value_error(concat("²", x0)))`  
  checks: unicode_digit_int_fails__check_unicode_digit_int_fails, unicode_digit_int_fails__formula

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
