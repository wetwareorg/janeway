# SPEC*

SRC `d58c9d4f714face17e110898a4b37a99b2b63a44c283aa09fdd93db525e98a51` · trace head `0bd13be99869effb70da683940a846fa4419f56095bd7e8d99cb1fa149bc5a3f`

> Summary written by the generator from the results; only the claims below were tested.

The program exits with status 2 and writes nothing to standard output if fewer than two arguments follow the program name or if, with enough arguments, atoi parses the base outside 2–36. It writes the usage message or the base error, respectively, to standard error. A successful run prints one newline-terminated line per number argument, in order, and leaves standard error empty. Zero prints as 0; when the result fits, positive integers use lowercase digits without leading zeroes, and negative integers with representable magnitudes get a leading minus sign. For example, arguments 16 and 255 print ff followed by a newline. A letter appended to a valid plain decimal base does not change the output or exit status, and a sole number argument with no initial decimal conversion prints as zero in an allowed base. A defined call to itoa_base returns the supplied buffer pointer, but converting the minimum int triggers signed overflow if its positive counterpart is not representable. None of the tested claims were refuted.

## Corroborated (11)

- **missing_arguments**: With fewer than two arguments after the program name, the program prints the usage message to standard error without checking the base, writes nothing to standard output, and exits with status 2.  
  `forall x0. (arg_count(x0) < 2 -> ((stderr(x0) = "usage: itoa BASE N...\n" & stdout(x0) = "") & exit_status(x0) = 2))`
- **base_range_error**: With at least two arguments after the program name, if atoi parses the base outside 2–36, the program prints the base error to standard error, writes nothing to standard output, and exits with status 2.  
  `forall x0. (forall x1. (((arg_count(x0) >= 2 & atoi(arg(x0, 1)) = x1) & (x1 < 2 | x1 > 36)) -> ((stderr(x0) = "itoa: base must be 2..36\n" & stdout(x0) = "") & exit_status(x0) = 2)))`
- **ordered_output**: A successful run writes exactly one newline-terminated line per number argument in argument order and leaves standard error empty.  
  `forall x0. (safe_invocation(x0) -> ((((line_count(stdout(x0)) = sub(arg_count(x0), 1) & newline_terminated(stdout(x0))) & stderr(x0) = "") & exit_status(x0) = 0) & (forall x1. ((x1 >= 2 & x1 <= arg_count(x0)) -> line(stdout(x0), sub(x1, 1)) = representation(atoi(arg(x0, x1)), atoi(arg(x0, 1)))))))`
- **zero**: In every allowed base, itoa_base writes zero as the single digit 0 followed by a null terminator.  
  `forall x0. (forall x1. (((x0 >= 2 & x0 <= 36) & writable_buffer_34(x1)) -> written_string(itoa_base(0, x0, x1)) = "0"))`
- **positive_digits**: In an allowed base, a positive integer whose representation fits in the buffer is written without leading zeroes using the digit alphabet 0123456789abcdefghijklmnopqrstuvwxyz.  
  `forall x0. (forall x1. (forall x2. (((((((x0 > 0 & c_int(x0)) & x1 >= 2) & x1 <= 36) & digits_fit_tmp(x0, x1)) & writable_buffer_34(x2)) & len(representation(x0, x1)) < 34) -> written_string(itoa_base(x0, x1, x2)) = unsigned_base_digits(x0, x1, "0123456789abcdefghijklmnopqrstuvwxyz"))))`
- **negative_sign**: In an allowed base, a negative integer with a representable magnitude is written as a minus sign followed by the digits of that magnitude, provided the result fits in the buffer.  
  `forall x0. (forall x1. (forall x2. ((((((((c_int(x0) & x0 < 0) & c_int(sub(0, x0))) & x1 >= 2) & x1 <= 36) & digits_fit_tmp(sub(0, x0), x1)) & writable_buffer_34(x2)) & len(representation(x0, x1)) < 34) -> written_string(itoa_base(x0, x1, x2)) = concat("-", representation(sub(0, x0), x1)))))`
- **returns_buffer**: A defined call to itoa_base returns the exact buffer pointer it received.  
  `forall x0. (forall x1. (forall x2. (defined_conversion(x0, x1, x2) -> itoa_base(x0, x1, x2) = x2)))`
- **trailing_junk_accepted**: Appending a non-digit letter to the plain decimal base argument of a valid invocation leaves its output and exit status unchanged.  
  `forall x0. ((safe_invocation(x0) & plain_decimal(arg(x0, 1))) -> ((stdout(replace_arg(x0, 1, concat(arg(x0, 1), "x"))) = stdout(x0) & stderr(replace_arg(x0, 1, concat(arg(x0, 1), "x"))) = stderr(x0)) & exit_status(replace_arg(x0, 1, concat(arg(x0, 1), "x"))) = 0))`
- **nonnumeric_as_zero**: With an allowed base, a sole number argument for which atoi performs no initial decimal conversion produces 0 followed by a newline rather than an error.  
  `forall x0. (forall x1. (((atoi(x0) >= 2 & atoi(x0) <= 36) & no_initial_decimal_conversion(x1)) -> ((stdout(invocation(x0, x1)) = "0\n" & stderr(invocation(x0, x1)) = "") & exit_status(invocation(x0, x1)) = 0)))`
- **minimum_int_overflow**: If the minimum int has no representable positive counterpart, itoa_base triggers signed overflow when negating it even with an allowed base and an adequate buffer.  
  `forall x0. (forall x1. ((((x0 >= 2 & x0 <= 36) & writable_buffer_34(x1)) & ~c_int(sub(0, int_min))) -> signed_overflow_in_itoa_base(int_min, x0, x1)))`
- **documented_example**: Passing 16 and 255 as the two arguments writes ff followed by a newline to standard output, leaves standard error empty, and exits with status 0.  
  `(stdout(invocation("16", "255")) = "ff\n" & stderr(invocation("16", "255")) = "") & exit_status(invocation("16", "255")) = 0`
