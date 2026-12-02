# SPEC*

SRC `98bb16f9a63fc4b87c701f689f5e15cd79624a108d00e34df7662b3ef1f93f67` · trace head `7b0a4fcae670f55eb666a9d450c9ce1ab00b61998ee628c6abfb2faaed742f5a`

> Summary written by the generator from the results; only the claims below were tested.

For numeric pairs, `merge` leaves the input unchanged and preserves a lone pair's endpoints even if they are reversed. Two pairs with distinct finite starts give the same merged values in either input order; for two finite pairs ordered by start, the second merges into the first if it starts strictly before the first ends, but not if it starts exactly at that end. `total` adds each merged pair's end minus its start plus one, in output order, using JavaScript number arithmetic, so two identical finite zero-width intervals stay separate and total two. An empty array merges to an empty array and totals zero. The CLI prints `[[1,6],[8,10]]` followed by a newline for the documented example and `[]` followed by a newline when the first argument is omitted or empty. It accepts a single one-element pair and prints its missing end as `null`. Invalid nonempty JSON causes an uncaught `SyntaxError`, and a top-level JSON object produces `TypeError: intervals.slice is not a function`; both cases exit with status 1 and no standard output. No tested claim was refuted.

## Corroborated (12)

- **documented_example**: The documented CLI example exits with status 0 and prints `[[1,6],[8,10]]` followed by a newline.  
  `stdout(cli("[[1,3],[2,6],[8,10]]")) = "[[1,6],[8,10]]\n" & exit_status(cli("[[1,3],[2,6],[8,10]]")) = 0`
- **empty_inputs**: An empty array merges to an empty array and totals zero, and the CLI prints `[]` followed by a newline when the first argument is omitted or empty.  
  `((merge(empty_array) = empty_array & total(empty_array) = 0) & stdout(no_arg) = "[]\n") & stdout(cli("")) = "[]\n"`
- **single_pair**: A lone numeric pair is returned with its endpoints unchanged, even if its start exceeds its end.  
  `forall x0. (forall x1. ((finite_number(x0) & finite_number(x1)) -> merge(singleton(pair(x0, x1))) = singleton(pair(x0, x1))))`
- **input_preserved**: Merging an array of numeric pairs leaves the input array and its pairs unchanged.  
  `forall x0. (numeric_pair_array(x0) -> input_after_merge(x0) = x0)`
- **two_pair_overlap**: For two finite numeric pairs ordered by start, if the second starts strictly before the first ends, the result is one pair with the first start and the larger end.  
  `forall x0. (forall x1. (forall x2. (forall x3. ((((((finite_number(x0) & finite_number(x1)) & finite_number(x2)) & finite_number(x3)) & x0 <= x2) & x2 < x1) -> merge(two_pairs(pair(x0, x1), pair(x2, x3))) = singleton(pair(x0, max(x1, x3)))))))`
- **endpoint_touch**: Two finite numeric pairs ordered by start remain separate when the second starts exactly where the first ends.  
  `forall x0. (forall x1. (forall x2. ((((finite_number(x0) & finite_number(x1)) & finite_number(x2)) & x0 <= x1) -> merge(two_pairs(pair(x0, x1), pair(x1, x2))) = two_pairs(pair(x0, x1), pair(x1, x2)))))`
- **sort_by_start**: Two finite numeric pairs with distinct starts produce the same merged values in descending and ascending start order.  
  `forall x0. (forall x1. (forall x2. (forall x3. (((((finite_number(x0) & finite_number(x1)) & finite_number(x2)) & finite_number(x3)) & x0 > x2) -> merge(two_pairs(pair(x0, x1), pair(x2, x3))) = merge(two_pairs(pair(x2, x3), pair(x0, x1)))))))`
- **total_merged_lengths**: For arrays of numeric pairs, `total` adds each merged pair's end minus its start plus one, in output order, using JavaScript number arithmetic.  
  `forall x0. (numeric_pair_array(x0) -> same_js_value(total(x0), sum_inclusive_lengths_js(merge(x0))))`
- **duplicate_singletons**: Two copies of the same finite numeric pair whose start equals its end remain separate and total two.  
  `forall x0. (finite_number(x0) -> (merge(two_pairs(pair(x0, x0), pair(x0, x0))) = two_pairs(pair(x0, x0), pair(x0, x0)) & total(two_pairs(pair(x0, x0), pair(x0, x0))) = 2))`
- **short_json_pair**: The CLI accepts a JSON array containing a single one-element array and prints the missing end as `null`.  
  `forall x0. (finite_number(x0) -> (exit_status(cli(json(singleton(singleton(x0))))) = 0 & stdout(cli(json(singleton(singleton(x0))))) = concat(json(singleton(pair(x0, null))), "\n")))`
- **invalid_json**: An invalid nonempty JSON first argument causes an uncaught `SyntaxError`, exit status 1, and no standard output.  
  `forall x0. (nonempty_invalid_json(x0) -> ((contains(stderr(cli(x0)), "SyntaxError:") & exit_status(cli(x0)) = 1) & stdout(cli(x0)) = ""))`
- **object_input_error**: A top-level JSON object causes the CLI to report `TypeError: intervals.slice is not a function` and exit with status 1 without writing to standard output.  
  `forall x0. (parses_to_json_object(x0) -> ((contains(stderr(cli(x0)), "TypeError: intervals.slice is not a function") & exit_status(cli(x0)) = 1) & stdout(cli(x0)) = ""))`
