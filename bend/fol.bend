# The canonical layer of janeway's first-order claims (src/fol.rs), as tokens.
# A claim's formula is shown to the user as canon text; reading that text back
# must give the same formula. Variables are de Bruijn levels: KVar{d} is the
# text x<d> (the prefix x, x_, .. is chosen in src/fol.rs::binder).

import Base

type Op is Data:
  OEq{}
  ONe{}
  OLt{}
  OLe{}
  OGt{}
  OGe{}

type Cn is Data:
  CAnd{}
  COr{}
  CImp{}
  CIff{}

type Qn is Data:
  QAll{}
  QEx{}

type Tk is Data:
  KSym{s: String}
  KVar{d: Nat}
  KNum{s: String}
  KStr{s: String}
  KLp{}
  KRp{}
  KCom{}
  KDot{}
  KNot{}
  KTrue{}
  KFalse{}
  KQ{q: Qn}
  KCmp{o: Op}
  KBin{c: Cn}

type Tm is Data:
  TVar{d: Nat}
  TSym{s: String}
  TNum{s: String}
  TStr{s: String}
  TApp{f: String, args: Args}

type Args is Data:
  A1{t: Tm}
  AC{t: Tm, rest: Args}

type Fm is Data:
  FTrue{}
  FFalse{}
  FProp{p: String}
  FPred{p: String, args: Args}
  FCmp{o: Op, a: Tm, b: Tm}
  FNot{g: Fm}
  FBin{c: Cn, a: Fm, b: Fm}
  FQu{q: Qn, b: Fm}

# Printing
# --------
# pa(a, acc): the arguments a, then acc

def pa(a: Args, acc: List<&2, Tk>) -> List<&2, Tk>:
  match a:
    case A1{TVar{d}}:
      KVar{d} <> acc
    case A1{TSym{s}}:
      KSym{s} <> acc
    case A1{TNum{s}}:
      KNum{s} <> acc
    case A1{TStr{s}}:
      KStr{s} <> acc
    case A1{TApp{f, b}}:
      KSym{f} <> KLp{} <> pa(b, KRp{} <> acc)
    case AC{TVar{d}, r}:
      KVar{d} <> KCom{} <> pa(r, acc)
    case AC{TSym{s}, r}:
      KSym{s} <> KCom{} <> pa(r, acc)
    case AC{TNum{s}, r}:
      KNum{s} <> KCom{} <> pa(r, acc)
    case AC{TStr{s}, r}:
      KStr{s} <> KCom{} <> pa(r, acc)
    case AC{TApp{f, b}, r}:
      KSym{f} <> KLp{} <> pa(b, KRp{} <> KCom{} <> pa(r, acc))

def pt(t: Tm, acc: List<&2, Tk>) -> List<&2, Tk>:
  pa(A1{t}, acc)

def Fm.is_cmp(f: Fm) -> Bool:
  match f:
    case FCmp{o, a, b}:
      True{}
    case _:
      False{}

def pf.not(c: Bool, x: List<&2, Tk>, y: List<&2, Tk>) -> List<&2, Tk>:
  match c:
    case True{}:
      KLp{} <> x
    case False{}:
      y

# pf(f, d, acc): f at binding depth d, then acc
def pf(f: Fm, +d: Nat, +acc: List<&2, Tk>) -> List<&2, Tk>:
  match f:
    case FTrue{}:
      KTrue{} <> acc
    case FFalse{}:
      KFalse{} <> acc
    case FProp{p}:
      KSym{p} <> acc
    case FPred{p, a}:
      KSym{p} <> KLp{} <> pa(a, KRp{} <> acc)
    case FCmp{o, a, b}:
      pt(a, KCmp{o} <> pt(b, acc))
    case FNot{+g}:
      KNot{} <> pf.not(Fm.is_cmp(g), pf(g, d, KRp{} <> acc), pf(g, d, acc))
    case FBin{c, a, b}:
      KLp{} <> pf(a, d, KBin{c} <> pf(b, d, KRp{} <> acc))
    case FQu{q, b}:
      KLp{} <> KQ{q} <> KVar{d} <> KDot{} <> pf(b, 1n+d, KRp{} <> acc)

# canon: the outer parentheses of a binary formula or a quantifier dropped
def canon(f: Fm) -> List<&2, Tk>:
  match f:
    case FBin{c, a, b}:
      pf(a, 0n, KBin{c} <> pf(b, 0n, []))
    case FQu{q, b}:
      KQ{q} <> KVar{0n} <> KDot{} <> pf(b, 1n, [])
    case f:
      pf(f, 0n, [])

# Reading
# -------
# read(n, md, ts): ts read in mode md (a formula, a term, or arguments up to
# their closing parenthesis), with fuel n for the recursion

type Md is Data:
  MF{}
  MT{}
  MA{}

type Res is Data:
  RF{f: Fm, rest: List<&2, Tk>}
  RT{t: Tm, rest: List<&2, Tk>}
  RA{a: Args, rest: List<&2, Tk>}
  RE{}

# The tokens to read a call's arguments from: none unless a "(" follows, so a
# bare symbol never reads ahead (the JS and C backends evaluate eagerly).
def Tk.gate(lp: Bool, ts: List<&2, Tk>) -> List<&2, Tk>:
  match lp:
    case True{}:
      ts
    case False{}:
      []

def Tk.lp_head(ts: List<&2, Tk>) -> Bool:
  match ts:
    case KLp{} <> r:
      True{}
    case _:
      False{}

def Tk.cmp_head(ts: List<&2, Tk>) -> Maybe<Op>:
  match ts:
    case KCmp{o} <> r:
      Some{o}
    case _:
      None{}

def Tk.q_head(ts: List<&2, Tk>) -> Maybe<Qn>:
  match ts:
    case KQ{q} <> KVar{d} <> KDot{} <> r:
      Some{q}
    case _:
      None{}

def Tk.tail(ts: List<&2, Tk>) -> List<&2, Tk>:
  match ts:
    case []:
      []
    case h <> r:
      r

# The tokens a quantifier body is read from: none unless a quantifier opens,
# so "(" never reads ahead into its own contents (the backends are eager).
def Tk.body(ts: List<&2, Tk>) -> List<&2, Tk>:
  match ts:
    case KQ{q} <> KVar{d} <> KDot{} <> r:
      r
    case _:
      []

def Res.after(x: Res) -> List<&2, Tk>:
  match x:
    case RF{f, r}:
      Tk.tail(r)
    case RT{t, r}:
      Tk.tail(r)
    case RA{a, r}:
      Tk.tail(r)
    case RE{}:
      []

def Res.cmp(x: Res) -> Maybe<Op>:
  match x:
    case RT{t, r}:
      Tk.cmp_head(r)
    case _:
      None{}

def Rd.sym(s: String, r: List<&2, Tk>, lp: Bool, y: Res) -> Res:
  match lp:
    case True{}:
      match y:
        case RA{a, r2}:
          RT{TApp{s, a}, r2}
        case _:
          RE{}
    case False{}:
      RT{TSym{s}, r}

def Rd.args(x: Res, y: Res) -> Res:
  match x:
    case RT{t, KRp{} <> r}:
      RA{A1{t}, r}
    case RT{t, KCom{} <> r}:
      match y:
        case RA{a, r2}:
          RA{AC{t, a}, r2}
        case _:
          RE{}
    case _:
      RE{}

def Rd.not(x: Res) -> Res:
  match x:
    case RF{g, r}:
      RF{FNot{g}, r}
    case _:
      RE{}

def Rd.qu(q: Qn, x: Res) -> Res:
  match x:
    case RF{b, KRp{} <> r}:
      RF{FQu{q, b}, r}
    case _:
      RE{}

def Rd.par(x: Res, y: Res) -> Res:
  match x:
    case RF{g, KRp{} <> r}:
      RF{g, r}
    case RF{a, KBin{c} <> r}:
      match y:
        case RF{b, KRp{} <> r2}:
          RF{FBin{c, a, b}, r2}
        case _:
          RE{}
    case _:
      RE{}

def Rd.lp(q: Maybe<Qn>, z: Res, x: Res, y: Res) -> Res:
  match q:
    case Some{qq}:
      Rd.qu(qq, z)
    case None{}:
      Rd.par(x, y)

def Rd.pred(t: Tm, r: List<&2, Tk>) -> Res:
  match t:
    case TSym{s}:
      RF{FProp{s}, r}
    case TApp{f, a}:
      RF{FPred{f, a}, r}
    case _:
      RE{}

def Rd.atom(x: Res, c: Maybe<Op>, y: Res) -> Res:
  match x:
    case RT{t, r}:
      match c:
        case Some{o}:
          match y:
            case RT{t2, r2}:
              RF{FCmp{o, t, t2}, r2}
            case _:
              RE{}
        case None{}:
          Rd.pred(t, r)
    case _:
      RE{}

def read(n: Nat, md: Md, +ts: List<&2, Tk>) -> Res:
  match n:
    case 0n:
      RE{}
    case 1n+(+m):
      match md:
        case MT{}:
          match ts:
            case KVar{d} <> r:
              RT{TVar{d}, r}
            case KNum{s} <> r:
              RT{TNum{s}, r}
            case KStr{s} <> r:
              RT{TStr{s}, r}
            case KSym{s} <> +r:
              Rd.sym(s, r, Tk.lp_head(r), read(m, MA{}, Tk.gate(Tk.lp_head(r), Tk.tail(r))))
            case _:
              RE{}
        case MA{}:
          match ts:
            case []:
              RE{}
            case _:
              +x = read(m, MT{}, ts)
              Rd.args(x, read(m, MA{}, Res.after(x)))
        case MF{}:
          match ts:
            case KTrue{} <> r:
              RF{FTrue{}, r}
            case KFalse{} <> r:
              RF{FFalse{}, r}
            case KNot{} <> r:
              Rd.not(read(m, MF{}, r))
            case KLp{} <> +r:
              +x = read(m, MF{}, r)
              Rd.lp(Tk.q_head(r), read(m, MF{}, Tk.body(r)), x, read(m, MF{}, Res.after(x)))
            case _:
              +x = read(m, MT{}, ts)
              Rd.atom(x, Res.cmp(x), read(m, MT{}, Res.after(x)))

def read_top.q(q: Qn, x: Res) -> Maybe<Fm>:
  match x:
    case RF{b, []}:
      Some{FQu{q, b}}
    case _:
      None{}

def read_top.f(x: Res, y: Res) -> Maybe<Fm>:
  match x:
    case RF{a, []}:
      Some{a}
    case RF{a, KBin{c} <> r}:
      match y:
        case RF{b, []}:
          Some{FBin{c, a, b}}
        case _:
          None{}
    case _:
      None{}

def read_top.go(q: Maybe<Qn>, z: Res, x: Res, y: Res) -> Maybe<Fm>:
  match q:
    case Some{qq}:
      read_top.q(qq, z)
    case None{}:
      read_top.f(x, y)

# read_top(n, ts): the canon tokens ts back to a formula
def read_top(+n: Nat, +ts: List<&2, Tk>) -> Maybe<Fm>:
  +x = read(n, MF{}, ts)
  read_top.go(Tk.q_head(ts), read(n, MF{}, Tk.body(ts)), x, read(n, MF{}, Res.after(x)))

# Fuel
# ----
def le(a: Nat, b: Nat) -> Bool:
  match a b:
    case 0n y:
      True{}
    case 1n+x 0n:
      False{}
    case 1n+x 1n+y:
      le(x, y)

# fuel enough to read arguments a, up to their closing parenthesis
def cA(a: Args) -> Nat:
  match a:
    case A1{TApp{f, b}}:
      2n+cA(b)
    case A1{t}:
      2n
    case AC{TApp{f, b}, r}:
      2n+Nat.add(cA(b), cA(r))
    case AC{t, r}:
      2n+cA(r)

def cT(t: Tm) -> Nat:
  match t:
    case TApp{f, b}:
      1n+cA(b)
    case _:
      1n

def cF(f: Fm) -> Nat:
  match f:
    case FTrue{}:
      1n
    case FFalse{}:
      1n
    case FProp{p}:
      2n
    case FPred{p, a}:
      2n+cA(a)
    case FCmp{o, a, b}:
      1n+Nat.add(cT(a), cT(b))
    case FNot{g}:
      2n+cF(g)
    case FBin{c, a, b}:
      1n+Nat.add(cF(a), cF(b))
    case FQu{q, b}:
      1n+cF(b)
