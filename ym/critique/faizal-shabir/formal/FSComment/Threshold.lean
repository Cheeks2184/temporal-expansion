import FSComment.Repair

/-! # Sharp exponent for independent scalar errors of bounded order -/

noncomputable section
open Filter Topology Set
namespace FSComment

variable {a C D p : ℝ} {x y : ℕ → ℝ}

structure PowerLaw (a p C : ℝ) (x : ℕ → ℝ) : Prop where
  coeff : 0 < a
  bound : 0 ≤ C
  zero : Tendsto x atTop (𝓝 0)
  pos : ∀ᶠ n in atTop, 0 < x n
  error : ∀ᶠ n in atTop, |residual a x n| ≤ C * x n ^ p

theorem PowerLaw.speed_limit (h : PowerLaw a p C x) (hp : 3 < p) :
    Tendsto (speed x) atTop (𝓝 a) := by
  apply tendsto_iff_norm_sub_tendsto_zero.2
  apply squeeze_zero' (g := fun n => C * x n^(p-3)) (Eventually.of_forall (fun _ => norm_nonneg _))
  · filter_upwards [h.pos, h.error] with n hn he
    have H : speed x n - a = -residual a x n / x n^3 := by
      unfold speed residual
      field_simp
      ring
    rw [H, Real.norm_eq_abs, abs_div, abs_neg, abs_of_pos (pow_pos hn 3),
      Real.rpow_sub hn, show x n ^ (3:ℝ) = x n ^ 3 by norm_cast, ← mul_div_assoc]
    exact div_le_div_of_nonneg_right he (pow_nonneg hn.le 3)
  · have ht := (h.zero.rpow_const (p := p-3) (Or.inr (by linarith))).const_mul C
    rwa [Real.zero_rpow (by linarith : p-3 ≠ 0), mul_zero] at ht

theorem PowerLaw.leading (h : PowerLaw a p C x) (hp : 3 < p) : Leading a x :=
  gain_leading h.coeff h.pos (speed_to_gain h.pos h.zero (h.speed_limit hp))

theorem above_four (hx : PowerLaw a p C x) (hy : PowerLaw a p D y) (hp : 4 < p) :
    Summable (fun n => |x n-y n|) :=
  power_repair hx.coeff (hx.leading (by linarith)) (hy.leading (by linarith))
    hp hx.bound hy.bound hx.error hy.error

theorem Fifth.at_four (h : Fifth a C x) : PowerLaw a 4 C x := by
  refine ⟨h.1, h.2.1, h.2.2.1, h.leading.pos, ?_⟩
  filter_upwards [h.2.2.2, h.2.2.1.eventually_lt_const zero_lt_one] with n hn h1
  exact hn.2.trans (mul_le_mul_of_nonneg_left (by
    rw [show x n ^ (4:ℝ) = x n ^ 4 by norm_cast]
    exact pow_le_pow_of_le_one hn.1.le h1.le (by decide)) h.2.1)

/-- Order four survives the change x ↦ x+x², with no differentiability of
the original errors. -/
theorem shift_step {u v : ℝ} (hu : 0 < u) (hv : 0 < v) (hvu : v ≤ u)
    (h1 : u ≤ 1) (ha : 0 < a) (hC : 0 ≤ C) (hr : |v-(u-a*u^3)| ≤ C*u^5) :
    |(v+v^2)-((u+u^2)-a*(u+u^2)^3)| ≤ (9*a+3*C)*(u+u^2)^4 := by
  have hr' : |v-(u-a*u^3)| ≤ C*u^4 := hr.trans
    (mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hu.le h1 (by decide)) hC)
  have hd : u-v ≤ (a+C)*u^3 := by
    linarith only [(abs_le.1 hr).1, mul_le_mul_of_nonneg_left
      (pow_le_pow_of_le_one hu.le h1 (by decide : 3 ≤ 5)) hC]
  have hs : u^2-v^2 ≤ 2*(a+C)*u^4 := by
    have hmul := mul_le_mul hd (show u+v ≤ 2*u by linarith) (by positivity)
      (show 0 ≤ (a+C)*u^3 by positivity)
    linarith only [hmul]
  have ht : (u+u^2)^3 - u^3 ≤ 7*u^4 := by
    linarith only [pow_le_pow_of_le_one hu.le h1 (by decide : 4 ≤ 6),
      pow_le_pow_of_le_one hu.le h1 (by decide : 4 ≤ 5)]
  have hpow := pow_le_pow_left₀ hu.le (le_add_of_nonneg_right (sq_nonneg u)) 3
  apply le_trans _ (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ hu.le (le_add_of_nonneg_right (sq_nonneg u)) 4) (by positivity))
  apply abs_le.2
  constructor
  · linarith only [(abs_le.1 hr').1, hs, mul_le_mul_of_nonneg_left hpow ha.le,
      show 0 ≤ a*u^4 by positivity]
  · linarith only [(abs_le.1 hr').2, pow_le_pow_left₀ hv.le hvu 2,
      mul_le_mul_of_nonneg_left ht ha.le, show 0 ≤ a*u^4 by positivity,
      show 0 ≤ C*u^4 by positivity]

theorem Fifth.shift_four (h : Fifth a C x) :
    PowerLaw a 4 (9*a+3*C) (shifted x) := by
  have ha := h.1
  have hC := h.2.1
  have ht := h.leading.shifted ha
  refine ⟨ha, by positivity, ht.zero ha, ht.pos, ?_⟩
  filter_upwards [h.2.2.2, h.decrement.2, (tendsto_add_atTop_nat 1).eventually h.leading.pos,
      h.2.2.1.eventually_lt_const zero_lt_one] with n hr hd hv h1
  have hle : x (n+1) ≤ x n :=
    hd.2.trans (sub_le_self _ (mul_nonneg (half_pos ha).le (pow_nonneg hr.1.le _)))
  rw [show shifted x n ^ (4:ℝ) = shifted x n ^ 4 by norm_cast]
  exact shift_step hr.1 hv hle h1.le ha hC hr.2

/-- A concrete pair saturating the borderline. The examples are not assumed
to solve the same exact autonomous recursion. -/
theorem at_four_counter (ha : 0 < a) (hD : 0 < D) :
    let x := sample a D
    PowerLaw a 4 (2*a^2) x ∧ PowerLaw a 4 (9*a+3*(2*a^2)) (shifted x) ∧
      ¬ Summable (fun n => |x n-shifted x n|) := by
  intro x
  have hf := sample_fifth ha hD
  refine ⟨hf.at_four, hf.shift_four, ?_⟩
  have he (n : ℕ) : |x n-shifted x n| = x n ^ 2 := by
    rw [shifted, sub_add_cancel_left, abs_neg, abs_of_nonneg (sq_nonneg _)]
  simp_rw [he]
  exact hf.leading.not_summable ha

end FSComment
