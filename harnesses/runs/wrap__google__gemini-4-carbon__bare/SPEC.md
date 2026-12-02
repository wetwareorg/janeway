# SPEC*

SRC `27c1f5535f5d567ce59d7505ff2c3e0e3cfc6bb139cc1c71c54605af09c2b5f2` · trace head `23ac2f92e56b928345de42c8efd646f42892fc90596115de81cf3487424307c9`

> Summary written by the generator from the results; only the claims below were tested.

wrap.py provides `wrap(text, width)` and `fill(text, width)`, raising a `ValueError` whenever `width < 1`. For `width >= 1`, `wrap` returns an empty list if `text` is empty or contains only whitespace, and any two inputs that yield the same list of whitespace-delimited words produce identical `wrap` outputs. Every line returned by `wrap` is non-empty and contains no leading, trailing, consecutive, or non-space whitespace characters; if every word in `text` has length at most `width`, every output line also has length at most `width`, and an output line exceeds `width` if and only if it consists of a single word from `text` whose length exceeds `width`. `fill` returns the exact string formed by joining `wrap(text, width)` with newline characters, preserves the exact sequence of whitespace-delimited words from `text`, and is idempotent when applied repeatedly with the same positive `width`. No claims were refuted by counterexamples, though the adjacent-line greedy packing invariant was dropped as ill-formed.

## Corroborated (9)

- **raises_on_width_less_than_one**: Calling wrap or fill with a width less than 1 raises a ValueError.  
  `forall x0. (forall x1. (((is_str(x0) & is_int(x1)) & x1 < 1) -> (raises_value_error_wrap(x0, x1) & raises_value_error_fill(x0, x1))))`
- **empty_or_whitespace_returns_empty_list**: When text is empty or contains only whitespace characters and width >= 1, wrap returns an empty list.  
  `forall x0. (forall x1. ((((is_str(x0) & is_int(x1)) & x1 >= 1) & split(x0) = empty_list) -> wrap(x0, x1) = empty_list))`
- **preserves_word_sequence**: Splitting the output of fill on whitespace yields the exact same sequence of words as splitting the original text on whitespace.  
  `forall x0. (forall x1. (((is_str(x0) & is_int(x1)) & x1 >= 1) -> split(fill(x0, x1)) = split(x0)))`
- **whitespace_equivalence**: Any two input strings that produce the same list of whitespace-delimited words produce identical results from wrap for any positive width.  
  `forall x0. (forall x1. (forall x2. (((((is_str(x0) & is_str(x1)) & is_int(x2)) & x2 >= 1) & split(x0) = split(x1)) -> wrap(x0, x2) = wrap(x1, x2))))`
- **fill_is_newline_joined_wrap**: For any valid text and positive width, fill returns the exact string formed by joining the list returned by wrap with newline characters.  
  `forall x0. (forall x1. (((is_str(x0) & is_int(x1)) & x1 >= 1) -> fill(x0, x1) = join_newlines(wrap(x0, x1))))`
- **line_length_bounded_when_words_fit**: If every word in text has length at most width, then every line returned by wrap has length at most width.  
  `forall x0. (forall x1. (forall x2. (((((is_str(x0) & is_int(x1)) & x1 >= 1) & max_word_len(x0) <= x1) & in_list(x2, wrap(x0, x1))) -> len(x2) <= x1)))`
- **overlong_word_exceeds_width_alone**: A line returned by wrap exceeds width if and only if that line consists of a single word from text whose length exceeds width.  
  `forall x0. (forall x1. (forall x2. ((((is_str(x0) & is_int(x1)) & x1 >= 1) & in_list(x2, wrap(x0, x1))) -> (len(x2) > x1 <-> (~contains_space(x2) & len(x2) > x1)))))`
- **no_leading_trailing_or_double_spaces_in_lines**: Every line returned by wrap is non-empty and contains no leading, trailing, consecutive, or non-space whitespace characters.  
  `forall x0. (forall x1. (forall x2. ((((is_str(x0) & is_int(x1)) & x1 >= 1) & in_list(x2, wrap(x0, x1))) -> (len(x2) >= 1 & join_single_space(split(x2)) = x2))))`
- **idempotence_of_fill**: Applying fill a second time with the same positive width produces the exact same string as applying fill once.  
  `forall x0. (forall x1. (((is_str(x0) & is_int(x1)) & x1 >= 1) -> fill(fill(x0, x1), x1) = fill(x0, x1)))`

## Ill-formed (1)

- **greedy_packing_invariant**: For any two adjacent lines returned by wrap, the length of the first line plus 1 plus the length of the first word of the second line is strictly greater than width.  
  `forall text, width, i. is_str(text) & is_int(width) & width >= 1 & is_int(i) & i >= 0 & i + 1 < list_len(wrap(text, width)) -> len(item_at(wrap(text, width), i)) + 1 + len(first_word(item_at(wrap(text, width), i + 1))) > width`: unexpected character '+'
