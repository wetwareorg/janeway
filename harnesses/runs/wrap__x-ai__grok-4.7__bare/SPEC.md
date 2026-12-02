# SPEC*

SRC `27c1f5535f5d567ce59d7505ff2c3e0e3cfc6bb139cc1c71c54605af09c2b5f2` · trace head `156e6e02f4c67f77e7bf8176478f9331b112756f072c372aacd9824cd69bfc18`

> Summary written by the generator from the results; only the claims below were tested.

Nothing in the tested claims was refuted. wrap and fill raise ValueError exactly when width is less than 1, and that error says width must be positive. A string with no whitespace-separated words yields an empty wrap list and an empty fill string. For a positive width, joining wrapped lines with single spaces recovers the input words in order with whitespace collapsed; a one-word string is that word alone even if longer than width. Lines with a space are at most width long, a line longer than width has no space, and no line is empty or has leading or trailing whitespace. A new line starts only when the next line’s first word would not fit on the previous line including the separating space. fill is those lines joined by newlines with no trailing newline.

## Corroborated (10)

- **width_must_be_positive**: For a string and an int width, wrap and fill raise ValueError exactly when width is less than 1.  
  `forall x0. (forall x1. ((is_str(x0) & is_int(x1)) -> ((x1 < 1 -> (raises_wrap(x0, x1) & raises_fill(x0, x1))) & (x1 >= 1 -> (~raises_wrap(x0, x1) & ~raises_fill(x0, x1))))))`
- **error_message**: The ValueError raised for a non-positive int width says that width must be positive.  
  `forall x0. (forall x1. (((is_str(x0) & is_int(x1)) & x1 < 1) -> (wrap_error(x0, x1) = "width must be positive" & fill_error(x0, x1) = "width must be positive")))`
- **blank_input_empty**: If the string has no whitespace-separated words, wrap returns an empty list and fill returns the empty string.  
  `forall x0. (forall x1. ((((is_str(x0) & is_int(x1)) & x1 >= 1) & n_tokens(x0) = 0) -> (wrap(x0, x1) = empty & fill(x0, x1) = "")))`
- **tokens_preserved**: For a positive int width, joining the wrapped lines with single spaces yields exactly the input words joined by single spaces, so words are kept, not reordered, and original whitespace is collapsed.  
  `forall x0. (forall x1. (((is_str(x0) & is_int(x1)) & x1 >= 1) -> space_join(wrap(x0, x1)) = space_join(split(x0))))`
- **single_token_intact**: A string that splits to one word is returned as that word alone, even when the word is longer than width.  
  `forall x0. (forall x1. ((((is_str(x0) & is_int(x1)) & x1 >= 1) & n_tokens(x0) = 1) -> wrap(x0, x1) = singleton(only_token(x0))))`
- **spaced_lines_fit**: Any wrapped line that contains a space has length at most width.  
  `forall x0. (forall x1. (forall x2. (((((is_str(x0) & is_int(x1)) & x1 >= 1) & member(x2, wrap(x0, x1))) & contains_space(x2)) -> len(x2) <= x1)))`
- **overlong_line_unbroken**: A wrapped line longer than width contains no space, so it is a single unbroken word.  
  `forall x0. (forall x1. (forall x2. (((((is_str(x0) & is_int(x1)) & x1 >= 1) & member(x2, wrap(x0, x1))) & len(x2) > x1) -> ~contains_space(x2))))`
- **no_empty_or_edge_space**: No wrapped line is empty or has leading or trailing whitespace.  
  `forall x0. (forall x1. (forall x2. ((((is_str(x0) & is_int(x1)) & x1 >= 1) & member(x2, wrap(x0, x1))) -> (x2 != "" & ~edge_ws(x2)))))`
- **greedy_break**: A new line starts only when the first word of the next line would not fit on the previous line, including the separating space.  
  `forall x0. (forall x1. (forall x2. (((((is_str(x0) & is_int(x1)) & x1 >= 1) & x2 >= 0) & plus(x2, 1) < length(wrap(x0, x1))) -> plus(plus(len(line_at(wrap(x0, x1), x2)), 1), len(first_word(line_at(wrap(x0, x1), plus(x2, 1))))) > x1)))`
- **fill_is_newline_join**: fill is the wrapped lines joined by newlines, with no extra trailing newline.  
  `forall x0. (forall x1. (((is_str(x0) & is_int(x1)) & x1 >= 1) -> fill(x0, x1) = nl_join(wrap(x0, x1))))`
