# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `3200b1c4c5f306a8a46c2bafd8fecf1a71fdcbbf65cc89703f61ac73781b92a9`

> Summary written by the generator from the results; only the claims below were tested.

The encoder writes each maximal run in order as its decimal length followed by the run character: `aaab` becomes `3a1b`, `a` becomes `1a`, and both functions return an empty string on empty input. The decoder turns `3a1b` back into `aaab` and handles ASCII counts with leading zeros or a value of zero when conversion and allocation fit Python’s runtime limits. Strings with no characters recognized by `str.isdigit()` round-trip, but nonempty strings made entirely of such digits round-trip to the empty string. Appending only digits to an input that already decodes successfully does not change its output. An initial non-digit raises a `ValueError` for the empty count, while an initial `²` followed by a non-digit raises a `ValueError` for the count `²`. Under Python’s standard exception hook, a missing mode argument or an initial non-digit in decoding mode produces no stdout and exits with status 1, with an `IndexError` or `ValueError` traceback respectively. The successful CLI dispatch-and-output claim was refuted by the CRLF test: encoding `aa\r\n` emitted `2a1\r1\n`, not the expected `2a1\n`.

## Corroborated (10)

- **encode_maximal_runs**: Encoding writes each maximal run in order as its decimal length followed by the run character.  
  `forall x0. (IsString(x0) -> encode(x0) = render_runs(maximal_runs(x0)))`
- **documented_and_small_inputs**: Encoding `aaab` returns `3a1b`, decoding `3a1b` returns `aaab`, both functions return the empty string on empty input, and encoding `a` returns `1a`.  
  `(((encode("aaab") = "3a1b" & decode("3a1b") = "aaab") & encode("") = "") & decode("") = "") & encode("a") = "1a"`
- **digit_free_round_trip**: Encoding and then decoding a string with no characters recognized by `str.isdigit()` returns the original string.  
  `forall x0. (DigitFreeString(x0) -> decode(encode(x0)) = x0)`
- **decode_count_pairs**: A sequence of pairs consisting of an ASCII decimal count and a character not recognized by `str.isdigit()` decodes to the concatenation of the specified repetitions, including counts with leading zeros or a value of zero, provided the conversions and allocations fit Python’s runtime limits.  
  `forall x0. (FitsRuntimeAsciiCountPairs(x0) -> decode(render_pairs(x0)) = concatenate_repetitions(x0))`
- **trailing_digits_ignored**: Appending a suffix consisting only of characters recognized by `str.isdigit()` to a string that already decodes successfully does not change the decoded output.  
  `forall x0. (forall x1. ((DecodeSucceeds(x0) & AllIsDigit(x1)) -> decode(concat(x0, x1)) = decode(x0)))`
- **digit_only_round_trip_loss**: Encoding and then decoding any nonempty string made entirely of characters recognized by `str.isdigit()` returns the empty string.  
  `forall x0. ((AllIsDigit(x0) & x0 != "") -> decode(encode(x0)) = "")`
- **missing_initial_count**: Decoding a nonempty string that starts with a character not recognized by `str.isdigit()` raises `ValueError` with the message `invalid literal for int() with base 10: ''`.  
  `forall x0. (StartsWithNonDigit(x0) -> (decode_exception_type(x0) = "ValueError" & decode_exception_message(x0) = "invalid literal for int() with base 10: ''"))`
- **superscript_digit_mismatch**: Decoding a string that starts with `²` immediately followed by a character not recognized by `str.isdigit()` raises `ValueError` with the message `invalid literal for int() with base 10: '²'`.  
  `forall x0. (StartsWithSuperscriptTwoThenNonDigit(x0) -> (decode_exception_type(x0) = "ValueError" & decode_exception_message(x0) = "invalid literal for int() with base 10: '²'"))`
- **cli_missing_mode**: Under Python’s standard exception hook, running the script with no mode argument exits with status 1, writes nothing to stdout, and ends its stderr traceback with `IndexError: list index out of range`.  
  `forall x0. ((StandardScriptInvocation(x0) & ~HasMode(x0)) -> ((exit_status(x0) = 1 & stdout(x0) = "") & last_line(stderr(x0)) = "IndexError: list index out of range"))`
- **cli_invalid_initial_character**: Under Python’s standard exception hook, a decoding invocation whose stdin text starts with a character not recognized by `str.isdigit()` exits with status 1, writes nothing to stdout, and ends its stderr traceback with `ValueError: invalid literal for int() with base 10: ''`.  
  `forall x0. ((((StandardScriptInvocation(x0) & HasMode(x0)) & mode(x0) != "encode") & StartsWithNonDigit(stdin_text(x0))) -> ((exit_status(x0) = 1 & stdout(x0) = "") & last_line(stderr(x0)) = "ValueError: invalid literal for int() with base 10: ''"))`

## Refuted (1)

- **cli_dispatch**: For a successful command-line invocation with a mode argument, stdout contains exactly the selected function's result on the text read from stdin, with no added newline; only the exact mode `encode` selects encoding.  
  `forall x0. ((HasMode(x0) & exit_status(x0) = 0) -> ((mode(x0) = "encode" -> stdout(x0) = encode(stdin_text(x0))) & (mode(x0) != "encode" -> stdout(x0) = decode(stdin_text(x0)))))`  
  counterexample (cli_dispatch__cli_exact_mode_and_bytes): `["encode","aa\r\n","2a1\n","b'2a1\\r1\\n'"]`
