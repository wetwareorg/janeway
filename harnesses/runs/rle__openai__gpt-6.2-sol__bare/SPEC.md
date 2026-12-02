# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `6456c544d78c3403f53dc41223f66a72c32c8bf48f66f892c63ffc8ca93582c5`

> Summary written by the generator from the results; only the claims below were tested.

The encoder writes each maximal run in order as its length in ASCII decimal followed by one copy of its character. Both encoding and decoding return an empty string for empty input. Strings with no characters accepted by Python’s str.isdigit round-trip, but not all strings do: encoding and then decoding "7" returns an empty string. The decoder returns an empty string for digit-only input, and appending only digits to an input that decodes successfully leaves its result unchanged. A zero count contributes no copies of the following non-digit character. The decoder raises ValueError if the input starts with a non-digit, and also for "1ab" and "²a". After obtaining the first command-line argument and reading standard input, the script encodes if that argument is exactly "encode" and decodes otherwise. None of the tested claims were refuted.

## Corroborated (12)

- **maximal_runs**: Encoding a string writes its maximal runs in order, each as its length in ASCII decimal followed by one copy of its character.  
  `forall x0. (IsString(x0) -> encode(x0) = render_runs(maximal_runs(x0)))`
- **empty_encoding**: Encoding an empty string returns an empty string.  
  `encode("") = ""`
- **empty_decoding**: Decoding an empty string returns an empty string.  
  `decode("") = ""`
- **nondigit_roundtrip**: Decoding the encoding of a string with no characters accepted by str.isdigit returns the original string.  
  `forall x0. ((IsString(x0) & ~ContainsIsdigitCharacter(x0)) -> decode(encode(x0)) = x0)`
- **digit_only_input**: Decoding a string made entirely of characters accepted by str.isdigit returns an empty string.  
  `forall x0. ((IsString(x0) & AllCharactersIsdigit(x0)) -> decode(x0) = "")`
- **trailing_digits**: Appending a digit-only suffix to a string that decodes successfully leaves the decoded result unchanged.  
  `forall x0. (forall x1. ((((IsString(x0) & IsString(x1)) & DecodeReturns(x0)) & AllCharactersIsdigit(x1)) -> decode(concat(x0, x1)) = decode(x0)))`
- **missing_initial_count**: Decoding a string that starts with a character not accepted by str.isdigit raises ValueError.  
  `forall x0. ((IsString(x0) & StartsWithNonIsdigitCharacter(x0)) -> DecodeRaisesValueError(x0))`
- **missing_later_count**: Decoding "1ab" raises ValueError because there is no count before the b.  
  `DecodeRaisesValueError("1ab")`
- **unparseable_digit**: Decoding "²a" raises ValueError because str.isdigit accepts "²" but int cannot parse it.  
  `DecodeRaisesValueError("²a")`
- **zero_count**: A zero count contributes no copies of the following non-digit character.  
  `forall x0. ((IsCharacter(x0) & ~Isdigit(x0)) -> decode(concat("0", x0)) = "")`
- **digit_roundtrip_failure**: Encoding "7" and then decoding the result produces an empty string.  
  `decode(encode("7")) = ""`
- **cli_mode**: After obtaining the first command-line argument and reading standard input, the script selects encoding if that argument is exactly "encode" and decoding otherwise.  
  `forall x0. (IsString(x0) -> (CliSelectsEncoding(x0) <-> x0 = "encode"))`
