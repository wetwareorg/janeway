# SPEC*

SRC `d58c9d4f714face17e110898a4b37a99b2b63a44c283aa09fdd93db525e98a51` · trace head `248986ec55e7050b0b1795e92d3a8bbe9c5e485636c1920ae2e29893a41369ee`

> Summary written by the generator from the results; only the claims below were tested.

With fewer than two arguments after the program name, the program prints a usage message to stderr and returns 2 without parsing the base. With enough arguments, it prints a base error to stderr and returns 2 if the parsed base is outside 2–36. The arguments "16junk" and "255junk" produce "ff" followed by a newline if stdout writes succeed. For bases 2–36 and integers whose magnitude fits in int, the conversion helper writes a null-terminated lowercase representation into a separate, sufficiently large writable buffer, using a leading minus sign only for negative values and a single digit "0" for zero. Whenever the helper returns normally with defined behavior, it returns the supplied buffer pointer. If INT_MIN has no representable positive counterpart, the helper's negation of INT_MIN has undefined behavior. If main completes the conversion loop, it returns 0 even if puts reported an error. None of the tested claims were refuted.

## Corroborated (8)

- **missing_operands**: With fewer than two arguments after the program name, main prints the usage message to stderr and returns 2 before parsing the base.  
  `forall x0. (argc(x0) < 3 -> ((status(x0) = 2 & stderr_text(x0) = "usage: itoa BASE N...\n") & ~parses_base(x0)))`
- **invalid_base**: With enough arguments, if the base parses to a value outside 2–36, main prints the base error to stderr and returns 2.  
  `forall x0. (((argc(x0) >= 3 & atoi_defined(arg(x0, 1))) & (atoi(arg(x0, 1)) < 2 | atoi(arg(x0, 1)) > 36)) -> (status(x0) = 2 & stderr_text(x0) = "itoa: base must be 2..36\n"))`
- **atoi_prefix**: A base argument of "16junk" and a single integer argument of "255junk" produce "ff" followed by a newline if stdout writes succeed.  
  `forall x0. ((((argc(x0) = 3 & arg(x0, 1) = "16junk") & arg(x0, 2) = "255junk") & stdout_writes_succeed(x0)) -> stdout_text(x0) = "ff\n")`
- **conversion_text**: For bases 2–36, an integer whose magnitude fits in int, and a separate writable buffer large enough for the result, the helper writes the canonical lowercase representation with a leading minus sign only for negative values and a terminating null byte.  
  `forall x0. (forall x1. (forall x2. (((((int_value(x0) & magnitude_fits_int(x0)) & x1 >= 2) & x1 <= 36) & adequate_separate_buffer(x2, x0, x1)) -> written_bytes(x0, x1, x2) = nul_terminated(canonical_lowercase(x0, x1)))))`
- **returns_buffer**: Whenever the conversion helper returns normally with defined behavior, it returns the buffer pointer supplied by the caller.  
  `forall x0. (forall x1. (forall x2. (defined_normal_return(x0, x1, x2) -> itoa_base(x0, x1, x2) = x2)))`
- **zero_digit**: In every base from 2 through 36, the helper writes zero as the single digit "0" followed by a null byte when the destination buffer is valid.  
  `forall x0. (forall x1. ((((int_value(x0) & x0 >= 2) & x0 <= 36) & adequate_separate_buffer(x1, 0, x0)) -> written_bytes(0, x0, x1) = nul_terminated("0")))`
- **minimum_negation**: If INT_MIN has no representable positive counterpart, passing it to the helper causes undefined behavior at the negation.  
  `~magnitude_fits_int(INT_MIN) -> (forall x0. (forall x1. undefined_at_negation(INT_MIN, x0, x1)))`
- **unchecked_output**: If main reaches the end of its conversion loop, it returns 0 even if a puts call reported an error.  
  `forall x0. (reaches_conversion_loop_end(x0) -> status(x0) = 0)`
