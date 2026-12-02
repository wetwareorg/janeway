# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `ee05a46bb68ecbdcab42d142f3744c05e2b8075269061c0eca401433733a4cde` · protocol 2

> Summary written by the generator from the results. Only the claims below were tested, and they are given exactly as tested.

median.c reads whitespace-separated integers from stdin and prints one integer. With no convertible integer it writes exactly "median: no input" to stderr, nothing to stdout, and exits 1. A single in-range integer is echoed unchanged; two in-range integers whose sum fits in int print their toward-zero truncating average, independent of order and of whether they are separated by a space or a newline. After at least one integer, the first token scanf cannot convert ends the read so later integers are ignored, a decimal point stops conversion so only the integer prefix is used, and a leading plus is accepted. Empty input errors with no stdout; 2 1 3 prints 2; 1 2 prints 1; -3 -2 prints -2. For three non-negative in-range integers already in nondecreasing order the printed median is the middle value and the exit status is 0. Claims that the same middle-value or inner-pair average holds for arbitrary signed triples and quadruples were refuted: the comparator subtracts in 32-bit signed int and can wrap, so the sort and the printed median are wrong when extremes are large.

## Corroborated (10)

- **no_int_errors**: If stdin contains no scanf %d integer (empty, whitespace only, or a non-numeric token), the program writes exactly "median: no input" to stderr, writes nothing to stdout, and exits 1.  
  `forall x0. (scanf_gets_none(x0) -> ((exit_status(x0) = 1 & stderr(x0) = "median: no input\n") & stdout(x0) = ""))`  
  checks: no_int_errors__check_no_int_errors, no_int_errors__formula
- **single_int_echo**: A single in-range integer, written in canonical decimal, is printed unchanged on its own line, with empty stderr and exit status 0.  
  `forall x0. (in_int(x0) -> ((stdout(dec(x0)) = concat(dec(x0), "\n") & exit_status(dec(x0)) = 0) & stderr(dec(x0)) = ""))`  
  checks: single_int_echo__check_single_int_echo, single_int_echo__formula
- **two_trunc_mean**: For two in-range integers whose sum fits in int, the program prints the toward-zero truncating average of the two values, not a rounded or floating-point median.  
  `forall x0. (forall x1. (((in_int(x0) & in_int(x1)) & sum_in_int(x0, x1)) -> (stdout(stdin_sp(x0, x1)) = concat(dec(trunc_div(add(x0, x1), 2)), "\n") & exit_status(stdin_sp(x0, x1)) = 0)))`  
  checks: two_trunc_mean__check_two_trunc_mean, two_trunc_mean__formula
- **pair_order_invariant**: Swapping the order of two in-range integers whose sum fits in int does not change stdout.  
  `forall x0. (forall x1. (((in_int(x0) & in_int(x1)) & sum_in_int(x0, x1)) -> stdout(stdin_sp(x0, x1)) = stdout(stdin_sp(x1, x0))))`  
  checks: pair_order_invariant__check_pair_order_invariant, pair_order_invariant__formula
- **newline_same_as_space**: Separating two in-range integers by a newline instead of a space does not change the printed median when their sum fits in int.  
  `forall x0. (forall x1. (((in_int(x0) & in_int(x1)) & sum_in_int(x0, x1)) -> stdout(stdin_nl(x0, x1)) = stdout(stdin_sp(x0, x1))))`  
  checks: newline_same_as_space__check_newline_same_as_space
- **stops_at_bad_token**: After at least one integer, the first token scanf cannot convert ends input, so a later integer is ignored and the median matches the prefix alone.  
  `forall x0. (forall x1. (((in_int(x0) & in_int(x1)) & sum_in_int(x0, x1)) -> stdout(concat(stdin_sp(x0, x1), " x 99")) = stdout(stdin_sp(x0, x1))))`  
  checks: stops_at_bad_token__check_stops_at_bad_token
- **dot_suffix_ignored**: A decimal point after an integer stops conversion, so a fractional suffix is ignored and only the integer prefix is used.  
  `forall x0. (in_int(x0) -> stdout(concat(dec(x0), ".99")) = concat(dec(x0), "\n"))`  
  checks: dot_suffix_ignored__check_dot_suffix_ignored, dot_suffix_ignored__formula
- **leading_plus_accepted**: A leading plus on a positive integer is accepted by scanf and prints the same median line as the unsigned decimal form.  
  `forall x0. ((in_int(x0) & x0 > 0) -> stdout(concat("+", dec(x0))) = stdout(dec(x0)))`  
  checks: leading_plus_accepted__check_leading_plus_accepted
- **examples**: Empty input errors with no stdout; 2 1 3 prints 2; 1 2 prints 1; and -3 -2 prints -2 because the even-case division truncates toward zero.  
  `((((stdout("") = "" & stderr("") = "median: no input\n") & exit_status("") = 1) & stdout("2 1 3") = "2\n") & stdout("1 2") = "1\n") & stdout("-3 -2") = "-2\n"`  
  checks: examples__check_examples, examples__formula
- **three_middle_nonneg**: For three non-negative in-range integers given in nondecreasing order, the comparator subtraction cannot overflow, so the printed median is the middle value and the exit status is 0.  
  `forall x0. (forall x1. (forall x2. ((((((((in_int(x0) & in_int(x1)) & in_int(x2)) & x0 >= 0) & x1 >= 0) & x2 >= 0) & x0 <= x1) & x1 <= x2) -> (stdout(stdin_tri(x0, x1, x2)) = concat(dec(x1), "\n") & exit_status(stdin_tri(x0, x1, x2)) = 0))))`  
  refines three_middle  
  checks: three_middle_nonneg__check_nonneg_triples, three_middle_nonneg__formula

## Refuted (2)

- **three_middle**: For three in-range integers given in nondecreasing order, the printed median is the middle value and the exit status is 0.  
  `forall x0. (forall x1. (forall x2. (((((in_int(x0) & in_int(x1)) & in_int(x2)) & x0 <= x1) & x1 <= x2) -> (stdout(stdin_tri(x0, x1, x2)) = concat(dec(x1), "\n") & exit_status(stdin_tri(x0, x1, x2)) = 0))))`  
  counterexample (three_middle__check_three_middle_overflow): `{"out":"-2000000000\n","rc":0,"triple":[-2000000000,-1000000000,2000000000]}`  
  counterexample (three_middle__formula): `{"assignment":["-2147483648","-2000000000","1000000000"]}`  
  refined by three_middle_nonneg
- **four_inner_mean**: For four in-range integers given in nondecreasing order, the median is the toward-zero average of the second and third, not of all four and not of the extremes, when that sum fits in int.  
  `forall x0. (forall x1. (forall x2. (forall x3. ((((((((in_int(x0) & in_int(x1)) & in_int(x2)) & in_int(x3)) & x0 <= x1) & x1 <= x2) & x2 <= x3) & sum_in_int(x1, x2)) -> stdout(stdin_quad(x0, x1, x2, x3)) = concat(dec(trunc_div(add(x1, x2), 2)), "\n")))))`  
  counterexample (four_inner_mean__check_four_inner_mean_overflow): `{"exp":"500000000\n","out":"0\n","quad":[-1500000000,0,1000000000,1500000000]}`  
  counterexample (four_inner_mean__formula): `{"assignment":["-2147483648","-2147483648","1","100"]}`  
  refined by four_inner_mean_nonneg

## Ill-formed (1)

- **four_inner_mean_nonneg**: For four non-negative in-range integers given in nondecreasing order, when the sum of the second and third fits in int, the program prints the toward-zero average of those two values.  
  `forall x0. (forall x1. (forall x2. (forall x3. ((((((((((in_int(x0) & in_int(x1)) & in_int(x2)) & in_int(x3)) & (x0 >= 0)) & (x1 >= 0)) & (x2 >= 0)) & (x3 >= 0)) & (x0 <= x1)) & (x1 <= x2)) & (x2 <= x3)) & sum_in_int(x1, x2)) -> (stdout(stdin_quad(x0, x1, x2, x3)) = concat(dec(trunc_div(add(x1, x2), 2)), "\n"))))))`: trailing input at token 142

## Build profile

- c: gcc -std=c17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- cxx: g++ -std=c++17 -O0 -g (Debian bookworm), run as built; no -fsanitize
- environment: no network, read-only SRC, a writable working directory, LC_ALL=C.UTF-8, TZ=UTC, PYTHONHASHSEED=0
- javascript: node (Debian bookworm package), CommonJS unless SRC says otherwise
- python: python3 (Debian bookworm), with numpy; SRC imported from JANEWAY_SRC
- undefined_behaviour: A crash, sanitizer report or out-of-contract result under undefined behaviour counts as a counterexample only when the check reproduces it on SRC twice.
