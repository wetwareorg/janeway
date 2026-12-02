# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `e18e6cdcbf31015d10e15f3209e182154bbb3edda405c23617c4a795eaa1df02` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

With no scanned int the program fails on stderr and writes nothing to stdout; with at least one int, successful allocation, and no overflowing comparator or even-case sum, it exits 0 and prints one newline-terminated line that is order-independent: the sorted middle value when the count is odd (including a lone input echoed as itself), or the toward-zero quotient of the two central sorted values when the count is even. Claims that scanning stops at the first non-integer token, that any whitespace separates ints, and that a digit prefix plus leftover junk always ends further conversions were refuted.

## Corroborated (8)

- **no_int_exits_one**: If stdin yields no integer that scanf("%d") accepts, the program writes exactly "median: no input\n" to stderr and exits with status 1.  
  `forall x0. (no_scanned_int(x0) -> (exit_code(x0) = 1 & stderr_text(x0) = "median: no input\n"))`  
  checks: no_int_exits_one__no_int_boundary_inputs, no_int_exits_one__formula
- **no_int_no_stdout**: On that no-integer path the program does not write a median line to stdout.  
  `forall x0. (no_scanned_int(x0) -> stdout_text(x0) = "")`  
  checks: no_int_no_stdout__no_int_stdout_empty, no_int_no_stdout__formula
- **success_exit_zero**: If at least one int is scanned and allocation and the sort comparator do not fail, the process exits with status 0.  
  `forall x0. (((has_scanned_int(x0) & alloc_ok(x0)) & cmp_no_overflow(x0)) -> exit_code(x0) = 0)`  
  checks: success_exit_zero__even_sum_overflow_and_realloc_growth, success_exit_zero__formula
- **odd_middle**: For an odd count of scanned ints, when allocation succeeds and no comparator subtraction overflows, stdout is the middle value of the ascending sort followed by a newline.  
  `forall x0. (((odd_count(x0) & alloc_ok(x0)) & cmp_no_overflow(x0)) -> stdout_text(x0) = odd_median_line(x0))`  
  checks: odd_middle__odd_counts_random_and_boundaries, odd_middle__formula
- **even_trunc_avg**: For an even positive count, when allocation succeeds and neither comparator subtraction nor the sum of the two central sorted values overflows, stdout is that sum divided by 2 with truncation toward zero, then a newline.  
  `forall x0. ((((even_count(x0) & alloc_ok(x0)) & cmp_no_overflow(x0)) & mid_sum_no_overflow(x0)) -> stdout_text(x0) = even_median_line(x0))`  
  checks: even_trunc_avg__even_counts_and_negative_sums, even_trunc_avg__formula
- **single_echo**: A single scanned integer is printed unchanged on stdout with a trailing newline and the program exits 0.  
  `forall x0. ((count(x0) = 1 & alloc_ok(x0)) -> (stdout_text(x0) = single_line(x0) & exit_code(x0) = 0))`  
  checks: single_echo__single_int_extremes_and_formats, single_echo__formula
- **order_irrelevant**: Permuting the same multiset of scanned ints does not change the printed line when allocation succeeds and the comparator does not overflow.  
  `forall x0. (forall x1. (((((same_multiset(x0, x1) & alloc_ok(x0)) & alloc_ok(x1)) & cmp_no_overflow(x0)) & cmp_no_overflow(x1)) -> stdout_text(x0) = stdout_text(x1)))`  
  checks: order_irrelevant__permute_multisets_odd_and_even, order_irrelevant__formula
- **even_toward_zero**: The even-case average is C integer division, so a negative non-integral midpoint truncates toward zero rather than toward negative infinity (for example the two central values -3 and -2 yield -2).  
  `forall x0. (forall x1. (((central_pair(x0, x1) & x0 = -3) & x1 = -2) -> even_quot(x0, x1) = -2))`  
  checks: even_toward_zero__negative_even_midpoint_truncation, even_toward_zero__formula

## Refuted (3)

- **stops_at_junk**: Scanning stops at the first token that is not an integer, and any later tokens are ignored; if at least one int was already read, only those ints are used.  
  `forall x0. (has_trailing_junk(x0) -> used_prefix_only(x0))`  
  counterexample (stops_at_junk__partial_integer_token_like_float_or_hex): `{"got_stdout":"100\n","input":"100 200 3.5 999\n","prefix_only_stdout":"150\n"}`  
  counterexample (stops_at_junk__formula): `{"assignment":["'100 200 3.5 999'"]}`  
  refined by partial_digit_prefix
- **whitespace_ok**: Integers separated only by whitespace, including newlines, are all consumed until EOF or a non-integer token.  
  `forall x0. ((ws_separated_ints(x0) & no_junk(x0)) -> scanned_count(x0) = token_count(x0))`  
  counterexample (whitespace_ok__unicode_whitespace_vs_ascii_whitespace): `{"expected_stdout":"20\n","got_stdout":"10\n","input_repr":"'10\\xa020\\xa030'","rc":0}`  
  counterexample (whitespace_ok__formula): `{"assignment":["'10\\xa020\\xa030'"]}`  
  refined by ascii_ws_only
- **partial_digit_prefix**: scanf("%d") accepts an optional sign plus the following digits as an integer even when non-digit junk remains on that token, then the next conversion fails on the leftover characters so nothing after that junk is read.  
  `forall x0. (has_digit_prefix_then_junk(x0) -> (includes_prefix_value(x0) & ~reads_after_junk(x0)))`  
  refines stops_at_junk  
  counterexample (partial_digit_prefix__mid_token_sign_allows_reading_subsequent_tokens): `{"actual_stdout":"500","expected_if_stopped_at_junk":"10","returncode":0,"stdin":"10-20 500 500 500"}`  
  counterexample (partial_digit_prefix__overflow_digit_prefix_with_junk_wraps_value): `{"actual_stdout":"-1","expected_prefix_value":"99999999999999999999","returncode":0,"stdin":"99999999999999999999abc"}`  
  counterexample (partial_digit_prefix__mid_token_sign_before_alpha_junk_converts_second): `{"actual_stdout":"50","expected_if_next_conversion_failed":"10","returncode":0,"stdin":"10+90abc"}`  
  counterexample (partial_digit_prefix__formula): `{"assignment":["'10+20 500'"]}`

## Ill-formed (1)

- **ascii_ws_only**: Integers are separated only by the ASCII whitespace scanf skips (space, tab, newline, vertical tab, form feed, carriage return); a Unicode space such as U+00A0 is not skipped and ends scanning after the integer that precedes it.  
  `forall x0. (ascii_ws_separated_ints(x0) -> scanned_count(x0) = token_count(x0)) & forall x0. (int_then_nbsp(x0) -> stops_after_that_int(x0))`: variable x0 is bound twice

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
