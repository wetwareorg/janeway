# SPEC*

SRC `98bb16f9a63fc4b87c701f689f5e15cd79624a108d00e34df7662b3ef1f93f67` · trace head `55e93cadee71b6dcdcd90ace0f883a50ba88d34d2a2672744f8085009bbcedf8`

> Summary written by the generator from the results; only the claims below were tested.

intervals.js is a Node.js module and CLI script exporting merge and total: on [], merge returns [] and total returns 0, and on [[1,3],[2,6],[8,10]], merge returns [[1,6],[8,10]] and total returns 9. Calling merge on any valid array of numeric pairs does not mutate the outer input array or any inner pair array, and on a single element with at least two numbers it returns a fresh single-element array [[a, b]] retaining only the first two entries. For finite numeric pairs, merge coalesces [[a, b], [c, d]] into [[a, max(b, d)]] whenever a <= c and c < b, is idempotent (merge(merge(xs)) equals merge(xs)), and for proper finite intervals (a <= b) produces pairs sorted by start where adjacent outputs satisfy prev[1] <= next[0]. When invoked from the command line with no argument or "", intervals.js exits with status 0 and prints "[]\n", and when given valid JSON encoding an array of numeric pairs it exits with status 0 and prints JSON.stringify(merge(JSON.parse(arg))) followed by a newline. Earlier claims that exact integer formulas c - a + 2 for touching safe-integer intervals and b - a + 1 for inverted safe-integer intervals always hold were refuted due to IEEE-754 double rounding near +/-Number.MAX_SAFE_INTEGER, and the claim that numeric-string endpoints are preserved across non-overlapping multi-pair inputs was refuted because lexicographic '<' comparison (such as "10" < "6") triggers false merging and numeric coercion via Math.max.

## Corroborated (7)

- **empty_and_doc_examples**: On an empty array merge returns [] and total returns 0, and on [[1,3],[2,6],[8,10]] merge returns [[1,6],[8,10]] and total returns 9.  
  `((merge(empty_array) = empty_array & total(empty_array) = 0) & merge(doc_example) = doc_expected) & total(doc_example) = 9`
- **single_pair_truncation_and_copy**: Calling merge on an array containing a single element with at least two numbers returns a new single-element array holding only its first two entries [a, b], discarding any extra elements.  
  `forall x0. (forall x1. (forall x2. ((is_number(x0) & is_number(x1)) -> (merge(singleton(triple(x0, x1, x2))) = singleton(pair(x0, x1)) & merge(singleton(pair(x0, x1))) = singleton(pair(x0, x1))))))`
- **input_array_not_mutated**: Calling merge on any valid array of numeric pairs neither mutates the outer input array nor mutates any inner pair array.  
  `forall x0. (is_finite_num_pair_array(x0) -> unchanged_after_merge(x0))`
- **strict_overlap_coalesces**: Whenever two finite numeric pairs [a, b] and [c, d] satisfy a <= c and c < b, merge([[a, b], [c, d]]) coalesces them into the single pair [[a, max(b, d)]].  
  `forall x0. (forall x1. (forall x2. (forall x3. ((((((is_finite_num(x0) & is_finite_num(x1)) & is_finite_num(x2)) & is_finite_num(x3)) & x0 <= x2) & x2 < x1) -> merge(two_pairs(pair(x0, x1), pair(x2, x3))) = singleton(pair(x0, max_val(x1, x3)))))))`
- **output_sorted_and_strictly_separated**: For any array of proper finite intervals [a, b] with a <= b, merge outputs pairs sorted by start where every adjacent pair satisfies prev[1] <= next[0].  
  `forall x0. (forall x1. ((((is_proper_finite_interval_array(x0) & is_int(x1)) & 0 <= x1) & add(x1, 1) < len(merge(x0))) -> (elem_start(merge(x0), x1) <= elem_end(merge(x0), x1) & elem_end(merge(x0), x1) <= elem_start(merge(x0), add(x1, 1)))))`
- **merge_idempotent**: For any array of finite numeric pairs, applying merge a second time to merge(xs) produces an identical array.  
  `forall x0. (is_finite_num_pair_array(x0) -> merge(merge(x0)) = merge(x0))`
- **cli_valid_and_default_args**: Running intervals.js with no argument or an empty-string argument exits with status 0 and prints "[]\n", and running it with valid JSON encoding an array of numeric pairs exits with status 0 and prints JSON.stringify(merge(JSON.parse(arg))) followed by a newline.  
  `(((exit_status(no_arg) = 0 & stdout(no_arg) = "[]\n") & exit_status("") = 0) & stdout("") = "[]\n") & (forall x0. (is_json_num_pair_array(x0) -> (exit_status(x0) = 0 & stdout(x0) = concat(json_stringify(merge(json_parse(x0))), "\n"))))`

## Refuted (3)

- **weakness_touching_endpoints_not_merged**: Contrary to the closed-interval union comment, two intervals [a, b] and [b, c] with a <= b and b <= c that touch only at endpoint b are not merged, and total double-counts b so total([[a, b], [b, c]]) equals c - a + 2.  
  `forall x0. (forall x1. (forall x2. (((((is_safe_int(x0) & is_safe_int(x1)) & is_safe_int(x2)) & x0 <= x1) & x1 <= x2) -> (merge(two_pairs(pair(x0, x1), pair(x1, x2))) = two_pairs(pair(x0, x1), pair(x1, x2)) & total(two_pairs(pair(x0, x1), pair(x1, x2))) = add(sub(x2, x0), 2)))))`  
  counterexample (weakness_touching_endpoints_not_merged__check_touching_endpoints_safe_int_overflow_and_r): `{"a":-9007199254740991,"b":-1,"c":9007199254740990,"exactTotal":"18014398509481983","merge":[[-9007199254740991,-1],[-1,9007199254740990]],"total":18014398509481984}`
- **weakness_inverted_intervals_accepted**: merge accepts inverted intervals [a, b] where a > b without error, and for a single inverted safe-integer pair total([[a, b]]) returns b - a + 1, which is zero or negative.  
  `forall x0. (forall x1. (((is_safe_int(x0) & is_safe_int(x1)) & x0 > x1) -> ((merge(singleton(pair(x0, x1))) = singleton(pair(x0, x1)) & total(singleton(pair(x0, x1))) = add(sub(x1, x0), 1)) & total(singleton(pair(x0, x1))) <= 0)))`  
  counterexample (weakness_inverted_intervals_accepted__check_inverted_safe_int_precision_and_random): `{"a":9007199254740991,"b":-9007199254740991,"exact":"-18014398509481981","merge":[[9007199254740991,-9007199254740991]],"total":-18014398509481980}`
- **weakness_non_integers_and_strings_accepted**: merge and total do not check that endpoints are integers, accepting floating-point numbers and numeric strings without throwing and preserving string endpoints in non-overlapping output.  
  `forall x0. (forall x1. ((is_numeric_string(x0) & is_numeric_string(x1)) -> merge(singleton(pair(x0, x1))) = singleton(pair(x0, x1))))`  
  counterexample (weakness_non_integers_and_strings_accepted__check_numeric_strings_singleton_and_non_overlapp): `{"got":[["2",12]],"input":[["2","6"],["10","12"]],"kind":"non_overlapping_strings"}`

## Ill-formed (1)

- **cli_invalid_json_or_non_array_exits_nonzero**: Running intervals.js with invalid JSON throws SyntaxError and exits with status 1, and running it with valid JSON that parses to null, a number, or a plain object throws TypeError and exits with status 1.  
  `forall s. (is_invalid_json(s) -> exit_status(s) = 1 & contains_str(stderr(s), "SyntaxError")) & forall s. (is_json_null_num_or_obj(s) -> exit_status(s) = 1 & contains_str(stderr(s), "TypeError"))`: variable s is bound twice
