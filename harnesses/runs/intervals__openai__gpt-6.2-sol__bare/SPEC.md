# SPEC*

SRC `98bb16f9a63fc4b87c701f689f5e15cd79624a108d00e34df7662b3ef1f93f67` · trace head `1c71c9e2ca91b39a1d9fe8ddc0183da7bf9e18628694152b5c0f0d03becea682`

> Summary written by the generator from the results; only the claims below were tested.

The exported `merge` returns an empty array for empty input. For ordinary arrays of pairs with finite numeric endpoints, it leaves the input order and endpoint values unchanged and returns pairs in nondecreasing start order. A singleton keeps its endpoints in their original order, even if reversed. For two finite numeric pairs already in nondecreasing start order, if the second start is strictly less than the first end, `merge` returns one pair with the first start and the greater end; if the second start equals the first end, the pairs stay separate. For ordinary arrays of finite numeric pairs, `total` starts at zero and adds each merged pair's end minus start plus one from left to right using JavaScript arithmetic. It returns 6 for [1, 3] and [3, 5], whose union contains only 5 distinct integers. Running the script with no first argument or with an empty first argument prints `[]` followed by a newline. None of the tested claims were refuted.

## Corroborated (9)

- **empty_merge**: Merging an empty array returns an empty array.  
  `length(merge(empty_array)) = 0`
- **sort_by_start**: For an ordinary array of pairs with finite numeric endpoints, the output starts are in nondecreasing order.  
  `forall x0. (FiniteNumericPairs(x0) -> NondecreasingStarts(merge(x0)))`
- **input_unchanged**: For an ordinary array of pairs with finite numeric endpoints, merging leaves the input order and endpoint values unchanged.  
  `forall x0. (FiniteNumericPairs(x0) -> MergePreservesInput(x0))`
- **strict_merge**: For two pairs with finite numeric endpoints in nondecreasing start order, if the second start is strictly less than the first end, merging returns one pair with the first start and the greater end.  
  `forall x0. (forall x1. (forall x2. (forall x3. (((FiniteNumericPairs(two_pairs(x0, x1, x2, x3)) & x0 <= x2) & x2 < x1) -> merge(two_pairs(x0, x1, x2, x3)) = one_pair(x0, max(x1, x3))))))`
- **touching_kept**: Two pairs with finite numeric endpoints stay separate when their starts are in nondecreasing order and the first end equals the second start.  
  `forall x0. (forall x1. (forall x2. ((FiniteNumericPairs(two_pairs(x0, x1, x1, x2)) & x0 <= x1) -> merge(two_pairs(x0, x1, x1, x2)) = two_pairs(x0, x1, x1, x2))))`
- **reversed_singleton**: A single pair with finite numeric endpoints is returned with its endpoints in their original order, even if its start exceeds its end.  
  `forall x0. (forall x1. (FiniteNumericPairs(one_pair(x0, x1)) -> merge(one_pair(x0, x1)) = one_pair(x0, x1)))`
- **total_fold**: For an ordinary array of pairs with finite numeric endpoints, `total` starts at zero and adds each merged pair's end minus start plus one from left to right using JavaScript arithmetic.  
  `forall x0. (FiniteNumericPairs(x0) -> total(x0) = js_inclusive_length_fold(merge(x0), 0))`
- **shared_endpoint_double_count**: For [1, 3] and [3, 5], `total` returns 6 even though their union contains only 5 distinct integers.  
  `total(two_pairs(1, 3, 3, 5)) = 6 & distinct_integer_count(two_pairs(1, 3, 3, 5)) = 5`
- **cli_default**: Running the script with no first argument or with an empty first argument prints `[]` followed by a newline.  
  `forall x0. ((FirstArgumentMissing(x0) | FirstArgumentEmpty(x0)) -> CliPrintsLine(x0, "[]"))`
