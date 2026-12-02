# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `85ad2a2472f56113c82f3c4675b3e1903bfd768143d7325da4f41c76b63c19d4` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

rle.py's encode and decode both leave the empty string empty, and encode never collapses a non-empty input to empty. A single character is written as a count of 1 plus that character; "aaab" becomes "3a1b" and decodes back, and ten a's become "10a" and decode back to ten a's. Runs that meet on different characters encode independently (the encoding of the concatenation is the concatenation of the encodings), but two adjacent a's merge into one run rather than staying as two separate encodings. Decode drops a trailing digit run with no following non-digit, and a leading zero in a count does not change how many times the following character is repeated. Encode is not injective, and there is at least one string that does not survive encode-then-decode. Claims that decode(encode(s)) equals s exactly when no character is a digit, that this holds for every string with no isdigit character, and that encode is injective, were refuted.

## Corroborated (11)

- **encode_empty**: Encoding the empty string yields the empty string.  
  `encode("") = ""`  
  checks: encode_empty__check_encode_empty_direct_and_cli, encode_empty__formula
- **decode_empty**: Decoding the empty string yields the empty string.  
  `decode("") = ""`  
  checks: decode_empty__check_decode_empty_direct_and_cli, decode_empty__formula
- **encode_nonempty**: Encoding any non-empty string yields a non-empty string.  
  `forall x0. (x0 != "" -> encode(x0) != "")`  
  checks: encode_nonempty__check_encode_nonempty_strings, encode_nonempty__formula
- **one_char_run**: A one-character string encodes as the digit 1 followed by that character.  
  `forall x0. (len(x0) = 1 -> encode(x0) = concat("1", x0))`  
  checks: one_char_run__check_one_char_run_unicode
- **example_aaab**: The string aaab encodes to 3a1b, and decoding 3a1b returns aaab.  
  `encode("aaab") = "3a1b" & decode("3a1b") = "aaab"`  
  checks: example_aaab__check_example_aaab, example_aaab__formula
- **ten_as**: Ten a characters encode as 10a and that encoding decodes to ten a characters.  
  `encode("aaaaaaaaaa") = "10a" & decode("10a") = "aaaaaaaaaa"`  
  checks: ten_as__check_ten_as, ten_as__formula
- **roundtrip_fails_on_digit**: There exists a string that does not survive encode followed by decode.  
  `exists x0. decode(encode(x0)) != x0`  
  checks: roundtrip_fails_on_digit__check_exists_roundtrip_failure, roundtrip_fails_on_digit__formula
- **split_at_change**: If two non-empty strings meet at different characters, encoding their concatenation equals concatenating their encodings.  
  `forall x0. (forall x1. (((x0 != "" & x1 != "") & last(x0) != first(x1)) -> encode(concat(x0, x1)) = concat(encode(x0), encode(x1))))`  
  checks: split_at_change__check_split_at_change_random_and_digits, split_at_change__formula
- **adjacent_same_merges**: Encoding two adjacent a characters together is not the same as concatenating the encodings of each a.  
  `encode(concat("a", "a")) != concat(encode("a"), encode("a"))`  
  checks: adjacent_same_merges__check_adjacent_same_merges, adjacent_same_merges__formula
- **trailing_digits_dropped**: Decode ignores a trailing digit run that is not followed by a non-digit, and a leading zero in a count does not change the repeated character.  
  `decode("1a2") = "a" & decode("01a") = decode("1a")`  
  checks: trailing_digits_dropped__check_trailing_digits_and_leading_zero, trailing_digits_dropped__formula
- **encode_not_injective**: Encode is not injective: two different strings can encode to the same text.  
  `exists x0. (exists x1. (encode(x0) = encode(x1) & x0 != x1))`  
  refines encode_injective  
  checks: encode_not_injective__search_encode_collision, encode_not_injective__verify_collision_witness_against_crash_mutants, encode_not_injective__formula

## Refuted (3)

- **roundtrip_no_isdigit**: If no character in a string has str.isdigit() true, decoding its encoding returns the original string.  
  `forall x0. (no_isdigit_char(x0) -> decode(encode(x0)) = x0)`  
  counterexample (roundtrip_no_isdigit__check_roundtrip_unicode_non_isdigit): `{"dec":"e","enc":"1e1110","s":"e10"}`  
  refined by roundtrip_iff_no_char_isdigit
- **encode_injective**: Two strings that encode to the same text are the same string.  
  `forall x0. (forall x1. (encode(x0) = encode(x1) -> x0 = x1))`  
  counterexample (encode_injective__attack_injectivity_digit_run_collision): `{"encoded":"111a","x0":"1a","x1_len":111}`  
  counterexample (encode_injective__formula): `{"assignment":["'1a'","'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'"]}`  
  refined by encode_not_injective
- **roundtrip_iff_no_char_isdigit**: A string equals the decoding of its encoding if and only if none of its characters satisfies str.isdigit().  
  `forall x0. (decode(encode(x0)) = x0 <-> no_char_isdigit(x0))`  
  refines roundtrip_no_isdigit  
  counterexample (roundtrip_iff_no_char_isdigit__unicode_isdigit_crash_and_accidental_roundtrip): `{"error":"ValueError: invalid literal for int() with base 10: '1²1'","input":"a²b","no_char_isdigit":false}`

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
