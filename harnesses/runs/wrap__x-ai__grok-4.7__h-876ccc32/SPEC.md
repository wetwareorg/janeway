# SPEC*

SRC `27c1f5535f5d567ce59d7505ff2c3e0e3cfc6bb139cc1c71c54605af09c2b5f2` · trace head `c7f58a9c6f041fc542c7036b6432e7745792ea51370a7def0b42e60c0c531d9b`

> Summary written by the generator from the results; only the claims below were tested.

wrap.py greedily packs whitespace-separated words into lines of at most the given width without breaking overlong words, and fill joins those lines with newlines and no trailing newline. Non-positive widths (including 0.5) raise ValueError with message width must be positive; positive integer widths accept ordinary strings; blank or whitespace-only input yields no lines and fill returns the empty string; every returned line is non-empty; a single whitespace-free word is kept intact even past width; runs of spaces, tabs, and newlines collapse to single spaces so an original newline is not a hard break when the joined words fit. The CLI with no width argument prints a single whitespace-free stdin word plus print's newline under the default width 70. Exact greedy boundaries hold for the tested literals (hello world fits at 11 not 10; aa bb at 5 not 4; a b c is three lines at width 1; a bb ccc at width 6 is a bb then ccc), and width 2.5 is accepted and splits a b because length 3 exceeds 2.5. Nothing was refuted.

## Corroborated (11)

- **nonpositive_int_width_errors**: For any string and any integer width less than 1, wrap raises ValueError with the message width must be positive.  
  `forall x0. (forall x1. (((is_str(x0) & is_int(x1)) & x1 < 1) -> (raises_value_error(x0, x1) & error_message(x0, x1) = "width must be positive")))`
- **positive_int_width_accepts_str**: For any ordinary string and any integer width of at least 1, wrap does not raise.  
  `forall x0. (forall x1. (((is_str(x0) & is_int(x1)) & x1 >= 1) -> ~raises_value_error(x0, x1)))`
- **blank_input_empty_list**: Empty text or text that is only whitespace produces an empty line list whenever width is a positive integer.  
  `forall x0. (forall x1. ((((is_str(x0) & is_int(x1)) & x1 >= 1) & is_blank(x0)) -> empty_result(wrap(x0, x1))))`
- **words_never_split**: A single whitespace-free word is always returned as one line, even when that line is longer than width.  
  `forall x0. (forall x1. (((((is_str(x0) & is_int(x1)) & x1 >= 1) & no_ws(x0)) & len(x0) >= 1) -> sole_line(wrap(x0, x1), x0)))`
- **whitespace_collapsed_not_hard_breaks**: Runs of spaces, tabs, and newlines are collapsed to single spaces, so an original newline is not kept as a line break when the joined words fit.  
  `forall x0. ((is_int(x0) & x0 >= 5) -> (sole_line(wrap("a   b\n\tc", x0), "a b c") & sole_line(wrap("x\ny", x0), "x y")))`
- **fill_joins_without_trailing_newline**: For a positive integer width, fill is exactly the wrap lines joined by newlines and never ends with a newline.  
  `forall x0. (forall x1. (((is_str(x0) & is_int(x1)) & x1 >= 1) -> (fill(x0, x1) = join_newlines(wrap(x0, x1)) & ~ends_with_newline(fill(x0, x1)))))`
- **blank_fill_is_empty_string**: Filling blank text at a positive integer width returns the empty string, not a newline.  
  `forall x0. (forall x1. ((((is_str(x0) & is_int(x1)) & x1 >= 1) & is_blank(x0)) -> fill(x0, x1) = ""))`
- **no_empty_lines**: Every line wrap returns for a positive integer width is non-empty, because empty split tokens are discarded and a line is appended only when it holds a word.  
  `forall x0. (forall x1. (((is_str(x0) & is_int(x1)) & x1 >= 1) -> ~contains_empty_line(wrap(x0, x1))))`
- **cli_preserves_single_word**: With no width argument, a stdin string that is one whitespace-free word is printed as that word plus the newline added by print, regardless of the default width 70.  
  `forall x0. (((is_str(x0) & no_ws(x0)) & len(x0) >= 1) -> stdout_default(x0) = concat(x0, "\n"))`
- **greedy_fit_examples**: Packing is greedy and exact at the width boundary: hello world fits on one line at width 11 but not 10, aa bb fits at 5 but not 4, a b c becomes three lines at width 1, and a bb ccc at width 6 stays left-greedy as a bb then ccc.  
  `((((two_lines(wrap("hello world", 10), "hello", "world") & sole_line(wrap("hello world", 11), "hello world")) & two_lines(wrap("aa bb", 4), "aa", "bb")) & sole_line(wrap("aa bb", 5), "aa bb")) & three_lines(wrap("a b c", 1), "a", "b", "c")) & two_lines(wrap("a bb ccc", 6), "a bb", "ccc")`
- **non_int_widths_compared_directly**: Width is not required to be an int: 0.5 raises the same ValueError, while 2.5 is accepted and splits a b because the space-separated length 3 exceeds 2.5.  
  `((raises_value_error("hi", 0.5) & error_message("hi", 0.5) = "width must be positive") & ~raises_value_error("a b", 2.5)) & two_lines(wrap("a b", 2.5), "a", "b")`
