# SPEC*

SRC `0cac31005c30317f7460a108662454bb871a9b54ba4d5dd481059c93e9c909ef` · trace head `3a6cd8816fd6fbc27a7d80d33db3d048b56c27678c0e2caa30f1142c49aaf298`

> Summary written by the generator from the results; only the claims below were tested.

No claims were refuted by counterexamples, though the claim regarding decoding strings without preceding digits was dropped as ill-formed. Both `encode` and `decode` map the empty string to the empty string. For any Python string `s`, `encode(s)` returns a string without raising an exception and is empty if and only if `s` is empty; it encodes a single character repeated `k` times (`k > 0`) as the decimal string of `k` followed by that character, and satisfies `encode(a + b) == encode(a) + encode(b)` whenever non-empty `a` and `b` do not share a boundary character. `decode(encode(s))` returns `s` for any string containing no characters satisfying `str.isdigit()`. However, `decode` silently ignores strings composed solely of digit characters (returning the empty string) and maps a zero count followed by a non-digit character to the empty string. Consequently, encoding any non-empty string composed exclusively of digit characters produces an all-digit string that decodes to the empty string rather than the original string, and decoding the encoding of a non-decimal digit character (where `str.isdigit()` is true but `int()` fails, such as `'²'`) followed by a non-digit character raises `ValueError`.

## Corroborated (9)

- **empty_string_roundtrip**: Both encode and decode map the empty string to the empty string.  
  `encode("") = "" & decode("") = ""`
- **roundtrip_for_nondigits**: For any string containing no characters that satisfy str.isdigit(), decoding its encoding returns the original string.  
  `forall x0. ((forall x1. (in_str(x1, x0) -> ~isdigit(x1))) -> decode(encode(x0)) = x0)`
- **encode_single_run**: Encoding a non-empty string consisting of a single character repeated k times produces the decimal string of k followed by that character.  
  `forall x0. (forall x1. ((len(x0) = 1 & x1 >= 1) -> encode(repeat(x0, x1)) = concat(str(x1), x0)))`
- **encode_disjoint_concat**: If string a is non-empty, string b is non-empty, and the last character of a differs from the first character of b, then encode(a + b) equals encode(a) + encode(b).  
  `forall x0. (forall x1. (((len(x0) > 0 & len(x1) > 0) & last_char(x0) != first_char(x1)) -> encode(concat(x0, x1)) = concat(encode(x0), encode(x1))))`
- **decode_drops_trailing_digits**: Decoding a string consisting solely of digit characters silently ignores them and returns the empty string without raising an error.  
  `forall x0. ((forall x1. (in_str(x1, x0) -> isdigit(x1))) -> decode(x0) = "")`
- **roundtrip_fails_on_only_digits**: Encoding any non-empty string composed exclusively of digit characters produces a string of only digits, which decodes to the empty string rather than the original string.  
  `forall x0. ((len(x0) > 0 & (forall x1. (in_str(x1, x0) -> isdigit(x1)))) -> decode(encode(x0)) = "")`
- **decode_zero_count**: Decoding a zero count followed by a non-digit character produces the empty string.  
  `forall x0. ((len(x0) = 1 & ~isdigit(x0)) -> decode(concat("0", x0)) = "")`
- **unicode_superscript_digit_bug**: Decoding the encoding of a non-decimal digit character (such as superscript two '²', where str.isdigit() is true but int() fails) followed by a non-digit character raises ValueError.  
  `forall x0. (forall x1. (((((len(x0) = 1 & isdigit(x0)) & ~isdecimal(x0)) & len(x1) = 1) & ~isdigit(x1)) -> raises_value_error_decode(encode(concat(x0, x1)))))`
- **encode_never_raises_on_str**: For any valid Python string s, encode(s) returns a string without raising an exception, and encode(s) is empty if and only if s is empty.  
  `forall x0. (is_str(x0) -> (is_str(encode(x0)) & (encode(x0) = "" <-> x0 = "")))`

## Ill-formed (1)

- **decode_raises_without_preceding_digit**: Decoding a string that starts with a non-digit character or has two consecutive non-digit characters raises a ValueError.  
  `forall s. ((len(s) > 0 & ~isdigit(char_at(s, 0))) | (exists i. (i >= 0 & i + 1 < len(s) & ~isdigit(char_at(s, i)) & ~isdigit(char_at(s, i + 1))))) -> raises_value_error_decode(s)`: unexpected character '+'
