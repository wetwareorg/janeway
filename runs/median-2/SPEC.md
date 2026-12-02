# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `31bf86941e7cea3c9d9ccf6242c2648647d8c196ec7dd772100760140b532ddb` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

median.c treats empty or whitespace-only stdin, and input with no integers at all, as failure: it writes the exact no-input line to stderr, writes nothing to stdout, and exits 1. Once at least one integer is scanned it exits 0 with a quiet stderr, including when a later non-integer token stops the scan. For a positive odd count of integers in [-1000000000, 1000000000] it prints the middle value of the ascending sort plus a newline; for a positive even count in that range it prints the toward-zero truncating quotient of the two central sorted values plus a newline, and does not round halves away from zero (1 2 yields 1; -1 0 yields 0). The concrete cases 1 3 2, 1 2 3 4, -5 -1, and -3 -2 print 2, 2, -3, and -2. Leading zeros and a leading plus are accepted; a comma stops the scan so only the integer before it is used; wholly non-numeric text is the no-input error. Nothing in the attack set was refuted; order-invariance of the same multiset and equality of a partial scan to the median of only the integers read before junk were inconclusive and are not asserted.

## Corroborated (9)

- **no_integers**: If scanf reads no integers, the program writes exactly "median: no input" plus a newline to stderr, writes nothing to stdout, and exits 1.  
  `forall x0. (int_count(x0) = 0 -> ((exit_status(x0) = 1 & stderr(x0) = "median: no input\n") & stdout(x0) = ""))`  
  checks: no_integers__check_no_integers, no_integers__formula
- **success_quiet**: If at least one integer is read, the program exits 0 and writes nothing to stderr.  
  `forall x0. (int_count(x0) > 0 -> (exit_status(x0) = 0 & stderr(x0) = ""))`  
  checks: success_quiet__check_success_quiet, success_quiet__formula
- **odd_middle**: For a positive odd count of integers each between -1000000000 and 1000000000, stdout is the middle value of the ascending sort followed by a newline.  
  `forall x0. (((int_count(x0) > 0 & bounded_ints(x0)) & mod(int_count(x0), 2) = 1) -> stdout(x0) = concat(decimal(sorted_at(x0, trunc_div(int_count(x0), 2))), "\n"))`  
  checks: odd_middle__check_odd_middle
- **even_trunc_mean**: For a positive even count of integers in that same bounded range, stdout is the toward-zero truncating quotient of the two central sorted values, followed by a newline.  
  `forall x0. (((int_count(x0) > 0 & bounded_ints(x0)) & mod(int_count(x0), 2) = 0) -> stdout(x0) = concat(decimal(trunc_div(add(sorted_at(x0, sub(trunc_div(int_count(x0), 2), 1)), sorted_at(x0, trunc_div(int_count(x0), 2))), 2)), "\n"))`  
  checks: even_trunc_mean__check_even_trunc_mean
- **trailing_junk_ok**: A non-integer token after at least one integer does not fail the program; it still exits 0.  
  `forall x0. ((int_count(x0) > 0 & has_trailing_nonint(x0)) -> exit_status(x0) = 0)`  
  checks: trailing_junk_ok__check_trailing_junk_ok, trailing_junk_ok__formula
- **whitespace_only**: Input that is empty or only whitespace is treated as no input: stderr is the no-input message and the exit status is 1.  
  `forall x0. (whitespace_only(x0) -> (exit_status(x0) = 1 & stderr(x0) = "median: no input\n"))`  
  checks: whitespace_only__check_whitespace_only, whitespace_only__formula
- **examples_core**: The inputs 1 3 2, 1 2 3 4, -5 -1, and -3 -2 print 2, 2, -3, and -2 respectively, each with a newline.  
  `((stdout("1 3 2") = "2\n" & stdout("1 2 3 4") = "2\n") & stdout("-5 -1") = "-3\n") & stdout("-3 -2") = "-2\n"`  
  checks: examples_core__check_examples_core, examples_core__formula
- **examples_permissive**: Leading zeros and a leading plus are accepted as integers, a comma stops the scan so only 1 is used, and non-numeric text is the no-input error.  
  `(((stdout("007") = "7\n" & stdout("+4 -2") = "1\n") & stdout("1,2,3") = "1\n") & stderr("abc") = "median: no input\n") & exit_status("abc") = 1`  
  checks: examples_permissive__check_examples_permissive, examples_permissive__formula
- **half_not_rounded**: An even count does not round halves away from zero: 1 and 2 print 1, and -1 and 0 print 0.  
  `(stdout("1 2") = "1\n" & stdout("-1 0") = "0\n") & stdout("1.9") = "1\n"`  
  checks: half_not_rounded__check_half_not_rounded, half_not_rounded__formula

## Inconclusive (2)

- **order_invariant**: Bounded inputs that scan as the same multiset of integers produce the same stdout, regardless of order or spacing.  
  `forall x0. (forall x1. ((bounded_ints(x0) & same_multiset(x0, x1)) -> stdout(x0) = stdout(x1)))`  
  order_invariant__check_order_invariant insensitive, order_invariant__formula insensitive
- **partial_scan_same**: When a non-integer token stops scanning, stdout matches the median of only the integers read before that token, for bounded inputs.  
  `forall x0. (((bounded_ints(x0) & has_trailing_nonint(x0)) & int_count(x0) > 0) -> stdout(x0) = stdout(int_prefix(x0)))`  
  partial_scan_same__check_partial_scan_same insensitive, partial_scan_same__formula insensitive

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
