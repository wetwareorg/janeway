# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `5d685a9a88d6f13ce61d35b805a7257db31f9db95bd8ae73f405ec9497c33ffb`

> Summary written by the generator from the results; only the claims below were tested.

roman.py converts integers in 1..3999 to Roman numerals with a greedy subtractive table (to_roman) and parses Roman strings back to ints with a one-character lookahead that subtracts when the next value is strictly larger (from_roman). Documented examples hold: to_roman(1994) is MCMXCIV and from_roman of that string is 1994; every integer from 1 through 3999 round-trips; 1 becomes I, 4 becomes IV, and 3999 becomes MMMCMXCIX. Integers outside 1..3999 raise ValueError with message roman numerals cover 1..3999. from_roman of the empty string returns 0; parsing is case-insensitive (mcmxciv is 1994) and does not enforce canonical form (IIII is 4; illegal IC is 99). As a script, a digit argument 1994 prints MCMXCIV and exits 0, while 4000 exits non-zero. No corroborated claim was refuted.

## Corroborated (12)

- **doc_example_to**: to_roman turns 1994 into the string MCMXCIV.  
  `to_roman(1994) = "MCMXCIV"`
- **doc_example_from**: from_roman turns MCMXCIV into 1994.  
  `from_roman("MCMXCIV") = 1994`
- **roundtrip_in_range**: Every integer from 1 through 3999 survives a to_roman then from_roman round trip.  
  `forall x0. ((x0 > 0 & x0 < 4000) -> from_roman(to_roman(x0)) = x0)`
- **bounds_error**: to_roman raises ValueError with message roman numerals cover 1..3999 for every integer outside 1..3999.  
  `forall x0. ((x0 <= 0 | x0 >= 4000) -> raises_msg(x0, "roman numerals cover 1..3999"))`
- **smallest**: The smallest accepted integer 1 becomes I.  
  `to_roman(1) = "I"`
- **largest**: The largest accepted integer 3999 becomes MMMCMXCIX.  
  `to_roman(3999) = "MMMCMXCIX"`
- **four_is_subtractive**: 4 is encoded with the subtractive pair IV, not four I characters.  
  `to_roman(4) = "IV"`
- **empty_parses_zero**: from_roman of the empty string returns 0 and does not raise.  
  `from_roman("") = 0`
- **case_insensitive**: from_roman accepts lowercase letters and still yields 1994 for mcmxciv.  
  `from_roman("mcmxciv") = 1994`
- **permissive_repeats**: from_roman accepts the non-canonical string IIII and values it as 4, which to_roman would not emit.  
  `from_roman("IIII") = 4 & to_roman(from_roman("IIII")) != "IIII"`
- **permissive_pair**: from_roman subtracts on any strictly larger next symbol, so the illegal pair IC is accepted as 99.  
  `from_roman("IC") = 99`
- **cli_digit_vs_error**: On the command line a digit argument 1994 prints MCMXCIV and exits 0, while 4000 exits non-zero.  
  `(stdout("1994") = "MCMXCIV\n" & exit_status("1994") = 0) & exit_status("4000") != 0`
