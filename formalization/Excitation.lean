import Std.Tactic

/-! The moment step of note 647. Positivity means that integrating any
quadratic nonnegative on the allowed interval gives a nonnegative result.
The measure construction and the derivative of each weight are external. -/
namespace Excitation
open Std Lean.Grind
attribute [local instance] Semiring.natCast Ring.intCast
variable {R : Type} [CommRing R] [LE R] [LT R] [LawfulOrderLT R]
  [IsLinearOrder R] [OrderedRing R]

def Positive (l mass first second : R) : Prop :=
  ∀ a b c : R, (∀ z : R, l ≤ z → z ≤ 1 → 0 ≤ a*z*z+b*z+c) →
    0 ≤ a*second+b*first+c*mass

/-- Compare one excitation to another. Swap them to get the opposite bound.
Both have energy cost J and the same integrated stress increment J + m. -/
theorem fourth_bound (l J m s t : R)
    (p : Positive l J m s) (q : Positive l J m t) :
    4*((J+2*m-3*s)-(J+2*m-3*t)) ≤ 3*J*(1-l)^2 := by
  have lower := p 4 (-4*(1+l)) ((1+l)^2) (by
    intro z _ _
    have sq : 0 ≤ (2*z-(1+l))^2 := by
      cases (show 0 ≤ 2*z-(1+l) ∨ 2*z-(1+l) ≤ 0 by grind) with
      | inl h =>
        have := OrderedRing.mul_le_mul_of_nonneg_left h h
        grind
      | inr h =>
        have h' : 0 ≤ -(2*z-(1+l)) := by grind
        have := OrderedRing.mul_le_mul_of_nonneg_left h' h'
        grind
    grind)
  have upper := q (-1) (1+l) (-l) (by
    intro z hl hu
    have := OrderedRing.mul_le_mul_of_nonneg_left
      (show 0 ≤ 1-z by grind) (show 0 ≤ z-l by grind)
    grind)
  grind

/-- A point mass acts positively on the interval. -/
theorem atom (l z w : R) (hl : l ≤ z) (hu : z ≤ 1) (hw : 0 ≤ w) :
    Positive l w (w*z) (w*z*z) := by
  intro a b c h
  have := OrderedRing.mul_le_mul_of_nonneg_left (h z hl hu) hw
  grind

/-- Repeated addition constructs arbitrary finite mixtures. -/
theorem add (l J K m n s t : R)
    (p : Positive l J m s) (q : Positive l K n t) :
    Positive l (J+K) (m+n) (s+t) := by
  intro a b c h
  have := p a b c h
  have := q a b c h
  grind

/-- Equal endpoint masses versus twice that mass at their midpoint.
This attains equality for abstract moments, without asserting that smooth
occupation functions attain the atomic measures. -/
theorem extremal (l z w : R) (hl : l ≤ 1) (hw : 0 ≤ w) (hz : 2*z = 1+l) :
    Positive l (w+w) (w*l+w) ((w+w)*z*z) ∧
    Positive l (w+w) (w*l+w) (w*l*l+w) ∧
    4*(3*(w*l*l+w)-3*((w+w)*z*z)) = 3*(w+w)*(1-l)^2 := by
  have center := atom l z (w+w) (by grind) (by grind) (by grind)
  have pair := add _ _ _ _ _ _ _ (atom l l w (by grind) hl hw)
    (atom l 1 w hl (by grind) hw)
  have hm : (w+w)*z = w*l+w := by grind
  have centerEq : Positive l (w+w) (w*l+w) ((w+w)*z*z) := by
    rw [← hm]
    exact center
  have he : w*1 = w := by grind
  rw [he, he] at pair
  exact ⟨centerEq, pair, by grind⟩

end Excitation

#print axioms Excitation.fourth_bound
#print axioms Excitation.extremal
