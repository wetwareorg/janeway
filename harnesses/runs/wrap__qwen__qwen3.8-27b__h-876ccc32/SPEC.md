# SPEC*

SRC `27c1f5535f5d567ce59d7505ff2c3e0e3cfc6bb139cc1c71c54605af09c2b5f2` · trace head `e60315659e3c386f2c7eefae6ac247f7a2587ad4bba85468d81cd725b5c89f6a`

> Summary written by the generator from the results; only the claims below were tested.

wrap.py implements a greedy word-wrap: wrap(text, width) splits text on whitespace, then packs tokens onto lines separated by single spaces, starting a new line whenever the next word would exceed the width. When every word fits within the width, every output line is at most width characters long. The result is an empty list if and only if the text contains no non-whitespace tokens. A width less than 1 raises a ValueError with the message 'width must be positive'. fill(text, width) produces the same content as wrap but as a single string with lines joined by newline characters. A single word longer than the width is placed on its own line, exceeding the width limit rather than being split or rejected. The output depends only on the sequence of whitespace-delimited tokens, not on the specific whitespace characters or their counts between them. The CLI prints the wrapped text followed by a trailing newline; with no width argument it defaults to 70. The behavior of the CLI with a non-integer width argument was inconclusive and is not asserted here.

## Corroborated (7)

- **all_lines_fit_when_words_fit**: When every whitespace-delimited word in the text is at most width characters long, every output line is at most width characters long.  
  `forall x0. (forall x1. (x1 >= 1 -> (max_word_len(x0) <= x1 -> all_fit(wrap(x0, x1), x1))))`
- **empty_result_iff_no_tokens**: The result is an empty list if and only if the text contains no non-whitespace tokens.  
  `forall x0. (forall x1. (x1 >= 1 -> (len(wrap(x0, x1)) = 0 <-> has_no_tokens(x0))))`
- **width_must_be_positive**: A width less than 1 raises a ValueError with the message 'width must be positive'.  
  `forall x0. (forall x1. (x1 < 1 -> raises_value_error(wrap(x0, x1))))`
- **fill_joins_with_newline**: fill produces the same content as wrap but as a single string with lines joined by newline characters.  
  `forall x0. (forall x1. (x1 >= 1 -> fill(x0, x1) = join_newline(wrap(x0, x1))))`
- **overlong_word_overflows**: A single word longer than the width is placed on its own line, exceeding the width limit rather than being split or rejected.  
  `exists x0. (exists x1. ((x1 >= 1 & len(wrap(x0, x1)) = 1) & len(line_at(wrap(x0, x1), 0)) > x1))`
- **output_depends_only_on_tokens**: The output depends only on the sequence of whitespace-delimited tokens, not on the specific whitespace characters or their counts between them.  
  `forall x0. (forall x1. (forall x2. (x2 >= 1 -> (tokens(x0) = tokens(x1) -> wrap(x0, x2) = wrap(x1, x2)))))`
- **cli_output_and_default**: The CLI prints the wrapped text followed by a trailing newline; with no width argument it defaults to 70.  
  `cli_stdout("hello world", "5") = "hello\nworld\n" & cli_stdout("hello", "") = "hello\n"`

## Inconclusive (1)

- **cli_nonint_arg_crashes**: A non-integer width argument causes the CLI to crash with a non-zero exit status.

## Ill-formed (3)

- **single_word_within_width**: A single word that fits within the width produces exactly one line containing just that word.  
  `forall w. (w >= 5 -> wrap("hello", w) = ["hello"])`: unexpected character '['
- **whitespace_collapse_examples**: Tabs, newlines, and multiple spaces are all collapsed to a single space; leading and trailing whitespace is stripped.  
  `wrap("a\tb", 10) = ["a b"] & wrap("a\nb", 10) = ["a b"] & wrap("  a  b  ", 10) = ["a b"]`: unexpected character '['
- **greedy_packing_examples**: Words are greedily packed: a word is appended to the current line if it fits with a single space, otherwise a new line begins.  
  `wrap("a b c", 4) = ["a b", "c"] & wrap("a b c d", 4) = ["a b", "c d"]`: unexpected character '['
