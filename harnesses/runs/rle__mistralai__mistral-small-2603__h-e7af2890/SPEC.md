# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `5776e128efa449a584ce82e7361a8c4cb22362668ec8c6d1d5dd5a0f01921feb`

> Summary written by the generator from the results; only the claims below were tested.

Only the CLI's handling of invalid modes survived scrutiny: when given a mode other than 'encode' or 'decode', the program exits with status 1 and writes an error message to stderr.

## Refuted (5)

- **round_trip**: Decoding an encoded string returns the original string.  
  `forall x0. decode(encode(x0)) = x0`  
  counterexample (round_trip__round_trip_digit_start): `{"decoded":"","encoded":"11","input":"1"}`
- **cli_encode_success**: Running the CLI in encode mode with any input exits with status 0 and writes the encoded string to stdout.  
  `forall x0. ((exit_status("encode", x0) = 0 & stdout("encode", x0) = encode(x0)) & stderr("encode", x0) = "")`  
  counterexample (cli_encode_success__cli_encode_newline): `{"input":"a\\nb","returncode":0,"stderr":"","stdout":"1a1\n1b"}`
- **cli_decode_success**: Running the CLI in decode mode with any input exits with status 0 and writes the decoded string to stdout.  
  `forall x0. ((exit_status("decode", x0) = 0 & stdout("decode", x0) = decode(x0)) & stderr("decode", x0) = "")`  
  counterexample (cli_decode_success__cli_decode_digit_start): `{"input":"1","returncode":0,"stderr":"","stdout":""}`
- **decode_invalid_example**: Decoding the invalid string 'a1' returns an empty string.  
  `decode("a1") = ""`  
  counterexample (decode_invalid_example__decode_a1_crash): `{"exception":"invalid literal for int() with base 10: ''","input":"a1"}`
- **cli_empty_input**: Running the CLI with empty input in either mode exits with status 0 and writes an empty string to stdout.  
  `((exit_status("encode", "") = 0 & stdout("encode", "") = "") & exit_status("decode", "") = 0) & stdout("decode", "") = ""`  
  counterexample (cli_empty_input__cli_decode_empty_crash): `{"input":"","returncode":0,"stderr":"","stdout":""}`

## Unfalsifiable (3)

- **encode_example**: Encoding the string 'aaab' yields the string '3a1b'.  
  critic: The claim is a single concrete example that matches the documented behavior of the encoder.
- **empty_string**: Encoding or decoding an empty string returns an empty string.  
  critic: The empty string is handled correctly by both encoder and decoder.
- **cli_invalid_mode**: Running the CLI with a mode other than 'encode' or 'decode' exits with status 1 and writes an error to stderr.  
  critic: The CLI correctly rejects invalid modes with non-zero exit and error output.

## Ill-formed (4)

- **single_char**: Encoding a single non-digit character yields '1' followed by that character, and decoding it returns the character.  
  `forall c. len(c) = 1 & ('0' > c | c > '9') -> encode(c) = concat("1", c) & decode(concat("1", c)) = c`: unexpected character '\''
- **all_same_chars**: Encoding a string of identical non-digit characters yields a single run with the count and character.  
  `forall s. (forall i. 0 <= i & i < len(s) -> s[i] = s[0]) & ('0' > s[0] | s[0] > '9') -> exists t. (forall i. 0 <= i & i < len(t) -> ('0' <= t[i] & t[i] <= '9')) & encode(s) = concat(t, s[0]) & decode(encode(s)) = s`: unexpected character '['
- **decode_trailing_digits**: Decoding a string followed by digits returns the same result as decoding the string alone.  
  `forall s. forall t. (forall i. 0 <= i & i < len(t) -> ('0' <= t[i] & t[i] <= '9')) -> decode(concat(s, t)) = decode(s)`: unexpected character '\''
- **decode_non_digit_prefix**: Decoding a single non-digit character returns an empty string.  
  `forall c. len(c) = 1 & ('0' > c | c > '9') -> decode(c) = ""`: unexpected character '\''
