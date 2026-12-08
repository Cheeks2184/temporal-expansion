import Std.Tactic

/-! Rank-one matter kinetic mixing after the regular label-volume equation
is solved. This checks the two-species characteristic polynomial, including
null covectors where division by the common metric symbol is unavailable. -/

namespace VolumeModes
open Std Lean.Grind
attribute [local instance] Semiring.natCast Ring.intCast
variable {R : Type} [CommRing R]

/-- The common metric factor s and the extra collective factor arise in
the full determinant even at s = 0. u and v include the kinetic slopes. -/
theorem two_species (a b s t u v : R) :
    (a*s + t*u^2)*(b*s + t*v^2) - (t*u*v)^2 =
    s*(a*b*s + t*(b*u^2 + a*v^2)) := by grind

end VolumeModes
