import Std

/-! Capability membranes, verbatim from wetwareorg/catalog `lean/Catalog/Membrane.lean` at
3606bcf1c4b527dbc6f1261fe45f3a6692b38bd7, plus `within_policy`. A check's sandbox gets
`attenuate requested grants`: never more than it asked for, never more than the profile grants. -/
namespace Janeway.Membrane

def SetEq {Element : Type} (left right : List Element) : Prop :=
  ∀ element, element ∈ left ↔ element ∈ right

def Subset {Element : Type} (left right : List Element) : Prop :=
  ∀ element, element ∈ left → element ∈ right

def meet {Capability : Type} [DecidableEq Capability]
    (left right : List Capability) : List Capability :=
  left.filter fun capability => decide (capability ∈ right)

def attenuate {Capability : Type} [DecidableEq Capability]
    (capabilities policy : List Capability) : List Capability :=
  meet capabilities policy

theorem meet_assoc {Capability : Type} [DecidableEq Capability]
    (a b c : List Capability) : SetEq (meet (meet a b) c) (meet a (meet b c)) := by
  intro capability
  simp [meet, List.mem_filter, and_comm]

theorem meet_comm {Capability : Type} [DecidableEq Capability]
    (a b : List Capability) : SetEq (meet a b) (meet b a) := by
  intro capability
  simp [meet, List.mem_filter, and_comm]

theorem meet_idem {Capability : Type} [DecidableEq Capability]
    (a : List Capability) : SetEq (meet a a) a := by
  intro capability
  simp [meet, List.mem_filter]

theorem attenuate_monotone {Capability : Type} [DecidableEq Capability]
    {smaller larger policy : List Capability}
    (subset : Subset smaller larger) :
    Subset (attenuate smaller policy) (attenuate larger policy) := by
  intro capability membership
  simp only [attenuate, meet, List.mem_filter, decide_eq_true_eq] at membership ⊢
  exact ⟨subset capability membership.1, membership.2⟩

theorem no_escalation {Capability : Type} [DecidableEq Capability]
    (capabilities policy : List Capability) :
    Subset (attenuate capabilities policy) capabilities := by
  intro capability membership
  simp only [attenuate, meet, List.mem_filter, decide_eq_true_eq] at membership
  exact membership.1


theorem within_policy {Capability : Type} [DecidableEq Capability]
    (capabilities policy : List Capability) :
    Subset (attenuate capabilities policy) policy := by
  intro capability membership
  simp only [attenuate, meet, List.mem_filter, decide_eq_true_eq] at membership
  exact membership.2

end Janeway.Membrane
