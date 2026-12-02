# SPEC*

SRC `98bb16f9a63fc4b87c701f689f5e15cd79624a108d00e34df7662b3ef1f93f67` · trace head `6df6f1e94b081501e07f3a043c050a3a806625e0a72db737938353b9a754b811`

> Summary written by the generator from the results; only the claims below were tested.

No claims were corroborated as all provided claims were found to be ill-formed.

## Ill-formed (8)

- **sorted_output**: The merge function returns a list of intervals sorted by their start values.  
  `forall intervals. forall i, j. (0 <= i < j < length(merge(intervals))) -> merge(intervals)[i][0] <= merge(intervals)[j][0]`: unexpected character '['
- **merge_condition**: Two intervals [a, b] and [c, d] (where a <= c) are merged if and only if c < b.  
  `forall a, b, c, d. (a <= c & c < b) -> merge([[a, b], [c, d]]) = [[a, max(b, d)]]`: unexpected character '['
- **no_merge_at_endpoint**: Two intervals [a, b] and [c, d] (where a <= c) are not merged if c >= b.  
  `forall a, b, c, d. (a <= c & c >= b) -> merge([[a, b], [c, d]]) = [[a, b], [c, d]]`: unexpected character '['
- **empty_merge**: Merging an empty array returns an empty array.  
  `merge([]) = []`: unexpected character '['
- **empty_total**: The total length of an empty set of intervals is 0.  
  `total([]) = 0`: unexpected character '['
- **identical_intervals_not_merged**: Two identical single-point intervals are not merged.  
  `merge([[1, 1], [1, 1]]) = [[1, 1], [1, 1]]`: unexpected character '['
- **total_endpoint_overlap**: The total length of intervals that only share an endpoint is the sum of their individual lengths.  
  `total([[1, 3], [3, 6]]) = 7`: unexpected character '['
- **total_strict_overlap**: The total length of intervals that strictly overlap is the length of their union.  
  `total([[1, 3], [2, 6]]) = 6`: unexpected character '['
