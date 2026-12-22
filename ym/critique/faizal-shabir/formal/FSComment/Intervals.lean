import FSComment.Profile

/-! # Finite descending runs, endpoint matching, and fixed compacts -/

noncomputable section
open Filter Topology Set
namespace FSComment

def invSq (z : ℝ) := 1 / z ^ 2

variable {u v B C c M b A δ : ℝ} {x : ℕ → ℝ} {f : ℝ → ℝ}

theorem inverse_gain (hu : 0 < u) (hv : 0 < v) (h : v ≤ u - c * u^3) :
    2*c ≤ invSq v - invSq u := by
  calc
    _ ≤ 2 * (u-v) / u^3 := by
      rw [le_div_iff₀ (by positivity)]
      linarith
    _ ≤ _ := by
      unfold invSq
      field_simp
      linarith [mul_nonneg (sq_nonneg (u-v)) (show 0 ≤ u + 2*v by positivity)]

theorem endpoint_cost (hv : 0 < v) (hA : 0 ≤ A) (hsmall : A*v^2 ≤ 1/2)
    (h : |u-v| ≤ A*v^3) : |invSq u - invSq v| ≤ 6*A := by
  have hu' : v ≤ 2*u := by
    linarith [(abs_le.1 h).1, mul_le_mul_of_nonneg_right hsmall hv.le]
  have hu : 0 < u := by linarith
  have he : invSq u - invSq v = (v-u)*(u+v)/(u^2*v^2) := by
    unfold invSq
    field_simp
    ring
  rw [he, abs_div, abs_mul, abs_sub_comm v u, abs_of_pos (by positivity : 0 < u+v),
    abs_of_pos (by positivity : 0 < u^2*v^2), div_le_iff₀ (by positivity)]
  calc
    _ ≤ A*v^3*(u+v) := mul_le_mul_of_nonneg_right h (by positivity)
    _ ≤ _ := by
      have hc : v*(u+v) ≤ 6*u^2 := by
        linarith [mul_nonneg (sub_nonneg.2 hu') (show 0 ≤ 3*u+v by positivity)]
      linarith [mul_le_mul_of_nonneg_left hc (show 0 ≤ A*v^2 by positivity)]

/-- All data are restricted to the current finite interval. -/
structure WeakInterval (B C u v : ℝ) (f : ℝ → ℝ) : Prop where
  lo : 0 < u
  lt : u < v
  pos : ∀ t ∈ Icc u v, 0 < f t
  cont : ContinuousOn f (Icc u v)
  small : ∀ t ∈ Ioo u v, C * f t ^ 2 ≤ B / 2
  law : ∀ t ∈ Ioo u v, ∃ d, HasDerivAt f d t ∧
    |t * d + B * f t ^ 3| ≤ C * f t ^ 5

theorem WeakInterval.inverse_drift (h : WeakInterval B C u v f) :
    B * Real.log (v/u) ≤ invSq (f v) - invSq (f u) := by
  have hu := h.lo
  have huv := h.lt
  have hv := hu.trans huv
  have hc : ContinuousOn (fun t => invSq (f t)) (Icc u v) := by
    simpa only [invSq, one_div, Pi.inv_def, Pi.pow_apply] using
      (h.cont.pow 2).inv₀ (fun t ht => pow_ne_zero _ (h.pos t ht).ne')
  have hd (t : ℝ) (ht : t ∈ Ioo u v) :
      HasDerivAt (fun s => invSq (f s)) (-2*deriv f t / f t ^ 3) t := by
    obtain ⟨d, hd, _⟩ := h.law _ ht
    have hp := h.pos t (Ioo_subset_Icc_self ht)
    have hh := (hd.pow 2).inv (by simpa using pow_ne_zero 2 hp.ne')
    have H : -2*deriv f t / f t ^ 3 = -(↑(2:ℕ)*f t^(2-1)*d)/(f t^2)^2 := by
      rw [hd.deriv]
      norm_num
      field_simp
    rw [H]
    simpa only [Pi.inv_def, Pi.pow_apply, invSq, one_div] using hh
  have hl : ContinuousOn Real.log (Icc u v) :=
    continuousOn_id.log (fun _ ht => (hu.trans_le ht.1).ne')
  obtain ⟨t, ht, he⟩ := exists_ratio_hasDerivAt_eq_ratio_slope _ _ huv hc hd Real.log
    (fun t => t⁻¹) hl (fun _ ht => Real.hasDerivAt_log (hu.trans ht.1).ne')
  have ht0 := hu.trans ht.1
  have hp := h.pos t (Ioo_subset_Icc_self ht)
  obtain ⟨d, htd, hd'⟩ := h.law _ ht
  rw [htd.deriv, ← Real.log_div hv.ne' hu.ne'] at he
  have ht' : B ≤ (-2*d / f t ^ 3) * t := by
    rw [div_mul_eq_mul_div, le_div_iff₀ (by positivity)]
    linarith [(le_abs_self _).trans hd',
      mul_le_mul_of_nonneg_right (h.small t ht) (pow_nonneg hp.le 3)]
  have hl' : 0 < Real.log (v/u) := Real.log_pos ((one_lt_div hu).2 huv)
  calc
    _ ≤ Real.log (v/u) * ((-2*d / f t ^ 3) * t) := by
      rw [mul_comm B]
      exact mul_le_mul_of_nonneg_left ht' hl'.le
    _ = _ := by rw [← mul_assoc, he, mul_assoc, inv_mul_cancel₀ ht0.ne', mul_one]

/-- A length obstruction under cubic matching only at the two endpoints.
The constants do not depend on the initial momentum or on the selected curve. -/
theorem finite_length {m : ℕ} (hM : 0 < M) (hb : 1 < b) (hA : 0 ≤ A)
    (h : WeakInterval B C (down M b m) M f)
    (hp : ∀ j ≤ m, 0 < x j)
    (hd : ∀ j < m, x (j+1) ≤ x j - c*x j^3)
    (h₀ : |x 0 - f M| ≤ A * f M ^ 3) (hs₀ : A * f M ^ 2 ≤ 1/2)
    (h₁ : |x m - f (down M b m)| ≤ A * f (down M b m) ^ 3)
    (hs₁ : A * f (down M b m) ^ 2 ≤ 1/2) :
    (2*c + B * Real.log b) * m ≤ 12*A := by
  have hstart := endpoint_cost (h.pos _ (right_mem_Icc.2 h.lt.le)) hA hs₀ h₀
  have hend := endpoint_cost (h.pos _ (left_mem_Icc.2 h.lt.le)) hA hs₁ h₁
  have hsum : (∑ _j ∈ Finset.range m, 2*c) ≤
      ∑ j ∈ Finset.range m, (invSq (x (j+1)) - invSq (x j)) := by
    apply Finset.sum_le_sum
    intro j hj
    have hj' := Finset.mem_range.1 hj
    exact inverse_gain (hp j hj'.le) (hp (j+1) hj') (hd j hj')
  rw [Finset.sum_range_sub (fun j => invSq (x j)), Finset.sum_const, Finset.card_range,
    nsmul_eq_mul] at hsum
  have hlog : M / down M b m = b^m := by
    have : 0 < b := by linarith
    unfold down
    field_simp
  have hi := h.inverse_drift
  rw [hlog, Real.log_pow] at hi
  linarith [(abs_le.1 hstart).1, (abs_le.1 hend).2]

/-- Independent of the placement of a mesh. Even pointwise ratio convergence
at two fixed, correctly ordered momenta fails for a nondecreasing interpolant. -/
theorem compact_pair (h : WeakLaw B C δ M f) (hu : 0 < u) (huv : u < v)
    (hv : v ≤ M) (hw : f u ≤ weakCut B C δ)
    (F : ℕ → ℝ → ℝ) (ho : ∀ᶠ n in atTop, F n u ≤ F n v) :
    ¬ (Tendsto (fun n => F n u / f u) atTop (𝓝 1) ∧
       Tendsto (fun n => F n v / f v) atTop (𝓝 1)) := by
  rintro ⟨h₁,h₂⟩
  have h₃ := h₁.mul_const (f u)
  have h₄ := h₂.mul_const (f v)
  have hpu := h.pos u ⟨hu, huv.le.trans hv⟩
  have hpv := h.pos v ⟨hu.trans huv, hv⟩
  simp only [div_mul_cancel₀ _ hpu.ne', one_mul] at h₃
  simp only [div_mul_cancel₀ _ hpv.ne', one_mul] at h₄
  exact (h.direction hu huv hv hw).not_ge (le_of_tendsto_of_tendsto h₃ h₄ ho)

end FSComment
