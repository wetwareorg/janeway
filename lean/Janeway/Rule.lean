/-! The decision rule of src/rule.rs, with the properties janeway relies on.
`outcome` is protocol 1, `outcome2` protocol 2; `status` serves both. -/
namespace Janeway

inductive Verdict | pass | fail | error deriving DecidableEq, Repr
inductive Outcome | refutes | corroborates | vacuous | inconclusive | insensitive | flaky deriving DecidableEq, Repr
inductive Status | corroborated | refuted | inconclusive | unfalsifiable | illFormed | flaky deriving DecidableEq, Repr

def outcome : Verdict → Option Verdict → Verdict → Outcome
  | .fail, some .fail, _ => .refutes
  | .pass, _, .pass => .vacuous
  | .pass, _, _ => .corroborates
  | _, _, _ => .inconclusive

def outcome2 (r a s : Verdict) (ms : List Verdict) : Outcome :=
  match r, a, s with
  | _, _, .pass | _, _, .fail => .vacuous
  | .fail, .fail, .error => .refutes
  | .pass, .pass, .error => if ms.any (· != .pass) then .corroborates else .insensitive
  | .pass, .fail, .error | .fail, .pass, .error => .flaky
  | _, _, _ => .inconclusive

def status (wellFormed falsifiable : Bool) (os : List Outcome) : Status :=
  if !wellFormed then .illFormed
  else if !falsifiable then .unfalsifiable
  else if os.contains .refutes then .refuted
  else if os.contains .flaky then .flaky
  else if os.contains .corroborates then .corroborated
  else .inconclusive

/-- A refutation needs SRC to fail the same check twice. -/
theorem refutes_iff (r : Verdict) (a : Option Verdict) (s : Verdict) :
    outcome r a s = .refutes ↔ r = .fail ∧ a = some .fail := by
  cases r <;> cases s <;> (try cases a) <;> (try rename_i v; cases v) <;> simp [outcome]

/-- A check that also passes on the empty sham never counts for a claim. -/
theorem sham_pass_never_corroborates (r : Verdict) (a : Option Verdict) :
    outcome r a .pass ≠ .corroborates := by
  cases r <;> (try cases a) <;> (try rename_i v; cases v) <;> simp [outcome]

/-- Corroboration needs a pass on SRC. -/
theorem corroborates_needs_pass (r : Verdict) (a : Option Verdict) (s : Verdict) :
    outcome r a s = .corroborates → r = .pass := by
  cases r <;> cases s <;> (try cases a) <;> (try rename_i v; cases v) <;> simp [outcome]

/-- One refutation decides the claim, whatever else corroborates it. -/
theorem refutation_wins (os : List Outcome) (h : Outcome.refutes ∈ os) :
    status true true os = .refuted := by
  simp [status, h]

/-- A surviving claim was well formed, falsifiable, never refuted or flaky, and corroborated at least once. -/
theorem corroborated_iff (wf fz : Bool) (os : List Outcome) :
    status wf fz os = .corroborated ↔
      wf = true ∧ fz = true ∧ Outcome.refutes ∉ os ∧ Outcome.flaky ∉ os ∧
        Outcome.corroborates ∈ os := by
  unfold status
  cases wf <;> cases fz <;> simp
  by_cases h1 : Outcome.refutes ∈ os <;> by_cases h3 : Outcome.flaky ∈ os <;>
    by_cases h2 : Outcome.corroborates ∈ os <;> simp [h1, h2, h3]

/-- Protocol 2: a check that reaches a verdict on the empty sham decides nothing. -/
theorem outcome2_sham_verdict_is_vacuous (r a : Verdict) (ms : List Verdict) (s : Verdict)
    (h : s ≠ .error) : outcome2 r a s ms = .vacuous := by
  cases s <;> simp_all [outcome2]

/-- Protocol 2: a refutation needs SRC to fail twice and the check to crash without SRC. -/
theorem outcome2_refutes_iff (r a s : Verdict) (ms : List Verdict) :
    outcome2 r a s ms = .refutes ↔ r = .fail ∧ a = .fail ∧ s = .error := by
  cases r <;> cases a <;> cases s <;> simp [outcome2] <;> split <;> simp

/-- Protocol 2: corroboration needs two passes on SRC, a crash on the sham and a killed mutant. -/
theorem outcome2_corroborates_iff (r a s : Verdict) (ms : List Verdict) :
    outcome2 r a s ms = .corroborates ↔
      r = .pass ∧ a = .pass ∧ s = .error ∧ ∃ m ∈ ms, m ≠ .pass := by
  cases r <;> cases a <;> cases s <;> simp [outcome2] <;> split <;> simp_all

/-- Adding checks can only move a claim toward refutation, never rescue a refuted one. -/
theorem refuted_stays_refuted (os more : List Outcome) (h : status true true os = .refuted) :
    status true true (os ++ more) = .refuted := by
  have : Outcome.refutes ∈ os := by
    unfold status at h
    by_cases h1 : Outcome.refutes ∈ os
    · exact h1
    · by_cases h3 : Outcome.flaky ∈ os <;> by_cases h2 : Outcome.corroborates ∈ os <;>
        simp [h1, h2, h3] at h
  exact refutation_wins _ (List.mem_append_left _ this)

end Janeway
