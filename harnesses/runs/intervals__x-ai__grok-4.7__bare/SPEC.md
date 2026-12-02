# SPEC*

SRC `98bb16f9a63fc4b87c701f689f5e15cd79624a108d00e34df7662b3ef1f93f67` · trace head `8fdf51e3d5fde9ab5e258ca807bc6cb53a3e1049202444928f20ed8ec17c8f08`

> Summary written by the generator from the results; only the claims below were tested.

merge copies and sorts intervals by start, then folds left to right, extending the previous end to the max end only when the next start is strictly less than that end. An empty list stays empty. A single interval keeps its endpoints. Strict overlap becomes one interval from the earlier start to the greater end; a gap or a mere endpoint touch leaves both intervals, in start order with original endpoints. When starts differ, input order does not change the result; when starts are equal, order is kept, so a point after a longer interval is absorbed but a point first is not merged into the longer one. Claims that total equals the exact integer sum of (end-start+1), double-counts a shared endpoint as an exact extra 1, or equals the mathematical merged length were refuted: IEEE addition drops units once spans pass 2^53.

## Corroborated (7)

- **empty**: Merging an empty list yields an empty list.  
  `merge(nil) = nil & total(nil) = 0`
- **single_preserved**: A single interval is returned unchanged as a one-element list with the same endpoints.  
  `forall x0. (forall x1. ((len(merge(one(x0, x1))) = 1 & fst_start(merge(one(x0, x1))) = x0) & fst_end(merge(one(x0, x1))) = x1))`
- **strict_overlap_merges**: If the later start is strictly before the earlier end, the two intervals become one starting at the earlier start and ending at the greater end.  
  `forall x0. (forall x1. (forall x2. (forall x3. ((x0 <= x2 & x2 < x1) -> ((len(merge(two(x0, x1, x2, x3))) = 1 & fst_start(merge(two(x0, x1, x2, x3))) = x0) & fst_end(merge(two(x0, x1, x2, x3))) = max(x1, x3))))))`
- **touch_not_merged**: Two intervals that only meet at an endpoint are left as two intervals, not combined.  
  `forall x0. (forall x1. (forall x2. ((x0 <= x1 & x1 <= x2) -> ((len(merge(two(x0, x1, x1, x2))) = 2 & fst_end(merge(two(x0, x1, x1, x2))) = x1) & snd_start(merge(two(x0, x1, x1, x2))) = x1))))`
- **gap_kept**: If the first interval ends before the second starts, both are kept in start order with their original endpoints.  
  `forall x0. (forall x1. (forall x2. (forall x3. (((x0 <= x1 & x1 < x2) & x2 <= x3) -> ((((len(merge(two(x0, x1, x2, x3))) = 2 & fst_start(merge(two(x0, x1, x2, x3))) = x0) & fst_end(merge(two(x0, x1, x2, x3))) = x1) & snd_start(merge(two(x0, x1, x2, x3))) = x2) & snd_end(merge(two(x0, x1, x2, x3))) = x3)))))`
- **distinct_starts_order_irrelevant**: When the two starts differ, swapping input order does not change the merge result.  
  `forall x0. (forall x1. (forall x2. (forall x3. (x0 < x2 -> merge(two(x0, x1, x2, x3)) = merge(two(x2, x3, x0, x1))))))`
- **same_start_order_sensitive**: A point interval followed by a longer interval with the same start is not merged, but the longer one first absorbs the point.  
  `forall x0. (forall x1. (x0 < x1 -> (len(merge(two(x0, x0, x0, x1))) = 2 & len(merge(two(x0, x1, x0, x0))) = 1)))`

## Refuted (3)

- **total_gap_sums_lengths**: For two non-touching intervals in start order, total is the sum of their individual (end - start + 1) lengths.  
  `forall x0. (forall x1. (forall x2. (forall x3. (((x0 <= x1 & x1 < x2) & x2 <= x3) -> total(two(x0, x1, x2, x3)) = add(add(sub(x1, x0), 1), add(sub(x3, x2), 1))))))`  
  counterexample (total_gap_sums_lengths__gap_total_past_mantissa): `{"expected":9007199254740994,"in":[[0,9007199254740992],[9007199254740994,9007199254740994]],"merge":[[0,9007199254740992],[9007199254740994,9007199254740994]],"total":9007199254740992}`
- **total_touch_double_counts**: When two intervals only touch at an endpoint, total counts that shared point twice.  
  `forall x0. (forall x1. (forall x2. ((x0 <= x1 & x1 <= x2) -> total(two(x0, x1, x1, x2)) = add(add(sub(x1, x0), 1), add(sub(x2, x1), 1)))))`  
  counterexample (total_touch_double_counts__touch_total_past_mantissa): `{"expected":9007199254740994,"in":[[0,9007199254740992],[9007199254740992,9007199254740992]],"merge":[[0,9007199254740992],[9007199254740992,9007199254740992]],"total":9007199254740992}`
- **total_overlap_is_merged_length**: When two intervals strictly overlap, total equals the length of the single merged interval.  
  `forall x0. (forall x1. (forall x2. (forall x3. ((x0 <= x2 & x2 < x1) -> total(two(x0, x1, x2, x3)) = add(sub(max(x1, x3), x0), 1)))))`  
  counterexample (total_overlap_is_merged_length__overlap_total_past_mantissa): `{"expected":9007199254740993,"in":[[0,9007199254740992],[1,2]],"merge":[[0,9007199254740992]],"total":9007199254740992}`
