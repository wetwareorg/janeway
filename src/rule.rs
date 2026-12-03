//! The decision rule. Mirrored in lean/Janeway/Rule.lean, which proves its properties and
//! re-derives every verdict in a trace. `outcome` and `status` are protocol 1; `outcome2` and
//! `status2` are protocol 2.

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
    /// Protocol 2: SRC passed twice but the check passed every mutant it named (or named none),
    /// so it cannot tell SRC from a changed SRC.
    Insensitive,
    /// Protocol 2: SRC passed once and failed once under the same check.
    Flaky,
}

pub fn outcome(real: Verdict, again: Option<Verdict>, sham: Verdict) -> Outcome {
    match (real, again, sham) {
        (Verdict::Fail, Some(Verdict::Fail), _) => Outcome::Refutes,
        (Verdict::Pass, _, Verdict::Pass) => Outcome::Vacuous,
        (Verdict::Pass, _, _) => Outcome::Corroborates,
        _ => Outcome::Inconclusive,
    }
}

/// Protocol 2. Every check runs on SRC twice, on the empty sham and on the mutants it names.
/// A check decides nothing unless it crashed on the sham (it could not reach a verdict without
/// SRC). It corroborates only if SRC passes twice and at least one mutant does not pass.
pub fn outcome2(real: Verdict, again: Verdict, sham: Verdict, mutants: &[Verdict]) -> Outcome {
    use Verdict::*;
    match (real, again, sham) {
        (_, _, Pass | Fail) => Outcome::Vacuous,
        (Fail, Fail, Error) => Outcome::Refutes,
        (Pass, Pass, Error) if mutants.iter().any(|m| *m != Pass) => Outcome::Corroborates,
        (Pass, Pass, Error) => Outcome::Insensitive,
        (Pass, Fail, Error) | (Fail, Pass, Error) => Outcome::Flaky,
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
    /// Protocol 2: some check passed and failed on the same SRC; never corroborated.
    Flaky,
    /// Protocol 2: an attack refuted the claim but its own formula check corroborated it.
    Contested,
}

impl Status {
    pub fn as_str(self) -> &'static str {
        match self {
            Status::Corroborated => "corroborated",
            Status::Refuted => "refuted",
            Status::Inconclusive => "inconclusive",
            Status::Unfalsifiable => "unfalsifiable",
            Status::IllFormed => "ill-formed",
            Status::Flaky => "flaky",
            Status::Contested => "contested",
        }
    }
}

impl Outcome {
    pub const ALL: [Outcome; 6] = [
        Outcome::Refutes,
        Outcome::Corroborates,
        Outcome::Vacuous,
        Outcome::Inconclusive,
        Outcome::Insensitive,
        Outcome::Flaky,
    ];
    pub fn parse(s: &str) -> Option<Outcome> {
        Self::ALL.into_iter().find(|o| o.as_str() == s)
    }
    pub fn as_str(self) -> &'static str {
        match self {
            Outcome::Refutes => "refutes",
            Outcome::Corroborates => "corroborates",
            Outcome::Vacuous => "vacuous",
            Outcome::Inconclusive => "inconclusive",
            Outcome::Insensitive => "insensitive",
            Outcome::Flaky => "flaky",
        }
    }
}

/// A claim survives only if it is well formed, the critic accepted its premise, no check
/// refutes it or is flaky on it, and at least one check corroborates it. Protocol 1 never
/// produces a flaky outcome, so this is also its rule.
pub fn status(well_formed: bool, falsifiable: bool, outcomes: &[Outcome]) -> Status {
    if !well_formed {
        Status::IllFormed
    } else if !falsifiable {
        Status::Unfalsifiable
    } else if outcomes.contains(&Outcome::Refutes) {
        Status::Refuted
    } else if outcomes.contains(&Outcome::Flaky) {
        Status::Flaky
    } else if outcomes.contains(&Outcome::Corroborates) {
        Status::Corroborated
    } else {
        Status::Inconclusive
    }
}

/// Protocol 2. The claim's own formula check outranks the critic's attacks: if it refutes, the
/// claim is refuted; if an attack refutes while the formula check corroborates, the claim is
/// contested, neither refuted nor corroborated. Otherwise as `status`.
pub fn status2(
    well_formed: bool,
    falsifiable: bool,
    attacks: &[Outcome],
    formula: &[Outcome],
) -> Status {
    let all: Vec<Outcome> = attacks.iter().chain(formula).copied().collect();
    if !well_formed || !falsifiable || formula.contains(&Outcome::Refutes) {
        status(well_formed, falsifiable, &all)
    } else if attacks.contains(&Outcome::Refutes) && formula.contains(&Outcome::Corroborates) {
        Status::Contested
    } else {
        status(well_formed, falsifiable, &all)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use Verdict::*;

    /// lean/Janeway/Rule.lean `refuted2_join_never_corroborated`, over all short outcome lists.
    #[test]
    fn joins_never_corroborate_a_refuted_claim() {
        let lists: Vec<Vec<Outcome>> = std::iter::once(vec![])
            .chain(Outcome::ALL.iter().map(|o| vec![*o]))
            .chain(
                Outcome::ALL
                    .iter()
                    .flat_map(|a| Outcome::ALL.iter().map(move |b| vec![*a, *b])),
            )
            .collect();
        for a in &lists {
            for f in &lists {
                if status2(true, true, a, f) != Status::Refuted {
                    continue;
                }
                for a2 in &lists {
                    for f2 in &lists {
                        let (aa, ff) = (
                            [a.clone(), a2.clone()].concat(),
                            [f.clone(), f2.clone()].concat(),
                        );
                        assert_ne!(status2(true, true, &aa, &ff), Status::Corroborated);
                        if f.contains(&Outcome::Refutes) {
                            assert_eq!(status2(true, true, &aa, &ff), Status::Refuted);
                        }
                    }
                }
            }
        }
    }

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

    #[test]
    fn protocol2_outcomes() {
        assert_eq!(outcome2(Fail, Fail, Error, &[]), Outcome::Refutes);
        assert_eq!(outcome2(Fail, Fail, Fail, &[]), Outcome::Vacuous);
        assert_eq!(outcome2(Pass, Pass, Pass, &[Fail]), Outcome::Vacuous);
        assert_eq!(
            outcome2(Pass, Pass, Error, &[Pass, Error]),
            Outcome::Corroborates
        );
        assert_eq!(
            outcome2(Pass, Pass, Error, &[Pass, Pass]),
            Outcome::Insensitive
        );
        assert_eq!(outcome2(Pass, Pass, Error, &[]), Outcome::Insensitive);
        assert_eq!(outcome2(Pass, Fail, Error, &[Fail]), Outcome::Flaky);
        assert_eq!(outcome2(Error, Pass, Error, &[Fail]), Outcome::Inconclusive);
        assert_eq!(
            status(true, true, &[Outcome::Corroborates, Outcome::Flaky]),
            Status::Flaky
        );
    }

    #[test]
    fn formula_check_contests_an_attack() {
        use Outcome::*;
        assert_eq!(
            status2(true, true, &[Refutes, Inconclusive], &[Corroborates]),
            Status::Contested
        );
        assert_eq!(
            status2(true, true, &[Corroborates], &[Refutes]),
            Status::Refuted
        );
        assert_eq!(status2(true, true, &[Refutes], &[]), Status::Refuted);
        assert_eq!(
            status2(true, true, &[Refutes], &[Inconclusive]),
            Status::Refuted
        );
        assert_eq!(
            status2(true, true, &[Corroborates], &[Corroborates]),
            Status::Corroborated
        );
        assert_eq!(
            status2(false, true, &[Refutes], &[Corroborates]),
            Status::IllFormed
        );
    }
}
