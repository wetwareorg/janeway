# janeway/bend LAWS: what the canonical layer of a claim must satisfy. The
# formula an AI wrote (its "fol") is shown to the user as canon text; these
# laws say that text reads back as exactly that formula, so no two formulas
# share one text.

import Base
import ./fol.bend as F

# LAW: canon reads back: with enough fuel, read_top(canon(f)) is f
law canon_read:
  for  f: F.Fm
  for +n: Nat
  for +h: {F.le(F.cF(f), n) == True{} : Bool}
  {F.read_top(n, F.canon(f)) == Some{f} : Maybe<F.Fm>}

# LAW: canon is injective
# two formulas with the same canon tokens are the same formula
law canon_inj:
  for +f: F.Fm
  for +g: F.Fm
  for  e: {F.canon(f) == F.canon(g) : List<&2, F.Tk>}
  {f == g : F.Fm}
