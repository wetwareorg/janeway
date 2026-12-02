# SPEC*

SRC `27c1f5535f5d567ce59d7505ff2c3e0e3cfc6bb139cc1c71c54605af09c2b5f2` · trace head `ddc049fb1385ed231137d3f222397810ab6fca6360afc4dafd214f4b90d8f9fd`

> Summary written by the generator from the results; only the claims below were tested.

The program provides a greedy word-wrapping utility where the wrap function splits text into lines of at most a specified width, although words exceeding this width are not split and occupy their own line. The fill function returns these wrapped lines joined by newline characters. The utility collapses all internal whitespace sequences into single spaces and is insensitive to trailing whitespace in the input. The number of lines produced is always less than or equal to the number of words in the input. The claim that the program handles all inputs within the width limit was refuted because the program crashes if the width is less than 1.

## Corroborated (6)

- **core_wrap**: The wrap function splits text into lines such that each line is at most the specified width, unless a single word exceeds that width.  
  `forall x0. (forall x1. (x1 >= 1 -> (forall x2. (member(x2, wrap(x0, x1)) -> (len(x2) <= x1 | (exists x3. (member(x3, split(x0)) & x2 = x3)))))))`
- **fill_definition**: The fill function returns the wrapped lines joined by newline characters.  
  `forall x0. (forall x1. (x1 >= 1 -> fill(x0, x1) = join("\n", wrap(x0, x1))))`
- **long_word_behavior**: Words longer than the width are not split and will occupy their own line, exceeding the width limit.  
  `forall x0. (forall x1. (x1 >= 1 & (exists x2. ((member(x2, split(x0)) & len(x2) > x1) -> (exists x3. (member(x3, wrap(x0, x1)) & len(x3) > x1))))))`
- **whitespace_collapsing**: All sequences of whitespace are collapsed into single spaces in the output.  
  `fill("a  b", 10) = "a b" & fill("a\nb", 10) = "a b"`
- **word_count_limit**: The number of lines produced is always less than or equal to the number of words in the input.  
  `forall x0. (forall x1. (x1 >= 1 -> len(wrap(x0, x1)) <= len(split(x0))))`
- **whitespace_insensitivity**: The output is identical regardless of the amount of trailing whitespace in the input.  
  `forall x0. (forall x1. (x1 >= 1 -> fill(x0, x1) = fill(concat(x0, "  "), x1)))`

## Refuted (1)

- **exact_width_fit**: If the total length of the text is within the width limit, it results in at most one line.  
  `forall x0. (forall x1. (len(x0) <= x1 -> len(wrap(x0, x1)) <= 1))`  
  counterexample (exact_width_fit__check_exact_width_fit): `"width must be positive"`

## Inconclusive (2)

- **cli_invalid_width_type**: Providing a non-integer width argument causes the program to exit with a non-zero status.
- **cli_invalid_width_value**: Providing a width less than 1 causes the program to exit with a non-zero status.

## Ill-formed (3)

- **empty_input**: Empty input text results in an empty list of lines and an empty fill string for any positive width.  
  `forall w. (w >= 1 -> wrap("", w) = [] & fill("", w) = "")`: unexpected character '['
- **cli_default_width**: The command-line interface defaults to a width of 70 characters if no argument is provided.  
  `stdout("a b", ["wrap.py"]) = "a b\n"`: unexpected character '['
- **cli_custom_width**: The command-line interface accepts a width argument to control wrapping.  
  `stdout("a b", ["wrap.py", "1"]) = "a\nb\n"`: unexpected character '['
