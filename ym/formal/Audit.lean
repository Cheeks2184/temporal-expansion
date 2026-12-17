import MassGap

#print axioms MassGap.lower_sheet
#print axioms MassGap.center_le
#print axioms MassGap.upper_center
#print axioms MassGap.misses_complex_strip
#print axioms MassGap.double_iterate
#print axioms MassGap.double_bound
#print axioms MassGap.dyadic_hole
#print axioms MassGap.nonlinear_hole

#print axioms MassGap.gram_coordinate
#print axioms MassGap.thermal_entry
#print axioms MassGap.thermal_pair_bound
#print axioms MassGap.packed_trace

/- One-dimensional nonvacuity check supplied by the independent thermal audit.
The only eigenvalue, coordinate, entry, and both budgets equal one. -/
namespace ThermalWitness
open scoped ComplexConjugate InnerProductSpace

private def v : Unit → ℂ := fun _ => 1
private def e : Unit → Unit → ℂ := fun _ _ => 1
private def t : Unit → ℝ := fun _ => 1
private def D : Unit → Unit → ℝ := fun _ _ => 1

example :
    Summable (fun z : Unit × Unit => t z.1 ^ (1 : ℝ) * t z.2 ^ (4 - 1 : ℝ) * D z.1 z.2) ∧
      ∑' z : Unit × Unit, t z.1 ^ (1 : ℝ) * t z.2 ^ (4 - 1 : ℝ) * D z.1 z.2 ≤
        ((1 : ℝ) ^ (1 - (1 / 2 : ℝ)) * (1 : ℝ) ^ (1 / 2 : ℝ)) *
          (∑' i : Unit, t i ^ (1 : ℝ)) ^ 2 := by
  apply MassGap.packed_trace v e t D
    (r := 1) (g := 1) (b := 1) (W := 4) (δ := 1 / 2)
  · intro i j
    simp [e]
  · intro i
    norm_num [t]
  · intro i j
    norm_num [D]
  · norm_num
  · norm_num
  · norm_num
  · norm_num
  · norm_num
  · intro i j
    norm_num [D]
  · norm_num
  · intro k
    norm_num [v]
  · intro i j
    norm_num [v, e, t, D]
  · exact Summable.of_finite

end ThermalWitness

#print axioms MassGap.polynomial_late
#print axioms MassGap.late_ratio
#print axioms MassGap.late_chord
#print axioms MassGap.even_to_all
#print axioms MassGap.endpoint_chord
#print axioms MassGap.endpoint_hole

namespace RetainedWitness
open MeasureTheory Filter Set

/-- An atom exactly at the desired edge. The comparison sequence depends
on the tolerance and its zero-lag value strictly exceeds the literal one. -/
example (m : ℝ) : (Measure.dirac m) (Iio m) = 0 := by
  let q := Real.exp (-m)
  have hq : 0 < q := Real.exp_pos _
  apply MassGap.endpoint_hole (Measure.dirac m) (fun n => q^n)
  · intro t ε hε
    refine ⟨fun n => (1+ε)*q^n, fun n => by positivity, ?_, ?_, ?_, ?_⟩
    · intro n
      dsimp only
      rw [pow_succ q (n+1), pow_succ q n]
      exact le_of_eq (by ring)
    · apply MassGap.polynomial_late _ (K := 1+ε) hq.le 0
      exact (Eventually.of_forall fun n => by simp).frequently
    · simp
    · nlinarith [mul_nonneg hε.le (pow_nonneg hq.le t)]
  · intro n
    exact integrable_dirac (by simp)
  · intro n
    rw [integral_dirac]

end RetainedWitness

#print axioms MassGap.orbit_convex
#print axioms MassGap.retained_complement
