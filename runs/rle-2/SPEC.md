# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `181e65fb5b9f10f31c5c9ac746fa3085ec6fe59fec4326efcb47370791e8d7bf` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

Nothing was refuted. Encode and decode leave the empty string unchanged, recover any string with no isdigit character, and match the documented runs for aaab, a, ab, and aabbaa. Digit characters break that round-trip when decode does not raise, including ASCII digit payloads that collapse to empty or drop the digit. Decode ignores a trailing ASCII 9 on a no-digit encoding, treats an all-isdigit string as empty, accepts zero and multi-digit counts, and is not a canonical fixed point of encode. Separate encodings do not always concatenate to the encoding of the concatenation. Decode raises ValueError on some digit-free inputs and on at least one encoding that absorbs a non-ASCII isdigit payload into a later count.

## Corroborated (12)

- **empty_identity**: Encoding or decoding the empty string yields the empty string.  
  `forall x0. (x0 = "" -> (encode(x0) = "" & decode(x0) = ""))`  
  checks: empty_identity__check_empty_identity, empty_identity__formula
- **no_digit_roundtrip**: Any string in which no character satisfies Python str.isdigit is exactly recovered by decoding its encoding.  
  `forall x0. (~has_digit(x0) -> decode(encode(x0)) = x0)`  
  checks: no_digit_roundtrip__check_no_digit_roundtrip, no_digit_roundtrip__formula
- **digit_breaks_roundtrip**: If a string contains a character for which str.isdigit is true and decoding its encoding does not raise, the decoded result differs from the original string.  
  `forall x0. ((has_digit(x0) & ~decode_raises(encode(x0))) -> decode(encode(x0)) != x0)`  
  checks: digit_breaks_roundtrip__formula
- **trailing_digit_ignored**: Appending a trailing ASCII digit 9 to the encoding of a string with no isdigit character does not change what decode returns.  
  `forall x0. (~has_digit(x0) -> decode(concat(encode(x0), "9")) = x0)`  
  checks: trailing_digit_ignored__check_trailing_digit_ignored, trailing_digit_ignored__formula
- **all_digits_decode_empty**: A string whose every character satisfies str.isdigit, including the empty string, decodes to empty and does not raise.  
  `forall x0. (all_digits(x0) -> (~decode_raises(x0) & decode(x0) = ""))`  
  checks: all_digits_decode_empty__check_all_digits_decode_empty, all_digits_decode_empty__formula
- **noncanonical_not_fixed**: Some strings decode without error but are not the canonical encoding of their decoded value, including non-merged runs and leftover digits.  
  `exists x0. (~decode_raises(x0) & encode(decode(x0)) != x0)`  
  checks: noncanonical_not_fixed__check_noncanonical_not_fixed, noncanonical_not_fixed__formula
- **adjacent_runs_merge**: Encoding two strings separately and concatenating those encodings is not always the same as encoding the concatenation, because equal characters across the boundary form one run.  
  `exists x0. (exists x1. encode(concat(x0, x1)) != concat(encode(x0), encode(x1)))`  
  checks: adjacent_runs_merge__check_adjacent_runs_merge, adjacent_runs_merge__formula
- **missing_count_raises**: Decode raises ValueError on some digit-free strings, such as a lone non-digit, because the count is empty when a non-digit is seen.  
  `exists x0. (~has_digit(x0) & decode_raises(x0))`  
  checks: missing_count_raises__check_missing_count_raises, missing_count_raises__formula
- **unicode_digit_can_raise**: There exists an input whose encoding makes decode raise ValueError, because a non-ASCII isdigit payload character is absorbed into a later count that int cannot parse.  
  `exists x0. decode_raises(encode(x0))`  
  checks: unicode_digit_can_raise__check_unicode_digit_can_raise, unicode_digit_can_raise__formula
- **documented_examples**: The runs in aaab, a, ab, and aabbaa encode as 3a1b, 1a, 1a1b, and 2a2b2a, and 3a1b decodes to aaab.  
  `(((encode("aaab") = "3a1b" & decode("3a1b") = "aaab") & encode("a") = "1a") & encode("ab") = "1a1b") & encode("aabbaa") = "2a2b2a"`  
  checks: documented_examples__check_documented_examples, documented_examples__formula
- **zero_and_multidigit_counts**: Decode accepts a zero count and multi-digit counts, so 0a and 00b yield empty, 02a yields aa, and ten a characters encode and decode as 10a.  
  `(((decode("0a") = "" & decode("00b") = "") & decode("02a") = "aa") & encode("aaaaaaaaaa") = "10a") & decode("10a") = "aaaaaaaaaa"`  
  checks: zero_and_multidigit_counts__check_zero_and_multidigit_counts, zero_and_multidigit_counts__formula
- **ascii_digit_payload_lost**: The digit character 1 encodes as 11 and decodes back to empty, and a1 encodes as 1a11 and decodes back to a.  
  `((encode("1") = "11" & decode(encode("1")) = "") & encode("a1") = "1a11") & decode(encode("a1")) = "a"`  
  checks: ascii_digit_payload_lost__check_ascii_digit_payload_lost, ascii_digit_payload_lost__formula

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
