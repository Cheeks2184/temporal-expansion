import Std.Tactic

/-! The cleared acceleration inequality with nonnegative total pressure,
in terms of the three squared characteristic speeds in the Einstein frame. -/
namespace KineticCones
open Std Lean.Grind
attribute [local instance] Semiring.natCast Ring.intCast
variable {R : Type} [CommRing R] [LE R] [LT R] [LawfulOrderLT R]
  [IsLinearOrder R] [OrderedRing R]

/-- With the tensor speed one, the squared spread bounds both other
squared speeds. Material acceleration forces six times that spread above seven. -/
theorem accelerating_spread (b2 scalar2 spread2 : R)
    (hb : 1 ≤ b2) (hlight : b2 ≤ spread2) (hscalar : scalar2 ≤ spread2)
    (hacc : b2 < 6 * (b2-1) * scalar2) : 7 < 6 * spread2 := by
  apply Classical.byContradiction
  intro hn
  have hu : 6 * scalar2 ≤ 7 := by grind
  have hp := OrderedRing.mul_le_mul_of_nonneg_left hu (show 0 ≤ b2-1 by grind)
  grind

end KineticCones
