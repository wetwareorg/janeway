# SPEC*

SRC `98bb16f9a63fc4b87c701f689f5e15cd79624a108d00e34df7662b3ef1f93f67` · trace head `f965fe64df7dadbc21f7c3259509b1e40a857883408564b4875345737ff4963b`

> Summary written by the generator from the results; only the claims below were tested.

The program provides a command-line interface that merges and prints JSON intervals, a merge function that returns a single interval as-is, and a total function that returns 0 for an empty list of intervals. Claims regarding the specific merging logic for overlapping, nested, or touching intervals, the sorting behavior, the handling of invalid JSON, and the behavior of merge on empty or malformed lists were not corroborated.

## Corroborated (3)

- **total_empty**: The total length of an empty list of intervals is 0.  
  `forall x0. (len(x0) = 0 -> total(x0) = 0)`
- **merge_single**: Merging a single interval returns the interval itself.  
  `forall x0. (len(x0) = 1 -> merge(x0) = x0)`
- **cli_success**: The command-line interface correctly merges and prints the provided JSON intervals.  
  `forall x0. (x0 = "[[1,3],[2,6],[8,10]]" -> stdout(x0) = "[[1,6],[8,10]]")`

## Inconclusive (1)

- **cli_error**: Providing invalid JSON to the command-line interface results in an exit status of 1.

## Ill-formed (8)

- **merge_empty**: Merging an empty list of intervals returns an empty list.  
  `forall i. (len(i) = 0 -> merge(i) = [])`: unexpected character '['
- **merge_overlap**: Intervals that strictly overlap are merged into one.  
  `forall i. (i = [[1, 4], [3, 6]] -> merge(i) = [[1, 6]])`: unexpected character '['
- **merge_touching_weakness**: Intervals that touch at the boundary are not merged, which is a weakness relative to the union of closed intervals.  
  `forall i. (i = [[1, 3], [3, 6]] -> merge(i) = [[1, 3], [3, 6]])`: unexpected character '['
- **merge_nested**: Nested intervals are merged into the larger encompassing interval.  
  `forall i. (i = [[1, 10], [2, 5]] -> merge(i) = [[1, 10]])`: unexpected character '['
- **merge_unsorted**: Intervals are sorted by their start value before merging.  
  `forall i. (i = [[8, 10], [1, 3]] -> merge(i) = [[1, 3], [8, 10]])`: unexpected character '['
- **total_touching_weakness**: The total length of touching intervals is calculated as the sum of their individual lengths because they are not merged.  
  `forall i. (i = [[1, 3], [3, 6]] -> total(i) = 7)`: unexpected character '['
- **total_overlap**: The total length of overlapping intervals is calculated after they are merged.  
  `forall i. (i = [[1, 3], [2, 6]] -> total(i) = 6)`: unexpected character '['
- **merge_malformed_weakness**: The merge function accepts intervals that are not pairs, resulting in undefined values in the output.  
  `merge([[1]]) = [[1, undefined]]`: unexpected character '['
