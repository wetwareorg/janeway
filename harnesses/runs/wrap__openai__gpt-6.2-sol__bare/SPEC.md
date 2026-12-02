# SPEC*

SRC `27c1f5535f5d567ce59d7505ff2c3e0e3cfc6bb139cc1c71c54605af09c2b5f2` · trace head `6f322ae65d7eeca9266b07e6d26258911316e854eb68abc46a5497289f638dbf`

> Summary written by the generator from the results; only the claims below were tested.

For string input, wrap and fill both raise ValueError with the message 'width must be positive' if the integer width is less than one. At positive integer widths, wrap returns an empty list exactly when Python's default split finds no words. Each output line is nonempty, with one space between words and no leading or trailing whitespace. A line can exceed the width only if it contains a single word, and appending the first word of the next line with a separating space would exceed the width. fill joins the lines with single newlines and adds no trailing newline; splitting its result on whitespace recovers the original word sequence, including duplicates. The unconditional claim that the script prints the filled text with a final newline when run without arguments was refuted: stdout can fail to encode text that fill returns successfully.

## Corroborated (7)

- **invalid_width**: For string input, wrap and fill both raise ValueError with the message 'width must be positive' when the integer width is less than one.  
  `forall x0. (forall x1. (((String(x0) & Integer(x1)) & x1 < 1) -> (WrapRaisesValueError(x0, x1, "width must be positive") & FillRaisesValueError(x0, x1, "width must be positive"))))`
- **no_words**: At any positive integer width, wrap returns an empty list if and only if Python's default split finds no words.  
  `forall x0. (forall x1. (((String(x0) & Integer(x1)) & x1 >= 1) -> (wrap(x0, x1) = empty_list <-> split(x0) = empty_list)))`
- **preserve_word_sequence**: At a positive integer width, splitting the filled text on whitespace recovers the original sequence of words, including duplicates.  
  `forall x0. (forall x1. (((String(x0) & Integer(x1)) & x1 >= 1) -> split(fill(x0, x1)) = split(x0)))`
- **normalize_line_spacing**: At a positive integer width, every line returned by wrap is nonempty and has exactly one space between words, with no leading or trailing whitespace.  
  `forall x0. (forall x1. (forall x2. ((((String(x0) & Integer(x1)) & x1 >= 1) & Member(x2, wrap(x0, x1))) -> (x2 != "" & x2 = join(" ", split(x2))))))`
- **overlong_lines**: A line returned by wrap exceeds the positive integer width only if it consists of a single word.  
  `forall x0. (forall x1. (forall x2. (((((String(x0) & Integer(x1)) & x1 >= 1) & Member(x2, wrap(x0, x1))) & len(x2) > x1) -> len(split(x2)) = 1)))`
- **greedy_breaks**: At a positive integer width, for every pair of consecutive lines returned by wrap, appending the first word of the second line to the first line with a separating space would make it exceed the width.  
  `forall x0. (forall x1. (forall x2. (forall x3. ((((String(x0) & Integer(x1)) & x1 >= 1) & Consecutive(x2, x3, wrap(x0, x1))) -> len(concat(concat(x2, " "), first(split(x3)))) > x1))))`
- **fill_joins_lines**: At a positive integer width, fill joins the lines returned by wrap with a single newline between consecutive lines and adds no trailing newline.  
  `forall x0. (forall x1. (((String(x0) & Integer(x1)) & x1 >= 1) -> (fill(x0, x1) = join("\n", wrap(x0, x1)) & ~EndsWith(fill(x0, x1), "\n"))))`

## Refuted (1)

- **cli_default_width**: With no command-line arguments beyond the script name, the script reads all of standard input, fills it at width 70, and prints the result followed by a newline.  
  `forall x0. (String(x0) -> cli_output(x0, empty_list) = concat(fill(x0, 70), "\n"))`  
  counterexample (cli_default_width__cli_encoding_mismatch): `{"error":["UnicodeEncodeError: 'ascii' codec can't encode character '\\xe9' in position 3: ordinal not in range(128)"],"expected":"café 猫 next\n","input":"café 猫\nnext","returncode":1,"stdout":"","stdout_encoding":"ascii:strict"}`
