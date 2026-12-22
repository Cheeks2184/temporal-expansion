import FSComment.Scales
import FSComment.Harmonic

/-! # Exact nonzero examples and the increasing-momentum repair -/

noncomputable section
open Filter Topology Set
namespace FSComment

variable {B b a D C : ℝ} {x : ℕ → ℝ}

/-- The exact solution above momentum 1, extended continuously by 1 below 1.
Only a small-coupling differential law is under consideration. -/
def running (B u : ℝ) := (Real.sqrt (1 + 2 * B * Real.log (max 1 u)))⁻¹

theorem running_smooth (hB : 0 < B) {u : ℝ} (hu : 1 < u) :
    HasDerivAt (running B) (-B * running B u ^ 3 / u) u := by
  have hu0 : 0 < u := by linarith
  have hl := Real.log_pos hu
  have h₀ : 0 < 1 + 2 * B * Real.log u := by positivity
  have hp := Real.sqrt_pos_of_pos h₀
  have hd := (((Real.hasDerivAt_log hu0.ne').const_mul (2*B)).const_add 1).sqrt h₀.ne'
  have he : running B =ᶠ[𝓝 u] (fun t => Real.sqrt (1 + 2*B*Real.log t))⁻¹ := by
    filter_upwards [lt_mem_nhds hu] with v hv
    simp [running, max_eq_right hv.le]
  have hd' := (hd.inv hp.ne').congr_of_eventuallyEq he
  have H : -B * running B u ^ 3 / u =
      -(2*B*u⁻¹ / (2*Real.sqrt (1+2*B*Real.log u))) /
        Real.sqrt (1+2*B*Real.log u) ^ 2 := by
    rw [running, max_eq_right hu.le]
    field_simp
  rw [H]
  exact hd'

theorem running_law (hB : 0 < B) (M : ℝ) : WeakLaw B 0 (1/2) M (running B) := by
  have hp (u : ℝ) : 0 < Real.sqrt (1 + 2 * B * Real.log (max 1 u)) := by
    have := Real.log_nonneg (le_max_left (1:ℝ) u)
    positivity
  refine ⟨hB, le_rfl, by norm_num, fun u _ => inv_pos.2 (hp u), ?_, ?_⟩
  · have hl : Continuous (fun u : ℝ => Real.log (max 1 u)) :=
      (continuous_const.max continuous_id).log fun u =>
        (zero_lt_one.trans_le (le_max_left (1:ℝ) u)).ne'
    exact ((continuous_const.add (continuous_const.mul hl)).sqrt.inv₀
      (fun t => (hp t).ne')).continuousOn
  · intro u _ h
    have hu : 1 < u := by
      by_contra! hu
      norm_num [running, max_eq_left hu] at h
    refine ⟨_, running_smooth hB hu, ?_⟩
    rw [show u * (-B * running B u ^ 3 / u) + B * running B u ^ 3 = 0 by
      have : 0 < u := by linarith
      field_simp
      ring, abs_zero, zero_mul]

/-- Reciprocal square exactly affine in the step number. -/
def sample (a D : ℝ) (n : ℕ) := (Real.sqrt (D + 2*a*n))⁻¹

theorem running_sample (B : ℝ) (hb : 1 < b) (n : ℕ) :
    running B (up 1 b n) = sample (B * Real.log b) 1 n := by
  simp only [running, sample, up, one_mul, max_eq_right (one_le_pow₀ hb.le),
    Real.log_pow]
  ring_nf

theorem sample_pos (ha : 0 < a) (hD : 0 < D) (n : ℕ) : 0 < sample a D n := by
  unfold sample
  positivity

theorem sample_sq (ha : 0 < a) (hD : 0 < D) (n : ℕ) :
    sample a D n ^ 2 = 1 / (D + 2*a*n) := by
  rw [sample, inv_pow, Real.sq_sqrt (by positivity), one_div]

theorem sample_leading (ha : 0 < a) (hD : 0 < D) : Leading a (sample a D) := by
  apply leading_of_scaled ha (Eventually.of_forall (sample_pos ha hD))
  have he := (tendsto_const_nhds (x := D)).div_atTop
    (tendsto_natCast_atTop_atTop (R := ℝ))
  have hl := (he.add_const (2*a)).inv₀ (by positivity)
  rw [zero_add, ← one_div] at hl
  apply hl.congr'
  filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
  rw [sample_sq ha hD]
  have hn' : 0 < (n:ℝ) := by positivity
  field_simp

/-- A scalar version of the first lines of (10.65)–(10.66), with no activity. -/
def Fifth (a C : ℝ) (x : ℕ → ℝ) : Prop :=
  0 < a ∧ 0 ≤ C ∧ Tendsto x atTop (𝓝 0) ∧
    ∀ᶠ n in atTop, 0 < x n ∧ |x (n+1) - (x n - a * x n ^ 3)| ≤ C * x n ^ 5

theorem Fifth.decrement (h : Fifth a C x) : Decrement (a/2) x := by
  obtain ⟨ha, hC, hz, hr⟩ := h
  have hsmall : Tendsto (fun i => C * x i ^ 2) atTop (𝓝 0) := by
    simpa using (hz.pow 2).const_mul C
  refine ⟨half_pos ha, ?_⟩
  filter_upwards [hr, hsmall.eventually_lt_const (half_pos ha)] with i hi hsm
  refine ⟨hi.1, ?_⟩
  linarith [(le_abs_self _).trans hi.2,
    mul_lt_mul_of_pos_right hsm (pow_pos hi.1 3)]

/-- Algebra of one exact step, with explicit fifth-order constant. -/
theorem sample_step {u v : ℝ} (ha : 0 < a) (hu : 0 < u) (hv : 0 < v)
    (he : v ^ 2 * (1 + 2*a*u^2) = u ^ 2) :
    v < u ∧ |v - (u - a*u^3)| ≤ 2*a^2*u^5 := by
  have he' : u ^ 2 - v ^ 2 = 2*a*u^2*v^2 := by linarith
  have hlt : v < u := by
    by_contra! hl
    linarith [pow_le_pow_left₀ hu.le hl 2, show 0 < 2*a*u^2*v^2 by positivity]
  have h1 : u-v ≤ a*u^3 := by
    apply le_of_mul_le_mul_left _ (show 0 < u+v by positivity)
    have hd : 0 ≤ a*u^2 * ((u-v) * (u+2*v)) := by
      have := sub_nonneg.2 hlt.le
      positivity
    linarith
  have h2 : a*u*v^2 ≤ u-v := by
    apply le_of_mul_le_mul_left _ (show 0 < u+v by positivity)
    linarith [mul_nonneg (show 0 ≤ a*u*v^2 by positivity) (sub_nonneg.2 hlt.le)]
  refine ⟨hlt, ?_⟩
  rw [abs_of_nonneg (by linarith : 0 ≤ v - (u - a*u^3))]
  calc
    _ ≤ a*u*(u^2-v^2) := by linarith
    _ = 2*a^2*u^3*v^2 := by rw [he']; ring
    _ ≤ 2*a^2*u^3*u^2 :=
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hv.le hlt.le _) (by positivity)
    _ = _ := by ring

theorem sample_fifth (ha : 0 < a) (hD : 0 < D) :
    Fifth a (2*a^2) (sample a D) := by
  refine ⟨ha, by positivity, (sample_leading ha hD).zero ha, ?_⟩
  filter_upwards with n
  refine ⟨sample_pos ha hD n,
    (sample_step ha (sample_pos ha hD n) (sample_pos ha hD (n+1)) ?_).2⟩
  rw [sample_sq ha hD, sample_sq ha hD, Nat.cast_add_one]
  field_simp
  ring

/-- A nonvacuity witness simultaneously granting the decrement, full
equivalent, and fifth-order residual. -/
theorem regular_witness (ha : 0 < a) (hD : 0 < D) :
    Decrement (a/2) (sample a D) ∧ Leading a (sample a D) ∧
    Fifth a (2*a^2) (sample a D) ∧ ¬Summable (fun n => sample a D n ^ 2) :=
  ⟨(sample_fifth ha hD).decrement, sample_leading ha hD, sample_fifth ha hD,
    (sample_leading ha hD).not_summable ha⟩

end FSComment
