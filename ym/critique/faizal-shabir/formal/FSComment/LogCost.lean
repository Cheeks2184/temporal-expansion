import FSComment.Harmonic

/-! # The cost of the harmonic comparison on every fixed tail

The denominator is the logarithm of the number of terms. Only arbitrarily
large lengths enter the limit, so its value at lengths zero and one is immaterial.
-/
noncomputable section
open Filter Topology
namespace FSComment

variable {F r x : ℕ → ℝ} {a c u : ℝ}

theorem log_increment :
    Tendsto (fun n : ℕ => (n:ℝ)*(Real.log ↑(n+1) - Real.log n)) atTop (𝓝 1) := by
  have h := (tendsto_const_nhds (x := (1:ℝ))).div_atTop
    (tendsto_atTop_add_const_right _ 1 (tendsto_natCast_atTop_atTop (R := ℝ)))
  have he := h.const_sub 1
  rw [sub_zero] at he
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' he tendsto_const_nhds
  · filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
    have hp : 0 < (n:ℝ) := by positivity
    have hq : 0 < (n:ℝ)+1 := by positivity
    have hl := Real.log_le_sub_one_of_pos (div_pos hp hq)
    rw [Real.log_div hp.ne' hq.ne'] at hl
    have hb := mul_le_mul_of_nonneg_left hl hp.le
    rw [show (n:ℝ)*(n/(n+1)-1) = 1/((n:ℝ)+1)-1 by field_simp; ring] at hb
    rw [Nat.cast_add_one]
    linarith only [hb]
  · filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
    have hp : 0 < (n:ℝ) := by positivity
    have hq : 0 < (n:ℝ)+1 := by positivity
    have hl := Real.log_le_sub_one_of_pos (div_pos hq hp)
    rw [Real.log_div hq.ne' hp.ne'] at hl
    rw [Nat.cast_add_one]
    apply (mul_le_mul_of_nonneg_left hl hp.le).trans_eq
    field_simp
    ring

/-- Eventual lower comparison of the increments leaves just one initial cost. -/
theorem log_drift_lower
    (h : Tendsto (fun n : ℕ => (n:ℝ)*(F (n+1)-F n)) atTop (𝓝 c)) (hu : u < c) :
    ∀ᶠ n in atTop, u < F n / Real.log n := by
  obtain ⟨v,huv,hvc⟩ := exists_between hu
  have hs := h.sub (log_increment.const_mul v)
  rw [mul_one] at hs
  obtain ⟨N,hN⟩ := eventually_atTop.1
    ((hs.eventually_const_lt (sub_pos.mpr hvc)).and (eventually_gt_atTop (0:ℕ)))
  have hb (n : ℕ) (hn : N ≤ n) : F N - v*Real.log N ≤ F n - v*Real.log n := by
    induction n, hn using Nat.le_induction with
    | base => exact le_rfl
    | succ n hn ih =>
      obtain ⟨hd,hp⟩ := hN n hn
      apply ih.trans
      apply le_of_mul_le_mul_left _ (show 0 < (n:ℝ) by positivity)
      linarith only [hd]
  have ht := (tendsto_const_nhds (x := F N - v*Real.log N)).div_atTop
    (Real.tendsto_log_atTop.comp (tendsto_natCast_atTop_atTop (R := ℝ)))
  filter_upwards [ht.eventually_const_lt (sub_neg.mpr huv),eventually_ge_atTop N,
    eventually_gt_atTop (1:ℕ)] with n hc hn hn'
  have hp := Real.log_pos (show 1 < (n:ℝ) by exact_mod_cast hn')
  change u-v < (F N - v*Real.log N) / Real.log n at hc
  rw [lt_div_iff₀ hp] at hc ⊢
  linarith only [hb n hn,hc]

theorem log_drift (h : Tendsto (fun n : ℕ => (n:ℝ)*(F (n+1)-F n)) atTop (𝓝 c)) :
    Tendsto (fun n => F n / Real.log n) atTop (𝓝 c) := by
  refine tendsto_order.2 ⟨fun _ hu => log_drift_lower h hu,?_⟩
  intro y hy
  have hn : Tendsto (fun n : ℕ => (n:ℝ)*(-F (n+1) - -F n)) atTop (𝓝 (-c)) := by
    apply h.neg.congr'
    filter_upwards with n
    ring
  filter_upwards [log_drift_lower (F := fun i => -F i) hn (neg_lt_neg hy)] with n he
  exact neg_lt_neg_iff.mp (by rwa [neg_div] at he)

theorem shifted_rate (h : Tendsto (fun n : ℕ => (n:ℝ)*r n) atTop (𝓝 c)) (k : ℕ) :
    Tendsto r atTop (𝓝 0) ∧
    Tendsto (fun n : ℕ => (n:ℝ)*r (n+k)) atTop (𝓝 c) := by
  have hz : Tendsto r atTop (𝓝 0) := by
    apply (h.div_atTop (tendsto_natCast_atTop_atTop (R := ℝ))).congr'
    filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
    exact mul_div_cancel_left₀ _ (show (n:ℝ) ≠ 0 by positivity)
  refine ⟨hz,?_⟩
  have ht := (h.sub (hz.const_mul (k:ℝ))).comp (tendsto_add_atTop_nat k)
  rw [mul_zero,sub_zero] at ht
  apply ht.congr'
  filter_upwards with n
  simp only [Function.comp_apply,Nat.cast_add]
  ring

def logCost (r : ℕ → ℝ) (k m : ℕ) := (∑ j ∈ Finset.range m, r (j+k)) / Real.log m

theorem log_cost (h : Tendsto (fun n : ℕ => (n:ℝ)*r n) atTop (𝓝 c)) (k : ℕ) :
    Tendsto (logCost r k) atTop (𝓝 c) := by
  apply log_drift (F := fun n => ∑ j ∈ Finset.range n, r (j+k))
  simpa only [Finset.sum_range_succ, add_sub_cancel_left] using (shifted_rate h k).2

theorem Leading.log_cost (h : Leading a x) (ha : 0 < a) (k : ℕ) :
    Tendsto (logCost (fun n => x n ^ 2) k) atTop (𝓝 (1/(2*a))) :=
  FSComment.log_cost (h.scaled ha) k

end FSComment
