# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `ed11f3cc163fbd4d19c9fd05a74705b15e514bb6591a962d1ca5e7a1abe0f43b` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

Nothing was refuted. Encode and decode are inverses only in one direction and only when the source has no digit characters: the empty string is the unique encode of empty and decodes to empty, documented cases such as aaab and ab round-trip through their count-prefixed forms, and a single non-digit character encodes as a leading 1 plus that character (including a leading-zero count that still decodes to it). Every non-empty encoding is at least two characters and starts with a digit. Decode is permissive: a missing leading count raises ValueError, but trailing digits are dropped, a zero or split run is accepted rather than rejected, and some successful decodings are not canonical encodings, so encode after decode need not recover the input. A string that contains a digit can fail the encode-then-decode round trip.

## Corroborated (11)

- **encode_empty_iff**: encode returns the empty string if and only if its input is empty.  
  `forall x0. (encode(x0) = "" <-> x0 = "")`  
  checks: encode_empty_iff__encode_empty_input, encode_empty_iff__encode_nonempty_inputs, encode_empty_iff__formula
- **decode_empty**: decode of the empty string is the empty string and does not raise.  
  `decode("") = ""`  
  checks: decode_empty__decode_empty_str, decode_empty__formula
- **doc_examples**: encode("aaab") is "3a1b", decode of that is "aaab", and encode("ab") is "1a1b".  
  `(encode("aaab") = "3a1b" & decode("3a1b") = "aaab") & encode("ab") = "1a1b"`  
  checks: doc_examples__doc_examples_exact, doc_examples__formula
- **roundtrip_without_digits**: If no character in s has str.isdigit true, decode(encode(s)) equals s.  
  `forall x0. (~has_digit(x0) -> decode(encode(x0)) = x0)`  
  checks: roundtrip_without_digits__roundtrip_nondigit_strings, roundtrip_without_digits__formula
- **single_nondigit_char**: A one-character string whose character is not a digit encodes as the character "1" concatenated with that character, and a leading zero count drops it while "01" plus that character decodes to it.  
  `forall x0. ((one_char(x0) & ~digit_char(x0)) -> ((encode(x0) = concat("1", x0) & decode(concat("0", x0)) = "") & decode(concat("01", x0)) = x0))`  
  checks: single_nondigit_char__single_nondigit_char_cases, single_nondigit_char__formula
- **trailing_digits_ignored**: If decode(s) succeeds, appending a (possibly empty) all-digit string does not change the decoded result; trailing digits are discarded.  
  `forall x0. (forall x1. ((decode_ok(x0) & all_digits(x1)) -> decode(concat(x0, x1)) = decode(x0)))`  
  checks: trailing_digits_ignored__formula
- **missing_count_raises**: If s is non-empty and its first character is not a digit, decode raises ValueError.  
  `forall x0. (first_nondigit(x0) -> decode_fails(x0))`  
  checks: missing_count_raises__missing_count_raises_value_error, missing_count_raises__formula
- **digit_breaks_roundtrip**: There exists a string containing a digit character for which decode(encode(s)) is not s.  
  `exists x0. (has_digit(x0) & decode(encode(x0)) != x0)`  
  checks: digit_breaks_roundtrip__formula
- **not_left_inverse**: decode is permissive: some successfully decoded string is not a canonical encoding, so encode(decode(s)) differs from s.  
  `exists x0. (decode_ok(x0) & encode(decode(x0)) != x0)`  
  checks: not_left_inverse__non_canonical_decode_witness, not_left_inverse__formula
- **nonempty_encode_min_len**: Every non-empty string encodes to a string of length at least 2 whose first character is a digit.  
  `forall x0. (x0 != "" -> (len(encode(x0)) >= 2 & first_digit(encode(x0))))`  
  checks: nonempty_encode_min_len__nonempty_encode_len_and_digit, nonempty_encode_min_len__formula
- **zero_and_split_runs**: decode("2a3") ignores the trailing count and returns "aa", and decode("2a2a") returns four a's rather than rejecting a non-canonical split.  
  `decode("2a3") = "aa" & decode("2a2a") = "aaaa"`  
  checks: zero_and_split_runs__decode_trailing_and_split_runs, zero_and_split_runs__formula

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
