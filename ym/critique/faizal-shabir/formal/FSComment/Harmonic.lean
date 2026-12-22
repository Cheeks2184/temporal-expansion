import FSComment.Basic

/-! # What the equivalent (10.63) implies, with the time unit visible -/

open Filter Topology Set
namespace FSComment

variable {a B b : ℝ} {x y : ℕ → ℝ}

/-- The literal numerator 1 + o(1) formulation, on a tail. -/
theorem leading_iff (ha : 0 < a) :
    Leading a x ↔ ∃ e : ℕ → ℝ, Tendsto e atTop (𝓝 0) ∧
      ∀ᶠ n in atTop, x n = (1 + e n) / Real.sqrt (2 * a * n) := by
  have hp : ∀ᶠ n : ℕ in atTop, 0 < Real.sqrt (2 * a * n) := by
    filter_upwards [eventually_gt_atTop (0 : ℕ)] with n hn
    positivity
  constructor
  · intro h
    unfold Leading at h
    refine ⟨fun n => x n * Real.sqrt (2 * a * n) - 1,
      by simpa using h.sub_const 1, ?_⟩
    filter_upwards [hp] with n hn
    rw [eq_div_iff hn.ne']
    ring
  · rintro ⟨e, he, h⟩
    unfold Leading
    have hl := he.const_add 1
    rw [add_zero] at hl
    apply hl.congr'
    filter_upwards [h, hp] with n hn hn'
    exact ((eq_div_iff hn'.ne').1 hn).symm

theorem Leading.pos (h : Leading a x) : ∀ᶠ n in atTop, 0 < x n := by
  unfold Leading at h
  exact (h.eventually_const_lt zero_lt_one).mono fun _ hn =>
    pos_of_mul_pos_left hn (Real.sqrt_nonneg _)

theorem Leading.zero (h : Leading a x) (ha : 0 < a) : Tendsto x atTop (𝓝 0) := by
  obtain ⟨e, he, h⟩ := (leading_iff ha).1 h
  exact ((he.const_add 1).div_atTop
    (Real.tendsto_sqrt_atTop.comp (tendsto_natCast_atTop_atTop.const_mul_atTop
      (show 0 < 2 * a by positivity)))).congr' (h.mono fun _ hn => hn.symm)

theorem Leading.scaled (h : Leading a x) (ha : 0 < a) :
    Tendsto (fun n : ℕ => (n : ℝ) * x n ^ 2) atTop (𝓝 (1 / (2*a))) := by
  unfold Leading at h
  have st := (h.pow 2).div_const (2*a)
  rw [one_pow] at st
  apply st.congr'
  filter_upwards with n
  rw [mul_pow, Real.sq_sqrt (by positivity)]
  field_simp

theorem leading_of_scaled (ha : 0 < a) (hp : ∀ᶠ n in atTop, 0 < x n)
    (h : Tendsto (fun n : ℕ => (n : ℝ) * x n ^ 2) atTop (𝓝 (1 / (2*a)))) :
    Leading a x := by
  have st := (h.const_mul (2*a)).sqrt
  rw [mul_one_div_cancel (by positivity : 2*a ≠ 0), Real.sqrt_one] at st
  apply st.congr'
  filter_upwards [hp] with n hn
  rw [show 2 * a * (n * x n ^ 2) = x n ^ 2 * (2*a*n) by ring,
    Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hn.le]

/-- Two coefficients per *the same* index have to agree. -/
theorem Leading.unique (hx : Leading a x) (hy : Leading B x) (ha : 0 < a) (hB : 0 < B) :
    a = B := by
  have H := tendsto_nhds_unique (hx.scaled ha) (hy.scaled hB)
  field_simp at H
  linarith

theorem raw_index (hB : 0 < B) (hb : 1 < b) (h₁ : Leading B x)
    (h₂ : Leading (B * Real.log b) x) : Real.log b = 1 := by
  have eq := h₁.unique h₂ hB (mul_pos hB (Real.log_pos hb))
  exact mul_left_cancel₀ hB.ne' (eq.symm.trans (mul_one B).symm)

/-- Changing units of time really does give the alternative normalization. -/
theorem time_unit : Leading (B * Real.log b) x ↔
    Tendsto (fun n : ℕ => x n * Real.sqrt (2 * B * (n * Real.log b))) atTop (𝓝 1) := by
  unfold Leading
  simp only [show ∀ n : ℕ, 2 * (B * Real.log b) * n = 2 * B * (n * Real.log b)
    from fun n => by ring]

theorem Leading.harmonic_lower (h : Leading a x) (ha : 0 < a) :
    ∀ᶠ n : ℕ in atTop, 1 / (n : ℝ) ≤ 4 * a * x n ^ 2 := by
  have hl := (h.scaled ha).eventually_const_lt
    (show 1 / (4*a) < 1 / (2*a) by
      exact one_div_lt_one_div_of_lt (by positivity) (by linarith))
  filter_upwards [hl, eventually_gt_atTop (0 : ℕ)] with n hn hn'
  rw [div_le_iff₀ (by positivity : (0:ℝ) < n)]
  linarith [(div_lt_iff₀ (by positivity : 0 < 4*a)).1 hn]

theorem Leading.not_summable (h : Leading a x) (ha : 0 < a) :
    ¬ Summable (fun n => x n ^ 2) := by
  intro hs
  apply Real.not_summable_one_div_natCast
  apply summable_le_tail (hs.mul_left (4*a))
  exact (h.harmonic_lower ha).mono fun _ hn => ⟨by positivity, hn⟩

/-- Divergence to +∞, rather than merely failure of a proof of convergence. -/
theorem Leading.all_tails (h : Leading a x) (ha : 0 < a) (k : ℕ) :
    Tendsto (fun m => ∑ j ∈ Finset.range m, x (j+k) ^ 2) atTop atTop := by
  exact (not_summable_iff_tendsto_nat_atTop_of_nonneg (fun _ => sq_nonneg _)).1
    (fun hs => h.not_summable ha ((summable_nat_add_iff k).1 hs))

/-- The specific majorant used after (10.59), for any other sequence. -/
theorem Leading.majorant (h : Leading a x) (ha : 0 < a) (y : ℕ → ℝ)
    {C : ℝ} (hC : 0 < C) (k : ℕ) :
    Tendsto (fun m => ∑ j ∈ Finset.range m, C * (x (j+k) ^ 2 + y (j+k) ^ 2))
      atTop atTop := by
  apply tendsto_atTop_mono' atTop _ ((h.all_tails ha k).const_mul_atTop hC)
  filter_upwards with n
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left
    (le_add_of_nonneg_right (sq_nonneg _)) hC.le

end FSComment
