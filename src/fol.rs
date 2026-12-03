//! First-order logic: the formal core of a SPEC claim, and its assembly set.
//!
//! Grammar (ASCII or Unicode):
//!   formula := ("forall" | "exists" | ∀ | ∃) var ([","] var)* "." formula | iff
//!   iff     := implies ("<->" implies)*          implies := or ["->" implies]
//!   or      := and ("|" and)*                     and     := unary ("&" unary)*
//!   unary   := ("~" | "!" | ¬) unary | "(" formula ")" | "true" | "false" | atom
//!   atom    := term [("=" | "!=" | "<" | "<=" | ">" | ">=") term]
//!   term    := ident ["(" term ("," term)* ")"] | number | "string"
//! Identifiers bound by a quantifier are variables; every other identifier is a constant,
//! function or predicate symbol. `parse_closed` (protocol 2) also requires a closed formula:
//! a bare identifier in a term must be bound, and a constant is written `c()`. Bound variables are renamed by binding depth (x0, x1, ...),
//! so alpha-equivalent formulas have one canonical form.

use std::collections::{BTreeMap, BTreeSet};

#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Term {
    Var(usize),
    Sym(String),
    Num(String),
    Str(String),
    App(String, Vec<Term>),
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub enum F {
    True,
    False,
    Pred(String, Vec<Term>),
    Not(Box<F>),
    And(Box<F>, Box<F>),
    Or(Box<F>, Box<F>),
    Implies(Box<F>, Box<F>),
    Iff(Box<F>, Box<F>),
    Forall(Box<F>),
    Exists(Box<F>),
}

const CMP: [&str; 6] = ["=", "!=", "<", "<=", ">", ">="];

#[derive(Clone, Debug, PartialEq)]
enum Tok {
    Id(String),
    Num(String),
    Str(String),
    Op(&'static str),
}

fn lex(s: &str) -> Result<Vec<Tok>, String> {
    let c: Vec<char> = s.chars().collect();
    let mut i = 0;
    let mut out = Vec::new();
    let ops: [(&str, &'static str); 21] = [
        ("<->", "<->"),
        ("->", "->"),
        ("!=", "!="),
        ("<=", "<="),
        (">=", ">="),
        ("=", "="),
        ("<", "<"),
        (">", ">"),
        ("(", "("),
        (")", ")"),
        (",", ","),
        (".", "."),
        ("~", "~"),
        ("!", "~"),
        ("&", "&"),
        ("|", "|"),
        ("¬", "~"),
        ("∧", "&"),
        ("∨", "|"),
        ("→", "->"),
        ("↔", "<->"),
    ];
    'outer: while i < c.len() {
        let ch = c[i];
        if ch.is_whitespace() {
            i += 1;
            continue;
        }
        match ch {
            '∀' => {
                out.push(Tok::Id("forall".into()));
                i += 1;
                continue;
            }
            '∃' => {
                out.push(Tok::Id("exists".into()));
                i += 1;
                continue;
            }
            '≠' => {
                out.push(Tok::Op("!="));
                i += 1;
                continue;
            }
            '≤' => {
                out.push(Tok::Op("<="));
                i += 1;
                continue;
            }
            '≥' => {
                out.push(Tok::Op(">="));
                i += 1;
                continue;
            }
            _ => {}
        }
        if ch.is_ascii_alphabetic() || ch == '_' {
            let st = i;
            while i < c.len() && (c[i].is_ascii_alphanumeric() || c[i] == '_' || c[i] == '\'') {
                i += 1;
            }
            out.push(Tok::Id(c[st..i].iter().collect()));
            continue;
        }
        if ch.is_ascii_digit()
            || (ch == '-'
                && i + 1 < c.len()
                && c[i + 1].is_ascii_digit()
                && !matches!(
                    out.last(),
                    Some(Tok::Id(_)) | Some(Tok::Num(_)) | Some(Tok::Str(_)) | Some(Tok::Op(")"))
                ))
        {
            let st = i;
            i += 1;
            while i < c.len() && c[i].is_ascii_digit() {
                i += 1;
            }
            if i + 1 < c.len() && c[i] == '.' && c[i + 1].is_ascii_digit() {
                i += 1;
                while i < c.len() && c[i].is_ascii_digit() {
                    i += 1;
                }
            }
            out.push(Tok::Num(c[st..i].iter().collect()));
            continue;
        }
        if ch == '"' {
            let mut v = String::new();
            i += 1;
            while i < c.len() && c[i] != '"' {
                if c[i] == '\\' && i + 1 < c.len() {
                    i += 1;
                    v.push(match c[i] {
                        'n' => '\n',
                        't' => '\t',
                        'r' => '\r',
                        'b' => '\u{8}',
                        'f' => '\u{c}',
                        'u' => {
                            let hex: String = c.iter().skip(i + 1).take(4).collect();
                            let ch = u32::from_str_radix(&hex, 16)
                                .ok()
                                .filter(|_| hex.len() == 4)
                                .and_then(char::from_u32)
                                .ok_or_else(|| format!("bad escape \\u{hex}"))?;
                            i += 4;
                            ch
                        }
                        x @ ('\\' | '"' | '/') => x,
                        x => return Err(format!("unsupported escape \\{x}")),
                    });
                } else {
                    v.push(c[i]);
                }
                i += 1;
            }
            if i >= c.len() {
                return Err("unterminated string".into());
            }
            i += 1;
            out.push(Tok::Str(v));
            continue;
        }
        for (pat, tok) in ops {
            let p: Vec<char> = pat.chars().collect();
            if c[i..].starts_with(&p) {
                out.push(Tok::Op(tok));
                i += p.len();
                continue 'outer;
            }
        }
        return Err(format!("unexpected character {ch:?}"));
    }
    Ok(out)
}

struct P {
    closed: bool,
    t: Vec<Tok>,
    i: usize,
    scope: Vec<String>,
    used: Vec<bool>,
}

impl P {
    fn peek(&self) -> Option<&Tok> {
        self.t.get(self.i)
    }
    fn eat(&mut self, op: &str) -> bool {
        if matches!(self.peek(), Some(Tok::Op(o)) if *o == op) {
            self.i += 1;
            true
        } else {
            false
        }
    }
    fn expect(&mut self, op: &str) -> Result<(), String> {
        if self.eat(op) {
            Ok(())
        } else {
            Err(format!("expected {op:?} at token {}", self.i))
        }
    }
    fn formula(&mut self) -> Result<F, String> {
        if let Some(Tok::Id(k)) = self.peek() {
            if k == "forall" || k == "exists" {
                let all = k == "forall";
                self.i += 1;
                let mut names = Vec::new();
                loop {
                    match self.peek() {
                        Some(Tok::Id(n)) if n != "forall" && n != "exists" => {
                            names.push(n.clone());
                            self.i += 1;
                            self.eat(",");
                        }
                        _ => break,
                    }
                }
                if names.is_empty() {
                    return Err("quantifier without a variable".into());
                }
                self.expect(".")?;
                for n in &names {
                    if self.scope.contains(n) {
                        return Err(format!("variable {n} is bound twice"));
                    }
                    self.scope.push(n.clone());
                    self.used.push(false);
                }
                let mut body = self.formula()?;
                for n in names.iter().rev() {
                    self.scope.pop();
                    if !self.used.pop().unwrap() {
                        return Err(format!(
                            "vacuous quantifier: {n} does not occur in its body"
                        ));
                    }
                    body = if all {
                        F::Forall(Box::new(body))
                    } else {
                        F::Exists(Box::new(body))
                    };
                }
                return Ok(body);
            }
        }
        self.iff()
    }
    fn iff(&mut self) -> Result<F, String> {
        let mut a = self.implies()?;
        while self.eat("<->") {
            let b = self.implies()?;
            a = F::Iff(Box::new(a), Box::new(b));
        }
        Ok(a)
    }
    fn implies(&mut self) -> Result<F, String> {
        let a = self.or()?;
        if self.eat("->") {
            let b = self.implies_rhs()?;
            return Ok(F::Implies(Box::new(a), Box::new(b)));
        }
        Ok(a)
    }
    fn implies_rhs(&mut self) -> Result<F, String> {
        if matches!(self.peek(), Some(Tok::Id(k)) if k == "forall" || k == "exists") {
            self.formula()
        } else {
            self.implies()
        }
    }
    fn or(&mut self) -> Result<F, String> {
        let mut a = self.and()?;
        while self.eat("|") {
            let b = self.and_rhs()?;
            a = F::Or(Box::new(a), Box::new(b));
        }
        Ok(a)
    }
    fn and_rhs(&mut self) -> Result<F, String> {
        if matches!(self.peek(), Some(Tok::Id(k)) if k == "forall" || k == "exists") {
            self.formula()
        } else {
            self.and()
        }
    }
    fn and(&mut self) -> Result<F, String> {
        let mut a = self.unary()?;
        while self.eat("&") {
            let b = if matches!(self.peek(), Some(Tok::Id(k)) if k == "forall" || k == "exists") {
                self.formula()?
            } else {
                self.unary()?
            };
            a = F::And(Box::new(a), Box::new(b));
        }
        Ok(a)
    }
    fn unary(&mut self) -> Result<F, String> {
        if self.eat("~") {
            let f = if matches!(self.peek(), Some(Tok::Id(k)) if k == "forall" || k == "exists") {
                self.formula()?
            } else {
                self.unary()?
            };
            return Ok(F::Not(Box::new(f)));
        }
        match self.peek() {
            Some(Tok::Id(k)) if k == "forall" || k == "exists" => return self.formula(),
            Some(Tok::Id(k)) if k == "true" => {
                self.i += 1;
                return Ok(F::True);
            }
            Some(Tok::Id(k)) if k == "false" => {
                self.i += 1;
                return Ok(F::False);
            }
            _ => {}
        }
        if matches!(self.peek(), Some(Tok::Op("("))) {
            // A parenthesis opens either a formula or a term on the left of a comparison.
            let save = (self.i, self.used.clone());
            self.i += 1;
            if let Ok(f) = self.formula() {
                if self.eat(")") && !matches!(self.peek(), Some(Tok::Op(o)) if CMP.contains(o)) {
                    return Ok(f);
                }
            }
            self.i = save.0;
            self.used = save.1;
            return Err(format!("expected a formula at token {}", self.i));
        }
        self.atom()
    }
    fn atom(&mut self) -> Result<F, String> {
        let a = self.term()?;
        if let Some(Tok::Op(o)) = self.peek().cloned() {
            if CMP.contains(&o) {
                self.i += 1;
                let b = self.term()?;
                return Ok(F::Pred(o.to_string(), vec![a, b]));
            }
        }
        match a {
            Term::App(p, args) => Ok(F::Pred(p, args)),
            Term::Sym(p) => Ok(F::Pred(p, vec![])),
            _ => Err("a variable, number or string is not a formula".into()),
        }
    }
    fn term(&mut self) -> Result<Term, String> {
        match self.peek().cloned() {
            Some(Tok::Num(n)) => {
                self.i += 1;
                Ok(Term::Num(n))
            }
            Some(Tok::Str(s)) => {
                self.i += 1;
                Ok(Term::Str(s))
            }
            Some(Tok::Id(n)) if n != "forall" && n != "exists" && n != "true" && n != "false" => {
                self.i += 1;
                if self.eat("(") {
                    if self.scope.contains(&n) {
                        return Err(format!("variable {n} applied as a function"));
                    }
                    if self.closed && self.eat(")") {
                        return Ok(Term::App(n, vec![]));
                    }
                    let mut args = vec![self.term()?];
                    while self.eat(",") {
                        args.push(self.term()?);
                    }
                    self.expect(")")?;
                    return Ok(Term::App(n, args));
                }
                if let Some(d) = self.scope.iter().rposition(|v| *v == n) {
                    self.used[d] = true;
                    return Ok(Term::Var(d));
                }
                Ok(Term::Sym(n))
            }
            t => Err(format!("expected a term, found {t:?}")),
        }
    }
}

pub fn parse(s: &str) -> Result<F, String> {
    parse_with(s, false)
}

/// Protocol 2: a closed formula. An identifier that no quantifier binds may not appear in a term,
/// so a forgotten `forall s.` is an error rather than a constant named `s`.
pub fn parse_closed(s: &str) -> Result<F, String> {
    let f = parse_with(s, true)?;
    fn term(t: &Term) -> Result<(), String> {
        match t {
            Term::Sym(n) => Err(format!(
                "unbound identifier {n}: quantify it, or write a constant as {n}()"
            )),
            Term::App(_, a) => a.iter().try_for_each(term),
            _ => Ok(()),
        }
    }
    fn walk(f: &F) -> Result<(), String> {
        match f {
            F::True | F::False => Ok(()),
            F::Pred(_, a) => a.iter().try_for_each(term),
            F::Not(g) | F::Forall(g) | F::Exists(g) => walk(g),
            F::And(a, b) | F::Or(a, b) | F::Implies(a, b) | F::Iff(a, b) => {
                walk(a)?;
                walk(b)
            }
        }
    }
    walk(&f)?;
    Ok(f)
}

fn parse_with(s: &str, closed: bool) -> Result<F, String> {
    let mut p = P {
        closed,
        t: lex(s)?,
        i: 0,
        scope: vec![],
        used: vec![],
    };
    if p.t.is_empty() {
        return Err("empty formula".into());
    }
    let f = p.formula()?;
    if p.i != p.t.len() {
        return Err(format!("trailing input at token {}", p.i));
    }
    Ok(f)
}

fn term_str(t: &Term, x: &str) -> String {
    match t {
        Term::Var(d) => format!("{x}{d}"),
        Term::Sym(s) | Term::Num(s) => s.clone(),
        Term::Str(s) => serde_json::to_string(s).unwrap(),
        Term::App(f, a) => format!(
            "{f}({})",
            a.iter()
                .map(|t| term_str(t, x))
                .collect::<Vec<_>>()
                .join(", ")
        ),
    }
}

fn render(f: &F, depth: usize, x: &str) -> String {
    let bin = |a: &F, op: &str, b: &F, da: usize, db: usize| {
        format!("({} {op} {})", render(a, da, x), render(b, db, x))
    };
    match f {
        F::True => "true".into(),
        F::False => "false".into(),
        F::Pred(p, a) if CMP.contains(&p.as_str()) && a.len() == 2 => {
            format!("{} {p} {}", term_str(&a[0], x), term_str(&a[1], x))
        }
        F::Pred(p, a) if a.is_empty() => p.clone(),
        F::Pred(p, a) => format!(
            "{p}({})",
            a.iter()
                .map(|t| term_str(t, x))
                .collect::<Vec<_>>()
                .join(", ")
        ),
        F::Not(g) => match **g {
            F::Pred(ref p, _) if CMP.contains(&p.as_str()) => format!("~({})", render(g, depth, x)),
            _ => format!("~{}", render(g, depth, x)),
        },
        F::And(a, b) => bin(a, "&", b, depth, depth),
        F::Or(a, b) => bin(a, "|", b, depth, depth),
        F::Implies(a, b) => bin(a, "->", b, depth, depth),
        F::Iff(a, b) => bin(a, "<->", b, depth, depth),
        F::Forall(b) => format!("(forall {x}{depth}. {})", render(b, depth + 1, x)),
        F::Exists(b) => format!("(exists {x}{depth}. {})", render(b, depth + 1, x)),
    }
}

/// Binder prefix: `x`, extended with `_` until no constant looks like `<prefix><digits>`.
fn binder(f: &F) -> String {
    let mut names = Vec::new();
    collect_names(f, &mut names);
    let mut x = "x".to_string();
    while names.iter().any(|n| {
        n.strip_prefix(x.as_str())
            .is_some_and(|d| !d.is_empty() && d.bytes().all(|b| b.is_ascii_digit()))
    }) {
        x.push('_');
    }
    x
}

fn collect_names(f: &F, out: &mut Vec<String>) {
    fn term(t: &Term, out: &mut Vec<String>) {
        match t {
            Term::Sym(n) => out.push(n.clone()),
            Term::App(n, a) => {
                out.push(n.clone());
                a.iter().for_each(|t| term(t, out));
            }
            _ => {}
        }
    }
    match f {
        F::True | F::False => {}
        F::Pred(p, a) => {
            out.push(p.clone());
            a.iter().for_each(|t| term(t, out));
        }
        F::Not(g) | F::Forall(g) | F::Exists(g) => collect_names(g, out),
        F::And(a, b) | F::Or(a, b) | F::Implies(a, b) | F::Iff(a, b) => {
            collect_names(a, out);
            collect_names(b, out);
        }
    }
}

/// Canonical text: bound variables renamed by depth, binary connectives and quantifiers parenthesised.
/// The outer parentheses of a top-level connective or quantifier are dropped (bend/fol.bend `canon`).
pub fn canon(f: &F) -> String {
    let s = render(f, 0, &binder(f));
    match f {
        F::And(..) | F::Or(..) | F::Implies(..) | F::Iff(..) | F::Forall(_) | F::Exists(_) => {
            s[1..s.len() - 1].to_string()
        }
        _ => s,
    }
}

/// Symbols with their arity and sort ("pred" or "fun"), used to check a spec for consistent use.
pub fn signature(f: &F, out: &mut BTreeMap<String, (String, usize)>) -> Result<(), String> {
    fn put(
        out: &mut BTreeMap<String, (String, usize)>,
        n: &str,
        sort: &str,
        ar: usize,
    ) -> Result<(), String> {
        if CMP.contains(&n) {
            return Ok(());
        }
        match out.get(n) {
            Some((s, a)) if s != sort || *a != ar => {
                Err(format!("symbol {n} used as {s}/{a} and as {sort}/{ar}"))
            }
            _ => {
                out.insert(n.to_string(), (sort.to_string(), ar));
                Ok(())
            }
        }
    }
    fn term(t: &Term, out: &mut BTreeMap<String, (String, usize)>) -> Result<(), String> {
        match t {
            Term::Sym(n) => put(out, n, "fun", 0),
            Term::App(n, a) => {
                put(out, n, "fun", a.len())?;
                a.iter().try_for_each(|x| term(x, out))
            }
            _ => Ok(()),
        }
    }
    match f {
        F::True | F::False => Ok(()),
        F::Pred(p, a) => {
            put(out, p, "pred", a.len())?;
            a.iter().try_for_each(|x| term(x, out))
        }
        F::Not(g) | F::Forall(g) | F::Exists(g) => signature(g, out),
        F::And(a, b) | F::Or(a, b) | F::Implies(a, b) | F::Iff(a, b) => {
            signature(a, out)?;
            signature(b, out)
        }
    }
}

/// Every compound sub-object (formula or term with at least one part), by canonical text.
/// Leaves (variables, constants, numbers, strings, 0-ary predicates, true, false) are the basic
/// building blocks; each compound object costs one join.
pub fn compounds(f: &F, depth: usize, out: &mut Vec<String>) {
    walk_compounds(f, depth, &binder(f), out)
}

fn walk_compounds(f: &F, depth: usize, x: &str, out: &mut Vec<String>) {
    fn term(t: &Term, x: &str, out: &mut Vec<String>) {
        // `c()` is a constant: a leaf, like a variable.
        if let Term::App(_, a) = t
            && !a.is_empty()
        {
            out.push(term_str(t, x));
            a.iter().for_each(|t| term(t, x, out));
        }
    }
    match f {
        F::True | F::False => {}
        F::Pred(_, a) => {
            if !a.is_empty() {
                out.push(render(f, depth, x));
                a.iter().for_each(|t| term(t, x, out));
            }
        }
        F::Not(g) => {
            out.push(render(f, depth, x));
            walk_compounds(g, depth, x, out);
        }
        F::Forall(g) | F::Exists(g) => {
            out.push(render(f, depth, x));
            walk_compounds(g, depth + 1, x, out);
        }
        F::And(a, b) | F::Or(a, b) | F::Implies(a, b) | F::Iff(a, b) => {
            out.push(render(f, depth, x));
            walk_compounds(a, depth, x, out);
            walk_compounds(b, depth, x, out);
        }
    }
}

/// Upper bound on the assembly index: joins needed to build f when every distinct
/// sub-object is built once and reused.
pub fn assembly_index(f: &F) -> usize {
    let mut v = Vec::new();
    compounds(f, 0, &mut v);
    v.into_iter().collect::<BTreeSet<_>>().len()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn alpha_equivalent_formulas_share_a_canonical_form() {
        let a = parse("forall s. decode(encode(s)) = s").unwrap();
        let b = parse("∀ t. decode(encode(t)) = t").unwrap();
        assert_eq!(canon(&a), canon(&b));
        assert_eq!(canon(&a), "forall x0. decode(encode(x0)) = x0");
        let z = parse("P(\"a\\u0000b\\fc\")").unwrap();
        assert_eq!(canon(&z), "P(\"a\\u0000b\\fc\")");
        assert_eq!(parse(&canon(&z)).unwrap(), z);
        let c = parse("forall s. P(s, x0)").unwrap();
        assert_eq!(canon(&c), "forall x_0. P(x_0, x0)");
        assert_eq!(parse(&canon(&c)).unwrap(), c);
    }

    #[test]
    fn canonical_text_reparses_to_itself() {
        for s in [
            "forall x, y. (P(x) & Q(y)) -> R(f(x, y))",
            "exists n. n >= 0 & ~(n = 3)",
            "forall x. P(x) <-> ~Q(x) | R",
            "forall a b. len(a) = len(b) -> (a = b | exists i. at(a, i) != at(b, i))",
            "~forall x. P(x)",
            "terminates(run(\"x y\"))",
            "out(x) = \"no input\\n\" | out(x) = \"say \\\"hi\\\"\"",
            "P(\")\") & Q",
            "P(\"(\") & Q",
            "f(\")(\") = a | ~(g(\"(\") = b)",
        ] {
            let c = canon(&parse(s).unwrap());
            assert_eq!(canon(&parse(&c).unwrap()), c, "{s}");
        }
    }

    #[test]
    fn outer_parens_do_not_depend_on_string_contents() {
        assert_eq!(canon(&parse("P(\")\") & Q").unwrap()), "P(\")\") & Q");
        assert_eq!(canon(&parse("P(\"(\") & Q").unwrap()), "P(\"(\") & Q");
        assert_eq!(canon(&parse("(P(\"(\")) & Q").unwrap()), "P(\"(\") & Q");
        assert_eq!(canon(&parse("P(\"(\")").unwrap()), "P(\"(\")");
    }

    #[test]
    fn precedence() {
        assert_eq!(
            canon(&parse("A & B | C -> D").unwrap()),
            "((A & B) | C) -> D"
        );
        assert_eq!(canon(&parse("A -> B -> C").unwrap()), "A -> (B -> C)");
    }

    #[test]
    fn rejects_ill_formed() {
        for s in [
            "forall x. P",
            "forall x. forall x. P(x)",
            "P(",
            "1",
            "forall . P",
            "forall x. x(1)",
            "",
        ] {
            assert!(parse(s).is_err(), "{s}");
        }
        assert!(parse("forall x. P(x)").is_ok());
    }

    #[test]
    fn signature_catches_arity_clashes() {
        let mut sig = BTreeMap::new();
        signature(&parse("forall x. P(f(x))").unwrap(), &mut sig).unwrap();
        assert!(signature(&parse("forall x. P(f(x, x))").unwrap(), &mut sig).is_err());
        assert!(signature(&parse("forall x. f(x) = x").unwrap(), &mut sig).is_ok());
        assert!(signature(&parse("P(f)").unwrap(), &mut sig).is_err());
    }

    #[test]
    fn closed_formulas() {
        assert!(parse("decode(encode(s)) = s").is_ok());
        let e = parse_closed("decode(encode(s)) = s").unwrap_err();
        assert!(e.contains("unbound identifier s"), "{e}");
        for s in [
            "forall s. decode(encode(s)) = s",
            "encode(empty()) = \"\"",
            "forall x. P(x) <-> ~Q(x) | R",
            "forall n. n >= 0 -> len(range(n)) = n",
        ] {
            let c = canon(&parse_closed(s).unwrap());
            assert_eq!(canon(&parse_closed(&c).unwrap()), c, "{s}");
        }
        assert_eq!(
            canon(&parse_closed("encode(empty()) = \"\"").unwrap()),
            "encode(empty()) = \"\""
        );
        assert!(parse("f() = 1").is_err());
    }

    #[test]
    fn assembly_index_counts_reuse_once() {
        // f(f(x)) = f(f(x)): compounds are the equation, f(f(x0)), f(x0) and the quantifier.
        let f = parse("forall x. f(f(x)) = f(f(x))").unwrap();
        assert_eq!(assembly_index(&f), 4);
        let mut v = Vec::new();
        compounds(&f, 0, &mut v);
        assert_eq!(v.len(), 6);
        // forall x. p(x, c()): the predicate and the quantifier; `c()` is a leaf.
        assert_eq!(
            assembly_index(&parse_closed("forall x. p(x, c())").unwrap()),
            2
        );
        assert!(parse_closed("forall x. x = x()").is_err());
    }
}
