# SPEC*

SRC `e009467427631cddb188e0d79f9d8361713866510a53a06f1b7324f56c68d79e` · trace head `625a279ab8aea5547f9b9bbe81822c5dffd5834217ec1a24806d3062ad126ecd`

> Summary written by the generator from the results; only the claims below were tested.

No claims were refuted. The encoder greedily converts integers from 1 through 3999 to Roman numerals that decode back to the original integers. It rejects integers outside that range with ValueError, but floats strictly between zero and one produce an empty string. The decoder accepts either case for the seven ASCII Roman numeral letters, subtracts a letter’s value only when the next letter has a larger value, and accepts empty, noncanonical, and repeated-letter inputs without enforcing the encoder’s maximum. Other ASCII characters raise KeyError. With no arguments, the script exits successfully without output. When all conversions succeed, it prints one result per argument in order, using isdigit to select integer parsing and encoding rather than Roman decoding. If the first argument is digit-only and parses as an out-of-range integer, the script exits with status 1, prints nothing to standard output, and reports the range error without processing later arguments.

## Corroborated (12)

- **greedy_encoding**: For each integer from 1 through 3999, to_roman visits the table entries in descending value order and emits as many copies of each entry as fit in the remaining value.  
  `forall x0. (((Integer(x0) & x0 >= 1) & x0 <= 3999) -> to_roman(x0) = greedy_roman(x0))`
- **encoding_range_error**: For every integer outside 1 through 3999, to_roman raises ValueError with the message 'roman numerals cover 1..3999'.  
  `forall x0. ((Integer(x0) & (x0 < 1 | x0 > 3999)) -> ToRomanRaises(x0, "ValueError", "roman numerals cover 1..3999"))`
- **documented_and_boundary_examples**: The integer 1994 encodes as MCMXCIV and decodes back to 1994, the integer 1 encodes as I, and the empty string decodes to zero.  
  `((to_roman(1994) = "MCMXCIV" & from_roman("MCMXCIV") = 1994) & to_roman(1) = "I") & from_roman("") = 0`
- **integer_round_trip**: Every integer from 1 through 3999 decodes back to itself after encoding.  
  `forall x0. (((Integer(x0) & x0 >= 1) & x0 <= 3999) -> from_roman(to_roman(x0)) = x0)`
- **adjacent_subtraction**: For strings containing only the seven ASCII Roman numeral letters in either case, from_roman sums the letter values, negating each value whose immediate successor is larger.  
  `forall x0. (AsciiRomanString(x0) -> from_roman(x0) = adjacent_subtractive_sum(upper(x0)))`
- **unchecked_repetition**: Any positive number of consecutive uppercase I characters decodes to that number, even above 3999.  
  `forall x0. ((Integer(x0) & x0 > 0) -> from_roman(repeat("I", x0)) = x0)`
- **noncanonical_and_negative**: The decoder accepts the noncanonical forms IL, IIV, and MCMCM and returns 49, 5, and 2800, respectively.  
  `(from_roman("IL") = 49 & from_roman("IIV") = 5) & from_roman("MCMCM") = 2800`
- **invalid_ascii_character**: An ASCII string containing any character other than the seven Roman numeral letters in either case causes from_roman to raise KeyError.  
  `forall x0. ((AsciiString(x0) & ~AsciiRomanString(x0)) -> FromRomanRaisesType(x0, "KeyError"))`
- **fractional_inputs**: A float strictly between zero and one passes the encoder’s range check and produces an empty string.  
  `forall x0. (((Float(x0) & x0 > 0) & x0 < 1) -> to_roman(x0) = "")`
- **cli_no_arguments**: With no user arguments, the script exits with status 0 and writes nothing to standard output or standard error.  
  `forall x0. (NoUserArguments(x0) -> ((exit_status(x0) = 0 & stdout(x0) = "") & stderr(x0) = ""))`
- **cli_successful_dispatch**: When all conversions succeed, the script prints one result per argument in order, parsing and encoding arguments that pass isdigit and decoding all other arguments as Roman numerals.  
  `forall x0. (AllArgumentConversionsSucceed(x0) -> ((stdout(x0) = dispatch_lines(x0) & stderr(x0) = "") & exit_status(x0) = 0))`
- **cli_out_of_range_stops**: If the first argument passes isdigit and parses as an integer outside 1 through 3999, the script writes nothing to standard output, exits with status 1, and ends its traceback with 'ValueError: roman numerals cover 1..3999' without processing later arguments.  
  `forall x0. (forall x1. ((FirstDigitArgumentParsesAs(x0, x1) & (x1 < 1 | x1 > 3999)) -> ((stdout(x0) = "" & exit_status(x0) = 1) & last_line(stderr(x0)) = "ValueError: roman numerals cover 1..3999")))`
