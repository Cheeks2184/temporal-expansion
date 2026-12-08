import Std.Tactic

/-! Algebra in the charged-string orbital comparison. Integrating the endpoint
moments and identifying the quantized energies are separate physical steps. -/
namespace OrbitalSpacing

open Std Lean.Grind
attribute [local instance] Semiring.natCast Ring.intCast
variable {R : Type} [CommRing R]

/-- After clearing denominators, 180 times the variance equals a sum of squares.
Here a,b are the signed endpoint charges and a+b is the total charge. -/
theorem endpoint_variance (a b : R) :
    36*(a^4-a^3*b+a^2*b^2-a*b^3+b^4) - 20*(a^2-a*b+b^2)^2 =
      (a+b)^4 + 15*(a+b)^2*(a-b)^2 := by grind

/-- If successive squared-energy increments agree, two adjacent resonance
energies determine the common increment after multiplying by their difference. -/
theorem paired_resonances (u v energy spacing : R)
    (left : spacing = 2*u*energy-u^2) (right : spacing = 2*v*energy+v^2) :
    spacing*(u-v) = u*v*(u+v) := by grind

end OrbitalSpacing
