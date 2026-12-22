import FSComment.Branches
import Mathlib.Algebra.Order.Star.Real
import Mathlib.Analysis.CStarAlgebra.Matrix
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Tactic.FinCases
open Filter Topology Matrix
open scoped Matrix.Norms.L2Operator

/-!
# One mesh step versus a fixed time

The matrix norm throughout this file is the Euclidean operator norm. The
example lives in a two-dimensional real Hilbert space, independent of the
field theory. It tests precisely the indicated inequalities.
-/
noncomputable section
namespace FSComment

abbrev Two := Matrix (Fin 2) (Fin 2) ℝ

/-- Dimensionless elapsed time in the exponential. Basis 0 is the vacuum. -/
def transfer (t : ℝ) : Two := diagonal ![1,Real.exp (-t)]
def observable : Two := !![0,1;1,0]
def pairValue (T : Two) : ℝ := (observable * T * observable) 0 0
def mesh (n : ℕ) := (1/2 : ℝ)^n

theorem transfer_pos (t : ℝ) : (transfer t).PosDef := by
  apply posDef_diagonal_iff.mpr
  intro i
  fin_cases i <;> simp [Real.exp_pos]

theorem transfer_vacuum (t : ℝ) (i : Fin 2) :
    transfer t i 0 = (1 : Two) i 0 := by
  fin_cases i <;> simp [transfer, Matrix.one_apply]

theorem transfer_zero : transfer 0 = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [transfer]

theorem transfer_add (u v : ℝ) : transfer (u+v) = transfer u * transfer v := by
  rw [transfer,transfer,transfer,diagonal_mul_diagonal]
  congr 1
  funext i
  fin_cases i <;> simp [Real.exp_add, mul_comm]

theorem transfer_power (t : ℝ) (n : ℕ) : transfer t ^ n = transfer (n*t) := by
  induction n with
  | zero => simp [transfer_zero]
  | succ n ih => rw [pow_succ, ih, Nat.cast_succ, add_mul, one_mul, transfer_add]

theorem transfer_contraction {t : ℝ} (ht : 0 ≤ t) : ‖transfer t‖ ≤ 1 := by
  rw [transfer, l2_opNorm_diagonal, pi_norm_le_iff_of_nonneg zero_le_one]
  intro i
  fin_cases i <;> simp [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _), ht]

theorem transfer_distance (u v : ℝ) :
    ‖transfer u-transfer v‖ = |Real.exp (-u)-Real.exp (-v)| := by
  rw [transfer,transfer,diagonal_sub,l2_opNorm_diagonal]
  apply le_antisymm
  · rw [pi_norm_le_iff_of_nonneg (abs_nonneg _)]
    intro i
    fin_cases i <;> simp [Real.norm_eq_abs]
  · simpa only [Fin.isValue, Matrix.cons_val_one, Matrix.cons_val_zero, Real.norm_eq_abs] using
      norm_le_pi_norm (fun i : Fin 2 =>
        ![(1:ℝ),Real.exp (-u)] i - ![(1:ℝ),Real.exp (-v)] i) 1

theorem transfer_pair (t : ℝ) : pairValue (transfer t) = Real.exp (-t) := by
  simp [transfer, pairValue, observable, Matrix.mul_apply, Fin.sum_univ_two, vecMul_diagonal]

/-- A positive insertion that kills the vacuum can contribute between two observables. -/
theorem positive_insertion :
    ∃ Q : Two, Q.PosSemidef ∧ (∀ i, Q i 0 = 0) ∧ pairValue Q = 1 := by
  refine ⟨diagonal ![0,1], posSemidef_diagonal_iff.mpr ?_, ?_, ?_⟩
  · intro i
    fin_cases i <;> simp
  · intro i
    fin_cases i <;> simp
  · simp [pairValue, observable, Matrix.mul_apply, Fin.sum_univ_two, vecMul_diagonal]

theorem transfer_lip {u v : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) :
    ‖transfer u-transfer v‖ ≤ |u-v| := by
  have H {x y : ℝ} (hx : 0 ≤ x) :
      Real.exp (-x) - Real.exp (-y) ≤ |x-y| := by
    have A : Real.exp (-x) * (x-y+1) ≤ Real.exp (-y) := by
      refine (mul_le_mul_of_nonneg_left (Real.add_one_le_exp (x-y)) (Real.exp_pos (-x)).le).trans ?_
      rw [← Real.exp_add, show -x + (x-y) = -y by ring]
    have B : Real.exp (-x) ≤ 1 := Real.exp_le_one_iff.mpr (neg_nonpos.mpr hx)
    have C := mul_le_mul_of_nonneg_left (neg_le_abs (x-y)) (Real.exp_pos (-x)).le
    nlinarith [mul_le_mul_of_nonneg_right B (abs_nonneg (x-y))]
  rw [transfer_distance, abs_le]
  have H' := H (y := u) hv
  rw [abs_sub_comm] at H'
  exact ⟨by linarith, H hu⟩

theorem mesh_half (n : ℕ) : mesh (n+1) = mesh n / 2 := by
  rw [mesh,mesh,pow_succ]
  ring

theorem mesh_pos (n : ℕ) : 0 < mesh n := by unfold mesh; positivity
theorem mesh_sum : Summable mesh := summable_geometric_of_lt_one (by norm_num) (by norm_num)

theorem unit_time (m : ℝ) (n : ℕ) : transfer (m*mesh n)^(2^n) = transfer m := by
  rw [transfer_power,mesh, Nat.cast_pow, Nat.cast_ofNat, one_div, inv_pow]
  congr 1
  field_simp

theorem exact_refinement (m : ℝ) (n : ℕ) :
    transfer (m*mesh (n+1))^2 = transfer (m*mesh n) := by
  rw [transfer_power, mesh_half]
  push_cast
  congr 1
  ring

/-- Changing to the two point basis gives an ordinary symmetric stochastic
kernel. The observable becomes multiplication by the signs +1 and -1. -/
def rotation : Two :=
  let s := (Real.sqrt 2)⁻¹
  !![s,s;s,-s]

theorem rotated_form (t : ℝ) :
    rotationᵀ = rotation ∧ rotation * rotation = 1 ∧
    rotation * observable * rotation = diagonal ![1,-1] ∧
    rotation * transfer t * rotation =
      !![(1+Real.exp (-t))/2, (1-Real.exp (-t))/2;
         (1-Real.exp (-t))/2, (1+Real.exp (-t))/2] := by
  have hs : (Real.sqrt 2)⁻¹ ^ 2 = 1/2 := by rw [inv_pow,Real.sq_sqrt (by norm_num),one_div]
  refine ⟨?_, ?_, ?_, ?_⟩
  all_goals
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [rotation,transfer,observable,Matrix.mul_apply, Fin.sum_univ_two,
        vecMul, dotProduct] <;>
      ring_nf <;> rw [hs] <;> ring

theorem stochastic_rows {t : ℝ} (ht : 0 ≤ t) (i : Fin 2) :
    (∀ j, 0 ≤ (rotation * transfer t * rotation) i j) ∧
      ∑ j, (rotation * transfer t * rotation) i j = 1 := by
  have he := (Real.exp_le_one_iff.mpr (neg_nonpos.mpr ht))
  rw [(rotated_form t).2.2.2]
  constructor
  · intro j
    fin_cases i <;> fin_cases j <;> simp <;> linarith [Real.exp_pos (-t)]
  · fin_cases i <;> simp [Fin.sum_univ_two] <;> ring

/-- The activity is a scalar with its usual norm. Both rates can be used
with exactly the same regular scalar recursion. -/
theorem transfer_mixed {a : ℝ} (ha : 0 < a) (m : ℝ) :
    Mixed a (1/2) (2*a^2) (sample a 1) (fun n => ‖m*mesh n‖) := by
  have h := sample_fifth ha zero_lt_one
  refine ⟨ha, ⟨by norm_num, by norm_num⟩, by positivity, h.2.2.1, ?_, ?_⟩
  · simpa using (mesh_sum.tendsto_atTop_zero.const_mul m).norm
  filter_upwards [h.2.2.2] with n hn
  refine ⟨hn.1, norm_nonneg _, ?_, hn.2.trans ?_⟩
  · rw [mesh_half, ← mul_div_assoc, norm_div, Real.norm_ofNat]
    linarith [show 0 ≤ 2*a^2*(sample a 1 n ^ 2 + ‖m*mesh n‖) * ‖m*mesh n‖ by positivity]
  · exact mul_le_mul_of_nonneg_left (by
      linarith [mul_nonneg hn.1.le (norm_nonneg (m*mesh n)), sq_nonneg ‖m*mesh n‖])
      (by positivity)

theorem transfer_comparison {m p : ℝ} (hm : 0 ≤ m) (hp : 0 ≤ p) (x : ℕ → ℝ) (n : ℕ) :
    ‖transfer (m*mesh n)-transfer (p*mesh n)‖ ≤
      1*(|x n - x n| + ‖m*mesh n - p*mesh n‖) := by
  simpa [Real.norm_eq_abs] using
    transfer_lip (mul_nonneg hm (mesh_pos n).le) (mul_nonneg hp (mesh_pos n).le)

theorem transfer_sum {m p : ℝ} (hm : 0 ≤ m) (hp : 0 ≤ p) :
    let S := fun n => transfer (m*mesh n)
    let T := fun n => transfer (p*mesh n)
    Summable (fun n => ‖S n - T n‖) ∧
      Tendsto (fun k => ∑' j, ‖S (j+k) - T (j+k)‖) atTop (𝓝 0) := by
  intro S T
  exact kernel_repair (transfer_mixed zero_lt_one m) (transfer_mixed zero_lt_one p)
    (by simp) zero_le_one (Eventually.of_forall (transfer_comparison hm hp _))

/-- The refinement identity in the order printed in (10.78). The remainder
annihilates the vacuum and is summable over the refinement index. -/
def meshError (m : ℝ) (n : ℕ) : Two :=
  transfer (m*mesh (n+1)) - transfer (m*mesh n)^2

theorem interlace {m : ℝ} (hm : 0 ≤ m) (n : ℕ) :
    transfer (m*mesh (n+1)) = 1 * transfer (m*mesh n)^2 * 1 - 0 + meshError m n ∧
    (∀ i, meshError m n i 0 = 0) ∧ ‖meshError m n‖ ≤ 2*m*mesh n := by
  have h := mul_nonneg hm (mesh_pos n).le
  refine ⟨by simp [meshError], ?_, ?_⟩
  · intro i
    rw [meshError, transfer_power, Matrix.sub_apply, transfer_vacuum,transfer_vacuum,sub_self]
  · rw [meshError, transfer_power]
    push_cast
    refine (transfer_lip (mul_nonneg hm (mesh_pos _).le) (by positivity)).trans ?_
    rw [mesh_half,abs_le]
    constructor <;> nlinarith

theorem two_rates (n : ℕ) :
    (∀ m : ℝ, m = 1 ∨ m = 2 → ‖meshError m n‖ ≤ 4*mesh n) ∧
    Summable (fun k => 4*mesh k) ∧
    ‖transfer (1*mesh n)-transfer (2*mesh n)‖ ≤ mesh n ∧
    pairValue (transfer (1*mesh n)^(2^n)) = Real.exp (-1) ∧
    pairValue (transfer (2*mesh n)^(2^n)) = Real.exp (-2) ∧
    Real.exp (-2) < Real.exp (-1) := by
  have h := mesh_pos n
  refine ⟨?_,mesh_sum.mul_left _,?_, by rw [unit_time, transfer_pair],
    by rw [unit_time, transfer_pair], Real.exp_lt_exp.mpr (by norm_num)⟩
  · rintro m (rfl|rfl)
    · exact (interlace zero_le_one n).2.2.trans (by linarith)
    · exact (interlace (by norm_num : (0:ℝ) ≤ 2) n).2.2.trans (by linarith)
  · exact (transfer_lip (by positivity) (by positivity)).trans (by rw [abs_le]; constructor <;> linarith)

/-- The numerical inequalities (10.80)–(10.81) allow the same strict
discrepancy at every step, even with any nonnegative error budget. -/
theorem finite_telescope (e : ℕ → ℝ) (he : ∀ n, 0 ≤ e n) (n : ℕ) :
    let d := fun k => |pairValue (transfer (1*mesh k)^(2^k))
      - pairValue (transfer (2*mesh k)^(2^k))|
    d (n+1) ≤ d n + e n ∧ d n ≤ d 0 + ∑ k ∈ Finset.range n, e k ∧
    d n = Real.exp (-1) - Real.exp (-2) ∧ 0 < d n := by
  intro d
  have H (k : ℕ) : d k = Real.exp (-1) - Real.exp (-2) := by
    dsimp only [d]
    rw [unit_time,unit_time,transfer_pair,transfer_pair,abs_of_pos]
    exact sub_pos.mpr (two_rates k).2.2.2.2.2
  rw [H (n+1), H n, H 0]
  exact ⟨le_add_of_nonneg_right (he _),le_add_of_nonneg_right
    (Finset.sum_nonneg fun i _ => he i), rfl,sub_pos.mpr (two_rates n).2.2.2.2.2⟩

/-- A consistent way to treat the number of mesh steps, with no commutativity. -/
theorem power_cost {E : Type*} [NormedRing E] [NormOneClass E]
    {A B : E} (hA : ‖A‖ ≤ 1) (hB : ‖B‖ ≤ 1) (n : ℕ) :
    ‖A^n - B^n‖ ≤ (n:ℝ) * ‖A-B‖ := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hb : ‖B^n‖ ≤ 1 := (norm_pow_le _ _).trans
      (pow_le_one₀ (norm_nonneg _) hB)
    rw [pow_succ, pow_succ, show A^n*A-B^n*B = (A^n-B^n)*A+B^n*(A-B) by
      rw [sub_mul, mul_sub]; abel, Nat.cast_succ, add_mul, one_mul]
    apply (norm_add_le _ _).trans
    exact add_le_add ((norm_mul_le _ _).trans ((mul_le_of_le_one_right
      (norm_nonneg _) hA).trans ih)) ((norm_mul_le _ _).trans
      (mul_le_of_le_one_left (norm_nonneg _) hb))

theorem fixed_time_repair {E : Type*} [NormedRing E] [NormOneClass E]
    {A B : ℕ → E} {J : ℕ → ℕ} {h : ℕ → ℝ} {T : ℝ}
    (hc : ∀ᶠ n in atTop, ‖A n‖ ≤ 1 ∧ ‖B n‖ ≤ 1 ∧ 0 < h n ∧ (J n:ℝ)*h n ≤ T)
    (he : Tendsto (fun n => ‖A n - B n‖ / h n) atTop (𝓝 0)) :
    Tendsto (fun n => ‖A n ^ J n - B n ^ J n‖) atTop (𝓝 0) := by
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds
    (show Tendsto (fun n => T*(‖A n-B n‖/h n)) atTop (𝓝 0) by
      simpa using he.const_mul T) (Eventually.of_forall fun n => norm_nonneg _) ?_
  filter_upwards [hc] with n hn
  obtain ⟨ha,hb,hp,hj⟩ := hn
  apply (power_cost ha hb _).trans
  rw [← mul_div_assoc, le_div_iff₀ hp, mul_right_comm]
  exact mul_le_mul_of_nonneg_right hj (norm_nonneg _)

end FSComment
