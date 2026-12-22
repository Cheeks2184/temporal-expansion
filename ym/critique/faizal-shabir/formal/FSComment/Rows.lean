import FSComment.Matched
import FSComment.Transfer

/-!
# The small bare hypotheses do not resolve fixed physical time

Both entries in row i use the same bare scalar, the same Euler recursion and
the same response map. Only the initial activity differs. The full output
difference sum tends to zero, even though the discrepancy at time one is fixed.
-/
noncomputable section
open Filter Topology Matrix
open scoped Matrix.Norms.L2Operator
namespace FSComment

def rowStart (i : ℕ) := Real.sqrt (mesh i)
def rowK (i : ℕ) (u : ℝ) (n : ℕ) := u * mesh (n+i)

theorem row_small :
    (∀ i, 0 < rowStart i ∧ rowStart i ^ 2 = mesh i) ∧
      Tendsto rowStart atTop (𝓝 0) := by
  refine ⟨fun i => ⟨Real.sqrt_pos.2 (mesh_pos i),Real.sq_sqrt (mesh_pos i).le⟩, ?_⟩
  unfold rowStart
  simpa only [Real.sqrt_zero] using mesh_sum.tendsto_atTop_zero.sqrt

theorem row_entry (a ρ : ℝ) (i : ℕ) {u : ℝ} (hu : 0 ≤ u) (hu' : u ≤ 2) :
    Bare a (1/2) 0 ρ 2 0 (rowStart i) (euler a (rowStart i))
      (fun n => ‖rowK i u n‖) := by
  refine ⟨norm_nonneg _, ?_, by simp [euler], ?_⟩
  · rw [rowK, zero_add, Real.norm_eq_abs, abs_of_nonneg (mul_nonneg hu (mesh_pos i).le),
      (row_small.1 i).2]
    exact mul_le_mul_of_nonneg_right hu' (mesh_pos i).le
  intro n _ _ _ _
  refine ⟨norm_nonneg _,?_,by simp [residual,euler]⟩
  dsimp only [rowK]
  rw [show n+1+i=n+i+1 by omega, mesh_half, ← mul_div_assoc, norm_div, Real.norm_ofNat,
    zero_mul,zero_mul,add_zero]
  linarith

theorem row_lip (i : ℕ) (x y : ℝ) {u v : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) (n : ℕ) :
    ‖transfer (rowK i u n) - transfer (rowK i v n)‖ ≤
      1*(|x-y| + ‖rowK i u n - rowK i v n‖) := by
  rw [one_mul,Real.norm_eq_abs]
  exact (transfer_lip (mul_nonneg hu (mesh_pos _).le) (mul_nonneg hv (mesh_pos _).le)).trans
    (le_add_of_nonneg_left (abs_nonneg _))

theorem row_discrepancy :
    let P := fun i u n => transfer (rowK i u n)
    (∀ i, Summable (fun n => ‖P i 1 n - P i 2 n‖)) ∧
    Tendsto (fun i => ∑' n, ‖P i 1 n - P i 2 n‖) atTop (𝓝 0) ∧
    ∀ i n : ℕ,
      pairValue (P i 1 n ^ (2^(n+i))) - pairValue (P i 2 n ^ (2^(n+i))) =
        Real.exp (-1) - Real.exp (-2) ∧ 0 < Real.exp (-1) - Real.exp (-2) := by
  intro P
  have h := transfer_sum zero_le_one (show (0:ℝ) ≤ 2 by norm_num)
  refine ⟨fun i => (summable_nat_add_iff i).mpr h.1, h.2, fun i n => ?_⟩
  have e := (two_rates (n+i)).2.2.2
  exact ⟨congrArg₂ (· - ·) e.1 e.2.1, sub_pos.mpr e.2.2⟩

/-- The cost across all meshes of a row is at most twice its first spacing. -/
theorem row_budget (i : ℕ) :
    (∑' n, ‖transfer (rowK i 1 n) - transfer (rowK i 2 n)‖) ≤
      ∑' n, mesh (n+i) ∧ (∑' n, mesh (n+i)) = 2 * mesh i := by
  constructor
  · apply (row_discrepancy.1 i).tsum_le_tsum _ ((summable_nat_add_iff i).mpr mesh_sum)
    intro n
    exact (two_rates (n+i)).2.2.1
  · simp only [mesh, pow_add, tsum_mul_right]
    rw [tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
    ring

/-- Subtract before taking absolute values. A horizon of length m retains
the difference at i+m even if every increment agrees. -/
theorem terminal_identity (S T : ℕ → ℝ) (i m : ℕ) :
    S i - T i = (S (i+m) - T (i+m)) +
      ∑ j ∈ Finset.range m, ((S (i+j) - S (i+j+1)) - (T (i+j) - T (i+j+1))) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, ← Nat.add_assoc]
    linarith

end FSComment
