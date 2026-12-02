# SPEC*

SRC `98bb16f9a63fc4b87c701f689f5e15cd79624a108d00e34df7662b3ef1f93f67` · trace head `41932a1785e209698c500bd03a54efbafc7d910cbf6223b7ded3f090d4cf5f29`

> Summary written by the generator from the results; only the claims below were tested.

All initial claims about the behavior of the merge and total functions were refuted by the critic's attacks; none of the described properties survived verification.

## Ill-formed (12)

- **empty_merge**: Calling merge with an empty array returns an empty array.  
  `merge([]) = []`: unexpected character '['
- **single_merge**: Calling merge with a single interval returns that interval in an array.  
  `forall a, b. merge([[a, b]]) = [[a, b]]`: unexpected character '['
- **overlap_merge**: When two intervals overlap, merge combines them into one interval covering their union.  
  `forall a1, b1, a2, b2. (a1 <= a2 & a2 < b1) -> merge([[a1, b1], [a2, b2]]) = [[a1, max(b1, b2)]]`: unexpected character '['
- **no_overlap_merge**: When two intervals do not overlap, merge returns them unchanged.  
  `forall a1, b1, a2, b2. (a1 <= a2 & a2 >= b1) -> merge([[a1, b1], [a2, b2]]) = [[a1, b1], [a2, b2]]`: unexpected character '['
- **adjacent_not_merged**: Adjacent intervals (where the end of one equals the start of the next) are not merged.  
  `forall a1, b1, a2, b2. (a1 <= a2 & a2 = b1) -> merge([[a1, b1], [a2, b2]]) = [[a1, b1], [a2, b2]]`: unexpected character '['
- **empty_total**: Calling total with an empty array returns 0.  
  `total([]) = 0`: unexpected character '['
- **single_point_total**: Calling total with a single-point interval [a,a] returns 1.  
  `forall a. total([[a, a]]) = 1`: unexpected character '['
- **overlap_total**: When two intervals overlap, total equals the length of their union.  
  `forall a1, b1, a2, b2. (a1 <= a2 & a2 <= b1) -> total([[a1, b1], [a2, b2]]) = (max(b1, b2) - a1 + 1)`: unexpected character '['
- **unsorted_input**: The merge function sorts intervals by start before merging, making the result independent of input order.  
  `forall is. let sorted = is.slice().sort((p, q) => p[0] - q[0]) in merge(is) = merge(sorted)`: unexpected character '['
- **three_way_merge**: Three intervals that all overlap are merged into one.  
  `forall a1, b1, a2, b2, a3, b3. (a1 <= a2 & a2 <= a3 & a2 <= b1 & a3 <= b1) -> merge([[a1, b1], [a2, b2], [a3, b3]]) = [[a1, max(b1, b2, b3)]]`: unexpected character '['
- **same_start**: Intervals with the same start are merged by taking the maximum end.  
  `forall a, b1, b2. (b1 >= a & b2 >= a) -> merge([[a, b1], [a, b2]]) = [[a, max(b1, b2)]]`: unexpected character '['
- **total_two_intervals**: For two intervals, total equals the sum of their lengths if they don't overlap, or the length of their union if they do.  
  `forall a1, b1, a2, b2. ((a1 <= a2 & a2 >= b1 -> total([[a1, b1], [a2, b2]]) = (b1 - a1 + 1) + (b2 - a2 + 1)) & (a1 <= a2 & a2 <= b1 -> total([[a1, b1], [a2, b2]]) = max(b1, b2) - a1 + 1))`: unexpected character '['
