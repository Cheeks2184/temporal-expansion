import FSComment.Intervals

/-! # A two-sided local step estimate from the differential law with a remainder -/

noncomputable section
open Set
namespace FSComment

variable {u v B C : ℝ} {f : ℝ → ℝ}

theorem WeakInterval.order (h : WeakInterval B C u v f) (hB : 0 < B) :
    StrictAntiOn f (Icc u v) := by
  apply strictAntiOn_of_deriv_neg (convex_Icc u v) h.cont
  rw [interior_Icc]
  intro t ht
  have hp := h.pos _ (Ioo_subset_Icc_self ht)
  obtain ⟨d, hd, he⟩ := h.law _ ht
  rw [hd.deriv]
  apply lt_of_mul_lt_mul_left (a := t) _ (h.lo.trans ht.1).le
  linarith only [(le_abs_self _).trans he,
    mul_le_mul_of_nonneg_right (h.small _ ht) (pow_nonneg hp.le 3),
    show 0 < B * f t ^ 3 by positivity]

/-- Cauchy's mean value theorem in log momentum, without interpolating discrete data. -/
theorem WeakInterval.middle (h : WeakInterval B C u v f) (hB : 0 < B) :
    let L := Real.log (v/u)
    ∃ z, f v ≤ z ∧ z ≤ f u ∧ C*z^2 ≤ B/2 ∧
      |f u - f v - B*L*z^3| ≤ C*L*z^5 := by
  intro L
  have hu := h.lo
  have hv := hu.trans h.lt
  have hL : 0 < L := Real.log_pos ((one_lt_div hu).2 h.lt)
  have hl : ContinuousOn Real.log (Icc u v) :=
    continuousOn_id.log (fun _ ht => (hu.trans_le ht.1).ne')
  have hd (t : ℝ) (ht : t ∈ Ioo u v) : HasDerivAt f (deriv f t) t := by
    obtain ⟨d, hd, _⟩ := h.law _ ht
    rwa [hd.deriv]
  obtain ⟨t, ht, he⟩ := exists_ratio_hasDerivAt_eq_ratio_slope f _ h.lt h.cont hd Real.log
    (fun t => t⁻¹) hl (fun _ ht => Real.hasDerivAt_log (hu.trans ht.1).ne')
  have ht' := Ioo_subset_Icc_self ht
  refine ⟨f t, (h.order hB ht' (right_mem_Icc.2 h.lt.le) ht.2).le,
    (h.order hB (left_mem_Icc.2 h.lt.le) ht' ht.1).le, h.small t ht, ?_⟩
  obtain ⟨d, htd, hr⟩ := h.law _ ht
  rw [htd.deriv, ← Real.log_div hv.ne' hu.ne'] at he
  have hstep : L*d*t = f v - f u := by
    unfold L
    rw [he, mul_assoc, inv_mul_cancel₀ (hu.trans ht.1).ne', mul_one]
  rw [show f u - f v - B*L*f t^3 = -(L*(t*d + B*f t^3)) by linarith only [hstep],
    abs_neg, abs_mul, abs_of_pos hL]
  linarith only [mul_le_mul_of_nonneg_left hr hL.le]

/-- The same error envelope covers evaluation of the cubic at either endpoint. -/
theorem WeakInterval.cubic (h : WeakInterval B C u v f) (hB : 0 < B) (hC : 0 ≤ C) :
    let L := Real.log (v/u)
    let a := B*L
    let x := f u
    let y := f v
    x - y ≤ 3/2*a*x^3 ∧
      ∀ w ∈ Icc y x, |x - y - a*w^3| ≤ (C*L + 9/2*a^2)*x^5 := by
  intro L a x y
  have hx : 0 < x := h.pos _ (left_mem_Icc.2 h.lt.le)
  have hy : 0 < y := h.pos _ (right_mem_Icc.2 h.lt.le)
  have hL : 0 < L := Real.log_pos ((one_lt_div h.lo).2 h.lt)
  have ha : 0 < a := mul_pos hB hL
  obtain ⟨z, hyz, hzx, hsm, hz⟩ := h.middle hB
  change y ≤ z at hyz
  change z ≤ x at hzx
  change |x-y-a*z^3| ≤ C*L*z^5 at hz
  have hz0 : 0 < z := hy.trans_le hyz
  have hupper : x - y ≤ 3/2*a*x^3 := by
    have hsmall : C*L*z^5 ≤ 1/2*a*z^3 := by
      unfold a
      linarith only [mul_le_mul_of_nonneg_right hsm (show 0 ≤ L*z^3 by positivity)]
    linarith only [hsmall, (le_abs_self _).trans hz,
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hz0.le hzx 3) ha.le]
  refine ⟨hupper, fun w hw => ?_⟩
  have he : x^3-y^3 ≤ 3*x^2*(x-y) := by
    linarith only [mul_nonneg (sq_nonneg (x-y)) (show 0 ≤ 2*x+y by positivity)]
  have diff : |z^3 - w^3| ≤ 9/2*a*x^5 := by
    have hc : x^3-y^3 ≤ 9/2*a*x^5 := by
      linarith only [he, mul_le_mul_of_nonneg_left hupper (show 0 ≤ 3*x^2 by positivity)]
    have hyw := pow_le_pow_left₀ hy.le hw.1 3
    have hwx := pow_le_pow_left₀ (hy.le.trans hw.1) hw.2 3
    have hyz' := pow_le_pow_left₀ hy.le hyz 3
    have hzx' := pow_le_pow_left₀ hz0.le hzx 3
    exact abs_le.2 ⟨by linarith only [hc,hyz',hwx], by linarith only [hc,hyw,hzx']⟩
  calc
    _ = |(x-y-a*z^3) + a*(z^3-w^3)| := by congr 1; ring
    _ ≤ |x-y-a*z^3| + |a*(z^3-w^3)| := abs_add_le _ _
    _ ≤ _ := by
      rw [abs_mul, abs_of_pos ha]
      linarith only [hz, mul_le_mul_of_nonneg_left diff ha.le,
        mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hz0.le hzx 5)
          (show 0 ≤ C*L by positivity)]

/-- One and the same weak step, read in the two possible directions. -/
theorem WeakInterval.both_signs (h : WeakInterval B C u v f) (hB : 0 < B) (hC : 0 ≤ C)
    (hs : 3 * (B * Real.log (v/u)) * f u ^ 2 ≤ 1) :
    let L := Real.log (v/u)
    let a := B*L
    let E := C*L + 9/2*a^2
    f v < f u ∧ |f v - (f u - a*f u^3)| ≤ E*f u^5 ∧
      |f u - (f v + a*f v^3)| ≤ 32*E*f v^5 := by
  intro L a E
  have hx := h.pos _ (left_mem_Icc.2 h.lt.le)
  have hy := h.pos _ (right_mem_Icc.2 h.lt.le)
  have hxy := h.order hB (left_mem_Icc.2 h.lt.le) (right_mem_Icc.2 h.lt.le) h.lt
  obtain ⟨hu, he⟩ := h.cubic hB hC
  have hL : 0 < L := Real.log_pos ((one_lt_div h.lo).2 h.lt)
  have hE : 0 ≤ E := by unfold E; positivity
  have h2 : f u ≤ 2*f v := by
    linarith only [hu, mul_le_mul_of_nonneg_right hs hx.le]
  refine ⟨hxy, ?_, ?_⟩
  · rw [show f v - (f u - a*f u^3) = -(f u - f v - a*f u^3) by ring, abs_neg]
    exact he _ (right_mem_Icc.2 hxy.le)
  · rw [show f u - (f v + a*f v^3) = f u - f v - a*f v^3 by ring]
    exact (he _ (left_mem_Icc.2 hxy.le)).trans (by
      change E * f u ^ 5 ≤ _
      linarith only [mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx.le h2 5) hE])

end FSComment
