/-! The decision rule of src/rule.rs, with the properties janeway relies on.
`outcome` and `status` are protocol 1, `outcome2` and `status2` protocol 2. -/
namespace Janeway

inductive Verdict | pass | fail | error deriving DecidableEq, Repr
inductive Outcome | refutes | corroborates | vacuous | inconclusive | insensitive | flaky deriving DecidableEq, Repr
inductive Status | corroborated | refuted | inconclusive | unfalsifiable | illFormed | flaky | contested deriving DecidableEq, Repr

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

/-- Protocol 2: the claim's own formula check outranks the critic's attacks. -/
def status2 (wellFormed falsifiable : Bool) (attacks formula : List Outcome) : Status :=
  if !wellFormed || !falsifiable || formula.contains .refutes then
    status wellFormed falsifiable (attacks ++ formula)
  else if attacks.contains .refutes && formula.contains .corroborates then .contested
  else status wellFormed falsifiable (attacks ++ formula)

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

/-- Protocol 2: a claim whose formula check refutes it is refuted, whatever the attacks say. -/
theorem formula_refutation_wins (as fs : List Outcome) (h : Outcome.refutes ∈ fs) :
    status2 true true as fs = .refuted := by
  simp [status2, status, h]

/-- Protocol 2: an attack refutation stands unless the formula check itself corroborates the claim. -/
theorem attack_refutation_wins (as fs : List Outcome) (h : Outcome.refutes ∈ as)
    (hf : Outcome.corroborates ∉ fs) : status2 true true as fs = .refuted := by
  simp [status2, status, h, hf]

/-- Protocol 2: a contested claim was refuted by an attack and corroborated by its own formula,
which nothing refuted. -/
theorem contested_iff (wf fz : Bool) (as fs : List Outcome) :
    status2 wf fz as fs = .contested ↔
      wf = true ∧ fz = true ∧ Outcome.refutes ∉ fs ∧ Outcome.refutes ∈ as ∧
        Outcome.corroborates ∈ fs := by
  by_cases h1 : Outcome.refutes ∈ fs <;> by_cases h2 : Outcome.refutes ∈ as <;>
    by_cases h3 : Outcome.corroborates ∈ fs <;> by_cases h4 : Outcome.corroborates ∈ as <;>
    by_cases h5 : Outcome.flaky ∈ fs <;> by_cases h6 : Outcome.flaky ∈ as <;>
    cases wf <;> cases fz <;> simp [status2, status, h1, h2, h3, h4, h5, h6]

/-- Protocol 2: a corroborated claim met protocol 1's bar over all its checks. -/
theorem corroborated2_iff (wf fz : Bool) (as fs : List Outcome) :
    status2 wf fz as fs = .corroborated ↔ status wf fz (as ++ fs) = .corroborated := by
  by_cases h1 : Outcome.refutes ∈ fs <;> by_cases h2 : Outcome.refutes ∈ as <;>
    by_cases h3 : Outcome.corroborates ∈ fs <;> by_cases h4 : Outcome.corroborates ∈ as <;>
    by_cases h5 : Outcome.flaky ∈ fs <;> by_cases h6 : Outcome.flaky ∈ as <;>
    cases wf <;> cases fz <;> simp [status2, status, h1, h2, h3, h4, h5, h6]

/-- Protocol 2: refuted means the formula check refuted, or an attack did and the formula check
did not corroborate. -/
theorem refuted2_iff (wf fz : Bool) (as fs : List Outcome) :
    status2 wf fz as fs = .refuted ↔
      wf = true ∧ fz = true ∧ (Outcome.refutes ∈ fs ∨
        (Outcome.refutes ∈ as ∧ Outcome.corroborates ∉ fs)) := by
  by_cases h1 : Outcome.refutes ∈ fs <;> by_cases h2 : Outcome.refutes ∈ as <;>
    by_cases h3 : Outcome.corroborates ∈ fs <;> by_cases h4 : Outcome.corroborates ∈ as <;>
    by_cases h5 : Outcome.flaky ∈ fs <;> by_cases h6 : Outcome.flaky ∈ as <;>
    cases wf <;> cases fz <;> simp [status2, status, h1, h2, h3, h4, h5, h6]

/-- Protocol 2: more attacks never rescue a refuted claim. -/
theorem refuted2_stays_refuted (as more fs : List Outcome) (h : status2 true true as fs = .refuted) :
    status2 true true (as ++ more) fs = .refuted := by
  rw [refuted2_iff] at h ⊢
  rcases h with ⟨-, -, h | ⟨h, h'⟩⟩
  · exact ⟨rfl, rfl, .inl h⟩
  · exact ⟨rfl, rfl, .inr ⟨List.mem_append_left _ h, h'⟩⟩

/-- Protocol 3: joining another observer's outcomes (attacks and formula checks) never turns a
refuted claim corroborated. -/
theorem refuted2_join_never_corroborated (as fs as' fs' : List Outcome)
    (h : status2 true true as fs = .refuted) :
    status2 true true (as ++ as') (fs ++ fs') ≠ .corroborated := by
  rw [refuted2_iff] at h
  intro hc
  rw [corroborated2_iff] at hc
  have hm : Outcome.refutes ∈ (as ++ as') ++ (fs ++ fs') := by
    rcases h with ⟨-, -, h | ⟨h, -⟩⟩
    · exact List.mem_append_right _ (List.mem_append_left _ h)
    · exact List.mem_append_left _ (List.mem_append_left _ h)
  rw [refutation_wins _ hm] at hc
  exact absurd hc (by decide)

/-- Protocol 3: a formula refutation survives any join. -/
theorem formula_refutation_survives_join (as fs as' fs' : List Outcome)
    (h : Outcome.refutes ∈ fs) :
    status2 true true (as ++ as') (fs ++ fs') = .refuted :=
  (refuted2_iff _ _ _ _).mpr ⟨rfl, rfl, .inl (List.mem_append_left _ h)⟩

end Janeway
