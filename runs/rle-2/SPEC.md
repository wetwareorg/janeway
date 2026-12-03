# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `db847f459717a526c0bbb1799226227ed9307f173ea29f7c5fada9b3b18e1590` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

rle.py run-length encodes by writing each maximal run as a decimal count glued to its character, and decodes by reading digit runs (including non-ASCII str.isdigit characters) as repeat counts for the following non-digit. Empty input round-trips; documented runs such as aaab become count-plus-character text; a string with no str.isdigit character round-trips; a non-empty encoding always starts with a digit; a lone ASCII digit encodes to two digits and decodes to empty; zero counts emit nothing, leading zeros do not raise the count, and a count of ten is honored; after a well-formed 1a prefix any all-digit suffix is dropped; a non-empty decode that does not start with a digit raises ValueError on an empty count; some inputs such as ²a encode to a digit run that int() rejects, so decode(encode(s)) raises ValueError; runs of three or more identical characters can encode strictly shorter (aaa becomes 3a). The CLI with mode exactly encode writes encode of stdin text with no added newline; any other mode decodes stdin when that call does not raise; missing argv[1] exits 1 with an IndexError whose message contains list index out of range. Refuted: it is not true that every string containing a str.isdigit character merely fails to round-trip (some crash in decode(encode)), and it is not true that a digit-free encoding is always at least as long as the input.

## Corroborated (11)

- **doc_and_empty**: Encoding the empty string yields the empty string, decoding the empty string yields the empty string, and the documented aaab example plus single-character and two-character runs encode as counts glued to each character.  
  `(((((encode("") = "" & decode("") = "") & encode("aaab") = "3a1b") & decode("3a1b") = "aaab") & encode("a") = "1a") & encode("ab") = "1a1b") & encode("aab") = "2a1b"`  
  checks: doc_and_empty__check_doc_and_empty, doc_and_empty__formula
- **digit_count_edges**: A lone ASCII digit encodes to two digits and decodes back to empty; a superscript two is treated as a digit by decode so it also fails to round-trip; a zero count emits nothing, leading zeros do not increase the count, and a two-digit count of ten is honored.  
  `(((((encode("1") = "11" & decode(encode("1")) = "") & encode("²") = "1²") & decode(encode("²")) = "") & decode("0a1b") = "b") & decode("01a") = "a") & decode("10a") = "aaaaaaaaaa"`  
  checks: digit_count_edges__check_digit_count_edges, digit_count_edges__formula
- **missing_mode_exit**: Running the script with no mode argument exits with status 1 and writes an IndexError whose message contains list index out of range, because sys.argv[1] is read before stdin.  
  `exit_status("missing-mode") = 1 & stderr_contains("missing-mode", "list index out of range")`  
  checks: missing_mode_exit__check_missing_mode_cli, missing_mode_exit__formula
- **lossless_without_isdigit**: If a string contains no character for which str.isdigit() is true, decoding its encoding returns that same string.  
  `forall x0. (~has_digit(x0) -> decode(encode(x0)) = x0)`  
  checks: lossless_without_isdigit__check_lossless_without_isdigit, lossless_without_isdigit__formula
- **encode_nonempty_starts_digit**: Encoding a non-empty string always yields a non-empty string whose first character satisfies str.isdigit(), since every run length is at least 1.  
  `forall x0. (x0 != "" -> (encode(x0) != "" & starts_with_digit(encode(x0))))`  
  checks: encode_nonempty_starts_digit__check_encode_nonempty_starts_digit, encode_nonempty_starts_digit__formula
- **trailing_digits_dropped**: After a well-formed 1a prefix, decode ignores any suffix whose every character satisfies str.isdigit(), including the empty suffix, and returns a single a.  
  `forall x0. (all_digits(x0) -> decode(concat("1a", x0)) = "a")`  
  checks: trailing_digits_dropped__check_trailing_digits_dropped
- **missing_count_raises**: Decode raises ValueError when the input is non-empty and its first character does not satisfy str.isdigit(), because int is called on an empty count.  
  `forall x0. ((x0 != "" & ~starts_with_digit(x0)) -> raises_value_error(x0))`  
  checks: missing_count_raises__check_missing_count_raises
- **cli_encode_exact**: When the script is run with mode encode, stdout is exactly encode of the full stdin bytes decoded as text, with no extra newline added.  
  `forall x0. stdout_for("encode", x0) = encode(x0)`  
  checks: cli_encode_exact__check_cli_encode_universal_newlines_and_modes, cli_encode_exact__formula
- **cli_other_mode_decodes**: When the script is run with a mode other than the exact string encode, including Encode and decode, it decodes stdin whenever that decode call does not raise.  
  `forall x0. (~raises_value_error(x0) -> (stdout_for("Encode", x0) = decode(x0) & stdout_for("decode", x0) = decode(x0)))`  
  checks: cli_other_mode_decodes__check_cli_other_mode_universal_newlines, cli_other_mode_decodes__formula
- **unicode_isdigit_decode_raises**: Some inputs that contain a non-ASCII str.isdigit character, such as "²a", encode to a string whose digit run int() rejects, so decode(encode(s)) raises ValueError instead of returning a string.  
  `exists x0. (x0 = "²a" & decode_raises_value_error(encode(x0)))`  
  refines isdigit_not_lossless  
  checks: unicode_isdigit_decode_raises__check_unicode_superscript_decode, unicode_isdigit_decode_raises__formula
- **long_run_encoding_shorter**: A run of three or more identical characters is written as a decimal count plus one character, so some digit-free strings, such as "aaa", have a strictly shorter encoding.  
  `exists x0. ((x0 = "aaa" & encode(x0) = "3a") & len(encode(x0)) < len(x0))`  
  refines nondigit_encoding_not_shorter  
  checks: long_run_encoding_shorter__check_aaa_and_run_compression, long_run_encoding_shorter__formula

## Refuted (2)

- **isdigit_not_lossless**: If a string contains any character for which str.isdigit() is true, decoding its encoding does not return the original string, because those characters are absorbed into counts.  
  `forall x0. (has_digit(x0) -> decode(encode(x0)) != x0)`  
  counterexample (isdigit_not_lossless__check_unicode_isdigit_crash_and_fixed_point): `{"encoded":"1²1a","exception":"ValueError(\"invalid literal for int() with base 10: '1²1'\")","input":"²a"}`  
  refined by unicode_isdigit_decode_raises
- **nondigit_encoding_not_shorter**: For a string with no str.isdigit() character, the encoding is at least as long as the input, because each character is written with a count of at least one.  
  `forall x0. (~has_digit(x0) -> len(x0) <= len(encode(x0)))`  
  counterexample (nondigit_encoding_not_shorter__check_nondigit_run_compresses): `{"enc":"3a","len_enc":2,"len_x0":3,"x0":"aaa"}`  
  counterexample (nondigit_encoding_not_shorter__formula): `{"assignment":["'aaa'"]}`  
  refined by long_run_encoding_shorter

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
