import FSComment.Comparison
import FSComment.Dynamics

/-!
# Recovering a legitimate comparison of two fixed trajectories

The quantity to estimate is a *difference*. The common cubic is retained
before taking absolute values. No common signed residual is assumed.
-/

noncomputable section
open Filter Topology Set
namespace FSComment

variable {a C D p : ℝ} {x y : ℕ → ℝ}

def residual (a : ℝ) (x : ℕ → ℝ) (n : ℕ) :=
  x (n+1) - (x n - a*x n^3)

def discount (a : ℝ) (x y : ℕ → ℝ) (n : ℕ) :=
  a * (x n ^ 2 + x n * y n + y n ^ 2)

theorem Leading.cross (h : Leading a x) (h' : Leading a y) (ha : 0 < a) :
    Tendsto (fun n : ℕ => (n:ℝ) * x n * y n) atTop (𝓝 (1 / (2*a))) := by
  unfold Leading at h h'
  have hs := (h.mul h').div_const (2*a)
  rw [one_mul] at hs
  apply hs.congr'
  filter_upwards with n
  rw [mul_mul_mul_comm, ← pow_two, Real.sq_sqrt (by positivity)]
  field_simp

theorem discount_limits (ha : 0 < a) (hx : Leading a x) (hy : Leading a y) :
    Tendsto (discount a x y) atTop (𝓝 0) ∧
      Tendsto (fun n : ℕ => ((n:ℝ)+1) * discount a x y n) atTop (𝓝 (3/2)) := by
  have hx' := hx.zero ha
  have hy' := hy.zero ha
  have hz : Tendsto (discount a x y) atTop (𝓝 0) := by
    unfold discount
    simpa using (((hx'.pow 2).add (hx'.mul hy')).add (hy'.pow 2)).const_mul a
  refine ⟨hz, ?_⟩
  have h := ((((hx.scaled ha).add (hx.cross hy ha)).add (hy.scaled ha)).const_mul a).add hz
  rw [show a * (1/(2*a) + 1/(2*a) + 1/(2*a)) + 0 = 3/2 by field_simp; ring] at h
  apply h.congr'
  filter_upwards with n
  unfold discount
  ring

theorem discounted_step (a : ℝ) (x y : ℕ → ℝ) (n : ℕ) (h : discount a x y n ≤ 1) :
    |x (n+1) - y (n+1)| ≤ (1 - discount a x y n) * |x n - y n| +
      |residual a x n - residual a y n| := by
  have he : x (n+1) - y (n+1) =
      (1 - discount a x y n) * (x n - y n) + (residual a x n - residual a y n) := by
    unfold discount residual
    ring
  rw [he]
  exact (abs_add_le _ _).trans (by rw [abs_mul, abs_of_nonneg (sub_nonneg.2 h)])

/-- The weight n+1 exploits the limiting discount 3/2. -/
theorem weighted_differences (ha : 0 < a) (hx : Leading a x) (hy : Leading a y)
    (hr : Summable (fun n : ℕ => ((n:ℝ)+1) * |residual a x n - residual a y n|)) :
    Summable (fun n => |x n - y n|) := by
  obtain ⟨h₁,h₂⟩ := discount_limits ha hx hy
  apply summable_cost (p := fun n => 4*(n:ℝ) * |x n - y n|) (hr.mul_left 4)
  filter_upwards [h₁.eventually_lt_const zero_lt_one,
    h₂.eventually_const_lt (show (5:ℝ)/4 < 3/2 by norm_num)] with n hn hn'
  refine ⟨abs_nonneg _, by positivity, by positivity, ?_⟩
  rw [Nat.cast_add_one]
  linarith only [mul_le_mul_of_nonneg_left (discounted_step a x y n hn.le)
      (show 0 ≤ 4*((n:ℝ)+1) by positivity),
    mul_le_mul_of_nonneg_right hn'.le (abs_nonneg (x n-y n))]

theorem individual_errors (ha : 0 < a) (hx : Leading a x) (hy : Leading a y)
    (hr : Summable (fun n : ℕ => ((n:ℝ)+1) * |residual a x n|))
    (hs : Summable (fun n : ℕ => ((n:ℝ)+1) * |residual a y n|)) :
    Summable (fun n => |x n-y n|) := by
  apply weighted_differences ha hx hy
  apply summable_le_tail (hr.add hs)
  filter_upwards with n
  refine ⟨by positivity, ?_⟩
  rw [← mul_add]
  exact mul_le_mul_of_nonneg_left (abs_sub _ _) (by positivity)

/-- For arbitrary real exponents greater than four, the weighted error is summable. -/
theorem power_budget (ha : 0 < a) (hx : Leading a x) (hp : 4 < p) (hC : 0 ≤ C)
    (h : ∀ᶠ n in atTop, |residual a x n| ≤ C * x n ^ p) :
    Summable (fun n : ℕ => ((n:ℝ)+1) * |residual a x n|) := by
  have hp' : 0 < p/2 := by linarith
  have hs := (Real.summable_one_div_nat_rpow.2 (show 1 < p/2-1 by linarith)).mul_left
    (2*C*(1/a)^(p/2))
  have hb := (hx.scaled ha).eventually_lt_const
    (one_div_lt_one_div_of_lt ha (show a < 2*a by linarith))
  apply summable_le_tail hs
  filter_upwards [h, hx.pos, hb, eventually_ge_atTop 1] with n hn hn' hc h1
  have h1' : 1 ≤ (n:ℝ) := by exact_mod_cast h1
  have hpos : 0 < (n:ℝ) := by linarith
  have hx2 : x n ^ 2 ≤ (1/a) / n := (le_div_iff₀ hpos).2 (by linarith)
  have hx3 : x n ^ p ≤ (1/a)^(p/2) / (n:ℝ)^(p/2) := by
    have ht := Real.rpow_le_rpow (sq_nonneg _) hx2 hp'.le
    rw [Real.div_rpow (by positivity) hpos.le, ← Real.rpow_two (x n),
      ← Real.rpow_mul hn'.le, show 2 * (p/2) = p by ring] at ht
    exact ht
  refine ⟨by positivity, ?_⟩
  calc
    _ ≤ 2*(n:ℝ) * (C * ((1/a)^(p/2) / (n:ℝ)^(p/2))) :=
      mul_le_mul (by linarith) (hn.trans (mul_le_mul_of_nonneg_left hx3 hC))
        (abs_nonneg _) (by positivity)
    _ = _ := by
      rw [Real.rpow_sub hpos, Real.rpow_one]
      field_simp

theorem power_repair (ha : 0 < a) (hx : Leading a x) (hy : Leading a y) (hp : 4 < p)
    (hC : 0 ≤ C) (hD : 0 ≤ D)
    (h : ∀ᶠ n in atTop, |residual a x n| ≤ C * x n ^ p)
    (h' : ∀ᶠ n in atTop, |residual a y n| ≤ D * y n ^ p) :
    Summable (fun n => |x n - y n|) :=
  individual_errors ha hx hy (power_budget ha hx hp hC h) (power_budget ha hy hp hD h')

/-- With a genuinely fifth-order residual one need not assume the equivalent. -/
theorem fifth_repair (hx : Fifth a C x) (hy : Fifth a D y) :
    Summable (fun n => |x n - y n|) := by
  apply power_repair hx.1 hx.leading hy.leading (show (4:ℝ) < ↑(5:ℕ) by norm_num)
    hx.2.1 hy.2.1
  · filter_upwards [hx.2.2.2] with n hn
    rw [Real.rpow_natCast]
    exact hn.2
  · filter_upwards [hy.2.2.2] with n hn
    rw [Real.rpow_natCast]
    exact hn.2

end FSComment
