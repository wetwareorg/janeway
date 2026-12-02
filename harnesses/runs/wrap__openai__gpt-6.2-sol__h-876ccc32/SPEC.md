# SPEC*

SRC `27c1f5535f5d567ce59d7505ff2c3e0e3cfc6bb139cc1c71c54605af09c2b5f2` · trace head `a63344e5287e9f72e541317885fca42204578a016693483b0748cc3dbd5260b8`

> Summary written by the generator from the results; only the claims below were tested.

For positive integer widths, wrap splits text on Python whitespace, discards the original spacing and paragraph breaks, and greedily packs whole words into lines separated by single spaces. Overlong words stay intact on lines of their own, width 1 puts each word on its own line, and text with no words produces no lines. The fill function joins the lines with newlines without adding a trailing newline. Both functions reject integer widths below 1 with ValueError("width must be positive"). The script defaults to width 70 or uses the first argument as the width if Python's int accepts it, ignoring later arguments; at a positive width it prints the filled text followed by a newline. A parsed width below 1 produces no stdout, reports the uncaught ValueError, and exits with status 1. The claim that an invalid integer argument's diagnostic preserves the conversion message verbatim was refuted: ASCII stderr can escape non-ASCII characters.

## Corroborated (11)

- **nonpositive_width**: For any text and integer width below 1, wrap and fill both raise ValueError with the message "width must be positive".  
  `forall x0. (forall x1. (((is_text(x0) & is_integer(x1)) & x1 < 1) -> (wrap_raises(x0, x1, "ValueError", "width must be positive") & fill_raises(x0, x1, "ValueError", "width must be positive"))))`
- **no_words**: At a positive integer width, empty or whitespace-only text yields no lines from wrap and an empty string from fill.  
  `forall x0. (forall x1. ((((is_text(x0) & is_integer(x1)) & x1 >= 1) & split(x0) = empty_list) -> (wrap(x0, x1) = empty_list & fill(x0, x1) = "")))`
- **word_order**: At a positive integer width, splitting the fill result on Python whitespace recovers the input's words in their original order.  
  `forall x0. (forall x1. (((is_text(x0) & is_integer(x1)) & x1 >= 1) -> split(fill(x0, x1)) = split(x0)))`
- **greedy_line_breaks**: At a positive integer width, each line takes the longest prefix of the remaining words that fits with single-space separators, or just the first word if that word exceeds the width.  
  `forall x0. (forall x1. (forall x2. ((((is_text(x0) & is_integer(x1)) & x1 >= 1) & valid_index(wrap(x0, x1), x2)) -> item(wrap(x0, x1), x2) = join(" ", longest_fitting_prefix_or_first(drop(split(x0), words_before_line(wrap(x0, x1), x2)), x1)))))`
- **overlong_words**: At a positive integer width, every word longer than the width appears intact on a line by itself, and no other line exceeds the width.  
  `forall x0. (forall x1. (((is_text(x0) & is_integer(x1)) & x1 >= 1) -> longer_than(wrap(x0, x1), x1) = longer_than(split(x0), x1)))`
- **width_one**: At width 1, wrap returns exactly the list of words produced by Python's whitespace splitting.  
  `forall x0. (is_text(x0) -> wrap(x0, 1) = split(x0))`
- **original_spacing_discarded**: At a positive integer width, texts with the same whitespace-separated words wrap identically, even if their original spacing or paragraph breaks differ.  
  `forall x0. (forall x1. (forall x2. (((((is_text(x0) & is_text(x1)) & is_integer(x2)) & x2 >= 1) & split(x0) = split(x1)) -> wrap(x0, x2) = wrap(x1, x2))))`
- **fill_join**: At a positive integer width, fill joins the lines returned by wrap with newlines without adding a trailing newline.  
  `forall x0. (forall x1. (((is_text(x0) & is_integer(x1)) & x1 >= 1) -> fill(x0, x1) = join("\n", wrap(x0, x1))))`
- **cli_default**: With no width argument, a successful invocation prints the width-70 fill followed by a newline, so empty stdin produces exactly one newline.  
  `forall x0. (((cli_input(x0) & no_arguments(x0)) & io_ok(x0)) -> (stdout(x0) = concat(fill(stdin_text(x0), 70), "\n") & exit_status(x0) = 0))`
- **cli_extra_arguments**: If Python's int converts the first argument to a positive width, the script prints the fill at that width followed by a newline and ignores all later arguments.  
  `forall x0. (forall x1. ((((cli_input(x0) & io_ok(x0)) & first_argument_parses_as(x0, x1)) & x1 >= 1) -> (stdout(x0) = concat(fill(stdin_text(x0), x1), "\n") & exit_status(x0) = 0)))`
- **cli_nonpositive**: If the first argument parses as an integer below 1, the script prints nothing to stdout, reports an uncaught exception with final diagnostic line "ValueError: width must be positive", and exits with status 1.  
  `forall x0. (forall x1. ((((cli_input(x0) & io_ok(x0)) & first_argument_parses_as(x0, x1)) & x1 < 1) -> ((stdout(x0) = "" & last_line(stderr(x0)) = "ValueError: width must be positive") & exit_status(x0) = 1)))`

## Refuted (1)

- **cli_invalid_integer**: If the first argument is rejected by Python's int conversion, the script prints nothing to stdout, reports that conversion's uncaught ValueError, and exits with status 1.  
  `forall x0. (forall x1. (((cli_input(x0) & io_ok(x0)) & first_argument_int_value_error(x0, x1)) -> ((stdout(x0) = "" & last_line(stderr(x0)) = concat("ValueError: ", x1)) & exit_status(x0) = 1)))`  
  counterexample (cli_invalid_integer__invalid_cli_stderr_encoding): `["猫","ascii",1,"b''","ValueError: invalid literal for int() with base 10: '\\u732b'","ValueError: invalid literal for int() with base 10: '猫'"]`
