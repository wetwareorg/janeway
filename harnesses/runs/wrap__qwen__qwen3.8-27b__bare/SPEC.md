# SPEC*

SRC `27c1f5535f5d567ce59d7505ff2c3e0e3cfc6bb139cc1c71c54605af09c2b5f2` · trace head `f555cc8b7ba8806908356177c355603a95abc77bcd7b2d2facabb8a535bd04f5`

> Summary written by the generator from the results; only the claims below were tested.

The function wrap(text, width) raises a ValueError when width is less than 1, and it preserves the sequence of words from the input: reading the output lines left to right and top to bottom yields the same word order as the input. The claim that all whitespace is always collapsed to a single space in the output was refuted—when the width is too small for two words to share a line, they are separated by a newline rather than a space. The claim that re-wrapping already-wrapped text at the same width is idempotent was also refuted, since the greedy algorithm can pack words more tightly than the original wrapping did.

## Corroborated (2)

- **width_must_be_positive**: Calling wrap with a width less than 1 raises a ValueError.  
  `forall x0. (x0 < 1 -> ~P(wrap("", x0)))`
- **word_order_preserved**: The sequence of words in the output lines, read left to right and top to bottom, matches the sequence of words in the input.  
  `forall x0. (forall x1. (x1 >= 1 -> words_in_order(wrap(x0, x1)) = words_in_order(x0)))`

## Refuted (2)

- **whitespace_collapsed**: Multiple consecutive whitespace characters between words are collapsed to a single space in the output.  
  `forall x0. (x0 >= 1 -> fill("a\t\t\tb", x0) = "a b")`  
  counterexample (whitespace_collapsed__test_small_width_separates_words): `{"actual":"a\nb","expected":"a b","width":1}`  
  counterexample (whitespace_collapsed__test_width_2_also_fails): `{"actual":"a\nb","expected":"a b","width":2}`
- **idempotent_on_already_wrapped**: Wrapping text that is already wrapped at the same width (with no line exceeding width and all words fitting) produces the same lines.  
  `forall x0. (forall x1. ((x1 >= 1 & P(already_wrapped(x0, x1))) -> wrap(x0, x1) = lines_of(x0)))`  
  counterexample (idempotent_on_already_wrapped__test_greedy_rewrap_changes_lines): `{"original_lines":["ab cd","e f"],"rewrapped_lines":["ab cd e","f"],"text":"ab cd\ne f","width":7}`

## Unfalsifiable (1)

- **fill_joins_with_newline**: fill produces the same result as joining the output of wrap with newline characters.  
  critic: This is a tautological restatement of the definition of fill; no finite run could contradict it because fill is literally defined as '\n'.join(wrap(text, width)).

## Ill-formed (5)

- **no_line_exceeds_width_for_short_words**: If every word in the input is at most width characters long, no output line exceeds width characters.  
  `forall t, w. (w >= 1 & forall x. P(word_of(x, t)) -> len(x) <= w) -> forall l. P(line_of(l, wrap(t, w))) -> len(l) <= w)`: trailing input at token 55
- **long_word_exceeds_width**: A single word longer than width is placed on its own line and that line exceeds width characters.  
  `forall w, x. (w >= 1 & len(x) > w) -> exists l. P(line_of(l, wrap(x, w))) & len(l) > w)`: trailing input at token 42
- **empty_input_gives_empty_list**: Wrapping an empty string or a string with only whitespace produces an empty list.  
  `forall w. w >= 1 -> wrap("", w) = [] & wrap("   ", w) = []`: unexpected character '['
- **single_word_shorter_than_width**: A single word whose length is at most width produces a list containing just that word.  
  `forall x, w. (w >= 1 & len(x) <= w) -> wrap(x, w) = [x]`: unexpected character '['
- **greedy_packing**: A word is placed on the current line if and only if it fits (current line length + 1 + word length <= width).  
  `forall l, x, w. (w >= 1 & len(l) + 1 + len(x) <= w) -> P(fits(x, l, w))`: unexpected character '+'
