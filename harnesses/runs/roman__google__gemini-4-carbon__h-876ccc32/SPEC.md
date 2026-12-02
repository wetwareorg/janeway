# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `fa581f61db668a5858ed6408c008f2ab4d8d7626b05f8e2b329c318b73b880e7`

> Summary written by the generator from the results; only the claims below were tested.

All eleven claims survived testing and none were refuted. roman.py converts integers from 1 through 3999 to non-empty uppercase Roman numeral strings composed of I, V, X, L, C, D, and M (including 1 -> 'I', 1994 -> 'MCMXCIV', and 3999 -> 'MMMCMXCIX') via to_roman(n), round-tripping with from_roman(s) and preserving unit increments across 1..3998. For integers n <= 0 or n >= 4000, to_roman(n) raises ValueError with the exact message 'roman numerals cover 1..3999', whereas floats strictly between 0 and 1 return '' and floats k + r (for integer k in 1..3999 and 0 < r < 1) return to_roman(k). from_roman(s) returns 0 on the empty string, evaluates strings of Roman numeral letters case-insensitively, raises KeyError on any string containing a character whose uppercase form is outside I, V, X, L, C, D, and M, and accepts non-canonical sequences such as 'IIII', 'IC', and 'VX' as well as doubling the value of s + s whenever the last character's value is at least the first character's value. When run as a CLI script, passing no arguments exits 0 with empty stdout, passing a decimal string for n in 1..3999 prints to_roman(n) with a newline and exits 0, passing '0' routes to to_roman(0) and fails with ValueError on stderr, and passing negative integer strings like '-1' fails str.isdigit(), routing to from_roman and failing with KeyError on '-' on stderr.

## Corroborated (11)

- **roundtrip_valid_int**: For every integer n from 1 through 3999, converting n with to_roman and back with from_roman yields n.  
  `forall x0. (((is_int(x0) & x0 >= 1) & x0 <= 3999) -> from_roman(to_roman(x0)) = x0)`
- **to_roman_output_alphabet**: For every integer n from 1 through 3999, to_roman(n) is a non-empty uppercase string made exclusively of the characters I, V, X, L, C, D, and M.  
  `forall x0. (((is_int(x0) & x0 >= 1) & x0 <= 3999) -> (len(to_roman(x0)) >= 1 & only_roman_upper(to_roman(x0))))`
- **documented_and_boundary_examples**: to_roman and from_roman handle the documented 1994 example ('MCMXCIV'), the boundaries 1 ('I') and 3999 ('MMMCMXCIX'), and map the empty string to 0.  
  `(((to_roman(1994) = "MCMXCIV" & from_roman("MCMXCIV") = 1994) & to_roman(1) = "I") & to_roman(3999) = "MMMCMXCIX") & from_roman("") = 0`
- **to_roman_additive_step**: For every integer n from 1 through 3998, from_roman(to_roman(n + 1)) equals from_roman(to_roman(n)) + 1.  
  `forall x0. (((is_int(x0) & x0 >= 1) & x0 <= 3998) -> from_roman(to_roman(add(x0, 1))) = add(from_roman(to_roman(x0)), 1))`
- **to_roman_out_of_range_error**: For any integer n that is at most 0 or at least 4000, to_roman(n) raises ValueError with the exact message 'roman numerals cover 1..3999'.  
  `forall x0. ((is_int(x0) & (x0 <= 0 | x0 >= 4000)) -> raises_error(to_roman(x0), "ValueError", "roman numerals cover 1..3999"))`
- **to_roman_float_weakness**: Because to_roman checks 0 < n < 4000 without verifying isinstance(n, int), any float strictly between 0 and 1 returns the empty string without error, and any float with integer part k in 1..3999 and fractional part strictly between 0 and 1 returns to_roman(k).  
  `forall x0. ((((is_float(x0) & x0 > 0) & x0 < 1) -> to_roman(x0) = "") & (forall x1. (((is_int(x1) & x1 >= 1) & x1 <= 3999) -> to_roman(add(x1, 0.5)) = to_roman(x1))))`
- **from_roman_case_insensitive**: For any string s composed of Roman numeral letters (I, V, X, L, C, D, M in upper or lower case), from_roman(s) equals from_roman(s.upper()) and from_roman(s.lower()).  
  `forall x0. (only_roman_ci(x0) -> (from_roman(x0) = from_roman(upper(x0)) & from_roman(x0) = from_roman(lower(x0))))`
- **from_roman_invalid_char_keyerror**: For any string s containing at least one character whose uppercase form is not in I, V, X, L, C, D, or M, from_roman(s) raises KeyError.  
  `forall x0. ((is_str(x0) & ~only_roman_ci(x0)) -> raises_type(from_roman(x0), "KeyError"))`
- **from_roman_noncanonical_weakness**: from_roman does not validate canonical Roman numeral syntax: repeating any non-empty Roman-letter string s twice doubles its value whenever its last character's value is at least its first character's value, and non-canonical forms like 'IIII', 'IC', and 'VX' are accepted.  
  `((from_roman("IIII") = 4 & from_roman("IC") = 99) & from_roman("VX") = 5) & (forall x0. (((is_int(x0) & x0 >= 1) & x0 <= 3999) -> from_roman(concat("M", to_roman(x0))) = add(1000, x0)))`
- **cli_valid_dispatch**: Running roman.py with no arguments exits with status 0 and empty stdout, while passing a decimal string for n in 1..3999 prints to_roman(n) followed by a newline and exits with status 0.  
  `(exit_status(run_cli(empty_args)) = 0 & stdout(run_cli(empty_args)) = "") & (forall x0. (((is_int(x0) & x0 >= 1) & x0 <= 3999) -> (exit_status(run_cli(single_arg(int_to_str(x0)))) = 0 & stdout(run_cli(single_arg(int_to_str(x0)))) = concat(to_roman(x0), "\n"))))`
- **cli_isdigit_negative_and_zero_weakness**: In the CLI, '0' satisfies str.isdigit() so it routes to to_roman(0) and exits non-zero with ValueError on stderr, whereas any negative integer string like '-1' fails str.isdigit() and routes to from_roman, exiting non-zero with KeyError on '-' on stderr.  
  `(exit_status(run_cli(single_arg("0"))) != 0 & contains(stderr(run_cli(single_arg("0"))), "ValueError: roman numerals cover 1..3999")) & (forall x0. ((is_int(x0) & x0 >= 1) -> (exit_status(run_cli(single_arg(concat("-", int_to_str(x0))))) != 0 & contains(stderr(run_cli(single_arg(concat("-", int_to_str(x0))))), "KeyError"))))`
