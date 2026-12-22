import FSComment.Profile

/-! # Non-implications of the particular majorants following (10.59) -/

noncomputable section
open Filter Topology Set
namespace FSComment

variable {a c q : ℝ} {x y p r : ℕ → ℝ}

/-- Decay follows from a vanishing additive error, with no summability assumption. -/
theorem forced_zero (hq : 0 ≤ q) (hq' : q < 1)
    (he : Tendsto r atTop (𝓝 0))
    (h : ∀ᶠ n in atTop, 0 ≤ p n ∧ p (n+1) ≤ q * p n + r n) :
    Tendsto p atTop (𝓝 0) := by
  refine tendsto_order.2 ⟨fun _ ha => h.mono fun _ hi => ha.trans_le hi.1, ?_⟩
  intro ε hε
  obtain ⟨k,hk⟩ := eventually_atTop.1
    (h.and (he.eventually_lt_const (mul_pos (sub_pos.2 hq') (half_pos hε))))
  have bound (j : ℕ) : p (j+k) ≤ q^j * p k + ε/2 := by
    induction j with
    | zero => simpa using (half_pos hε).le
    | succ j ih =>
      have hj := hk (j+k) (Nat.le_add_left _ _)
      rw [show j.succ+k = j+k+1 by omega, pow_succ]
      linarith only [hj.1.2, hj.2, mul_le_mul_of_nonneg_left ih hq]
  have hz := (tendsto_pow_atTop_nhds_zero_of_lt_one hq hq').mul_const (p k)
  rw [zero_mul] at hz
  obtain ⟨N, hN⟩ := eventually_atTop.1 (hz.eventually_lt_const (half_pos hε))
  filter_upwards [eventually_ge_atTop (N+k)] with n hn
  have hb := bound (n-k)
  rw [Nat.sub_add_cancel (by omega : k ≤ n)] at hb
  linarith only [hb, hN (n-k) (by omega)]

/-- Both examples use the very same real-valued readout. -/
def readout (g K : ℝ) := g + K

theorem readout_lip (g g' K K' : ℝ) :
    |readout g K - readout g' K'| ≤ |g-g'| + |K-K'| := by
  rw [show readout g K - readout g' K' = (g-g')+(K-K') by unfold readout; ring]
  exact abs_add_le _ _

/-- Numerical hypotheses for a test of the printed estimates. The two
activities are real, the second identically zero. The response is scalar.
This is deliberately not a definition of admissible Yang–Mills trajectories. -/
structure ComparisonData (a q : ℝ) (x y p : ℕ → ℝ) : Prop where
  positive : 0 < a
  contraction : 0 ≤ q ∧ q < 1
  left : Leading a x
  right : Leading a y
  left_step : Decrement (a/16) x
  right_step : Decrement (a/16) y
  decay : Tendsto p atTop (𝓝 0)
  scalar : ∀ n, |x n-y n| ≤ x n ^ 2 + y n ^ 2
  activity : ∀ n, |p (n+1)| ≤ q * |p n| + x n ^ 2
  difference : ∀ n, |p (n+1)-0| ≤ q * |p n - 0| + (x n ^ 2 + y n ^ 2)
  lipschitz : ∀ n, |readout (x n) (p n) - readout (y n) 0| ≤ |x n-y n| + |p n-0|

def shifted (x : ℕ → ℝ) (n : ℕ) := x n + x n ^ 2

theorem Leading.shifted (h : Leading a x) (ha : 0 < a) :
    Leading a (FSComment.shifted x) := by
  have hz := (h.zero ha).const_add 1
  rw [add_zero] at hz
  unfold Leading at *
  have hh := hz.mul h
  rw [one_mul] at hh
  apply hh.congr'
  filter_upwards with n
  unfold FSComment.shifted
  ring

theorem Decrement.relax (h : Decrement c x) {d : ℝ} (hd : 0 < d) (hc : d ≤ c) :
    Decrement d x := by
  refine ⟨hd, ?_⟩
  filter_upwards [h.2] with n hn
  exact ⟨hn.1, hn.2.trans (sub_le_sub_left
    (mul_le_mul_of_nonneg_right hc (pow_nonneg hn.1.le 3)) _)⟩

theorem Decrement.shifted (h : Decrement c x) :
    Decrement (c/8) (FSComment.shifted x) := by
  have hc := h.1
  refine ⟨by positivity, ?_⟩
  have hnext := (tendsto_add_atTop_nat 1).eventually h.2
  filter_upwards [h.2, hnext, h.zero.eventually_lt_const zero_lt_one] with n hn hn' h1
  have hx := hn.1
  have hx' : 0 < x (n+1) := hn'.1
  have hle : x (n+1) ≤ x n := hn.2.trans (sub_le_self _ (by positivity))
  unfold FSComment.shifted
  have hs : x n + x n ^ 2 ≤ 2*x n := by nlinarith
  refine ⟨by positivity, ?_⟩
  linarith only [hn.2, pow_le_pow_left₀ hx'.le hle 2,
    mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) hs 3) hc.le]

theorem left_control (ha : 0 < a) (h : Decrement (a/2) x) :
    Decrement (a/16) x := h.relax (by positivity) (by linarith)

theorem response_tails (ha : 0 < a) (h : Leading a x)
    (he : ∀ n, |readout (x n) (p n) - readout (y n) 0| = x n ^ 2) (k : ℕ) :
    Tendsto (fun m => ∑ j ∈ Finset.range m,
      |readout (x (j+k)) (p (j+k)) - readout (y (j+k)) 0|) atTop atTop := by
  simp_rw [he]
  exact h.all_tails ha k

/-- Failure from the coupling term alone, even granting the common leading
coefficient and an eventual strict cubic decrement for both inputs. -/
theorem scalar_counter (ha : 0 < a) (hq : 0 ≤ q) (hq' : q < 1) {D : ℝ} (hD : 0 < D) :
    let x := sample a D
    ComparisonData a q x (shifted x) (fun _ => 0) ∧
    ∀ k : ℕ, Tendsto (fun m => ∑ j ∈ Finset.range m,
      |readout (x (j+k)) 0 - readout (shifted x (j+k)) 0|) atTop atTop := by
  intro x
  have hl : Leading a x := sample_leading ha hD
  have hd : Decrement (a/2) x := (sample_fifth ha hD).decrement
  have he (n : ℕ) : |x n - shifted x n| = x n ^ 2 := by
    rw [shifted, sub_add_cancel_left, abs_neg, abs_of_nonneg (sq_nonneg _)]
  constructor
  · refine ⟨ha, ⟨hq,hq'⟩, hl, hl.shifted ha, left_control ha hd,
      by simpa only [div_div_eq_mul_div, div_div, show (2:ℝ)*8 = 16 by norm_num] using
        hd.shifted, tendsto_const_nhds, ?_, ?_, ?_, fun _ => readout_lip ..⟩
    · intro n
      rw [he]
      exact le_add_of_nonneg_right (sq_nonneg _)
    · intro n
      simp [sq_nonneg]
    · intro n
      simp only [sub_zero, abs_zero, mul_zero, zero_add]
      positivity
  · intro k
    exact response_tails (y := shifted x) (p := fun _ => 0) ha hl
      (fun n => by simpa [readout] using he n) k

/-- Failure from the activity term alone, even with identical couplings. -/
theorem activity_counter (ha : 0 < a) (hq : 0 ≤ q) (hq' : q < 1) {D : ℝ} (hD : 0 < D) :
    let x := sample a D
    let p := fun n => x n ^ 2
    ComparisonData a q x x p ∧
    ∀ k : ℕ, Tendsto (fun m => ∑ j ∈ Finset.range m,
      |readout (x (j+k)) (p (j+k)) - readout (x (j+k)) 0|) atTop atTop := by
  intro x p
  have hl : Leading a x := sample_leading ha hD
  have hd : Decrement (a/16) x := left_control ha (sample_fifth ha hD).decrement
  have he (n : ℕ) : |p (n+1)| ≤ q * |p n| + x n ^ 2 := by
    apply le_add_of_nonneg_of_le (by positivity)
    unfold p x
    rw [abs_of_nonneg (sq_nonneg _), sample_sq ha hD, sample_sq ha hD, Nat.cast_add_one]
    exact one_div_le_one_div_of_le (by positivity) (by linarith)
  constructor
  · refine ⟨ha, ⟨hq,hq'⟩, hl, hl, hd, hd, ?_, ?_, he, ?_, fun _ => readout_lip ..⟩
    · simpa [p] using (hl.zero ha).pow 2
    · intro n
      rw [sub_self, abs_zero]
      positivity
    · intro n
      rw [sub_zero, sub_zero]
      linarith [he n, sq_nonneg (x n)]
  · intro k
    exact response_tails (y := x) (p := p) ha hl
      (fun n => by simp [readout, p, abs_of_nonneg (sq_nonneg (x n))]) k

/-- The same bounds also permit exactly identical data. -/
theorem zero_difference (ha : 0 < a) (hq : 0 ≤ q) (hq' : q < 1) {D : ℝ} (hD : 0 < D) :
    let x := sample a D
    ComparisonData a q x x (fun _ => 0) ∧
    Summable (fun n => |readout (x n) 0 - readout (x n) 0|) := by
  intro x
  have hl : Leading a x := sample_leading ha hD
  have hd : Decrement (a/16) x := left_control ha (sample_fifth ha hD).decrement
  refine ⟨⟨ha, ⟨hq,hq'⟩, hl, hl, hd, hd, tendsto_const_nhds,
    ?_, ?_, ?_, fun _ => readout_lip ..⟩, by simp⟩
  · intro n
    rw [sub_self, abs_zero]
    positivity
  · intro n
    simp [sq_nonneg]
  · intro n
    simp only [sub_zero, abs_zero, mul_zero, zero_add]
    positivity

end FSComment
