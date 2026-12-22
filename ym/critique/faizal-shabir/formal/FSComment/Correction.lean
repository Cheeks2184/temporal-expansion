import FSComment.Dynamics
import FSComment.Windows

/-! # An exact cubic recurrence whose inverse-square correction is unbounded -/

noncomputable section
open Filter Topology Set
namespace FSComment

def euler (a z : ℝ) : ℕ → ℝ
  | 0 => z
  | n+1 => euler a z n - a * (euler a z n) ^ 3

variable {a z : ℝ}

theorem euler_start (ha : 0 < a) :
    ∃ z : ℝ, 0 < z ∧ a*z^2 ≤ 1/2 := by
  refine ⟨sample a (2*a) 0, sample_pos ha (by positivity) _, ?_⟩
  rw [sample_sq ha (by positivity), Nat.cast_zero, mul_zero, add_zero]
  field_simp
  norm_num

theorem euler_small (ha : 0 < a) (hz : 0 < z) (h0 : a*z^2 ≤ 1/2) (j : ℕ) :
    0 < euler a z j ∧ a * euler a z j ^ 2 ≤ 1/2 := by
  induction j with
  | zero => exact ⟨hz,h0⟩
  | succ j ih =>
    have h1 : 0 < euler a z (j+1) := by
      rw [euler]
      linarith only [ih.1, mul_le_mul_of_nonneg_right ih.2 ih.1.le]
    have h2 : euler a z (j+1) ≤ euler a z j := by
      rw [euler]
      exact sub_le_self _ (mul_nonneg ha.le (pow_nonneg ih.1.le _))
    exact ⟨h1, (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ h1.le h2 2) ha.le).trans ih.2⟩

theorem euler_fifth (ha : 0 < a) (hz : 0 < z) (h0 : a*z^2 ≤ 1/2) :
    Fifth a 0 (euler a z) := by
  have hd : Decrement a (euler a z) :=
    ⟨ha, Eventually.of_forall fun n =>
      ⟨(euler_small ha hz h0 n).1, by rw [euler]⟩⟩
  exact ⟨ha, le_rfl, hd.zero, Eventually.of_forall fun n =>
    ⟨(euler_small ha hz h0 n).1, by rw [euler, sub_self, abs_zero, zero_mul]⟩⟩

theorem cubic_correction (ha : 0 < a) (hz : 0 < z) (h0 : a*z^2 ≤ 1/2) :
    let ε := invSq (z-a*z^3) - invSq z - 2*a
    ε = a^2*z^2 * ((3-2*(a*z^2))/(1-a*z^2)^2) ∧
    a^2*z^2 ≤ ε ∧ ε ≤ 12*a^2*z^2 := by
  intro ε
  have hp : 0 < 1-a*z^2 := by linarith
  have hq : 0 ≤ a*z^2 := by positivity
  have he : ε = a^2*z^2 * ((3-2*(a*z^2))/(1-a*z^2)^2) := by
    unfold ε invSq
    rw [show z-a*z^3 = z*(1-a*z^2) by ring]
    generalize ht : 1 - a*z^2 = t at *
    field_simp
    rw [← ht]
    ring
  refine ⟨he, ?_⟩
  rw [he]
  have hd : 0 < (1-a*z^2)^2 := by positivity
  have hlo : 1 ≤ (3-2*(a*z^2))/(1-a*z^2)^2 := by
    rw [le_div_iff₀ hd]
    nlinarith [pow_le_pow_left₀ hp.le (by linarith : 1-a*z^2 ≤ 1) 2]
  have hhi : (3-2*(a*z^2))/(1-a*z^2)^2 ≤ 12 := by
    rw [div_le_iff₀ hd]
    nlinarith [pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 1/2)
      (by linarith : 1/2 ≤ 1-a*z^2) 2]
  exact ⟨le_mul_of_one_le_right (by positivity) hlo,
    by linarith only [mul_le_mul_of_nonneg_left hhi (by positivity : 0 ≤ a^2*z^2)]⟩

/-- The analogue of (10.73) fails even with *zero* residual in the discrete
cubic update, while the leading law still holds. -/
theorem unbounded_correction (ha : 0 < a) (hz : 0 < z) (h0 : a*z^2 ≤ 1/2) :
    let x := euler a z
    Leading a x ∧
      (∀ n, a^2 * x n ^ 2 ≤ gain x n - 2*a ∧ gain x n - 2*a ≤ 12*a^2*x n^2) ∧
      ¬Summable (fun n => |gain x n - 2*a|) ∧
      Tendsto (fun m : ℕ => invSq (x m) - invSq z - 2*a*m) atTop atTop := by
  intro x
  have hl : Leading a x := (euler_fifth ha hz h0).leading
  have he (i : ℕ) : a^2*x i ^ 2 ≤ gain x i - 2*a ∧ gain x i - 2*a ≤ 12*a^2*x i^2 := by
    obtain ⟨hi, hi'⟩ := euler_small ha hz h0 i
    unfold gain x
    rw [euler]
    exact (cubic_correction ha hi hi').2
  refine ⟨hl, he, ?_, ?_⟩
  · intro hs
    apply hl.not_summable ha
    apply summable_le_tail (hs.mul_left (1/a^2))
    filter_upwards with n
    refine ⟨sq_nonneg _, ?_⟩
    rw [one_div, inv_mul_eq_div, le_div_iff₀ (by positivity)]
    linarith only [(he n).1, le_abs_self (gain x n - 2*a)]
  · apply tendsto_atTop_mono' atTop _
      ((hl.all_tails ha 0).const_mul_atTop (show 0 < a^2 by positivity))
    filter_upwards with n
    rw [Finset.mul_sum]
    calc
      _ ≤ ∑ j ∈ Finset.range n, (gain x j - 2*a) :=
        Finset.sum_le_sum fun j _ => (he j).1
      _ = _ := by
        rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
        unfold gain
        rw [Finset.sum_range_sub (fun j => invSq (x j))]
        have : x 0 = z := rfl
        rw [this]
        ring

/-- The other possibility is genuine boundedness, as for the exact sampled flow. -/
theorem zero_correction (ha : 0 < a) (hz : 0 < z) (n : ℕ) :
    gain (sample a z) n = 2*a ∧ invSq (sample a z n) - z - 2*a*n = 0 := by
  rw [gain, profile_inverse ha hz, profile_inverse ha hz, Nat.cast_add_one]
  constructor <;> ring

end FSComment
