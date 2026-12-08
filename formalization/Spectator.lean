import Std.Tactic

/-! Cleared algebra behind the single-scalar stress map. The inverse function
theorem, stress conservation and the Friedmann equation enter separately. -/

namespace Spectator
open Std Lean.Grind
attribute [local instance] Semiring.natCast Ring.intCast
variable {R : Type} [CommRing R]

/-- Along a background trajectory, the kinetic-derivative terms cancel. -/
theorem stress_jacobian (pφ pX rφ rX φa Xa : R) :
    rX * (pφ * φa + pX * Xa) - pX * (rφ * φa + rX * Xa) =
    (pφ * rX - pX * rφ) * φa := by grind

/-- A spectator variation preserving pressure and density lies in the
kernel of the stress map. These two identities expose its determinant. -/
theorem fixed_stress (pφ pX rφ rX δφ δX : R)
    (hp : pφ * δφ + pX * δX = 0) (hr : rφ * δφ + rX * δX = 0) :
    (pφ * rX - pX * rφ) * δφ = 0 ∧
    (pφ * rX - pX * rφ) * δX = 0 := by
  constructor
  · calc
      _ = rX * (pφ * δφ + pX * δX) - pX * (rφ * δφ + rX * δX) := by grind
      _ = 0 := by rw [hp, hr]; grind
  · calc
      _ = pφ * (rφ * δφ + rX * δX) - rφ * (pφ * δφ + pX * δX) := by grind
      _ = 0 := by rw [hp, hr]; grind

/-- For the lapse mode the adiabatic and rest-frame squared speeds differ
by the squared logarithmic-slope factor times the rest-frame speed. -/
theorem speed_difference (sound w u : R) (h : sound * (1 + u) = w) :
    sound - w * (1-u) = sound * u^2 := by rw [← h]; grind

end Spectator
