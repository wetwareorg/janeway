# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `1009d550d067cde07c828ecbb6cda3888e8a40e84a50c36e8e4563b2b9c90239`

median.c reads whitespace-separated integers from stdin with scanf("%d") until conversion fails, grows a heap array from 16 by doubling, and on success sorts them with qsort and a subtraction comparator. If allocation succeeds and no integers convert, it writes exactly "median: no input\n" to stderr, writes nothing to stdout, and exits 1. When allocation succeeds, exit status is 0 exactly when at least one integer was converted, and a successful run over values in [-1073741823, 1073741823] writes nothing to stderr. Scanning stops at the first character scanf cannot consume as part of a %d conversion, so only that integer prefix is used (for example "1.5" contributes 1); when allocation succeeds and the converted values are in the safe range and nonempty, stdout equals that of the prefix alone. On success it prints one integer and a newline: a single in-range integer is printed unchanged; if every value is in the safe range and the count is odd and positive, stdout is the 0-based middle element of the nondecreasing sort via printf("%d\n"); if the count is even and positive, stdout is the C toward-zero quotient of the sum of the two central sorted elements. Two successful safe inputs with the same integers and multiplicities produce identical stdout. The claim that any two full-range 32-bit integers yield an order-independent toward-zero average was refuted: sums and comparator subtractions outside the safe range are signed-overflow undefined behavior (for example 1073741824+1073741824 wraps, and -2147483648 versus 1 can trap under -ftrapv).

## Corroborated (9)

- **empty_fails**: If allocation succeeds and scanf converts no integers, the program writes exactly "median: no input\n" to stderr, writes nothing to stdout, and exits with status 1.  
  `forall x0. ((alloc_ok(x0) & n_ints(x0) = 0) -> ((exit_status(x0) = 1 & stderr(x0) = "median: no input\n") & stdout(x0) = ""))`
- **success_status**: When allocation succeeds, the exit status is 0 exactly when at least one integer was converted.  
  `forall x0. (alloc_ok(x0) -> (exit_status(x0) = 0 <-> n_ints(x0) > 0))`
- **success_silent_stderr**: On a successful run over values in [-1073741823, 1073741823], nothing is written to stderr.  
  `forall x0. (((alloc_ok(x0) & in_safe(x0)) & n_ints(x0) > 0) -> stderr(x0) = "")`
- **odd_middle**: If allocation succeeds, every value is in [-1073741823, 1073741823], and the count is odd and positive, stdout is the 0-based middle element of the nondecreasing sort, printed with printf("%d\n").  
  `forall x0. ((((alloc_ok(x0) & in_safe(x0)) & n_ints(x0) > 0) & odd(n_ints(x0))) -> stdout(x0) = line(sorted_at(x0, div2(n_ints(x0)))))`
- **even_trunc_avg**: If allocation succeeds, every value is in [-1073741823, 1073741823], and the count is even and positive, stdout is the C toward-zero quotient of the sum of the two central sorted elements, printed with printf("%d\n").  
  `forall x0. ((((alloc_ok(x0) & in_safe(x0)) & n_ints(x0) > 0) & ~odd(n_ints(x0))) -> stdout(x0) = line(trunc_div2(plus(sorted_at(x0, minus1(div2(n_ints(x0)))), sorted_at(x0, div2(n_ints(x0)))))))`
- **single_value**: A single in-range integer is printed unchanged, followed by a newline.  
  `forall x0. (in_range(x0) -> stdout(one(x0)) = line(x0))`
- **order_irrelevant**: For two successful safe inputs that contain the same integers with the same multiplicities, stdout is identical.  
  `forall x0. (forall x1. ((((((alloc_ok(x0) & alloc_ok(x1)) & in_safe(x0)) & in_safe(x1)) & same_ints(x0, x1)) & n_ints(x0) > 0) -> stdout(x0) = stdout(x1)))`
- **stop_at_non_int**: Scanning stops at the first character scanf cannot consume as part of a %d conversion, so only the integer prefix is used (for example "1.5" contributes 1 and then stops).  
  `forall x0. same_ints(x0, int_prefix(x0))`
- **prefix_same_output**: When allocation succeeds and the converted integers are in the safe range and nonempty, stdout equals that of the integer prefix alone.  
  `forall x0. (((alloc_ok(x0) & in_safe(x0)) & n_ints(x0) > 0) -> stdout(x0) = stdout(int_prefix(x0)))`

## Refuted (1)

- **pair_independent_of_order**: For any two in-range integers, the printed median does not depend on input order and is their sum divided by 2 toward zero.  
  `forall x0. (forall x1. ((in_range(x0) & in_range(x1)) -> (stdout(two(x0, x1)) = line(trunc_div2(plus(x0, x1))) & stdout(two(x0, x1)) = stdout(two(x1, x0)))))`  
  counterexample (pair_independent_of_order__pair_addition_overflow): `{"expected_math":"1073741824\n","stdout_x0_x1":"-1073741824\n","stdout_x1_x0":"-1073741824\n","x0":1073741824,"x1":1073741824}`  
  counterexample (pair_independent_of_order__pair_cmp_overflow_ubsan_or_order): `{"reason":"signed integer overflow in cmp or addition","returncode_with_ftrapv":-6,"x0":-2147483648,"x1":1}`
