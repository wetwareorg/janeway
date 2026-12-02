# SPEC*

SRC `d58c9d4f714face17e110898a4b37a99b2b63a44c283aa09fdd93db525e98a51` · trace head `d3b85c1ad1cd57d1ded523742b7abeeaa12642f6d89b42bc19363b2293649c09`

> Summary written by the generator from the results; only the claims below were tested.

itoa is a small C command-line tool: ./itoa BASE N... converts each integer argument into base BASE using lowercase digits and prints one result per line. With no arguments, or only a base and no numbers, it writes exactly "usage: itoa BASE N...\n" to stderr, nothing to stdout, and exits 2. For every base from 2 through 36 and every 32-bit int except the most negative one, it exits 0, writes nothing to stderr, and prints the string itoa_base writes followed by a single newline; non-negative values are the lowercase base-b digit string of n ("0" when n is 0, otherwise no leading zero), negatives are a minus sign followed by the digits of the absolute value, and those strings contain no uppercase letter. Two valid numbers produce the first line immediately followed by the second, exit 0. Documented cases print ff, 101, -42, and z (each with a newline) for 255/16, 5/2, -42/10, and 35/36, and the base-16 case exits 0. atoi is permissive: trailing junk is ignored, non-numeric numbers print as 0, a 0x prefix is not hexadecimal, and any base whose atoi value is 0 is rejected with the base-range error and status 2 when a number is present. -2147483648 is not rejected by usage or base checks; conversion still attempts unary negation of that most-negative int. What was refuted: an integer base outside 2..36 is not always rejected, because a decimal wider than 32 bits can survive atoi as a value inside 2..36 and be accepted.

## Corroborated (10)

- **usage_too_few**: Invoking itoa with no arguments, or with only a base and no numbers, writes exactly "usage: itoa BASE N...\n" to stderr, writes nothing to stdout, and exits with status 2.  
  `((exit_noargs = 2 & stderr_noargs = "usage: itoa BASE N...\n") & stdout_noargs = "") & ((exit_onearg = 2 & stderr_onearg = "usage: itoa BASE N...\n") & stdout_onearg = "")`
- **success_prints_itoa**: For every base from 2 through 36 and every 32-bit int n except the most negative one, itoa exits 0, writes nothing to stderr, and prints the string itoa_base writes followed by a single newline.  
  `forall x0. (forall x1. (((x0 >= 2 & x0 <= 36) & (x1 >= -2147483647 & x1 <= 2147483647)) -> ((exit1(x0, x1) = 0 & stderr1(x0, x1) = "") & stdout1(x0, x1) = concat(itoa_base(x1, x0), "\n"))))`
- **nonneg_value_no_lead_zero**: For every base from 2 through 36 and every n from 0 to 2147483647, itoa_base returns the lowercase base-b digit string of n, which is "0" when n is 0 and otherwise has no leading zero.  
  `forall x0. (forall x1. (((x0 >= 2 & x0 <= 36) & (x1 >= 0 & x1 <= 2147483647)) -> (value_in_base(itoa_base(x1, x0), x0) = x1 & ((x1 = 0 & itoa_base(x1, x0) = "0") | (x1 > 0 & ~starts_with(itoa_base(x1, x0), "0"))))))`
- **neg_is_signed_magnitude**: For every base from 2 through 36 and every positive 32-bit int n, the string itoa_base writes for -n is a minus sign followed by the string it writes for n.  
  `forall x0. (forall x1. (((x0 >= 2 & x0 <= 36) & (x1 > 0 & x1 <= 2147483647)) -> itoa_base(neg(x1), x0) = concat("-", itoa_base(x1, x0))))`
- **no_uppercase_digits**: For every in-range base and every 32-bit int other than the most negative one, the string itoa_base writes contains no uppercase letter.  
  `forall x0. (forall x1. (((x0 >= 2 & x0 <= 36) & (x1 >= -2147483647 & x1 <= 2147483647)) -> ~has_upper(itoa_base(x1, x0))))`
- **two_numbers_concat_lines**: With a valid base and two 32-bit integers other than the most negative one, stdout is the first number's line immediately followed by the second number's line, and the exit status is 0.  
  `forall x0. (forall x1. (forall x2. (((x0 >= 2 & x0 <= 36) & ((x1 >= -2147483647 & x1 <= 2147483647) & (x2 >= -2147483647 & x2 <= 2147483647))) -> (stdout2(x0, x1, x2) = concat(stdout1(x0, x1), stdout1(x0, x2)) & exit2(x0, x1, x2) = 0))))`
- **documented_examples**: itoa prints ff for 255 in base 16, 101 for 5 in base 2, -42 for -42 in base 10, and z for 35 in base 36, each followed by a newline, and the base-16 case exits 0.  
  `(((stdout1(16, 255) = "ff\n" & stdout1(2, 5) = "101\n") & stdout1(10, -42) = "-42\n") & stdout1(36, 35) = "z\n") & exit1(16, 255) = 0`
- **atoi_ignores_trailing_junk**: atoi parsing is permissive: a valid base with trailing non-digits is still accepted, a non-numeric number argument is printed as 0, and a 0x prefix is not treated as hexadecimal.  
  `forall x0. ((x0 >= 2 & x0 <= 36) -> ((stdout_str(concat(str(x0), "xyz"), "7") = stdout1(x0, 7) & exit_str(concat(str(x0), "xyz"), "7") = 0) & (stdout_str(str(x0), "foo") = "0\n" & stdout_str(str(x0), "0x10") = "0\n")))`
- **atoi_zero_base_rejected**: Any base argument whose atoi value is 0, including a non-numeric string, is rejected with the base-range error on stderr and exit status 2 when a number argument is also present.  
  `forall x0. (atoi(x0) = 0 -> (exit_str(x0, "1") = 2 & stderr_str(x0, "1") = "itoa: base must be 2..36\n"))`
- **int_min_not_validated**: The argument -2147483648 is not rejected by the usage or base checks for any valid base; itoa still attempts the conversion, which negates that most-negative int with unary minus.  
  `forall x0. ((x0 >= 2 & x0 <= 36) -> (stderr_str(str(x0), "-2147483648") != "itoa: base must be 2..36\n" & stderr_str(str(x0), "-2147483648") != "usage: itoa BASE N...\n"))`

## Refuted (1)

- **bad_base_rejected**: If the base argument is an integer outside 2..36 and at least one number argument is present, itoa writes exactly "itoa: base must be 2..36\n" to stderr, writes nothing to stdout, and exits with status 2.  
  `forall x0. ((x0 < 2 | x0 > 36) -> ((exit1(x0, 0) = 2 & stderr1(x0, 0) = "itoa: base must be 2..36\n") & stdout1(x0, 0) = ""))`  
  counterexample (bad_base_rejected__wide_decimal_base_wraps_into_range): `{"base":"4294967298","code":0,"stderr":"","stdout":"0\n","value":4294967298}`
