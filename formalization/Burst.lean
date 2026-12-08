import Std.Tactic

/-! A finite family of closed corrected-time intervals can be met by a
single source window iff every ordered pair satisfies the crossing test.
Use the standard ordered ring interface, with no analysis dependencies. -/
namespace BurstWindow
open Std Lean.Grind

variable {R : Type} [CommRing R] [LE R] [LT R] [LawfulOrderLT R]
  [IsLinearOrder R] [OrderedRing R]

/-- A member that minimizes the upper endpoint, for a nonempty list. -/
private theorem leastUpper (x : R × R) (xs : List (R × R)) :
    ∃ p ∈ x :: xs, ∀ q ∈ x :: xs, p.2 ≤ q.2 := by
  induction xs generalizing x with
  | nil => exact ⟨x, by simp, by simp⟩
  | cons y ys ih =>
    obtain ⟨p, hp, hmin⟩ := ih y
    by_cases hx : x.2 ≤ p.2
    · refine ⟨x, by simp, ?_⟩
      intro q hq
      rcases List.mem_cons.mp hq with rfl | h
      · exact le_refl _
      · exact le_trans hx (hmin q h)
    · refine ⟨p, List.mem_cons_of_mem _ hp, ?_⟩
      intro q hq
      rcases List.mem_cons.mp hq with rfl | h
      · grind
      · exact hmin q h

/-- Feasibility of a single emission window for all retained signals. -/
theorem window_iff_pairs (x : R × R) (xs : List (R × R)) (W : R)
    (hw : 0 ≤ W) (ordered : ∀ p ∈ x :: xs, p.1 ≤ p.2) :
    (∃ T : R, ∀ p ∈ x :: xs, ∃ t : R, p.1 ≤ t ∧ t ≤ p.2 ∧ T ≤ t ∧ t ≤ T + W) ↔
    (∀ p ∈ x :: xs, ∀ q ∈ x :: xs, p.1 ≤ q.2 + W) := by
  constructor
  · rintro ⟨T, h⟩ p hp q hq
    obtain ⟨u, hu⟩ := h p hp
    obtain ⟨v, hv⟩ := h q hq
    grind
  · intro pairs
    obtain ⟨q, hq, hmin⟩ := leastUpper x xs
    refine ⟨q.2, ?_⟩
    intro p hp
    have hr := ordered p hp
    have hs := pairs p hp q hq
    have ht := hmin p hp
    by_cases h : p.1 ≤ q.2
    · exact ⟨q.2, by grind⟩
    · exact ⟨p.1, by grind⟩

/-- Ordered-pair test in terms of raw arrival and inverse-energy endpoints. -/
theorem dispersion_pair (a b k h l W : R) :
    a - k*h ≤ b - k*l + W ↔ k*(l-h) ≤ W+b-a := by
  grind

end BurstWindow
