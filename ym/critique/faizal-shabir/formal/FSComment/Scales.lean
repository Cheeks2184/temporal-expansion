import FSComment.Basic

/-! # The two scale conventions and the weak differential law -/

noncomputable section
open Filter Topology Set
namespace FSComment

def down (M b : ℝ) (k : ℕ) := M / b ^ k
def up (M b : ℝ) (k : ℕ) := M * b ^ k

variable {M b B C δ c : ℝ} {x : ℕ → ℝ} {f : ℝ → ℝ}

theorem grids (hM : 0 < M) (hb : 1 < b) (k : ℕ) :
    0 < down M b (k+1) ∧ down M b (k+1) < down M b k ∧ down M b k ≤ M ∧
    0 < up M b k ∧ up M b k < up M b (k+1) ∧
    Real.log (down M b (k+1) / down M b k) = -Real.log b ∧
    Real.log (up M b (k+1) / up M b k) = Real.log b := by
  have hb0 : 0 < b := by linarith
  have hp : 0 < b ^ k := by positivity
  have hstep : b ^ k < b ^ (k+1) := by
    rw [pow_succ]
    exact lt_mul_of_one_lt_right hp hb
  unfold down up
  refine ⟨by positivity, div_lt_div_of_pos_left hM hp hstep,
    (div_le_iff₀ hp).2 (le_mul_of_one_le_right hM.le (one_le_pow₀ hb.le)),
    by positivity, mul_lt_mul_of_pos_left hstep hM, ?_, ?_⟩
  · rw [pow_succ, show M / (b ^ k * b) / (M / b ^ k) = b⁻¹ by field_simp, Real.log_inv]
  · rw [pow_succ, show M * (b ^ k * b) / (M * b ^ k) = b by field_simp]

theorem down_zero (M : ℝ) (hb : 1 < b) : Tendsto (down M b) atTop (𝓝 0) := by
  unfold down
  simpa [div_eq_mul_inv] using
    (tendsto_inv_atTop_zero.comp (tendsto_pow_atTop_atTop_of_one_lt hb)).const_mul M

/-- The moving cells never probe a fixed compact subset of the open-at-zero interval
once the index is large enough. -/
theorem cells_escape (M : ℝ) (hb : 1 < b) {K : Set ℝ} (hc : IsCompact K)
    (hK : K ⊆ Ioc 0 M) :
    ∀ᶠ n in atTop, Disjoint (Ico (down M b (n+1)) (down M b n)) K := by
  rcases K.eq_empty_or_nonempty with he | he
  · simp [he]
  obtain ⟨z, hz, hmin⟩ := hc.exists_isMinOn he continuousOn_id
  filter_upwards [(down_zero M hb).eventually_lt_const (hK hz).1] with n hn
  exact disjoint_left.2 (fun _ h1 h2 => (not_lt.mpr (show z ≤ _ from hmin h2))
    (h1.2.trans hn))

/-- The sign of the logarithmic difference quotient is reversed on the two grids. -/
theorem Decrement.secants (h : Decrement c x) (hM : 0 < M) (hb : 1 < b) :
    ∀ᶠ k in atTop,
       0 < (x (k+1) - x k) / Real.log (down M b (k+1) / down M b k) ∧
       (x (k+1) - x k) / Real.log (up M b (k+1) / up M b k) < 0 := by
  have hc := h.1
  filter_upwards [h.2] with k hk
  obtain ⟨_, _, _, _, _, hd, hu⟩ := grids hM hb k
  have hx := hk.1
  have hdiff : x (k+1) - x k < 0 := by
    linarith [hk.2, show 0 < c * x k ^ 3 by positivity]
  rw [hd, hu]
  exact ⟨div_pos_of_neg_of_neg hdiff (neg_neg_of_pos (Real.log_pos hb)),
    div_neg_of_neg_of_pos hdiff (Real.log_pos hb)⟩

/-- A positive continuous comparison curve and a uniform fifth-order bound.
No equation is assumed outside the weak region or at the right endpoint. -/
structure WeakLaw (B C δ M : ℝ) (f : ℝ → ℝ) : Prop where
  posB : 0 < B
  nonnegC : 0 ≤ C
  posδ : 0 < δ
  pos : ∀ u ∈ Ioc 0 M, 0 < f u
  cont : ContinuousOn f (Ioc 0 M)
  eqn : ∀ u ∈ Ioo 0 M, f u ≤ δ →
    ∃ d, HasDerivAt f d u ∧ |u * d + B * (f u) ^ 3| ≤ C * (f u) ^ 5

/-- A threshold chosen small enough to absorb a fifth-order error. -/
def weakCut (B C δ : ℝ) := min δ (Real.sqrt (B / (2 * (C+1))))

theorem cut_pos (hB : 0 < B) (hC : 0 ≤ C) (hδ : 0 < δ) : 0 < weakCut B C δ := by
  unfold weakCut
  positivity

theorem fifth_small {z : ℝ} (hB : 0 < B) (hC : 0 ≤ C)
    (hz : 0 < z) (hw : z ≤ weakCut B C δ) : C * z ^ 5 < B * z ^ 3 := by
  have hs := pow_le_pow_left₀ hz.le (hw.trans (min_le_right _ _)) 2
  rw [Real.sq_sqrt (by positivity), le_div_iff₀ (by positivity)] at hs
  have ht : C * z ^ 2 < B := by nlinarith [sq_nonneg z]
  calc
    C * z ^ 5 = C * z ^ 2 * z ^ 3 := by ring
    _ < _ := mul_lt_mul_of_pos_right ht (pow_pos hz 3)

theorem WeakLaw.negative (h : WeakLaw B C δ M f) {u : ℝ} (hu : u ∈ Ioo 0 M)
    (hw : f u ≤ weakCut B C δ) : ∃ d, HasDerivAt f d u ∧ d < 0 := by
  obtain ⟨d, hd, he⟩ := h.eqn u hu (hw.trans (min_le_left _ _))
  have hlt := (le_abs_self _).trans_lt
    (he.trans_lt (fifth_small h.posB h.nonnegC (h.pos u ⟨hu.1, hu.2.le⟩) hw))
  refine ⟨d, hd, ?_⟩
  exact lt_of_mul_lt_mul_left (a := u) (by linarith) hu.1.le

/-- Starting weak at the lower momentum rules out any increase, even when
smallness on the intervening interval has not been assumed. -/
theorem WeakLaw.direction (h : WeakLaw B C δ M f) {u v : ℝ}
    (hu : 0 < u) (huv : u < v) (hv : v ≤ M) (hw : f u ≤ weakCut B C δ) :
    f v < f u := by
  by_contra! hbad
  have hsubset : Icc u v ⊆ Ioc 0 M :=
    fun _ hz => ⟨hu.trans_le hz.1, hz.2.trans hv⟩
  obtain ⟨a, ha, hmin⟩ := isCompact_Icc.exists_isMinOn (nonempty_Icc.2 huv.le)
    (h.cont.mono hsubset)
  have H : ∃ z ∈ Ico u v, IsMinOn f (Icc u v) z := by
    rcases lt_or_eq_of_le ha.2 with hlt | he
    · exact ⟨a, ⟨ha.1, hlt⟩, hmin⟩
    · subst a
      exact ⟨u, ⟨le_rfl, huv⟩, fun _ hy => hbad.trans (hmin hy)⟩
  obtain ⟨z, hz, hzmin⟩ := H
  obtain ⟨d, hd, hd0⟩ := h.negative ⟨hu.trans_le hz.1, hz.2.trans_le hv⟩
    ((hzmin (left_mem_Icc.2 huv.le)).trans hw)
  have hsl := hd.tendsto_slope_zero_right.eventually_lt_const hd0
  obtain ⟨t, ht, ht'⟩ := (hsl.and (eventually_mem_set.2
    (Ioo_mem_nhdsGT (sub_pos.2 hz.2)))).exists
  rw [smul_eq_mul] at ht
  have hm : f z ≤ f (z+t) := hzmin ⟨by linarith [hz.1, ht'.1], by linarith [ht'.2]⟩
  exact ht.not_ge (mul_nonneg (inv_nonneg.2 ht'.1.le) (sub_nonneg.2 hm))

theorem WeakLaw.floor (h : WeakLaw B C δ M f) (hM : 0 < M) :
    ∃ η > 0, ∀ u ∈ Ioc 0 M, η ≤ f u := by
  refine ⟨min (weakCut B C δ) (f M),
    lt_min (cut_pos h.posB h.nonnegC h.posδ) (h.pos M ⟨hM, le_rfl⟩), ?_⟩
  intro u hu
  rcases lt_or_eq_of_le hu.2 with hlt | he
  · by_cases hw : f u ≤ weakCut B C δ
    · exact (min_le_right _ _).trans (h.direction hu.1 hlt le_rfl hw).le
    · exact (min_le_left _ _).trans (le_of_not_ge hw)
  · rw [he]
    exact min_le_right _ _

/-- No asymptotic ratio matching, even allowing arbitrary sample locations
in a fixed bounded momentum interval. -/
theorem no_ratio (h : Decrement c x) (hM : 0 < M) (w : WeakLaw B C δ M f)
    {s : ℕ → ℝ} (hs : ∀ᶠ n in atTop, s n ∈ Ioc 0 M) :
    ¬ Tendsto (fun n => x n / f (s n)) atTop (𝓝 1) := by
  obtain ⟨η, hη, hfloor⟩ := w.floor hM
  intro hr
  obtain ⟨n, hn, hx, hs'⟩ := ((hr.eventually_const_lt (show (1:ℝ)/2 < 1 by norm_num)).and
    ((h.zero.eventually_lt_const (half_pos hη)).and hs)).exists
  have H := (lt_div_iff₀ (w.pos _ hs')).1 hn
  linarith [hfloor _ hs']

theorem down_no_ratio (h : Decrement c x) (hM : 0 < M) (hb : 1 < b)
    (w : WeakLaw B C δ M f) {s : ℕ → ℝ}
    (hs : ∀ᶠ k in atTop, s k ∈ Icc (down M b (k+1)) (down M b k)) :
    ¬ Tendsto (fun k => x k / f (s k)) atTop (𝓝 1) := by
  apply no_ratio h hM w
  filter_upwards [hs] with k hk
  obtain ⟨hp, _, hle, _⟩ := grids hM hb k
  exact ⟨hp.trans_le hk.1, hk.2.trans hle⟩

/-- On any open cell, a step interpolation has zero derivative, which
violates (10.64) at positive sufficiently small coupling. -/
theorem step_failure {u v t z : ℝ} (hB : 0 < B) (hC : 0 ≤ C)
    (ht : t ∈ Ioo u v) (hz : 0 < z) (hw : z ≤ weakCut B C δ)
    (hcell : ∀ s ∈ Ioo u v, f s = z) :
    HasDerivAt f 0 t ∧ ∀ d, HasDerivAt f d t →
      C * f t ^ 5 < |t * d + B * f t ^ 3| := by
  have hd : HasDerivAt f 0 t := (hasDerivAt_const t z).congr_of_eventuallyEq
    (eventuallyEq_of_mem (Ioo_mem_nhds ht.1 ht.2) hcell)
  refine ⟨hd, fun d hd' => ?_⟩
  rw [hd'.unique hd, mul_zero, zero_add, hcell t ht, abs_of_pos (by positivity)]
  exact fifth_small hB hC hz hw

/-- A same-scale cubic change at weak coupling gives ratio one. -/
theorem scheme_ratio {y : ℕ → ℝ} (hy : Tendsto y atTop (𝓝 0))
    (hp : ∀ᶠ n in atTop, 0 < y n)
    (he : ∀ᶠ n in atTop, |x n - y n| ≤ C * y n ^ 3) :
    Tendsto (fun n => x n / y n) atTop (𝓝 1) := by
  apply tendsto_iff_norm_sub_tendsto_zero.2
  apply squeeze_zero' (g := fun n => C * y n ^ 2) (Eventually.of_forall (fun _ => norm_nonneg _))
  · filter_upwards [hp, he] with i hi hi'
    rw [Real.norm_eq_abs, div_sub_one hi.ne', abs_div, abs_of_pos hi, div_le_iff₀ hi]
    linarith
  · simpa using (hy.pow 2).const_mul C

end FSComment
