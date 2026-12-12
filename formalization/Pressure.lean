import Std.Tactic

/-! The pointwise velocity inequality of note 686. The passage to a
proper-volume average and the dynamical work equation are analytic steps. -/
namespace Pressure
open Std Lean.Grind
attribute [local instance] Semiring.natCast Ring.intCast
variable {R : Type} [CommRing R] [LE R] [LT R] [LawfulOrderLT R]
  [IsLinearOrder R] [OrderedRing R]

private theorem sq_nonneg (a : R) : 0 ≤ a^2 := by
  cases (show 0 ≤ a ∨ a ≤ 0 by grind) with
  | inl h =>
    have := OrderedRing.mul_le_mul_of_nonneg_left h h
    grind
  | inr h =>
    have h' : 0 ≤ -a := by grind
    have := OrderedRing.mul_le_mul_of_nonneg_left h' h'
    grind

/-- Coordinates (u,x) and (w,z) have norm one. No quadrant restriction. -/
theorem scatter (u x w z : R) (hx : u^2+x^2=1) (hz : w^2+z^2=1) :
    4*x*z*(x-z)^2 ≤ (u-w)^2+(x-z)^2 := by
  let d := u*w+x*z
  let l := u*w-x*z
  have hd : 0 ≤ 1-d := by
    have := sq_nonneg (u-w)
    have := sq_nonneg (x-z)
    grind
  have hl : 0 ≤ 1+l := by
    have := sq_nonneg (u+w)
    have := sq_nonneg (x-z)
    grind
  have diff : (x-z)^2 = (1-d)*(1+l) := by grind
  have prod := OrderedRing.mul_le_mul_of_nonneg_left hl hd
  have hsum : 0 ≤ l^2+(1-d)*(1+l) := by
    have := sq_nonneg l
    grind
  have := OrderedRing.mul_le_mul_of_nonneg_left hsum hd
  have scaled := congrArg (fun t => 4*x*z*t) diff
  grind

end Pressure

#print axioms Pressure.scatter
