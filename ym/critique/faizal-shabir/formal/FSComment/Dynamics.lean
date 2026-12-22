import FSComment.Intervals

/-! # Reciprocal increments, including the factor 1/4 in (10.68) -/

noncomputable section
open Filter Topology Set
namespace FSComment

variable {a C : ℝ} {x K : ℕ → ℝ}

def gain (x : ℕ → ℝ) (n : ℕ) := invSq (x (n+1)) - invSq (x n)
def speed (x : ℕ → ℝ) (n : ℕ) := (x n - x (n+1)) / x n ^ 3

theorem average_increments {h : ℕ → ℝ} {L : ℝ}
    (hl : Tendsto (fun n => h (n+1) - h n) atTop (𝓝 L)) :
    Tendsto (fun n => h n / (n:ℝ)) atTop (𝓝 L) := by
  have ht := hl.cesaro.add (tendsto_const_div_atTop_nhds_zero_nat (h 0))
  rw [add_zero] at ht
  apply ht.congr'
  filter_upwards with i
  rw [Finset.sum_range_sub]
  ring

theorem gain_leading (ha : 0 < a) (hp : ∀ᶠ n in atTop, 0 < x n)
    (h : Tendsto (gain x) atTop (𝓝 (2*a))) : Leading a x := by
  have hl := average_increments (h := fun n => invSq (x n)) h
  have ht := hl.inv₀ (by positivity)
  rw [← one_div] at ht
  apply leading_of_scaled ha hp
  apply ht.congr'
  filter_upwards with n
  simp [invSq, div_eq_mul_inv]

theorem Fifth.speed_limit (h : Fifth a C x) :
    Tendsto (speed x) atTop (𝓝 a) := by
  obtain ⟨_, _, hz, hr⟩ := h
  apply tendsto_iff_norm_sub_tendsto_zero.2
  apply squeeze_zero' (g := fun n => C * x n^2) (Eventually.of_forall (fun _ => norm_nonneg _))
  · filter_upwards [hr] with n hn
    have hp := hn.1
    have he : speed x n - a = -(x (n+1) - (x n - a*x n^3)) / x n^3 := by
      unfold speed
      field_simp
      ring
    rw [he, Real.norm_eq_abs, abs_div, abs_neg, abs_of_pos (pow_pos hp 3),
      div_le_iff₀ (pow_pos hp 3)]
    linarith only [hn.2]
  · simpa using (hz.pow 2).const_mul C

theorem gain_formula {u v : ℝ} (hu : 0 < u) (hv : 0 < v) :
    invSq v - invSq u = ((u-v) / u^3) * (1+v/u) / (v/u)^2 := by
  unfold invSq
  field_simp
  ring

theorem speed_to_gain (hp : ∀ᶠ n in atTop, 0 < x n)
    (hz : Tendsto x atTop (𝓝 0)) (hs : Tendsto (speed x) atTop (𝓝 a)) :
    Tendsto (gain x) atTop (𝓝 (2*a)) := by
  have hr : Tendsto (fun n => x (n+1) / x n) atTop (𝓝 1) := by
    have hh := (tendsto_const_nhds (x := (1:ℝ))).sub (hs.mul (hz.pow 2))
    norm_num at hh
    apply hh.congr'
    filter_upwards [hp] with n hn
    unfold speed
    field_simp
    ring
  have hc := (hs.mul (hr.const_add 1)).div (hr.pow 2) (by norm_num)
  rw [show a*(1+1)/(1:ℝ)^2 = 2*a by ring] at hc
  apply hc.congr'
  filter_upwards [hp, (tendsto_add_atTop_nat 1).eventually hp] with n hn hnext
  exact (gain_formula hn hnext).symm

theorem Fifth.gain_limit (h : Fifth a C x) :
    Tendsto (gain x) atTop (𝓝 (2*a)) :=
  speed_to_gain (h.2.2.2.mono fun _ hn => hn.1) h.2.2.1 h.speed_limit

theorem Fifth.leading (h : Fifth a C x) : Leading a x :=
  gain_leading h.1 (h.2.2.2.mono fun _ hn => hn.1) h.gain_limit

/-- The printed matching coefficient, with a common bound absorbing the two
uniform big-O constants. K denotes a nonnegative norm. -/
def Quarter (a C : ℝ) (x K : ℕ → ℝ) : Prop :=
  ∀ᶠ n in atTop, |1/(4*x (n+1)^2) - 1/(4*x n^2) - a| ≤ C*(x n^2 + K n)

theorem Quarter.gain_limit (h : Quarter a C x K)
    (hx : Tendsto x atTop (𝓝 0)) (hk : Tendsto K atTop (𝓝 0)) :
    Tendsto (gain x) atTop (𝓝 (4*a)) := by
  apply tendsto_iff_norm_sub_tendsto_zero.2
  apply squeeze_zero' (g := fun n => 4*(C*(x n^2 + K n)))
    (Eventually.of_forall (fun _ => norm_nonneg _))
  · filter_upwards [h] with n hn
    have he : gain x n - 4*a = 4*(1/(4*x (n+1)^2) - 1/(4*x n^2) - a) := by
      simp only [gain, invSq, div_eq_mul_inv, mul_inv_rev]
      ring
    rw [Real.norm_eq_abs, he, abs_mul, abs_of_pos (by norm_num : (0:ℝ) < 4)]
    exact mul_le_mul_of_nonneg_left hn (by norm_num)
  · simpa using (((hx.pow 2).add hk).const_mul C).const_mul 4

/-- An o(1) error in (10.72) is already inconsistent with (10.68). -/
theorem quarter_conflict (ha : 0 < a) (hx : Tendsto x atTop (𝓝 0))
    (hk : Tendsto K atTop (𝓝 0)) (h : Quarter a C x K) :
    ¬ Tendsto (gain x) atTop (𝓝 (2*a)) := by
  intro hl
  linarith [tendsto_nhds_unique (h.gain_limit hx hk) hl]

/-- No reliance on the printed claim of summable errors in (10.72).
The printed equivalent (10.74) alone suffices, with K tending to zero. -/
theorem quarter_vs_leading (ha : 0 < a) (hx : Leading a x)
    (hk : Tendsto K atTop (𝓝 0)) : ¬ Quarter a C x K := by
  intro h
  have hl := h.gain_limit (hx.zero ha) hk
  rw [show 4*a = 2*(2*a) by ring] at hl
  have hh := gain_leading (a := 2*a) (by positivity) hx.pos hl
  linarith [hx.unique hh ha (by positivity)]

end FSComment
