# SPEC*

SRC `98bb16f9a63fc4b87c701f689f5e15cd79624a108d00e34df7662b3ef1f93f67` · trace head `d868c29f59107d2c97e743472733e796fc194267de319118a988290d63fc7126`

> Summary written by the generator from the results; only the claims below were tested.

merge() returns a list sorted by start, and consecutive intervals in the output never overlap in the sense that each interval's start is at least the previous interval's end. The CLI prints the JSON-serialized merged result for valid input and an empty array when no argument is given. No claim was refuted; however, most claims (overlapping_merged, touching_not_merged, empty_input, single_interval_unchanged, nested_interval_absorbed, total_single_interval, total_overcounts_touching, inverted_interval_negative_total) were ill-formed and could not be properly attacked, and invalid_json_nonzero_exit was inconclusive.

## Corroborated (3)

- **output_sorted_by_start**: The output of merge is always sorted by the start of each interval.  
  `forall x0. (is_valid(x0) -> is_sorted_by_start(merge(x0)))`
- **output_non_overlapping**: Consecutive intervals in the merge output never overlap (the start of each is at least the end of the previous).  
  `forall x0. (is_valid(x0) -> is_non_overlapping(merge(x0)))`
- **cli_examples**: The CLI prints the JSON-serialized merged result for valid input and an empty array when no argument is given.  
  `stdout("[[1,3],[2,6],[8,10]]") = "[[1,6],[8,10]]" & stdout("") = "[]"`

## Inconclusive (1)

- **invalid_json_nonzero_exit**: Passing a string that is not valid JSON to the CLI causes a non-zero exit status.

## Ill-formed (8)

- **overlapping_merged**: Two intervals that strictly overlap (start of second is less than end of first, with first starting no later than second) are merged into a single interval spanning from the earlier start to the later end.  
  `forall a, b, c, d. (a <= c & c <= d & c < b -> merge([[a,b],[c,d]]) = [[a, max(b,d)]])`: unexpected character '['
- **touching_not_merged**: Two closed integer intervals that share only their boundary point (end of first equals start of second) are NOT merged, which is incorrect for closed intervals.  
  `forall a, b. (a <= b -> merge([[a,b],[b,add(b,1)]]) = [[a,b],[b,add(b,1)]])`: unexpected character '['
- **empty_input**: An empty list of intervals produces an empty merged list and a total of zero.  
  `merge([]) = [] & total([]) = 0`: unexpected character '['
- **single_interval_unchanged**: A single valid interval is returned unchanged by merge.  
  `forall a, b. (a <= b -> merge([[a,b]]) = [[a,b]])`: unexpected character '['
- **nested_interval_absorbed**: An interval fully contained within another is absorbed, leaving only the outer interval.  
  `forall a, b, c, d. (a <= c & d <= b -> merge([[a,b],[c,d]]) = [[a,b]])`: unexpected character '['
- **total_single_interval**: The total for a single valid interval [a,b] equals the number of integers it covers, which is b - a + 1.  
  `forall a, b. (a <= b -> total([[a,b]]) = add(sub(b, a), 1))`: unexpected character '['
- **total_overcounts_touching**: total overcounts the true union size when intervals touch at a single point, because the shared endpoint is counted twice.  
  `total([[1,3],[3,5]]) = 6`: unexpected character '['
- **inverted_interval_negative_total**: An interval with start greater than end (inverted) produces a negative contribution to total, which is nonsensical for a count of covered integers.  
  `forall a, b. (a > b -> total([[a,b]]) < 0)`: unexpected character '['
