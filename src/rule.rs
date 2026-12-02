//! The decision rule. Mirrored in lean/Janeway/Rule.lean, which proves its properties and
//! re-derives every verdict in a trace.

use crate::sandbox::Verdict;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Outcome {
    /// SRC fails the check twice: a reproducible counterexample.
    Refutes,
    /// SRC passes and the sham does not: the check depends on SRC and found nothing.
    Corroborates,
    /// SRC and the sham both pass: the check does not test SRC.
    Vacuous,
    /// A crash, a timeout, or a failure that did not reproduce.
    Inconclusive,
}

pub fn outcome(real: Verdict, again: Option<Verdict>, sham: Verdict) -> Outcome {
    match (real, again, sham) {
        (Verdict::Fail, Some(Verdict::Fail), _) => Outcome::Refutes,
        (Verdict::Pass, _, Verdict::Pass) => Outcome::Vacuous,
        (Verdict::Pass, _, _) => Outcome::Corroborates,
        _ => Outcome::Inconclusive,
    }
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Status {
    Corroborated,
    Refuted,
    Inconclusive,
    Unfalsifiable,
    IllFormed,
}

impl Status {
    pub fn as_str(self) -> &'static str {
        match self {
            Status::Corroborated => "corroborated",
            Status::Refuted => "refuted",
            Status::Inconclusive => "inconclusive",
            Status::Unfalsifiable => "unfalsifiable",
            Status::IllFormed => "ill-formed",
        }
    }
}

impl Outcome {
    pub fn as_str(self) -> &'static str {
        match self {
            Outcome::Refutes => "refutes",
            Outcome::Corroborates => "corroborates",
            Outcome::Vacuous => "vacuous",
            Outcome::Inconclusive => "inconclusive",
        }
    }
}

/// A claim survives only if it is well formed, the critic accepted its premise, no check
/// refutes it and at least one check corroborates it.
pub fn status(well_formed: bool, falsifiable: bool, outcomes: &[Outcome]) -> Status {
    if !well_formed {
        Status::IllFormed
    } else if !falsifiable {
        Status::Unfalsifiable
    } else if outcomes.contains(&Outcome::Refutes) {
        Status::Refuted
    } else if outcomes.contains(&Outcome::Corroborates) {
        Status::Corroborated
    } else {
        Status::Inconclusive
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use Verdict::*;

    #[test]
    fn outcomes() {
        assert_eq!(outcome(Fail, Some(Fail), Error), Outcome::Refutes);
        assert_eq!(outcome(Fail, Some(Pass), Error), Outcome::Inconclusive);
        assert_eq!(outcome(Pass, None, Pass), Outcome::Vacuous);
        assert_eq!(outcome(Pass, None, Error), Outcome::Corroborates);
        assert_eq!(outcome(Pass, None, Fail), Outcome::Corroborates);
        assert_eq!(outcome(Error, None, Error), Outcome::Inconclusive);
    }

    #[test]
    fn one_refutation_beats_any_corroboration() {
        let o = [
            Outcome::Corroborates,
            Outcome::Corroborates,
            Outcome::Refutes,
        ];
        assert_eq!(status(true, true, &o), Status::Refuted);
        assert_eq!(
            status(true, true, &[Outcome::Vacuous]),
            Status::Inconclusive
        );
        assert_eq!(
            status(true, false, &[Outcome::Corroborates]),
            Status::Unfalsifiable
        );
    }
}
