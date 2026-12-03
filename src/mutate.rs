//! Mutants (protocol 2): single-token edits of SRC. A check that passes on SRC must fail on at
//! least one mutant it names, so it is shown to be sensitive to the code it claims to test.

use serde::Serialize;
use std::path::Path;

/// Every edit janeway makes, besides incrementing a decimal integer literal.
pub const SWAPS: [(&str, &str); 16] = [
    ("<=", "<"),
    (">=", ">"),
    ("==", "!="),
    ("!=", "=="),
    ("&&", "||"),
    ("||", "&&"),
    ("<", "<="),
    (">", ">="),
    ("+", "-"),
    ("-", "+"),
    ("and", "or"),
    ("or", "and"),
    ("True", "False"),
    ("False", "True"),
    ("true", "false"),
    ("false", "true"),
];

const SOURCE: [&str; 17] = [
    "py", "js", "mjs", "ts", "c", "h", "cc", "cpp", "hpp", "rs", "go", "rb", "java", "sh", "lua",
    "php", "swift",
];
const MAX_SITES: usize = 400;

#[derive(Clone, Serialize)]
pub struct Site {
    pub id: String,
    pub path: String,
    pub offset: usize,
    pub line: usize,
    pub from: String,
    pub to: String,
}

/// True if `(from, to)` is an edit janeway would make.
pub fn allowed(from: &str, to: &str) -> bool {
    SWAPS.contains(&(from, to))
        || (!from.is_empty()
            && from.len() <= 18
            && from.bytes().all(|b| b.is_ascii_digit())
            && from.parse::<u64>().ok().map(|n| (n + 1).to_string()) == Some(to.to_string()))
}

fn word(b: u8) -> bool {
    b.is_ascii_alphanumeric() || b == b'_'
}

/// Candidate edits in one file, outside comments and string literals as far as a line scan can tell.
fn scan(path: &str, text: &str, out: &mut Vec<(u8, Site)>) {
    let hash_comments = path.ends_with(".py") || path.ends_with(".sh") || path.ends_with(".rb");
    let mut base = 0;
    for (ln, line) in text.split_inclusive('\n').enumerate() {
        let b = line.as_bytes();
        let t = line.trim_start();
        let slash =
            !hash_comments && (t.starts_with("//") || t.starts_with("/*") || t.starts_with('*'));
        if slash || t.starts_with('#') {
            base += line.len();
            continue;
        }
        let (mut i, mut quote) = (0, 0u8);
        while i < b.len() {
            let c = b[i];
            if quote != 0 {
                if c == b'\\' {
                    i += 2;
                    continue;
                }
                if c == quote {
                    quote = 0;
                }
                i += 1;
                continue;
            }
            if c == b'"' || c == b'\'' || c == b'`' {
                quote = c;
                i += 1;
                continue;
            }
            // In Python `//` is floor division, not a comment.
            if (hash_comments && c == b'#') || (!hash_comments && b[i..].starts_with(b"//")) {
                break;
            }
            let prev = if i > 0 { b[i - 1] } else { b' ' };
            let next = |k: usize| b.get(i + k).copied().unwrap_or(b' ');
            let mut push = |rank: u8, from: &str, to: String| {
                out.push((
                    rank,
                    Site {
                        id: String::new(),
                        path: path.to_string(),
                        offset: base + i,
                        line: ln + 1,
                        from: from.to_string(),
                        to,
                    },
                ))
            };
            if !c.is_ascii() {
                i += 1;
                continue;
            }
            if word(c) {
                let n = b[i..].iter().take_while(|x| word(**x)).count();
                let w = &line[i..i + n];
                if !word(prev) {
                    if let Some((_, to)) = SWAPS.iter().find(|(f, _)| *f == w) {
                        push(0, w, to.to_string());
                    } else if w.bytes().all(|x| x.is_ascii_digit())
                        && w.len() <= 18
                        && next(n) != b'.'
                        && prev != b'.'
                        && allowed(w, &(w.parse::<u64>().unwrap() + 1).to_string())
                    {
                        push(2, w, (w.parse::<u64>().unwrap() + 1).to_string());
                    }
                }
                i += n;
                continue;
            }
            let two = line.get(i..i + 2).unwrap_or("");
            let op = ["<=", ">=", "==", "!=", "&&", "||"]
                .into_iter()
                .find(|o| *o == two);
            if let Some(o) = op {
                let clean = !matches!(next(2), b'=' | b'<' | b'>' | b'&' | b'|')
                    && !matches!(prev, b'=' | b'<' | b'>' | b'!' | b'&' | b'|');
                if clean {
                    push(0, o, SWAPS.iter().find(|(f, _)| *f == o).unwrap().1.into());
                }
                i += 2;
                continue;
            }
            let ops = b"<>+-=!&|*/%^~:";
            let lone = !ops.contains(&prev) && !ops.contains(&next(1));
            match c {
                b'<' | b'>' if lone => {
                    push(0, &line[i..i + 1], format!("{}=", c as char));
                }
                b'+' | b'-' if lone => {
                    let before = line[..i].trim_end();
                    let p = before.bytes().last().unwrap_or(b'(');
                    let w = before
                        .rsplit(|c: char| !(c.is_ascii_alphanumeric() || c == '_'))
                        .next()
                        .unwrap_or("");
                    let keyword = [
                        "return", "in", "not", "and", "or", "if", "elif", "else", "case", "yield",
                        "print", "await", "throw",
                    ]
                    .contains(&w);
                    if (word(p) && !keyword) || p == b')' || p == b']' {
                        push(1, &line[i..i + 1], if c == b'+' { "-" } else { "+" }.into());
                    }
                }
                _ => {}
            }
            i += 1;
        }
        base += line.len();
    }
}

/// Mutation sites of SRC, at most MAX_SITES, preferring comparisons and booleans, then
/// arithmetic, then integer literals; numbered m1, m2, ... in path and offset order.
pub fn sites(dir: &Path, files: &[(String, String)]) -> Vec<Site> {
    let mut all = Vec::new();
    for (p, _) in files {
        let ext = p.rsplit('.').next().unwrap_or("");
        if !p.contains('.') || !SOURCE.contains(&ext) {
            continue;
        }
        if let Ok(t) = std::fs::read_to_string(dir.join(p)) {
            scan(p, &t, &mut all);
        }
    }
    all.sort_by(|a, b| (a.0, &a.1.path, a.1.offset).cmp(&(b.0, &b.1.path, b.1.offset)));
    let mut keep: Vec<Site> = all.into_iter().take(MAX_SITES).map(|x| x.1).collect();
    keep.sort_by(|a, b| (&a.path, a.offset).cmp(&(&b.path, b.offset)));
    for (n, s) in keep.iter_mut().enumerate() {
        s.id = format!("m{}", n + 1);
    }
    keep
}

/// SRC with one site edited.
pub fn apply(text: &[u8], s: &Site) -> Option<Vec<u8>> {
    let end = s.offset + s.from.len();
    if text.get(s.offset..end)? != s.from.as_bytes() || !allowed(&s.from, &s.to) {
        return None;
    }
    Some([&text[..s.offset], s.to.as_bytes(), &text[end..]].concat())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn finds_operators_outside_strings_and_comments() {
        let src = "def f(n):\n    # n < 0 is fine\n    if n <= 9 and s != \"<\":\n        return n + 1\n    return -1\n";
        let mut v = Vec::new();
        scan("a.py", src, &mut v);
        let got: Vec<String> = v
            .iter()
            .map(|(_, s)| format!("{}:{}->{}", s.line, s.from, s.to))
            .collect();
        assert_eq!(
            got,
            [
                "3:<=->< ",
                "3:9->10",
                "3:and->or",
                "3:!=->==",
                "4:+->-",
                "4:1->2",
                "5:1->2"
            ]
            .map(|s| s.replace(' ', ""))
        );
        let s = &v[0].1;
        let m = apply(src.as_bytes(), s).unwrap();
        assert!(String::from_utf8(m).unwrap().contains("if n < 9"));
        assert!(allowed("9", "10") && !allowed("9", "11") && !allowed("<", ">"));
    }

    #[test]
    fn floor_division_is_not_a_comment() {
        let lines = |path: &str, src: &str| -> Vec<String> {
            let mut v = Vec::new();
            scan(path, src, &mut v);
            v.iter()
                .map(|(_, s)| format!("{}->{}", s.from, s.to))
                .collect()
        };
        assert!(lines("a.py", "    return n // 2 + 1\n").contains(&"+->-".to_string()));
        assert!(!lines("a.c", "x = 1; // y < 2\n").contains(&"<-><=".to_string()));
    }
}
