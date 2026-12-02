# SPEC*

SRC `98bb16f9a63fc4b87c701f689f5e15cd79624a108d00e34df7662b3ef1f93f67` · trace head `c2bef8eddfe64c705863c394a4b8dc5b21db72010ac03ca15abddbf977da5e56`

> Summary written by the generator from the results; only the claims below were tested.

SRC exports `merge` and `total` for arrays of numeric intervals and acts as a CLI script. On an empty array, `merge` returns `[]` and `total` returns `0`. Without mutating its input array or sub-arrays, `merge` returns newly allocated 2-element arrays (discarding elements beyond index 1) sorted so every adjacent pair `[a1, b1]`, `[a2, b2]` of finite-endpoint intervals satisfies `a1 <= a2` and `b1 <= a2`; it combines `[a, b]` and `[c, d]` (with `a <= c` and `c < b`) into `[a, max(b, d)]`, leaves endpoint-touching intervals `[a, b]` and `[b, c]` (`a <= b <= c`) separate despite the header comment, and is idempotent on arrays of finite intervals with `a <= b`. When executed directly as a main script, passing no argument or an empty string outputs `"[]"`, while passing valid JSON intervals outputs the JSON serialization of `merge` on the parsed input. Exact mathematical formulas for `total` on single or touching finite intervals were refuted due to IEEE-754 floating-point precision loss past `2^53` and overflow to `Infinity`, and the claim that inverted intervals (`b < a`) break `merge` idempotence was refuted because `merge` remains idempotent even on inverted finite intervals.

## Corroborated (8)

- **empty_merge_and_total**: Merging an empty array returns an empty array, and the total of an empty array is 0.  
  `len(merge(empty_array)) = 0 & total(empty_array) = 0`
- **strict_overlap_merges**: For finite numbers a, b, c, d with a <= c and c < b, merge([[a, b], [c, d]]) combines them into a single interval [a, max(b, d)].  
  `forall x0. (forall x1. (forall x2. (forall x3. ((((((finite_num(x0) & finite_num(x1)) & finite_num(x2)) & finite_num(x3)) & x0 <= x2) & x2 < x1) -> merge(pair_list(interval(x0, x1), interval(x2, x3))) = single_list(interval(x0, max(x1, x3)))))))`
- **touching_intervals_do_not_merge**: Contrary to the header comment, two intervals [a, b] and [b, c] with finite numbers a <= b <= c that touch at b are not merged and remain two separate intervals.  
  `forall x0. (forall x1. (forall x2. (((((finite_num(x0) & finite_num(x1)) & finite_num(x2)) & x0 <= x1) & x1 <= x2) -> len(merge(pair_list(interval(x0, x1), interval(x1, x2)))) = 2)))`
- **non_mutating_input**: Calling merge on a valid array of numeric pairs does not mutate the input array or any of its element sub-arrays.  
  `forall x0. (valid_intervals(x0) -> unchanged_after_merge(x0))`
- **output_sorted_and_non_strictly_overlapping**: For any array of intervals with finite numeric endpoints, every adjacent pair [a1, b1], [a2, b2] in merge(xs) satisfies a1 <= a2 and b1 <= a2.  
  `forall x0. (forall x1. ((((finite_intervals(x0) & int_idx(x1)) & 0 <= x1) & plus(x1, 1) < len(merge(x0))) -> (start(at(merge(x0), x1)) <= start(at(merge(x0), plus(x1, 1))) & end(at(merge(x0), x1)) <= start(at(merge(x0), plus(x1, 1))))))`
- **output_elements_are_fresh_pairs**: Every element in the array returned by merge is a newly allocated 2-element array containing only the first two elements of an input interval, discarding any extra elements beyond index 1.  
  `forall x0. (forall x1. (forall x2. ((finite_num(x0) & finite_num(x1)) -> len(at(merge(single_list(triple(x0, x1, x2))), 0)) = 2)))`
- **merge_idempotent_on_finite_valid_intervals**: For any array of intervals with finite numbers a <= b, applying merge twice produces the exact same value as applying merge once.  
  `forall x0. (finite_ordered_intervals(x0) -> merge(merge(x0)) = merge(x0))`
- **cli_default_and_execution**: Running intervals.js as a main script with no argument or an empty-string argument outputs "[]", and passing valid JSON intervals outputs the JSON serialization of merge on that parsed input.  
  `(cli_stdout_no_arg = "[]" & cli_stdout("") = "[]") & (forall x0. (finite_intervals(x0) -> cli_stdout(json_stringify(x0)) = json_stringify(merge(x0))))`

## Refuted (3)

- **touching_intervals_double_count_in_total**: For finite numbers a <= b <= c, total([[a, b], [b, c]]) equals (b - a + 1) + (c - b + 1), double-counting the shared endpoint b.  
  `forall x0. (forall x1. (forall x2. (((((finite_num(x0) & finite_num(x1)) & finite_num(x2)) & x0 <= x1) & x1 <= x2) -> total(pair_list(interval(x0, x1), interval(x1, x2))) = plus(plus(minus(x1, x0), 1), plus(minus(x2, x1), 1)))))`  
  counterexample (touching_intervals_double_count_in_total__float_overflow_and_rounding_in_total): `{"a":0,"b":9007199254740992,"c":9007199254740992,"exact":"9007199254740994","got":9007199254740992}`  
  counterexample (touching_intervals_double_count_in_total__negative_zero_accumulator_in_total): `{"a":-1.7976931348623157e+308,"b":1.7976931348623157e+308,"c":1.7976931348623157e+308,"got":"Infinity","reason":"overflow to non-finite Infinity"}`
- **single_interval_total_formula**: For any single interval [a, b] of finite numbers (even when b < a), total([[a, b]]) equals b - a + 1.  
  `forall x0. (forall x1. ((finite_num(x0) & finite_num(x1)) -> total(single_list(interval(x0, x1))) = plus(minus(x1, x0), 1)))`  
  counterexample (single_interval_total_formula__precision_overflow_and_neg_zero_single_total): `{"a":-1.7976931348623157e+308,"b":1.7976931348623157e+308,"got":"Infinity","reason":"overflows to Infinity instead of finite b - a + 1"}`
- **inverted_interval_breaks_idempotence**: Because merge checks a < last[1] without requiring intervals to have a <= b, there exist inputs with inverted intervals (where b < a) for which merge(merge(xs)) differs from merge(xs).  
  `exists x0. (finite_intervals(x0) & merge(merge(x0)) != merge(x0))`  
  counterexample (inverted_interval_breaks_idempotence__exhaustive_search_for_non_idempotent_witness): `"merge is algebraically idempotent on ALL finite intervals (even inverted b < a): in merge(xs), starts are non-decreasing and each pushed element has a >= previous last[1], which is never mutated afterward, so pass 2 preserves sort order via stable TimSort and a < last[1] is always false."`
