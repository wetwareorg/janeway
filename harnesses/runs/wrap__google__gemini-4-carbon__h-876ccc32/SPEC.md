# SPEC*

SRC `27c1f5535f5d567ce59d7505ff2c3e0e3cfc6bb139cc1c71c54605af09c2b5f2` · trace head `1f9b6a7ec4ecd75b745c068d2e4fc941e1a49a629f46845dcd6ae317b6a89dc3`

> Summary written by the generator from the results; only the claims below were tested.

All twelve claims survived testing and none were refuted. SRC implements greedy word wrapping via wrap(text, width) and fill(text, width), where fill joins the lines produced by wrap with newline characters. It raises ValueError with message "width must be positive" whenever width < 1, returns [] from wrap and "" from fill on empty or whitespace-only strings, preserves the sequence of whitespace-delimited words, keeps lines non-empty and at most width characters when all words fit, and packs greedily so each line plus a space and the next word strictly exceeds width. Its corroborated weaknesses are that str.split() destroys all original whitespace runs and paragraph breaks, overlong words are left unsplit on lines exceeding width, and non-int widths such as True and floats >= 1.0 are accepted. Its CLI wraps stdin at default width 70 (printing a trailing newline and exiting 0), exits non-zero with ValueError on stderr for non-integer or non-positive first arguments, and silently ignores extra arguments after the first.

## Corroborated (12)

- **width_less_than_one_raises_value_error**: Both wrap and fill raise ValueError with exact message "width must be positive" whenever width is less than 1.  
  `forall x0. (forall x1. (((is_str(x0) & is_num(x1)) & x1 < 1) -> (raises_error(call_wrap(x0, x1), "ValueError", "width must be positive") & raises_error(call_fill(x0, x1), "ValueError", "width must be positive"))))`
- **empty_or_whitespace_returns_empty**: For any string containing zero whitespace-delimited words and width >= 1, wrap returns an empty list and fill returns the empty string.  
  `forall x0. (forall x1. ((((is_str(x0) & is_int(x1)) & x1 >= 1) & list_len(split_ws(x0)) = 0) -> (list_len(wrap(x0, x1)) = 0 & fill(x0, x1) = "")))`
- **preserves_word_sequence**: Splitting the output of fill on whitespace yields the exact same sequence of words in the same order as splitting the input text on whitespace.  
  `forall x0. (forall x1. (((is_str(x0) & is_int(x1)) & x1 >= 1) -> split_ws(fill(x0, x1)) = split_ws(x0)))`
- **fill_is_newline_joined_wrap**: For any string and valid width >= 1, fill returns the exact lines produced by wrap joined by newline characters.  
  `forall x0. (forall x1. (((is_str(x0) & is_int(x1)) & x1 >= 1) -> fill(x0, x1) = join_lines(wrap(x0, x1))))`
- **weakness_overlong_word_exceeds_width**: Contrary to the docstring promise, if an input word has length strictly greater than width, wrap places that unsplit word on a line exceeding width characters.  
  `forall x0. (forall x1. ((((is_str(x0) & is_int(x1)) & x1 >= 1) & max_word_len(x0) > x1) -> (max_line_len(wrap(x0, x1)) = max_word_len(x0) & max_line_len(wrap(x0, x1)) > x1)))`
- **bounded_line_length_when_words_fit**: When every word in text has length at most width, every line returned by wrap is non-empty and has length at most width.  
  `forall x0. (forall x1. (forall x2. (((((((is_str(x0) & is_int(x1)) & x1 >= 1) & max_word_len(x0) <= x1) & is_int(x2)) & x2 >= 0) & x2 < list_len(wrap(x0, x1))) -> (str_len(item(wrap(x0, x1), x2)) >= 1 & str_len(item(wrap(x0, x1), x2)) <= x1))))`
- **greedy_packing_maximality**: Greedy wrapping never breaks a line early: for every consecutive pair of lines in wrap(text, width), the length of the first line plus 1 plus the length of the first word of the next line strictly exceeds width.  
  `forall x0. (forall x1. (forall x2. ((((((is_str(x0) & is_int(x1)) & x1 >= 1) & is_int(x2)) & x2 >= 0) & add(x2, 1) < list_len(wrap(x0, x1))) -> add(add(str_len(item(wrap(x0, x1), x2)), 1), str_len(first_word(item(wrap(x0, x1), add(x2, 1))))) > x1)))`
- **weakness_destroys_whitespace_and_paragraphs**: Because wrap uses text.split(), all runs of spaces, tabs, and paragraph breaks are collapsed so any two strings with identical whitespace-split word lists produce identical output.  
  `forall x0. (forall x1. (forall x2. (((((is_str(x0) & is_str(x1)) & is_int(x2)) & x2 >= 1) & split_ws(x0) = split_ws(x1)) -> wrap(x0, x2) = wrap(x1, x2))))`
- **weakness_accepts_float_and_bool_width**: wrap and fill do not check that width is an int, so True is accepted as width 1 and floats >= 1.0 are accepted while False raises ValueError.  
  `forall x0. (is_str(x0) -> ((wrap(x0, true_val) = wrap(x0, 1) & wrap(x0, 5.9) = wrap(x0, 5)) & raises_error(call_wrap(x0, false_val), "ValueError", "width must be positive")))`
- **cli_default_width_and_trailing_newline**: When invoked as a script with no arguments, SRC wraps stdin at default width 70, prints fill(stdin, 70) followed by a trailing newline, and exits with status 0.  
  `forall x0. (is_str(x0) -> ((exit_status(run_cli_no_arg(x0)) = 0 & stdout(run_cli_no_arg(x0)) = concat(fill(x0, 70), "\n")) & stderr(run_cli_no_arg(x0)) = ""))`
- **cli_invalid_or_extra_args_behavior**: In CLI mode, a non-integer or non-positive first argument exits with non-zero status and ValueError on stderr, whereas extra arguments beyond sys.argv[1] are silently ignored.  
  `forall x0. (is_str(x0) -> (((((exit_status(run_cli_one_arg(x0, "0")) != 0 & contains_str(stderr(run_cli_one_arg(x0, "0")), "ValueError: width must be positive")) & exit_status(run_cli_one_arg(x0, "abc")) != 0) & contains_str(stderr(run_cli_one_arg(x0, "abc")), "ValueError")) & exit_status(run_cli_two_args(x0, "10", "ignored")) = 0) & stdout(run_cli_two_args(x0, "10", "ignored")) = concat(fill(x0, 10), "\n")))`
- **concrete_examples**: Concrete examples verify greedy packing at exact boundary width, paragraph collapsing, width 1 word-per-line splitting, and unsplit overlong words.  
  `((fill("a bb ccc dddd", 6) = "a bb\nccc\ndddd" & fill("hello\n\n  world", 20) = "hello world") & fill("supercalifragilistic a", 5) = "supercalifragilistic\na") & fill("x y z", 1) = "x\ny\nz"`
