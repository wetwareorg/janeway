# SPEC*

SRC `98bb16f9a63fc4b87c701f689f5e15cd79624a108d00e34df7662b3ef1f93f67` · trace head `6655b0fe477e7c32a6d953d35d9364b4cb8124c77f5aa64b4daf4007d449d358`

> Summary written by the generator from the results; only the claims below were tested.

No claims survived the attacks; every tested property was either ill-formed, unfalsifiable, or refuted by counterexamples.

## Inconclusive (1)

- **total_non_negative**: total(intervals) is always non-negative.

## Unfalsifiable (1)

- **idempotent_merge**: Merging already merged intervals returns the same result.  
  critic: The claim is mathematically true for all inputs where merge does not crash; both sides of the equation either succeed and return identical results or both crash, so no finite run can contradict it.

## Ill-formed (10)

- **empty_merge**: merge([]) returns an empty array.  
  `merge([]) = []`: unexpected character '['
- **single_interval_merge**: Merging a single interval returns that interval unchanged.  
  `forall a, b. merge([[a, b]]) = [[a, b]]`: unexpected character '['
- **sorted_output**: The merged intervals are sorted by their start values.  
  `forall intervals, i, j. (i < j & i < len(merge(intervals)) & j < len(merge(intervals))) -> merge(intervals)[i][0] <= merge(intervals)[j][0]`: unexpected character '['
- **non_overlapping_merged**: Merged intervals do not overlap; each interval's end is <= the next interval's start.  
  `forall intervals, i, j. (i < j & i < len(merge(intervals)) & j < len(merge(intervals))) -> merge(intervals)[i][1] <= merge(intervals)[j][0]`: unexpected character '['
- **preserves_union**: The union of merged intervals equals the union of the input intervals.  
  `forall intervals, x. (exists i. i < len(intervals) & intervals[i][0] <= x & x <= intervals[i][1]) <-> (exists j. j < len(merge(intervals)) & merge(intervals)[j][0] <= x & x <= merge(intervals)[j][1])`: unexpected character '['
- **empty_total**: total([]) returns 0.  
  `total([]) = 0`: unexpected character '['
- **single_interval_total**: total([[a,b]]) returns b - a + 1.  
  `forall a, b. total([[a, b]]) = sub(add(b, 1), a)`: unexpected character '['
- **example_from_comment**: merge([[1,3],[2,6],[8,10]]) returns [[1,6],[8,10]].  
  `merge([[1, 3], [2, 6], [8, 10]]) = [[1, 6], [8, 10]]`: unexpected character '['
- **adjacent_not_merged**: Adjacent intervals like [1,3] and [3,5] are not merged by merge.  
  `merge([[1, 3], [3, 5]]) = [[1, 3], [3, 5]]`: unexpected character '['
- **weakness_invalid_intervals**: merge can return intervals where start > end when given invalid inputs like [[5,3]].  
  `exists intervals, i. i < len(merge(intervals)) & merge(intervals)[i][0] > merge(intervals)[i][1]`: unexpected character '['
