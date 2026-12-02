# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `5524584644e24f1813c0798d5deea141a75b3ac870553ed33e42f2d20a24f367`

> Summary written by the generator from the results; only the claims below were tested.

The round-trip property fails for inputs that begin with a digit followed by a different character (e.g., encode('1a') yields '111a', and decode('111a') returns a long string of 'a's rather than '1a'), and encoding does not preserve strings containing digits (e.g., encode('a1!') yields '1a111!', which decodes incorrectly). No general correctness properties survived testing.

## Refuted (2)

- **round_trip**: For any input string, decoding an encoded string returns the original.  
  `forall x0. decode(encode(x0)) = x0`  
  counterexample (round_trip__round_trip_digit_start): `{"decoded":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","encoded":"111a","input":"1a"}`
- **non_alnum_round_trip**: Encoding and decoding preserves strings containing non-alphanumeric characters.  
  `forall x0. decode(encode(x0)) = x0`  
  counterexample (non_alnum_round_trip__non_alnum_with_digit): `{"decoded":"a!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!","encoded":"1a111!","input":"a1!"}`

## Unfalsifiable (6)

- **empty_string**: Encoding or decoding an empty string returns an empty string.  
  critic: The claim is a conjunction of two equalities that hold by inspection of the empty-input paths in both functions.
- **single_char**: Encoding and then decoding a single-character string returns that character.  
  critic: For any single character c, encode(c) produces '1'+c and decode('1'+c) reproduces c, so the round-trip always holds.
- **length_bound**: The encoded string is at most twice as long as the input string.  
  critic: Each character in the input contributes at most two characters to the output (e.g., 'a' -> '1a'), so len(encode(s)) <= 2*len(s) always holds.
- **zero_count**: Decoding a run with count zero produces an empty string for that run.  
  critic: decode('0a') multiplies the character 'a' by int('0'), yielding an empty string, matching the claim.
- **example_aaab**: Encoding 'aaab' yields '3a1b' and decoding '3a1b' yields 'aaab'.  
  critic: The encoder and decoder explicitly implement the 'aaab' ↔ '3a1b' example in their docstring and code paths.
- **example_invalid_decode**: Decoding 'a1b' does not return any string.  
  critic: decode('a1b') raises ValueError when attempting int('') on the first non-digit character, so no string is returned.

## Ill-formed (4)

- **decode_all_digits**: Decoding a string composed entirely of digits returns an empty string.  
  `forall d. (forall i. (0 <= i & i < len(d) -> digit(d[i])) -> decode(d) = "")`: unexpected character '['
- **decode_non_digit_start_fails**: Decoding a string that starts with a non-digit does not return any string.  
  `forall t. (len(t) > 0 & ~digit(t[0]) -> ~exists s. decode(t) = s)`: unexpected character '['
- **digit_sequences_contiguous**: In an encoded string, digit characters form contiguous sequences without leading zeros.  
  `forall s. forall i. (i < len(encode(s)) -> (digit(encode(s)[i]) -> (i = 0 | digit(encode(s)[sub(i, 1)]))))`: unexpected character '['
- **script_encode_stdout**: Running the script with 'encode' writes the encoded output to stdout.  
  `forall text. stdout(run(["encode"], text)) = encode(text)`: unexpected character '['
