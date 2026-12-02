# SPEC*

SRC `98bb16f9a63fc4b87c701f689f5e15cd79624a108d00e34df7662b3ef1f93f67` · trace head `a1a4583fee18c7632cff03cfcb31e7a1bfdebb4a918d0e141ac3f4f092a06a53`

> Summary written by the generator from the results; only the claims below were tested.

intervals.js exports merge and total. merge sorts by start and extends the previous interval only when the next start is strictly less than the previous end, emitting a fresh pair rather than rewriting the caller's inner arrays. Shared endpoints stay split, so total's inclusive length b-a+1 double-counts a touch; equal starts are order-dependent under a stable sort; inverted ranges are kept and total can return a negative length. As a CLI it JSON-parses argv[2] (falsy becomes []) and prints JSON.stringify(merge(...)), exiting 1 on parse or non-array JSON. Refuted: merge does not mutate the caller's first end to the absorbed end, and a third trailing element is dropped rather than preserved.

## Corroborated (10)

- **doc_sort_empty_examples**: The CLI prints [[1,6],[8,10]] for the documented sample, sorts [[8,10],[1,3]] to [[1,3],[8,10]], and prints [] for [] or a falsy argument.  
  `((stdout("[[1,3],[2,6],[8,10]]") = "[[1,6],[8,10]]" & stdout("[[8,10],[1,3]]") = "[[1,3],[8,10]]") & stdout("[]") = "[]") & stdout("") = "[]"`
- **bad_json_syntax_error**: A truncated JSON argument prints a SyntaxError mentioning Unexpected end of JSON input and exits 1.  
  `contains(stderr("["), "Unexpected end of JSON input") & exit_status("[") = 1`
- **cli_delegates_to_merge**: For JSON arrays of number pairs, CLI stdout is exactly JSON.stringify of merge of the parsed value.  
  `forall x0. (json_array_of_number_pairs(x0) -> stdout(x0) = json_stringify(merge(json_parse(x0))))`
- **merges_only_strict_overlap**: For small integers a<=c<b and any small integer d, merge of [[a,b],[c,d]] is the single interval [[a,max(b,d)]] in canonical JSON.  
  `forall x0. (forall x1. (forall x2. (forall x3. ((((((small_int(x0) & small_int(x1)) & small_int(x2)) & small_int(x3)) & x0 <= x2) & x2 < x1) -> stdout(ivpair(x0, x1, x2, x3)) = one_iv(x0, max(x1, x3))))))`
- **shared_endpoint_not_merged**: Closed intervals that only meet at an endpoint are not merged: for small integers a<=b, [[a,b],[b,b+1]] is unchanged.  
  `forall x0. (forall x1. (((small_int(x0) & small_int(x1)) & x0 <= x1) -> stdout(ivpair(x0, x1, x1, add(x1, 1))) = ivpair(x0, x1, x1, add(x1, 1))))`
- **equal_start_order_dependent**: With equal starts, a point interval placed first is not absorbed, but the same point placed second is absorbed into a longer interval.  
  `forall x0. (forall x1. (((small_int(x0) & small_int(x1)) & x0 < x1) -> (stdout(ivpair(x0, x0, x0, x1)) = ivpair(x0, x0, x0, x1) & stdout(ivpair(x0, x1, x0, x0)) = one_iv(x0, x1))))`
- **total_inclusive_length**: total of a single non-inverted small interval [a,b] is the inclusive integer count b-a+1.  
  `forall x0. (forall x1. (((small_int(x0) & small_int(x1)) & x0 <= x1) -> total(json_parse(one_iv(x0, x1))) = add(sub(x1, x0), 1)))`
- **total_double_counts_touch**: total double-counts a shared endpoint because those intervals are not merged: [[a,b],[b,c]] with a<b<c sums both inclusive lengths.  
  `forall x0. (forall x1. (forall x2. (((((small_int(x0) & small_int(x1)) & small_int(x2)) & x0 < x1) & x1 < x2) -> total(json_parse(ivpair(x0, x1, x1, x2))) = add(add(sub(x1, x0), 1), add(sub(x2, x1), 1)))))`
- **inverted_intervals_accepted**: An inverted pair [a,b] with b<a is kept as-is and total returns the negative inclusive length b-a+1.  
  `forall x0. (forall x1. (((small_int(x0) & small_int(x1)) & x1 < x0) -> (stdout(one_iv(x0, x1)) = one_iv(x0, x1) & total(json_parse(one_iv(x0, x1))) = add(sub(x1, x0), 1))))`
- **non_array_json_exits**: Valid JSON that is not an array, such as null or a number, makes the CLI throw and exit 1.  
  `forall x0. (json_non_array(x0) -> exit_status(x0) = 1)`

## Refuted (2)

- **mutates_caller_end**: merge reuses the caller's inner arrays, so for small integers a<=c<b<d, after merge([[a,b],[c,d]]) the first input pair's end is d.  
  `forall x0. (forall x1. (forall x2. (forall x3. (((((((small_int(x0) & small_int(x1)) & small_int(x2)) & small_int(x3)) & x0 <= x2) & x2 < x1) & x1 < x3) -> first_end_after(x0, x1, x2, x3) = x3))))`  
  counterexample (mutates_caller_end__caller_end_not_rewritten): `{"a":-2147483648,"b":-2147483645,"c":-2147483647,"d":2147483647,"end":-2147483645}`
- **trailing_elements_preserved**: A one-interval list whose inner array has a third element is printed unchanged, not normalized to a pair.  
  `forall x0. (forall x1. (forall x2. (((small_int(x0) & small_int(x1)) & small_int(x2)) -> stdout(triple_json(x0, x1, x2)) = triple_json(x0, x1, x2))))`  
  counterexample (trailing_elements_preserved__third_element_dropped): `{"arg":"[[-2147483648,-2147483648,0]]","stdout":"[[-2147483648,-2147483648]]"}`
