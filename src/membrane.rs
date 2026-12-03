//! Capability membranes (`∩`), as `lean/Janeway/Membrane.lean`: a check gets
//! `attenuate(requested, grants)`, never more than it asked for nor more than the profile grants.

/// What a check may ask for when it names nothing.
pub const DEFAULT: [&str; 3] = ["src", "tmp", "seed"];

/// The capabilities of `a` that `b` also holds, in `a`'s order.
pub fn meet(a: &[String], b: &[String]) -> Vec<String> {
    a.iter().filter(|c| b.contains(c)).cloned().collect()
}

pub fn attenuate(requested: &[String], policy: &[String]) -> Vec<String> {
    meet(requested, policy)
}

pub fn valid(c: &str) -> bool {
    DEFAULT.contains(&c)
        || c.strip_prefix("tool:").is_some_and(|n| {
            !n.is_empty()
                && n.len() <= 32
                && n.bytes()
                    .all(|b| b.is_ascii_lowercase() || b.is_ascii_digit() || b == b'-')
        })
}

#[cfg(test)]
mod tests {
    use super::*;

    fn v(xs: &[&str]) -> Vec<String> {
        xs.iter().map(|x| x.to_string()).collect()
    }

    #[test]
    fn no_escalation_and_within_policy() {
        let (asked, policy) = (v(&["tool:z3", "src", "seed"]), v(&["src", "tmp", "seed"]));
        let got = attenuate(&asked, &policy);
        assert_eq!(got, v(&["src", "seed"]));
        assert!(got.iter().all(|c| asked.contains(c) && policy.contains(c)));
        assert_eq!(meet(&asked, &asked), asked);
        assert!(valid("tool:z3") && !valid("tool:../x") && !valid("net"));
    }
}
