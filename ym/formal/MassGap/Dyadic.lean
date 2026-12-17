import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open MeasureTheory Filter Set
open scoped Topology

/-!
Transfer of a nonlinear dyadic bound to a hole of a positive Laplace measure.
Use a finite time-damped measure so the conclusion cannot be an artifact of
the value of a nonintegrable Bochner integral. No assertions about gauge
dynamics, Ward identities, or spectral completeness are axioms here.
-/
namespace MassGap

/-- All distance doublings matter. A finite initial segment does not suffice. -/
theorem double_iterate (w : ℕ → ℝ) (hw : ∀ n, 0 ≤ w n)
    (hstep : ∀ n, w (n + 1) ≤ (w n)^2) (n : ℕ) :
    w n ≤ w 0 ^ (2^n : ℕ) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, pow_mul]
    exact (hstep n).trans (pow_le_pow_left₀ (hw n) ih _)

/-- The normalization pays the growth of the prefactor at each doubling. -/
theorem double_bound (c : ℕ → ℝ) {A B : ℝ} (ha : 0 < A) (hb : 1 ≤ B)
    (hc : ∀ n, 0 ≤ c n) (hstep : ∀ n, c (n + 1) ≤ A * B^n * (c n)^2)
    (n : ℕ) : A * B * c n ≤ (A * B * c 0) ^ (2^n : ℕ) := by
  have hb' : 0 < B := lt_of_lt_of_le zero_lt_one hb
  let w := fun k : ℕ => A * B^(k+1) * c k
  have hx : ∀ k, 0 ≤ w k := fun k => mul_nonneg (by positivity) (hc k)
  have hy : ∀ k, w (k + 1) ≤ (w k)^2 := by
    intro k
    calc
      _ ≤ A * B^(k+1+1) * (A * B^k * (c k)^2) :=
        mul_le_mul_of_nonneg_left (hstep k) (by positivity)
      _ = (w k)^2 := by dsimp [w]; rw [pow_succ B (k+1), pow_succ B k]; ring
  calc
    _ ≤ w n := by
      exact mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_left (by
          rw [pow_succ]
          exact le_mul_of_one_le_left hb'.le (one_le_pow₀ hb)) ha.le) (hc n)
    _ ≤ _ := by simpa [w] using double_iterate w hx hy n

/-- A positive measure cannot assign any weight to energies strictly below
m if its dyadic Laplace samples have that exponential upper rate. -/
theorem dyadic_hole (μ : Measure ℝ) [IsFiniteMeasure μ] {τ m K : ℝ}
    (ht : 0 < τ)
    (hi : ∀ n : ℕ, Integrable (fun E : ℝ => Real.exp (-τ*E) ^ (2^n : ℕ)) μ)
    (hmom : ∀ n : ℕ, (∫ E : ℝ, Real.exp (-τ*E) ^ (2^n : ℕ) ∂μ) ≤
      K * Real.exp (-τ*m) ^ (2^n : ℕ)) :
    μ (Iio m) = 0 := by
  have half : ∀ b < m, μ (Iic b) = 0 := by
    intro b hb
    let r := Real.exp (-τ*m) / Real.exp (-τ*b)
    have hr : r < 1 := (div_lt_one (Real.exp_pos _)).mpr
      (Real.exp_lt_exp.mpr (by nlinarith))
    have hpos : 0 ≤ r := by dsimp [r]; positivity
    have small : Tendsto (fun n : ℕ => K * r ^ (2^n : ℕ)) atTop (𝓝 0) := by
      have limit := (tendsto_pow_atTop_nhds_zero_of_lt_one hpos hr).comp
        (tendsto_pow_atTop_atTop_of_one_lt (α := ℕ) Nat.one_lt_two)
      simpa only [Function.comp_def, mul_zero] using limit.const_mul K
    apply (measureReal_eq_zero_iff (μ := μ) (s := Iic b)).mp
    refine le_antisymm (ge_of_tendsto small (Eventually.of_forall ?_)) measureReal_nonneg
    intro n
    dsimp [r]
    rw [div_pow, ← mul_div_assoc]
    apply (le_div_iff₀ (by positivity)).mpr
    rw [← smul_eq_mul, ← setIntegral_const]
    refine le_trans ?_ (hmom n)
    refine le_trans ?_ (setIntegral_le_integral (s := Iic b) (hi n)
      (Eventually.of_forall fun x => by dsimp; positivity))
    apply setIntegral_mono_on (integrable_const _).integrableOn (hi n).integrableOn measurableSet_Iic
    intro E hE
    exact pow_le_pow_left₀ (Real.exp_pos _).le (Real.exp_le_exp.mpr
      (mul_le_mul_of_nonpos_left (mem_Iic.mp hE) (by linarith))) _
  let s := fun q : {q : ℚ // (q : ℝ) < m} => Iic (q.val : ℝ)
  refine measure_mono_null (t := ⋃ q, s q) ?_ (measure_iUnion_null fun q => half _ q.property)
  intro E hE
  obtain ⟨q,hq,hqm⟩ := exists_rat_btwn (mem_Iio.mp hE)
  exact mem_iUnion.mpr ⟨⟨q, hqm⟩, mem_Iic.mpr hq.le⟩

/-- Non-vacuous application hypothesis: one small normalized sample and
a bound for all subsequent doublings, with no gap or rate in the inputs.
The finite measure's dyadic samples are bounded by c, for instance after
one additional positive time damping of the original spectral measure. -/
theorem nonlinear_hole (μ : Measure ℝ) [IsFiniteMeasure μ] (c : ℕ → ℝ)
    {τ A B : ℝ} (ht : 0 < τ) (ha : 0 < A) (hb : 1 ≤ B)
    (hc : ∀ n, 0 ≤ c n) (hstep : ∀ n, c (n+1) ≤ A * B^n * (c n)^2)
    (hseed : 0 < A * B * c 0 ∧ A * B * c 0 < 1)
    (hi : ∀ n : ℕ, Integrable (fun E : ℝ => Real.exp (-τ*E) ^ (2^n : ℕ)) μ)
    (hmom : ∀ n : ℕ, (∫ E : ℝ, Real.exp (-τ*E) ^ (2^n : ℕ) ∂μ) ≤ c n) :
    0 < -Real.log (A * B * c 0) / τ ∧
    μ (Iio (-Real.log (A * B * c 0) / τ)) = 0 := by
  have hb' : 0 < B := lt_of_lt_of_le zero_lt_one hb
  refine ⟨div_pos (neg_pos.mpr (Real.log_neg hseed.1 hseed.2)) ht,
    dyadic_hole μ (K := 1 / (A * B)) ht hi ?_⟩
  intro n
  have hex : -τ * (-Real.log (A * B * c 0) / τ) = Real.log (A * B * c 0) := by
    rw [← mul_div_assoc, neg_mul_neg, mul_comm τ, mul_div_cancel_right₀ _ ht.ne']
  rw [hex, Real.exp_log hseed.1, one_div, ← div_eq_inv_mul]
  refine (hmom n).trans ((le_div_iff₀ (by positivity)).mpr ?_)
  rw [mul_comm]
  exact double_bound c ha hb hc hstep n

end MassGap
