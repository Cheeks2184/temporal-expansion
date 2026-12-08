import Std.Tactic

/-! Algebraic part of the expanding dust history test. The order assumptions
cover any linearly ordered commutative ring in the standard library interface. -/
namespace DisformalDust
open Std Lean.Grind
attribute [local instance] Semiring.natCast Ring.intCast

variable {R : Type} [CommRing R]

/-- Numerator of the material acceleration condition when the charge is positive. -/
def numerator (p x : R) : R :=
  x^3*(5-4*x^2) + p*(-1+5*x^2-2*x^4) + p^2*x*(3*x^2-2)

/-- Difference of the two cross-products in S > q_E, before the chart change. -/
theorem acceleration_cross_product (p x : R) :
    3*x^2*(p+x)*(2-x^2+p*x) - (1+x^2+2*p*x)*(p+x^3) = numerator p x := by
  unfold numerator
  grind

/-- Coefficients in the positive chart t = x/(1-x), evaluated by Horner's rule. -/
def chart (p t : R) : R :=
  ((((((p+1)^2*t + (8*p+10-2*p^2))*t + (5*p+5-9*p^2))*t
     - (5*p+8*p^2))*t - (5*p+2*p^2))*t - p)

/-- Cleared-denominator identity, including the chart relation without division. -/
theorem chart_identity (p x t : R) (h : (1+t)*x=t) :
    (1+t)^5 * numerator p x = chart p t := by
  unfold numerator chart
  grind

section Ordered
variable [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]

/-- One Horner step. A nonpositive coefficient preserves growth wherever the
new value is positive; a known positive old value suffices for any coefficient. -/
private theorem step {t u a b : R} (ht : 0 < t) (htu : t ≤ u)
    (hab : 0 < a → a ≤ b) (c : R) (hc : 0 < a ∨ c ≤ 0) :
    0 < a*t+c → a*t+c ≤ b*u+c := by
  intro h
  have ha : 0 < a := by
    cases hc with
    | inl hp => exact hp
    | inr hn =>
      by_cases hpos : 0 < a
      · exact hpos
      · have hprod := OrderedRing.mul_nonpos_of_nonpos_of_nonneg
          (show a ≤ 0 by grind) (le_of_lt ht)
        grind
  have h₁ := OrderedRing.mul_le_mul_of_nonneg_left htu (le_of_lt ha)
  have h₂ := OrderedRing.mul_le_mul_of_nonneg_right (hab ha) (show 0 ≤ u by grind)
  grind

/-- Once positive, the transformed acceleration polynomial stays positive toward
larger chart coordinate. No root count or continuity axiom is required. -/
theorem chart_persists {p t u : R} (hp : 0 < p) (ht : 0 < t) (htu : t ≤ u)
    (h : 0 < chart p t) : 0 < chart p u := by
  let a : R := (p+1)^2
  let b : R := 8*p+10-2*p^2
  let c : R := 5*p+5-9*p^2
  have hs := OrderedRing.sq_nonneg (a := p)
  have ha : 0 < a := by dsimp [a]; grind
  have hb := step ht htu (a := a) (b := a) (fun _ => le_refl _) b (Or.inl ha)
  have mid : 0 < a*t+b ∨ c ≤ 0 := by
    have hat := OrderedRing.mul_pos ha ht
    dsimp [b, c]
    grind
  have hc := step ht htu hb c mid
  have hd := step ht htu hc (-(5*p+8*p^2)) (Or.inr (by grind))
  have he := step ht htu hd (-(5*p+2*p^2)) (Or.inr (by grind))
  have hf := step ht htu he (-p) (Or.inr (by grind))
  unfold chart at h ⊢
  dsimp [a,b,c] at hf
  grind

/-- Pull the sign result back to two ordered physical coordinates with positive
chart representatives. In the real interval (0,1) take t = x/(1-x). -/
theorem numerator_persists {p x y t u : R} (hp : 0 < p) (hxy : x ≤ y)
    (ht : 0 < t) (hu : 0 < u) (hx : (1+t)*x=t) (hy : (1+u)*y=u)
    (h : 0 < numerator p x) : 0 < numerator p y := by
  have oneT : 0 < 1+t := by grind
  have oneU : 0 < 1+u := by grind
  have order := OrderedRing.mul_le_mul_of_nonneg_right hxy
    (le_of_lt (OrderedRing.mul_pos oneT oneU))
  have left : x*((1+t)*(1+u)) = t + t*u := by grind
  have right : y*((1+t)*(1+u)) = u + t*u := by grind
  rw [left, right] at order
  have htu : t ≤ u := by grind
  have pow5 {z : R} (hz : 0 < z) : 0 < z^5 := by
    have h2 := OrderedRing.mul_pos hz hz
    have h4 := OrderedRing.mul_pos h2 h2
    have h5 := OrderedRing.mul_pos h4 hz
    grind
  have product := OrderedRing.mul_pos (pow5 oneT) h
  rw [chart_identity p x t hx] at product
  have result := chart_persists hp ht htu product
  rw [← chart_identity p y u hy] at result
  have halves := OrderedRing.mul_pos_iff.mp result
  have := pow5 oneU
  grind

end Ordered

/-- info: 'DisformalDust.numerator_persists' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms numerator_persists
section PhysicalInterval
variable {F : Type} [Field F] [LE F] [LT F] [LawfulOrderLT F] [IsLinearOrder F] [OrderedRing F]

private theorem positive_chart {x : F} (hx : 0 < x) (hx1 : x < 1) :
    ∃ t : F, 0 < t ∧ (1+t)*x=t := by
  have hd : 0 < 1-x := by grind
  refine ⟨x/(1-x), ?_, ?_⟩
  · rw [Field.div_eq_mul_inv]
    exact OrderedRing.mul_pos hx (Field.IsOrdered.inv_pos_iff.mpr hd)
  · have h := Field.div_mul_cancel (x := x) (show 1-x ≠ 0 by grind)
    grind

/-- In particular, sign persistence holds on the whole physical open interval
without supplying any chart witnesses. -/
theorem interval_persists {p x y : F} (hp : 0 < p) (hx : 0 < x) (hxy : x ≤ y)
    (hy : y < 1) (h : 0 < numerator p x) : 0 < numerator p y := by
  obtain ⟨t, ht, htx⟩ := positive_chart hx (show x < 1 by grind)
  obtain ⟨u, hu, huy⟩ := positive_chart (show 0 < y by grind) hy
  exact numerator_persists hp hxy ht hu htx huy h

end PhysicalInterval

/-- info: 'DisformalDust.interval_persists' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms interval_persists

section ConeSpread
variable [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]

/-- The material deceleration numerator is nonnegative whenever both
squared tensor/photon speed and scalar kinetic coefficient are at least 3/4.
Use scaled inequalities to avoid division and extra field assumptions. -/
theorem cone_square {s k : R} (hs : 3 ≤ 4*s) (hs1 : s ≤ 1)
    (hk : 3 ≤ 4*k) (hk1 : k ≤ 1) :
    0 ≤ k*(3-k-2*s) - 3*(1-s)*(3-2*k-s) := by
  let a := 4*(1-k)
  let b := 4*(1-s)
  have ha : 0 ≤ a := by dsimp [a]; grind
  have hb : 0 ≤ b := by dsimp [b]; grind
  have hac : 0 ≤ 1-a := by dsimp [a]; grind
  have hbc : 0 ≤ 1-b := by dsimp [b]; grind
  have := OrderedRing.mul_nonneg ha hbc
  have := OrderedRing.mul_nonneg hb hac
  have := OrderedRing.mul_nonneg ha hac
  have := OrderedRing.mul_nonneg hb hbc
  have hid : 16*(k*(3-k-2*s) - 3*(1-s)*(3-2*k-s)) =
      3*(a*(1-b)) + 5*(b*(1-a)) + a*(1-a) + 3*(b*(1-b)) := by
    dsimp [a,b]
    grind
  grind

/-- With v=K/G and h=G-1, the strictly positive pressure term raises
the cleared acceleration numerator throughout the same speed square. -/
theorem fluid_square {s v h : R} (hs : 3 ≤ 4*s) (hs1 : s ≤ 1)
    (hv : 3 ≤ 4*v) (hv1 : v ≤ 1) (hp : 0 < h) :
    0 < v*(2*(1-s)+(1-v-v*h)+3*h) -
        3*(1-s)*((1-s)+2*(1-v-v*h)) := by
  have hd := cone_square hs hs1 hv hv1
  have vh := OrderedRing.mul_pos (show 0 < v by grind) hp
  have extra := OrderedRing.mul_pos vh (show 0 < 3-v+6*(1-s) by grind)
  grind

end ConeSpread

/-- info: 'DisformalDust.cone_square' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms cone_square
/-- info: 'DisformalDust.fluid_square' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms fluid_square
end DisformalDust
