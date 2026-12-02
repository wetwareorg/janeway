# SPEC*

SRC `98bb16f9a63fc4b87c701f689f5e15cd79624a108d00e34df7662b3ef1f93f67` · trace head `7c0b67d415207f014714b80053dc235c6a3e1970b88c78e7c882cb947d64aab0`

> Summary written by the generator from the results; only the claims below were tested.

Only one claim survived the critic's attacks: merge is idempotent, meaning applying it to an already-merged list returns the same list unchanged. The critic confirmed this holds even with the strict-inequality merge condition, since the same non-merge behavior applies on a second pass. All other claims (overlap merging, touching-interval behavior, empty input, total correctness, total overcounting, single-interval passthrough) were ill-formed and could not be verified or refuted in the sandbox, so they are not asserted here.

## Corroborated (1)

- **idempotent**: Applying merge to an already-merged list of intervals returns the same list unchanged.  
  `forall x0. merge(merge(x0)) = merge(x0)`

## Ill-formed (7)

- **overlap_merge_correct**: Overlapping intervals are correctly merged into a single spanning interval.  
  `merge([[1,3],[2,6]]) = [[1,6]]`: unexpected character '['
- **touching_intervals_not_merged**: Two closed intervals sharing exactly one endpoint are not merged into a single interval.  
  `merge([[1,3],[3,5]]) = [[1,3],[3,5]]`: unexpected character '['
- **empty_input**: Merging an empty list of intervals produces an empty list.  
  `merge([]) = []`: unexpected character '['
- **total_overlap_correct**: The total number of distinct integers covered by overlapping intervals is computed correctly.  
  `total([[1,3],[2,6]]) = 6`: unexpected character '['
- **total_touching_overcounts**: The total overcounts by one when two closed intervals share an endpoint, because the shared point is counted in both intervals.  
  `total([[1,3],[3,5]]) = 6`: unexpected character '['
- **total_empty**: The total of an empty list of intervals is zero.  
  `total([]) = 0`: unexpected character '['
- **single_interval_unchanged**: A list containing a single interval is returned unchanged by merge.  
  `forall a, b. merge([[a,b]]) = [[a,b]]`: unexpected character '['
