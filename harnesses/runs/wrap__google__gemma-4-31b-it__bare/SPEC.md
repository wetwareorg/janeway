# SPEC*

SRC `27c1f5535f5d567ce59d7505ff2c3e0e3cfc6bb139cc1c71c54605af09c2b5f2` · trace head `6f61aebe8706f7a6978e8cafc5eccc4a07ce1c59bbe9771e194fd281b0c0899e`

> Summary written by the generator from the results; only the claims below were tested.

The wrap function raises a ValueError if the width is less than 1. The fill function returns the lines produced by wrap joined by newline characters. The words in the resulting output lines maintain the same order as they appeared in the original input text. Claims regarding empty input handling, specific line width limits, word preservation, and the exact nature of space separation were not corroborated.

## Corroborated (3)

- **width_error**: If width is less than 1, wrap raises a ValueError.  
  `forall x0. (forall x1. (x1 < 1 -> raises_value_error(wrap(x0, x1))))`
- **fill_definition**: The fill function returns the lines from wrap joined by newline characters.  
  `forall x0. (forall x1. (x1 >= 1 -> fill(x0, x1) = join("\n", wrap(x0, x1))))`
- **word_order**: The words in the output lines appear in the same order as they did in the input text.  
  `forall x0. (forall x1. (x1 >= 1 -> join(" ", split(fill(x0, x1))) = join(" ", split(x0))))`

## Ill-formed (4)

- **empty_input**: An empty string or a string consisting only of whitespace results in an empty list of lines.  
  `forall t, w. (w >= 1 & split(t) = []) -> wrap(t, w) = []`: unexpected character '['
- **line_width_limit**: Each line is at most width characters long, unless a single word in the input exceeds that width.  
  `forall t, w. w >= 1 -> forall l. (l in wrap(t, w) -> (len(l) <= w | exists word. (word in split(t) & len(word) > w & l = word)))`: expected a formula at token 12
- **word_preservation**: All words from the original text (as defined by whitespace splitting) are present in the output lines.  
  `forall t, w. w >= 1 -> forall word. (word in split(t) -> exists l. (l in wrap(t, w) & word in split(l)))`: expected a formula at token 12
- **single_space_sep**: Words within each line are separated by exactly one space, with no leading or trailing whitespace.  
  `forall t, w. w >= 1 -> forall l. (l in wrap(t, w) -> l = join(" ", split(l)))`: expected a formula at token 12
