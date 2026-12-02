# SPEC*

SRC `27c1f5535f5d567ce59d7505ff2c3e0e3cfc6bb139cc1c71c54605af09c2b5f2` · trace head `9385128737f4aa068bfb6a79c014d8421c8532ffba7b91e96f668a8bcb74c26d`

> Summary written by the generator from the results; only the claims below were tested.

Only one claim survived: for any width greater than 1, there exists text whose last wrapped line is shorter than the width; the analogous claim fails when width equals 1 because no last line can be shorter than one character.

## Corroborated (1)

- **last_line_shorter_possible**: For any width greater than 1, there exists text whose last wrapped line is shorter than the width.  
  `forall x0. (exists x1. (len(x1) > 0 & len(last(wrap(x1, x0))) < x0))`

## Unfalsifiable (3)

- **non_positive_width_error**: wrap raises ValueError with message 'width must be positive' when width is less than 1.  
  critic: The claim is a direct restatement of the implemented behavior and cannot be contradicted by any finite run.
- **newlines_normalized**: Newlines in the input are treated the same as spaces by wrap.  
  critic: The claim is a direct restatement of the implemented behavior (split() treats all whitespace uniformly) and cannot be contradicted by any finite run.
- **fill_function**: fill(text, width) joins the wrapped lines with newlines.  
  critic: The claim is a direct restatement of the implemented behavior and cannot be contradicted by any finite run.

## Ill-formed (8)

- **core_constraint**: Every line produced by wrap(text, width) has at most width characters.  
  `forall t. forall w. forall l in wrap(t, w). len(l) <= w`: expected "." at token 10
- **empty_input**: wrap with an empty string returns an empty list.  
  `forall w. wrap("", w) = []`: unexpected character '['
- **single_word_fits**: A single word that fits in the width becomes a one-line list.  
  `forall w. forall t. (len(t) <= w) -> wrap(t, w) = [t]`: unexpected character '['
- **width_one_constraint**: With width=1, every non-empty input produces one-character lines.  
  `forall t. forall w. ((w = 1) & (t != "")) -> forall l in wrap(t, w). len(l) = 1`: expected "." at token 24
- **main_explicit_width**: The main program with an explicit width argument prints the filled text and exits with status 0.  
  `forall text. forall w. exit_status(main(text, ["prog", str(w)])) = 0 & stdout(main(text, ["prog", str(w)])) = fill(text, w)`: unexpected character '['
- **main_default_width**: The main program with no width argument uses 70 as the default width.  
  `exit_status(main("", ["prog"])) = 0 & stdout(main("", ["prog"])) = fill("", 70)`: unexpected character '['
- **non_empty_lines**: Every line produced by wrap is a non-empty string.  
  `forall t. forall w. forall l in wrap(t, w). l != ""`: expected "." at token 10
- **greedy_example**: wrap('a b c', 3) returns ['a b', 'c'] demonstrating greedy packing.  
  `wrap("a b c", 3) = ["a b", "c"]`: unexpected character '['
