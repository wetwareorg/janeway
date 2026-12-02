# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `c3e48526a663ddca4db6dac9771ea1cdd837f21f26abb5c47229cee6bd2ddb6f`

> Summary written by the generator from the results; only the claims below were tested.

No claims were corroborated by the critic's attacks. All ten claims remained inconclusive: the critic found no counterexamples but raised objections on several (e.g., the well-formedness claim is undermined when the input itself contains digit characters, and the round-trip claim's definition of 'digit' is ambiguous for unicode). Since no claim survived as corroborated, no assertions can be made about the program's behavior based on this round of verification.

## Inconclusive (10)

- **encode_empty**: Encoding an empty string produces an empty string.
- **decode_empty**: Decoding an empty string produces an empty string.
- **roundtrip_no_digits**: For any string containing no digit characters, decoding the encoding of that string returns the original string.
- **roundtrip_fails_with_digits**: The encode-then-decode round-trip does not preserve strings that contain digit characters.
- **decode_trailing_digit_lost**: Decoding a string that ends with a digit silently discards the final run because no non-digit character triggers its emission.
- **decode_leading_non_digit_throws**: Decoding a non-empty string whose first character is not a digit raises a ValueError because int is called on an empty string.
- **encode_abc**: Encoding a string of all-distinct characters produces a sequence of '1' followed by each character.
- **encode_output_wellformed**: The output of encode is always a well-formed RLE string consisting of one or more digits followed by exactly one non-digit character, repeated.
- **multi_digit_decode**: Decode correctly handles multi-digit run lengths, expanding '10a' to ten copies of 'a'.
- **encode_not_idempotent**: Applying encode twice to a string yields a different result than applying it once, because the digits in the first encoding are themselves re-encoded.
