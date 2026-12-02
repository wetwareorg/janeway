# janeway/bend PROOF: the proofs of LAWS.bend. Fuel facts first, then the
# arguments, terms, comparisons and formulas read back, then canon.

import Base
import ./fol.bend as F
import ./LAWS.bend as Laws

def disc(T: Type, b: Bool) -> Type:
  match b:
    case True{}:
      T
    case False{}:
      Unit

law efq:
  for -T: Type
  for  e: {False{} == True{} : Bool}
  T

def efq(T, e):
  %e : disc(T, _)
  Unit{}

law le_succ_r:
  for  a: Nat
  for  b: Nat
  for +h: {F.le(a, b) == True{} : Bool}
  {F.le(a, 1n+b) == True{} : Bool}

def le_succ_r(a, b, h):
  match a:
    case 0n:
      {==}
    case 1n+x:
      match b:
        case 0n:
          efq({F.le(1n+x, 1n) == True{} : Bool}, h)
        case 1n+y:
          le_succ_r(x, y, h)

law le_add_l:
  for  a: Nat
  for -b: Nat
  for  c: Nat
  for +h: {F.le(Nat.add(a, b), c) == True{} : Bool}
  {F.le(a, c) == True{} : Bool}

def le_add_l(a, b, c, h):
  match a:
    case 0n:
      {==}
    case 1n+x:
      match c:
        case 0n:
          efq({F.le(1n+x, 0n) == True{} : Bool}, h)
        case 1n+z:
          le_add_l(x, b, z, h)

law le_add_r:
  for  a: Nat
  for +b: Nat
  for +c: Nat
  for +h: {F.le(Nat.add(a, b), c) == True{} : Bool}
  {F.le(b, c) == True{} : Bool}

def le_add_r(a, b, c, h):
  match a:
    case 0n:
      h
    case 1n+(+x):
      match c:
        case 0n:
          efq({F.le(b, 0n) == True{} : Bool}, h)
        case 1n+z:
          le_succ_r(b, z, le_add_r(x, b, z, h))

def la.c1(+f: String, +R: List<&2, F.Tk>, +k: Nat, +y: F.Res) -> F.Res:
  F.Rd.args(F.Rd.sym(f, R, True{}, y), F.read(1n+k, F.MA{}, F.Res.after(F.Rd.sym(f, R, True{}, y))))

law la:
  for  a: F.Args
  for +n: Nat
  for +rest: List<&2, F.Tk>
  for +h: {F.le(F.cA(a), n) == True{} : Bool}
  {F.read(n, F.MA{}, F.pa(a, F.KRp{} <> rest)) == F.RA{a, rest} : F.Res}

def la(a, n, rest, h):
  match a n:
    case F.A1{F.TVar{d}} 0n:
      efq({F.read(0n, F.MA{}, F.pa(F.A1{F.TVar{d}}, F.KRp{} <> rest)) == F.RA{F.A1{F.TVar{d}}, rest} : F.Res}, h)
    case F.A1{F.TVar{d}} 1n+m:
      match m:
        case 0n:
          efq({F.read(1n, F.MA{}, F.pa(F.A1{F.TVar{d}}, F.KRp{} <> rest)) == F.RA{F.A1{F.TVar{d}}, rest} : F.Res}, h)
        case 1n+k:
          {==}
    case F.A1{F.TSym{s}} 0n:
      efq({F.read(0n, F.MA{}, F.pa(F.A1{F.TSym{s}}, F.KRp{} <> rest)) == F.RA{F.A1{F.TSym{s}}, rest} : F.Res}, h)
    case F.A1{F.TSym{s}} 1n+m:
      match m:
        case 0n:
          efq({F.read(1n, F.MA{}, F.pa(F.A1{F.TSym{s}}, F.KRp{} <> rest)) == F.RA{F.A1{F.TSym{s}}, rest} : F.Res}, h)
        case 1n+k:
          {==}
    case F.A1{F.TNum{s}} 0n:
      efq({F.read(0n, F.MA{}, F.pa(F.A1{F.TNum{s}}, F.KRp{} <> rest)) == F.RA{F.A1{F.TNum{s}}, rest} : F.Res}, h)
    case F.A1{F.TNum{s}} 1n+m:
      match m:
        case 0n:
          efq({F.read(1n, F.MA{}, F.pa(F.A1{F.TNum{s}}, F.KRp{} <> rest)) == F.RA{F.A1{F.TNum{s}}, rest} : F.Res}, h)
        case 1n+k:
          {==}
    case F.A1{F.TStr{s}} 0n:
      efq({F.read(0n, F.MA{}, F.pa(F.A1{F.TStr{s}}, F.KRp{} <> rest)) == F.RA{F.A1{F.TStr{s}}, rest} : F.Res}, h)
    case F.A1{F.TStr{s}} 1n+m:
      match m:
        case 0n:
          efq({F.read(1n, F.MA{}, F.pa(F.A1{F.TStr{s}}, F.KRp{} <> rest)) == F.RA{F.A1{F.TStr{s}}, rest} : F.Res}, h)
        case 1n+k:
          {==}
    case F.A1{F.TApp{+f, +b}} 0n:
      efq({F.read(0n, F.MA{}, F.pa(F.A1{F.TApp{f, b}}, F.KRp{} <> rest)) == F.RA{F.A1{F.TApp{f, b}}, rest} : F.Res}, h)
    case F.A1{F.TApp{+f, +b}} 1n+m:
      match m:
        case 0n:
          efq({F.read(1n, F.MA{}, F.pa(F.A1{F.TApp{f, b}}, F.KRp{} <> rest)) == F.RA{F.A1{F.TApp{f, b}}, rest} : F.Res}, h)
        case 1n+(+k):
          +R = {F.KLp{} <> F.pa(b, F.KRp{} <> (F.KRp{} <> rest)) : List<&2, F.Tk>}
          Equal.cong(F.Res, F.Res,
            y => la.c1(f, R, k, y),
            F.read(k, F.MA{}, F.pa(b, F.KRp{} <> (F.KRp{} <> rest))),
            F.RA{b, F.KRp{} <> rest},
            la(b, k, F.KRp{} <> rest, h))
    case F.AC{F.TVar{+d}, +r} 0n:
      efq({F.read(0n, F.MA{}, F.pa(F.AC{F.TVar{d}, r}, F.KRp{} <> rest)) == F.RA{F.AC{F.TVar{d}, r}, rest} : F.Res}, h)
    case F.AC{F.TVar{+d}, +r} 1n+m:
      match m:
        case 0n:
          efq({F.read(1n, F.MA{}, F.pa(F.AC{F.TVar{d}, r}, F.KRp{} <> rest)) == F.RA{F.AC{F.TVar{d}, r}, rest} : F.Res}, h)
        case 1n+(+k):
          +P = {F.pa(r, F.KRp{} <> rest) : List<&2, F.Tk>}
          Equal.cong(F.Res, F.Res,
            +y => F.Rd.args(F.RT{F.TVar{d}, F.KCom{} <> P}, y),
            F.read(1n+k, F.MA{}, P),
            F.RA{r, rest},
            la(r, 1n+k, rest, le_succ_r(F.cA(r), k, h)))
    case F.AC{F.TSym{+s}, +r} 0n:
      efq({F.read(0n, F.MA{}, F.pa(F.AC{F.TSym{s}, r}, F.KRp{} <> rest)) == F.RA{F.AC{F.TSym{s}, r}, rest} : F.Res}, h)
    case F.AC{F.TSym{+s}, +r} 1n+m:
      match m:
        case 0n:
          efq({F.read(1n, F.MA{}, F.pa(F.AC{F.TSym{s}, r}, F.KRp{} <> rest)) == F.RA{F.AC{F.TSym{s}, r}, rest} : F.Res}, h)
        case 1n+(+k):
          +P = {F.pa(r, F.KRp{} <> rest) : List<&2, F.Tk>}
          Equal.cong(F.Res, F.Res,
            +y => F.Rd.args(F.RT{F.TSym{s}, F.KCom{} <> P}, y),
            F.read(1n+k, F.MA{}, P),
            F.RA{r, rest},
            la(r, 1n+k, rest, le_succ_r(F.cA(r), k, h)))
    case F.AC{F.TNum{+s}, +r} 0n:
      efq({F.read(0n, F.MA{}, F.pa(F.AC{F.TNum{s}, r}, F.KRp{} <> rest)) == F.RA{F.AC{F.TNum{s}, r}, rest} : F.Res}, h)
    case F.AC{F.TNum{+s}, +r} 1n+m:
      match m:
        case 0n:
          efq({F.read(1n, F.MA{}, F.pa(F.AC{F.TNum{s}, r}, F.KRp{} <> rest)) == F.RA{F.AC{F.TNum{s}, r}, rest} : F.Res}, h)
        case 1n+(+k):
          +P = {F.pa(r, F.KRp{} <> rest) : List<&2, F.Tk>}
          Equal.cong(F.Res, F.Res,
            +y => F.Rd.args(F.RT{F.TNum{s}, F.KCom{} <> P}, y),
            F.read(1n+k, F.MA{}, P),
            F.RA{r, rest},
            la(r, 1n+k, rest, le_succ_r(F.cA(r), k, h)))
    case F.AC{F.TStr{+s}, +r} 0n:
      efq({F.read(0n, F.MA{}, F.pa(F.AC{F.TStr{s}, r}, F.KRp{} <> rest)) == F.RA{F.AC{F.TStr{s}, r}, rest} : F.Res}, h)
    case F.AC{F.TStr{+s}, +r} 1n+m:
      match m:
        case 0n:
          efq({F.read(1n, F.MA{}, F.pa(F.AC{F.TStr{s}, r}, F.KRp{} <> rest)) == F.RA{F.AC{F.TStr{s}, r}, rest} : F.Res}, h)
        case 1n+(+k):
          +P = {F.pa(r, F.KRp{} <> rest) : List<&2, F.Tk>}
          Equal.cong(F.Res, F.Res,
            +y => F.Rd.args(F.RT{F.TStr{s}, F.KCom{} <> P}, y),
            F.read(1n+k, F.MA{}, P),
            F.RA{r, rest},
            la(r, 1n+k, rest, le_succ_r(F.cA(r), k, h)))
    case F.AC{F.TApp{+f, +b}, +r} 0n:
      efq({F.read(0n, F.MA{}, F.pa(F.AC{F.TApp{f, b}, r}, F.KRp{} <> rest)) == F.RA{F.AC{F.TApp{f, b}, r}, rest} : F.Res}, h)
    case F.AC{F.TApp{+f, +b}, +r} 1n+m:
      match m:
        case 0n:
          efq({F.read(1n, F.MA{}, F.pa(F.AC{F.TApp{f, b}, r}, F.KRp{} <> rest)) == F.RA{F.AC{F.TApp{f, b}, r}, rest} : F.Res}, h)
        case 1n+(+k):
          +P = {F.pa(r, F.KRp{} <> rest) : List<&2, F.Tk>}
          +R = {F.KLp{} <> F.pa(b, F.KRp{} <> (F.KCom{} <> P)) : List<&2, F.Tk>}
          +Yb = {F.read(k, F.MA{}, F.pa(b, F.KRp{} <> (F.KCom{} <> P))) : F.Res}
          +Bb = {F.RA{b, F.KCom{} <> P} : F.Res}
          Equal.trans(F.Res, la.c1(f, R, k, Yb), la.c1(f, R, k, Bb), F.RA{F.AC{F.TApp{f, b}, r}, rest},
            Equal.cong(F.Res, F.Res, y => la.c1(f, R, k, y), Yb, Bb, la(b, k, F.KCom{} <> P, le_add_l(F.cA(b), F.cA(r), k, h))),
            Equal.cong(F.Res, F.Res, y => F.Rd.args(F.RT{F.TApp{f, b}, F.KCom{} <> P}, y), F.read(1n+k, F.MA{}, P), F.RA{r, rest},
              la(r, 1n+k, rest, le_succ_r(F.cA(r), k, le_add_r(F.cA(b), F.cA(r), k, h)))))

law le_succ_l:
  for  a: Nat
  for +b: Nat
  for +h: {F.le(1n+a, b) == True{} : Bool}
  {F.le(a, b) == True{} : Bool}

def le_succ_l(a, b, h):
  match b:
    case 0n:
      efq({F.le(a, 0n) == True{} : Bool}, h)
    case 1n+y:
      le_succ_r(a, y, h)

law lt:
  for  t: F.Tm
  for +n: Nat
  for +rest: List<&2, F.Tk>
  for +h: {F.le(F.cT(t), n) == True{} : Bool}
  for +hl: {F.Tk.lp_head(rest) == False{} : Bool}
  {F.read(n, F.MT{}, F.pt(t, rest)) == F.RT{t, rest} : F.Res}

def lt(t, n, rest, h, hl):
  match t n:
    case F.TVar{+d} 0n:
      efq({F.read(0n, F.MT{}, F.pt(F.TVar{d}, rest)) == F.RT{F.TVar{d}, rest} : F.Res}, h)
    case F.TVar{d} 1n+m:
      {==}
    case F.TSym{+s} 0n:
      efq({F.read(0n, F.MT{}, F.pt(F.TSym{s}, rest)) == F.RT{F.TSym{s}, rest} : F.Res}, h)
    case F.TSym{+s} 1n+(+m):
      Equal.cong(Bool, F.Res, c => F.Rd.sym(s, rest, c, F.read(m, F.MA{}, F.Tk.gate(c, F.Tk.tail(rest)))), F.Tk.lp_head(rest), False{}, hl)
    case F.TNum{+s} 0n:
      efq({F.read(0n, F.MT{}, F.pt(F.TNum{s}, rest)) == F.RT{F.TNum{s}, rest} : F.Res}, h)
    case F.TNum{s} 1n+m:
      {==}
    case F.TStr{+s} 0n:
      efq({F.read(0n, F.MT{}, F.pt(F.TStr{s}, rest)) == F.RT{F.TStr{s}, rest} : F.Res}, h)
    case F.TStr{s} 1n+m:
      {==}
    case F.TApp{+f, +b} 0n:
      efq({F.read(0n, F.MT{}, F.pt(F.TApp{f, b}, rest)) == F.RT{F.TApp{f, b}, rest} : F.Res}, h)
    case F.TApp{+f, +b} 1n+(+m):
      Equal.cong(F.Res, F.Res, y => F.Rd.sym(f, F.KLp{} <> F.pa(b, F.KRp{} <> rest), True{}, y), F.read(m, F.MA{}, F.pa(b, F.KRp{} <> rest)), F.RA{b, rest}, la(b, m, rest, h))

def lc.c1(+m: Nat, +y: F.Res) -> F.Res:
  F.Rd.atom(y, F.Res.cmp(y), F.read(m, F.MT{}, F.Res.after(y)))

law lc:
  for  a: F.Tm
  for +o: F.Op
  for +b: F.Tm
  for +n: Nat
  for +rest: List<&2, F.Tk>
  for +h: {F.le(1n+Nat.add(F.cT(a), F.cT(b)), n) == True{} : Bool}
  for +hl: {F.Tk.lp_head(rest) == False{} : Bool}
  {F.read(n, F.MF{}, F.pt(a, F.KCmp{o} <> F.pt(b, rest))) == F.RF{F.FCmp{o, a, b}, rest} : F.Res}

def lc(a, o, b, n, rest, h, hl):
  match a n:
    case F.TVar{+d} 0n:
      efq({F.read(0n, F.MF{}, F.pt(F.TVar{d}, F.KCmp{o} <> F.pt(b, rest))) == F.RF{F.FCmp{o, F.TVar{d}, b}, rest} : F.Res}, h)
    case F.TVar{+d} 1n+(+m):
      +A = {F.TVar{d} : F.Tm}
      +P = {F.KCmp{o} <> F.pt(b, rest) : List<&2, F.Tk>}
      Equal.trans(F.Res, lc.c1(m, F.read(m, F.MT{}, F.pt(A, P))), lc.c1(m, F.RT{A, P}), F.RF{F.FCmp{o, A, b}, rest},
        Equal.cong(F.Res, F.Res, y => lc.c1(m, y), F.read(m, F.MT{}, F.pt(A, P)), F.RT{A, P}, lt(A, m, P, le_add_l(F.cT(A), F.cT(b), m, h), {==})),
        Equal.cong(F.Res, F.Res, y => F.Rd.atom(F.RT{A, P}, Some{o}, y), F.read(m, F.MT{}, F.pt(b, rest)), F.RT{b, rest}, lt(b, m, rest, le_add_r(F.cT(A), F.cT(b), m, h), hl)))
    case F.TSym{+s} 0n:
      efq({F.read(0n, F.MF{}, F.pt(F.TSym{s}, F.KCmp{o} <> F.pt(b, rest))) == F.RF{F.FCmp{o, F.TSym{s}, b}, rest} : F.Res}, h)
    case F.TSym{+s} 1n+(+m):
      +A = {F.TSym{s} : F.Tm}
      +P = {F.KCmp{o} <> F.pt(b, rest) : List<&2, F.Tk>}
      Equal.trans(F.Res, lc.c1(m, F.read(m, F.MT{}, F.pt(A, P))), lc.c1(m, F.RT{A, P}), F.RF{F.FCmp{o, A, b}, rest},
        Equal.cong(F.Res, F.Res, y => lc.c1(m, y), F.read(m, F.MT{}, F.pt(A, P)), F.RT{A, P}, lt(A, m, P, le_add_l(F.cT(A), F.cT(b), m, h), {==})),
        Equal.cong(F.Res, F.Res, y => F.Rd.atom(F.RT{A, P}, Some{o}, y), F.read(m, F.MT{}, F.pt(b, rest)), F.RT{b, rest}, lt(b, m, rest, le_add_r(F.cT(A), F.cT(b), m, h), hl)))
    case F.TNum{+s} 0n:
      efq({F.read(0n, F.MF{}, F.pt(F.TNum{s}, F.KCmp{o} <> F.pt(b, rest))) == F.RF{F.FCmp{o, F.TNum{s}, b}, rest} : F.Res}, h)
    case F.TNum{+s} 1n+(+m):
      +A = {F.TNum{s} : F.Tm}
      +P = {F.KCmp{o} <> F.pt(b, rest) : List<&2, F.Tk>}
      Equal.trans(F.Res, lc.c1(m, F.read(m, F.MT{}, F.pt(A, P))), lc.c1(m, F.RT{A, P}), F.RF{F.FCmp{o, A, b}, rest},
        Equal.cong(F.Res, F.Res, y => lc.c1(m, y), F.read(m, F.MT{}, F.pt(A, P)), F.RT{A, P}, lt(A, m, P, le_add_l(F.cT(A), F.cT(b), m, h), {==})),
        Equal.cong(F.Res, F.Res, y => F.Rd.atom(F.RT{A, P}, Some{o}, y), F.read(m, F.MT{}, F.pt(b, rest)), F.RT{b, rest}, lt(b, m, rest, le_add_r(F.cT(A), F.cT(b), m, h), hl)))
    case F.TStr{+s} 0n:
      efq({F.read(0n, F.MF{}, F.pt(F.TStr{s}, F.KCmp{o} <> F.pt(b, rest))) == F.RF{F.FCmp{o, F.TStr{s}, b}, rest} : F.Res}, h)
    case F.TStr{+s} 1n+(+m):
      +A = {F.TStr{s} : F.Tm}
      +P = {F.KCmp{o} <> F.pt(b, rest) : List<&2, F.Tk>}
      Equal.trans(F.Res, lc.c1(m, F.read(m, F.MT{}, F.pt(A, P))), lc.c1(m, F.RT{A, P}), F.RF{F.FCmp{o, A, b}, rest},
        Equal.cong(F.Res, F.Res, y => lc.c1(m, y), F.read(m, F.MT{}, F.pt(A, P)), F.RT{A, P}, lt(A, m, P, le_add_l(F.cT(A), F.cT(b), m, h), {==})),
        Equal.cong(F.Res, F.Res, y => F.Rd.atom(F.RT{A, P}, Some{o}, y), F.read(m, F.MT{}, F.pt(b, rest)), F.RT{b, rest}, lt(b, m, rest, le_add_r(F.cT(A), F.cT(b), m, h), hl)))
    case F.TApp{+f, +b2} 0n:
      efq({F.read(0n, F.MF{}, F.pt(F.TApp{f, b2}, F.KCmp{o} <> F.pt(b, rest))) == F.RF{F.FCmp{o, F.TApp{f, b2}, b}, rest} : F.Res}, h)
    case F.TApp{+f, +b2} 1n+(+m):
      +A = {F.TApp{f, b2} : F.Tm}
      +P = {F.KCmp{o} <> F.pt(b, rest) : List<&2, F.Tk>}
      Equal.trans(F.Res, lc.c1(m, F.read(m, F.MT{}, F.pt(A, P))), lc.c1(m, F.RT{A, P}), F.RF{F.FCmp{o, A, b}, rest},
        Equal.cong(F.Res, F.Res, y => lc.c1(m, y), F.read(m, F.MT{}, F.pt(A, P)), F.RT{A, P}, lt(A, m, P, le_add_l(F.cT(A), F.cT(b), m, h), {==})),
        Equal.cong(F.Res, F.Res, y => F.Rd.atom(F.RT{A, P}, Some{o}, y), F.read(m, F.MT{}, F.pt(b, rest)), F.RT{b, rest}, lt(b, m, rest, le_add_r(F.cT(A), F.cT(b), m, h), hl)))

law qh_pt:
  for t: F.Tm
  for -acc: List<&2, F.Tk>
  {F.Tk.q_head(F.pt(t, acc)) == None{} : Maybe<F.Qn>}

def qh_pt(t, acc):
  match t:
    case F.TVar{d}:
      {==}
    case F.TSym{s}:
      {==}
    case F.TNum{s}:
      {==}
    case F.TStr{s}:
      {==}
    case F.TApp{f, b}:
      {==}

law qh_pf:
  for f: F.Fm
  for -d: Nat
  for +acc: List<&2, F.Tk>
  {F.Tk.q_head(F.pf(f, d, acc)) == None{} : Maybe<F.Qn>}

def qh_pf(f, d, acc):
  match f:
    case F.FCmp{o, a, b}:
      qh_pt(a, F.KCmp{o} <> F.pt(b, acc))
    case F.FTrue{}:
      {==}
    case F.FFalse{}:
      {==}
    case F.FProp{p}:
      {==}
    case F.FPred{p, a}:
      {==}
    case F.FNot{g}:
      {==}
    case F.FBin{c, a, b}:
      {==}
    case F.FQu{q, b}:
      {==}

def lf.n1(+k: Nat, +r: List<&2, F.Tk>, c: Maybe<F.Qn>) -> F.Res:
  F.Rd.not(F.Rd.lp(c, F.read(k, F.MF{}, F.Tk.drop3(r)), F.read(k, F.MF{}, r), F.read(k, F.MF{}, F.Res.after(F.read(k, F.MF{}, r)))))

def lf.n2(+k: Nat, +y: F.Res) -> F.Res:
  F.Rd.not(F.Rd.par(y, F.read(k, F.MF{}, F.Res.after(y))))

def lf.b1(+k: Nat, +r: List<&2, F.Tk>, c: Maybe<F.Qn>) -> F.Res:
  F.Rd.lp(c, F.read(k, F.MF{}, F.Tk.drop3(r)), F.read(k, F.MF{}, r), F.read(k, F.MF{}, F.Res.after(F.read(k, F.MF{}, r))))

def lf.b2(+k: Nat, +y: F.Res) -> F.Res:
  F.Rd.par(y, F.read(k, F.MF{}, F.Res.after(y)))

def lf.p1(+p: String, +rest: List<&2, F.Tk>, +k: Nat, +c: Bool) -> F.Res:
  lc.c1(1n+k, F.Rd.sym(p, rest, c, F.read(k, F.MA{}, F.Tk.gate(c, F.Tk.tail(rest)))))

law lf:
  for  f: F.Fm
  for +d: Nat
  for +n: Nat
  for +rest: List<&2, F.Tk>
  for +h: {F.le(F.cF(f), n) == True{} : Bool}
  for +hl: {F.Tk.lp_head(rest) == False{} : Bool}
  for +hc: {F.Tk.cmp_head(rest) == None{} : Maybe<F.Op>}
  {F.read(n, F.MF{}, F.pf(f, d, rest)) == F.RF{f, rest} : F.Res}

def lf(f, d, n, rest, h, hl, hc):
  match f:
    case F.FTrue{}:
      match n:
        case 0n:
          efq({F.read(0n, F.MF{}, F.pf(F.FTrue{}, d, rest)) == F.RF{F.FTrue{}, rest} : F.Res}, h)
        case 1n+m:
          {==}
    case F.FFalse{}:
      match n:
        case 0n:
          efq({F.read(0n, F.MF{}, F.pf(F.FFalse{}, d, rest)) == F.RF{F.FFalse{}, rest} : F.Res}, h)
        case 1n+m:
          {==}
    case F.FProp{+p}:
      match n:
        case 0n:
          efq({F.read(0n, F.MF{}, F.pf(F.FProp{p}, d, rest)) == F.RF{F.FProp{p}, rest} : F.Res}, h)
        case 1n+(+m):
          match m:
            case 0n:
              efq({F.read(1n, F.MF{}, F.pf(F.FProp{p}, d, rest)) == F.RF{F.FProp{p}, rest} : F.Res}, h)
            case 1n+(+k):
              Equal.trans(F.Res, lf.p1(p, rest, k, F.Tk.lp_head(rest)), lf.p1(p, rest, k, False{}), F.RF{F.FProp{p}, rest},
                Equal.cong(Bool, F.Res, c => lf.p1(p, rest, k, c), F.Tk.lp_head(rest), False{}, hl),
                Equal.cong(Maybe<F.Op>, F.Res, c => F.Rd.atom(F.RT{F.TSym{p}, rest}, c, F.read(1n+k, F.MT{}, F.Tk.tail(rest))), F.Tk.cmp_head(rest), None{}, hc))
    case F.FPred{+p, +a}:
      match n:
        case 0n:
          efq({F.read(0n, F.MF{}, F.pf(F.FPred{p, a}, d, rest)) == F.RF{F.FPred{p, a}, rest} : F.Res}, h)
        case 1n+(+m):
          match m:
            case 0n:
              efq({F.read(1n, F.MF{}, F.pf(F.FPred{p, a}, d, rest)) == F.RF{F.FPred{p, a}, rest} : F.Res}, h)
            case 1n+(+k):
              +R = {F.KLp{} <> F.pa(a, F.KRp{} <> rest) : List<&2, F.Tk>}
              +X = {F.read(k, F.MA{}, F.pa(a, F.KRp{} <> rest)) : F.Res}
              Equal.trans(F.Res, lc.c1(1n+k, F.Rd.sym(p, R, True{}, X)), lc.c1(1n+k, F.Rd.sym(p, R, True{}, F.RA{a, rest})), F.RF{F.FPred{p, a}, rest},
                Equal.cong(F.Res, F.Res, y => lc.c1(1n+k, F.Rd.sym(p, R, True{}, y)), X, F.RA{a, rest}, la(a, k, rest, h)),
                Equal.cong(Maybe<F.Op>, F.Res, c => F.Rd.atom(F.RT{F.TApp{p, a}, rest}, c, F.read(1n+k, F.MT{}, F.Tk.tail(rest))), F.Tk.cmp_head(rest), None{}, hc))
    case F.FCmp{o, a, b}:
      lc(a, o, b, n, rest, h, hl)
    case F.FNot{g}:
      match g:
        case F.FCmp{+o, +a, +b}:
          match n:
            case 0n:
              efq({F.read(0n, F.MF{}, F.pf(F.FNot{F.FCmp{o, a, b}}, d, rest)) == F.RF{F.FNot{F.FCmp{o, a, b}}, rest} : F.Res}, h)
            case 1n+(+m):
              match m:
                case 0n:
                  efq({F.read(1n, F.MF{}, F.pf(F.FNot{F.FCmp{o, a, b}}, d, rest)) == F.RF{F.FNot{F.FCmp{o, a, b}}, rest} : F.Res}, h)
                case 1n+(+k):
                  +r = {F.pt(a, F.KCmp{o} <> F.pt(b, F.KRp{} <> rest)) : List<&2, F.Tk>}
                  +X = {F.read(k, F.MF{}, r) : F.Res}
                  +Q = {F.RF{F.FCmp{o, a, b}, F.KRp{} <> rest} : F.Res}
                  Equal.trans(F.Res, lf.n1(k, r, F.Tk.q_head(r)), lf.n2(k, Q), F.RF{F.FNot{F.FCmp{o, a, b}}, rest},
                    Equal.trans(F.Res, lf.n1(k, r, F.Tk.q_head(r)), lf.n1(k, r, None{}), lf.n2(k, Q),
                      Equal.cong(Maybe<F.Qn>, F.Res, c => lf.n1(k, r, c), F.Tk.q_head(r), None{}, qh_pt(a, F.KCmp{o} <> F.pt(b, F.KRp{} <> rest))),
                      Equal.cong(F.Res, F.Res, y => lf.n2(k, y), X, Q, lf(F.FCmp{o, a, b}, d, k, F.KRp{} <> rest, h, {==}, {==}))),
                    {==})
        case F.FTrue{}:
          match n:
            case 0n:
              efq({F.read(0n, F.MF{}, F.pf(F.FNot{F.FTrue{}}, d, rest)) == F.RF{F.FNot{F.FTrue{}}, rest} : F.Res}, h)
            case 1n+(+m):
              Equal.cong(F.Res, F.Res, y => F.Rd.not(y), F.read(m, F.MF{}, F.pf(F.FTrue{}, d, rest)), F.RF{F.FTrue{}, rest}, lf(F.FTrue{}, d, m, rest, le_succ_l(F.cF(F.FTrue{}), m, h), hl, hc))
        case F.FFalse{}:
          match n:
            case 0n:
              efq({F.read(0n, F.MF{}, F.pf(F.FNot{F.FFalse{}}, d, rest)) == F.RF{F.FNot{F.FFalse{}}, rest} : F.Res}, h)
            case 1n+(+m):
              Equal.cong(F.Res, F.Res, y => F.Rd.not(y), F.read(m, F.MF{}, F.pf(F.FFalse{}, d, rest)), F.RF{F.FFalse{}, rest}, lf(F.FFalse{}, d, m, rest, le_succ_l(F.cF(F.FFalse{}), m, h), hl, hc))
        case F.FProp{+p}:
          match n:
            case 0n:
              efq({F.read(0n, F.MF{}, F.pf(F.FNot{F.FProp{p}}, d, rest)) == F.RF{F.FNot{F.FProp{p}}, rest} : F.Res}, h)
            case 1n+(+m):
              Equal.cong(F.Res, F.Res, y => F.Rd.not(y), F.read(m, F.MF{}, F.pf(F.FProp{p}, d, rest)), F.RF{F.FProp{p}, rest}, lf(F.FProp{p}, d, m, rest, le_succ_l(F.cF(F.FProp{p}), m, h), hl, hc))
        case F.FPred{+p, +a}:
          match n:
            case 0n:
              efq({F.read(0n, F.MF{}, F.pf(F.FNot{F.FPred{p, a}}, d, rest)) == F.RF{F.FNot{F.FPred{p, a}}, rest} : F.Res}, h)
            case 1n+(+m):
              Equal.cong(F.Res, F.Res, y => F.Rd.not(y), F.read(m, F.MF{}, F.pf(F.FPred{p, a}, d, rest)), F.RF{F.FPred{p, a}, rest}, lf(F.FPred{p, a}, d, m, rest, le_succ_l(F.cF(F.FPred{p, a}), m, h), hl, hc))
        case F.FNot{+g2}:
          match n:
            case 0n:
              efq({F.read(0n, F.MF{}, F.pf(F.FNot{F.FNot{g2}}, d, rest)) == F.RF{F.FNot{F.FNot{g2}}, rest} : F.Res}, h)
            case 1n+(+m):
              Equal.cong(F.Res, F.Res, y => F.Rd.not(y), F.read(m, F.MF{}, F.pf(F.FNot{g2}, d, rest)), F.RF{F.FNot{g2}, rest}, lf(F.FNot{g2}, d, m, rest, le_succ_l(F.cF(F.FNot{g2}), m, h), hl, hc))
        case F.FBin{+c, +a, +b}:
          match n:
            case 0n:
              efq({F.read(0n, F.MF{}, F.pf(F.FNot{F.FBin{c, a, b}}, d, rest)) == F.RF{F.FNot{F.FBin{c, a, b}}, rest} : F.Res}, h)
            case 1n+(+m):
              Equal.cong(F.Res, F.Res, y => F.Rd.not(y), F.read(m, F.MF{}, F.pf(F.FBin{c, a, b}, d, rest)), F.RF{F.FBin{c, a, b}, rest}, lf(F.FBin{c, a, b}, d, m, rest, le_succ_l(F.cF(F.FBin{c, a, b}), m, h), hl, hc))
        case F.FQu{+q, +b}:
          match n:
            case 0n:
              efq({F.read(0n, F.MF{}, F.pf(F.FNot{F.FQu{q, b}}, d, rest)) == F.RF{F.FNot{F.FQu{q, b}}, rest} : F.Res}, h)
            case 1n+(+m):
              Equal.cong(F.Res, F.Res, y => F.Rd.not(y), F.read(m, F.MF{}, F.pf(F.FQu{q, b}, d, rest)), F.RF{F.FQu{q, b}, rest}, lf(F.FQu{q, b}, d, m, rest, le_succ_l(F.cF(F.FQu{q, b}), m, h), hl, hc))
    case F.FBin{+c, +a, +b}:
      match n:
        case 0n:
          efq({F.read(0n, F.MF{}, F.pf(F.FBin{c, a, b}, d, rest)) == F.RF{F.FBin{c, a, b}, rest} : F.Res}, h)
        case 1n+(+m):
          +P = {F.pf(b, d, F.KRp{} <> rest) : List<&2, F.Tk>}
          +r = {F.pf(a, d, F.KBin{c} <> P) : List<&2, F.Tk>}
          +X = {F.read(m, F.MF{}, r) : F.Res}
          +Q = {F.RF{a, F.KBin{c} <> P} : F.Res}
          Equal.trans(F.Res, lf.b1(m, r, F.Tk.q_head(r)), lf.b2(m, Q), F.RF{F.FBin{c, a, b}, rest},
            Equal.trans(F.Res, lf.b1(m, r, F.Tk.q_head(r)), lf.b1(m, r, None{}), lf.b2(m, Q),
              Equal.cong(Maybe<F.Qn>, F.Res, c => lf.b1(m, r, c), F.Tk.q_head(r), None{}, qh_pf(a, d, F.KBin{c} <> P)),
              Equal.cong(F.Res, F.Res, y => lf.b2(m, y), X, Q, lf(a, d, m, F.KBin{c} <> P, le_add_l(F.cF(a), F.cF(b), m, h), {==}, {==}))),
            Equal.cong(F.Res, F.Res, y => F.Rd.par(Q, y), F.read(m, F.MF{}, P), F.RF{b, F.KRp{} <> rest}, lf(b, d, m, F.KRp{} <> rest, le_add_r(F.cF(a), F.cF(b), m, h), {==}, {==})))
    case F.FQu{+q, +b}:
      match n:
        case 0n:
          efq({F.read(0n, F.MF{}, F.pf(F.FQu{q, b}, d, rest)) == F.RF{F.FQu{q, b}, rest} : F.Res}, h)
        case 1n+(+m):
          Equal.cong(F.Res, F.Res, y => F.Rd.qu(q, y), F.read(m, F.MF{}, F.pf(b, 1n+d, F.KRp{} <> rest)), F.RF{b, F.KRp{} <> rest}, lf(b, 1n+d, m, F.KRp{} <> rest, h, {==}, {==}))

def ct.one(+n: Nat, +ts: List<&2, F.Tk>, c: Maybe<F.Qn>) -> Maybe<F.Fm>:
  F.read_top.go(c, F.read(n, F.MF{}, F.Tk.drop3(ts)), F.read(n, F.MF{}, ts), F.read(n, F.MF{}, F.Res.after(F.read(n, F.MF{}, ts))))

def ct.two(+n: Nat, +y: F.Res) -> Maybe<F.Fm>:
  F.read_top.f(y, F.read(n, F.MF{}, F.Res.after(y)))

def Laws.canon_read(f, n, h):
  match f:
    case F.FBin{+c, +a, +b}:
      +P = {F.pf(b, 0n, []) : List<&2, F.Tk>}
      +ts = {F.pf(a, 0n, F.KBin{c} <> P) : List<&2, F.Tk>}
      +Q = {F.RF{a, F.KBin{c} <> P} : F.Res}
      +h1 = {le_succ_l(Nat.add(F.cF(a), F.cF(b)), n, h) : {F.le(Nat.add(F.cF(a), F.cF(b)), n) == True{} : Bool}}
      Equal.trans(Maybe<F.Fm>, ct.one(n, ts, F.Tk.q_head(ts)), ct.two(n, Q), Some{F.FBin{c, a, b}},
        Equal.trans(Maybe<F.Fm>, ct.one(n, ts, F.Tk.q_head(ts)), ct.one(n, ts, None{}), ct.two(n, Q),
          Equal.cong(Maybe<F.Qn>, Maybe<F.Fm>, c => ct.one(n, ts, c), F.Tk.q_head(ts), None{}, qh_pf(a, 0n, F.KBin{c} <> P)),
          Equal.cong(F.Res, Maybe<F.Fm>, y => ct.two(n, y), F.read(n, F.MF{}, ts), Q, lf(a, 0n, n, F.KBin{c} <> P, le_add_l(F.cF(a), F.cF(b), n, h1), {==}, {==}))),
        Equal.cong(F.Res, Maybe<F.Fm>, y => F.read_top.f(Q, y), F.read(n, F.MF{}, P), F.RF{b, []}, lf(b, 0n, n, [], le_add_r(F.cF(a), F.cF(b), n, h1), {==}, {==})))
    case F.FQu{+q, +b}:
      Equal.cong(F.Res, Maybe<F.Fm>, y => F.read_top.q(q, y), F.read(n, F.MF{}, F.pf(b, 1n, [])), F.RF{b, []}, lf(b, 1n, n, [], le_succ_l(F.cF(b), n, h), {==}, {==}))
    case F.FTrue{}:
      +ts = {F.pf(F.FTrue{}, 0n, []) : List<&2, F.Tk>}
      Equal.trans(Maybe<F.Fm>, ct.one(n, ts, F.Tk.q_head(ts)), ct.one(n, ts, None{}), Some{F.FTrue{}},
        Equal.cong(Maybe<F.Qn>, Maybe<F.Fm>, c => ct.one(n, ts, c), F.Tk.q_head(ts), None{}, qh_pf(F.FTrue{}, 0n, [])),
        Equal.cong(F.Res, Maybe<F.Fm>, y => ct.two(n, y), F.read(n, F.MF{}, ts), F.RF{F.FTrue{}, []}, lf(F.FTrue{}, 0n, n, [], h, {==}, {==})))
    case F.FFalse{}:
      +ts = {F.pf(F.FFalse{}, 0n, []) : List<&2, F.Tk>}
      Equal.trans(Maybe<F.Fm>, ct.one(n, ts, F.Tk.q_head(ts)), ct.one(n, ts, None{}), Some{F.FFalse{}},
        Equal.cong(Maybe<F.Qn>, Maybe<F.Fm>, c => ct.one(n, ts, c), F.Tk.q_head(ts), None{}, qh_pf(F.FFalse{}, 0n, [])),
        Equal.cong(F.Res, Maybe<F.Fm>, y => ct.two(n, y), F.read(n, F.MF{}, ts), F.RF{F.FFalse{}, []}, lf(F.FFalse{}, 0n, n, [], h, {==}, {==})))
    case F.FProp{+p}:
      +ts = {F.pf(F.FProp{p}, 0n, []) : List<&2, F.Tk>}
      Equal.trans(Maybe<F.Fm>, ct.one(n, ts, F.Tk.q_head(ts)), ct.one(n, ts, None{}), Some{F.FProp{p}},
        Equal.cong(Maybe<F.Qn>, Maybe<F.Fm>, c => ct.one(n, ts, c), F.Tk.q_head(ts), None{}, qh_pf(F.FProp{p}, 0n, [])),
        Equal.cong(F.Res, Maybe<F.Fm>, y => ct.two(n, y), F.read(n, F.MF{}, ts), F.RF{F.FProp{p}, []}, lf(F.FProp{p}, 0n, n, [], h, {==}, {==})))
    case F.FPred{+p, +a}:
      +ts = {F.pf(F.FPred{p, a}, 0n, []) : List<&2, F.Tk>}
      Equal.trans(Maybe<F.Fm>, ct.one(n, ts, F.Tk.q_head(ts)), ct.one(n, ts, None{}), Some{F.FPred{p, a}},
        Equal.cong(Maybe<F.Qn>, Maybe<F.Fm>, c => ct.one(n, ts, c), F.Tk.q_head(ts), None{}, qh_pf(F.FPred{p, a}, 0n, [])),
        Equal.cong(F.Res, Maybe<F.Fm>, y => ct.two(n, y), F.read(n, F.MF{}, ts), F.RF{F.FPred{p, a}, []}, lf(F.FPred{p, a}, 0n, n, [], h, {==}, {==})))
    case F.FCmp{+o, +a, +b}:
      +ts = {F.pf(F.FCmp{o, a, b}, 0n, []) : List<&2, F.Tk>}
      Equal.trans(Maybe<F.Fm>, ct.one(n, ts, F.Tk.q_head(ts)), ct.one(n, ts, None{}), Some{F.FCmp{o, a, b}},
        Equal.cong(Maybe<F.Qn>, Maybe<F.Fm>, c => ct.one(n, ts, c), F.Tk.q_head(ts), None{}, qh_pf(F.FCmp{o, a, b}, 0n, [])),
        Equal.cong(F.Res, Maybe<F.Fm>, y => ct.two(n, y), F.read(n, F.MF{}, ts), F.RF{F.FCmp{o, a, b}, []}, lf(F.FCmp{o, a, b}, 0n, n, [], h, {==}, {==})))
    case F.FNot{+g}:
      +ts = {F.pf(F.FNot{g}, 0n, []) : List<&2, F.Tk>}
      Equal.trans(Maybe<F.Fm>, ct.one(n, ts, F.Tk.q_head(ts)), ct.one(n, ts, None{}), Some{F.FNot{g}},
        Equal.cong(Maybe<F.Qn>, Maybe<F.Fm>, c => ct.one(n, ts, c), F.Tk.q_head(ts), None{}, qh_pf(F.FNot{g}, 0n, [])),
        Equal.cong(F.Res, Maybe<F.Fm>, y => ct.two(n, y), F.read(n, F.MF{}, ts), F.RF{F.FNot{g}, []}, lf(F.FNot{g}, 0n, n, [], h, {==}, {==})))

def Fm.or(+d: F.Fm, m: Maybe<F.Fm>) -> F.Fm:
  match m:
    case Some{x}:
      x
    case None{}:
      d

law le_refl:
  for a: Nat
  {F.le(a, a) == True{} : Bool}

def le_refl(a):
  match a:
    case 0n:
      {==}
    case 1n+x:
      le_refl(x)

law le_plus_l:
  for  a: Nat
  for -b: Nat
  {F.le(a, Nat.add(a, b)) == True{} : Bool}

def le_plus_l(a, b):
  match a:
    case 0n:
      {==}
    case 1n+x:
      le_plus_l(x, b)

law le_plus_r:
  for  a: Nat
  for +b: Nat
  {F.le(b, Nat.add(a, b)) == True{} : Bool}

def le_plus_r(a, b):
  match a:
    case 0n:
      le_refl(b)
    case 1n+(+x):
      le_succ_r(b, Nat.add(x, b), le_plus_r(x, b))

def Laws.canon_inj(f, g, e):
  +N = {Nat.add(F.cF(f), F.cF(g)) : Nat}
  +E = {Equal.trans(Maybe<F.Fm>, Some{f}, F.read_top(N, F.canon(g)), Some{g},
    Equal.trans(Maybe<F.Fm>, Some{f}, F.read_top(N, F.canon(f)), F.read_top(N, F.canon(g)),
      Equal.sym(Maybe<F.Fm>, F.read_top(N, F.canon(f)), Some{f}, Laws.canon_read(f, N, le_plus_l(F.cF(f), F.cF(g)))),
      Equal.cong(List<&2, F.Tk>, Maybe<F.Fm>, ts => F.read_top(N, ts), F.canon(f), F.canon(g), e)),
    Laws.canon_read(g, N, le_plus_r(F.cF(f), F.cF(g)))) : {Some{f} == Some{g} : Maybe<F.Fm>}}
  Equal.cong(Maybe<F.Fm>, F.Fm, m => Fm.or(f, m), Some{f}, Some{g}, E)
