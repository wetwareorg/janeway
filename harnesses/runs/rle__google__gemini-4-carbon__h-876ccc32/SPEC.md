# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `f9e05d0ee90937d19b089994ed0fe3928bd576c542601cf1b10fb88703dfd4bb`

> Summary written by the generator from the results; only the claims below were tested.

SRC (rle.py) provides naive run-length `encode` and `decode` functions for Python strings and a CLI wrapper reading `sys.stdin` based on `sys.argv[1]`. `encode` maps the empty string to the empty string, encodes single-character runs as the decimal count concatenated with the character, preserves concatenation across distinct boundary characters, and roundtrips cleanly via `decode` for any string containing no `str.isdigit()` characters. Because `encode` does not escape digits and `decode` accumulates `str.isdigit()` characters before calling `int(n)` on each non-digit character, ASCII-digit-only strings encode to digit-only strings that `decode` silently turns into the empty string, trailing digits at the end of a valid encoded string are silently ignored, strings starting with a non-digit raise `ValueError`, and superscript digits like `'²'` (which satisfy `isdigit()` but fail `int()`) cause `ValueError` in `decode('²a')` and `decode('1²a')`. However, the claim that appending a non-digit character to any valid encoded string raises `ValueError` was refuted, because encoding a string ending in a digit (such as `encode('5') == '15'`) leaves trailing digits that serve as a valid run count for the appended non-digit (`decode('15a') == 'a' * 15`). On the CLI, passing `'encode'` as `sys.argv[1]` writes `encode(stdin)` to stdout with exit status 0, passing any other first argument falls back to running `decode(stdin)`, and passing no arguments exits with status 1 and an `IndexError` traceback on stderr.

## Corroborated (11)

- **roundtrip_non_digit_strings**: Decoding the encoded form of any string that contains no `str.isdigit()` characters returns the original string.  
  `forall x0. ((is_str(x0) & ~has_isdigit_char(x0)) -> decode(encode(x0)) = x0)`
- **encode_single_run**: Encoding a positive repetition of a single character returns the decimal representation of the count concatenated with that character.  
  `forall x0. (forall x1. (((is_char(x0) & is_int(x1)) & x1 >= 1) -> encode(repeat(x0, x1)) = concat(int_to_str(x1), x0)))`
- **encode_disjoint_boundary_concat**: Encoding the concatenation of two non-empty strings whose boundary characters differ equals the concatenation of their individual encodings.  
  `forall x0. (forall x1. (((((is_str(x0) & is_str(x1)) & len(x0) >= 1) & len(x1) >= 1) & last_char(x0) != first_char(x1)) -> encode(concat(x0, x1)) = concat(encode(x0), encode(x1))))`
- **concrete_examples_and_empty**: Encoding and decoding empty strings return empty strings, and concrete examples such as `'aaab'` <-> `'3a1b'` and zero-count `'0a'` -> `''` work as implemented.  
  `(((encode("") = "" & decode("") = "") & encode("aaab") = "3a1b") & decode("3a1b") = "aaab") & decode("0a") = ""`
- **digit_roundtrip_corruption_or_error**: Encoding a string consisting solely of ASCII digits produces a string of only ASCII digits, which `decode` silently turns into the empty string rather than restoring the input.  
  `forall x0. (((is_str(x0) & len(x0) >= 1) & all_ascii_digits(x0)) -> (decode(encode(x0)) = "" & decode(encode(x0)) != x0))`
- **decode_silently_drops_trailing_digits**: Appending any sequence of ASCII digits to the end of a valid encoded string does not change the output of `decode` because trailing digits without a following non-digit are ignored.  
  `forall x0. (forall x1. ((((is_str(x0) & valid_encoded(x0)) & is_str(x1)) & all_ascii_digits(x1)) -> decode(concat(x0, x1)) = decode(x0)))`
- **decode_missing_count_raises_value_error**: Calling `decode` on a string starting with a non-digit character raises `ValueError` because `int("")` fails.  
  `forall x0. (forall x1. (((is_char(x0) & ~char_isdigit(x0)) & is_str(x1)) -> raises_value_error(decode_call(concat(x0, x1)))))`
- **decode_unicode_superscript_digit_error**: Characters like superscript `'²'` satisfy `str.isdigit()` so `encode('²')` produces `'1²'`, and `decode` raises `ValueError` on both `'²a'` and `'1²a'` because `int()` rejects superscript digits.  
  `forall x0. ((is_char(x0) & ~char_isdigit(x0)) -> ((encode("²") = "1²" & raises_value_error(decode_call(concat("²", x0)))) & raises_value_error(decode_call(concat("1²", x0)))))`
- **cli_encode_mode**: When invoked as a script with first argument `'encode'`, the program writes `encode(stdin)` to stdout and exits with status 0.  
  `forall x0. (is_str(x0) -> ((stdout(run_cli(list1("encode"), x0)) = encode(x0) & stderr(run_cli(list1("encode"), x0)) = "") & exit_status(run_cli(list1("encode"), x0)) = 0))`
- **cli_permissive_fallback_to_decode**: When invoked as a script with any first argument other than `'encode'` (even invalid mode names like `'help'`), the program falls back to running `decode(stdin)`.  
  `forall x0. (forall x1. ((((is_str(x0) & x0 != "encode") & is_str(x1)) & valid_encoded(x1)) -> (stdout(run_cli(list1(x0), x1)) = decode(x1) & exit_status(run_cli(list1(x0), x1)) = 0)))`
- **cli_no_args_index_error**: Invoking the script with no command-line arguments exits with status 1 and writes an `IndexError` traceback to stderr.  
  `forall x0. (is_str(x0) -> (exit_status(run_cli(empty_list, x0)) = 1 & contains_substr(stderr(run_cli(empty_list, x0)), "IndexError")))`

## Refuted (1)

- **decode_consecutive_nondigits_raises_value_error**: Calling `decode` on a valid encoded string followed immediately by a non-digit character raises `ValueError` when attempting `int("")` on the uncounted character.  
  `forall x0. (forall x1. ((((is_str(x0) & valid_encoded(x0)) & is_char(x1)) & ~char_isdigit(x1)) -> raises_value_error(decode_call(concat(x0, x1)))))`  
  counterexample (decode_consecutive_nondigits_raises_value_error__encoded_digit_string_followed_by_nondigit): `{"decoded":"aaaaaaaaaaaaaaa","x0":"15","x1":"a"}`
