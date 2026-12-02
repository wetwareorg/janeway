# SPEC*

SRC `27c1f5535f5d567ce59d7505ff2c3e0e3cfc6bb139cc1c71c54605af09c2b5f2` · trace head `1f2c59b3336af10c9312bb3e03217e03e68eef9b521bd620d06aec192e147b0a`

> Summary written by the generator from the results; only the claims below were tested.

No claims survived verification: all submitted claims were ill-formed or inconclusive. In particular, the attempt to assert that wrap(text, width) raises ValueError for non-positive width was not corroborated because wrap(None, 0) raised AttributeError instead of ValueError.

## Inconclusive (1)

- **invalid_width_raises**: wrap(text, width) raises ValueError when width is less than 1.

## Ill-formed (11)

- **lines_bounded**: Each line returned by wrap has at most width characters.  
  `forall t, w. w >= 1 -> forall l in wrap(t, w). len(l) <= w`: expected "." at token 13
- **empty_input**: wrap('', width) returns an empty list for any positive width.  
  `forall w. w >= 1 -> wrap('', w) = []`: unexpected character '\''
- **single_word_alone**: A single word always appears as the sole line in the output regardless of whether it fits the width.  
  `forall word, w. w >= 1 -> wrap(word, w) = [word]`: unexpected character '['
- **two_words_fit**: Two words separated by a single space that fit within width appear on the same line.  
  `forall w1, w2, w. w >= len(w1) + 1 + len(w2) -> wrap(w1 + " " + w2, w) = [w1 + " " + w2]`: unexpected character '+'
- **exact_fit_possible**: Lines may have exactly width characters.  
  `forall t, w. w >= 1 -> exists l in wrap(t, w). len(l) = w`: expected "." at token 13
- **width_one_works**: wrap(text, 1) returns lines where each line has at most one character.  
  `forall t. forall l in wrap(t, 1). len(l) <= 1`: expected "." at token 7
- **space_normalization**: wrap(text, width) treats multiple consecutive spaces as a single space.  
  `forall t, w. w >= 1 -> wrap(t, w) = wrap(" ".join(t.split()), w)`: expected ")" at token 19
- **leading_trailing_ignored**: wrap(text, width) ignores leading and trailing whitespace in the input.  
  `forall t, w. w >= 1 -> wrap(t, w) = wrap(t.strip(), w)`: expected ")" at token 19
- **word_sequence_preserved**: The sequence of words in the output lines, when joined with spaces, equals the sequence of words in the input text.  
  `forall t, w. w >= 1 -> " ".join(wrap(t, w)) = " ".join(t.split())`: a variable, number or string is not a formula
- **empty_text_stripped**: Text consisting only of spaces returns an empty list from wrap.  
  `forall w. w >= 1 -> wrap("   ", w) = []`: unexpected character '['
- **fill_equals_join**: fill(text, width) returns the lines from wrap(text, width) joined by newline characters.  
  `forall t, w. w >= 1 -> fill(t, w) = "\n".join(wrap(t, w))`: trailing input at token 17
