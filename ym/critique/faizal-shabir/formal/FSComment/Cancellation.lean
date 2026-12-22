import FSComment.Repair

/-!
# Signed comparison errors

Taking the absolute value before summing a weighted error is only a
sufficient test. Here the exact test uses ordinary ordered tails of the
signed error. Only absolutely summable auxiliary sequences enter a tsum.
-/

noncomputable section
open Filter Topology
namespace FSComment

variable {a : ℝ} {x y w : ℕ → ℝ}

theorem Leading.cubes (hx : Leading a x) (ha : 0 < a) :
    Summable (fun n => x n ^ 3) := by
  have hs := regular_witness ha zero_lt_one
  apply summable_le_tail (hs.1.cubes.mul_left 64)
  filter_upwards [hx.pos, hx.eventually_le_const (by norm_num : (1:ℝ) < 2),
    hs.2.1.eventually_const_le (by norm_num : (1:ℝ)/2 < 1),
    eventually_gt_atTop (0:ℕ)] with n hn h1 h2 hn'
  have ht : x n ≤ 4 * sample a 1 n := by
    apply le_of_mul_le_mul_right _ (show 0 < Real.sqrt (2*a*n) by positivity)
    linarith
  refine ⟨by positivity, ?_⟩
  linarith [pow_le_pow_left₀ hn.le ht 3]

theorem tail_step (hw : Summable w) (n : ℕ) :
    (∑' i, w (i+n)) = w n + ∑' i, w (i+(n+1)) := by
  have H := ((summable_nat_add_iff n).2 hw).tsum_eq_zero_add
  simpa only [zero_add, show ∀ i : ℕ, i+1+n=i+(n+1) by intro i; omega] using H

/-- A first absolute moment suffices to sum the absolute tails. -/
theorem weighted_tails (hw : Summable w)
    (hu : Summable (fun n : ℕ => ((n:ℝ)+1)*|w n|)) :
    Summable (fun n => ∑' i, w (i+n)) := by
  let t := fun n => ∑' i, |w (i+n)|
  let r := fun n => ∑' i : ℕ, (((i+n:ℕ):ℝ)+1)*|w (i+n)|
  have hs : Summable t := by
    apply summable_cost (r := fun _ => 0) (p := fun n => r n - (n:ℝ)*t n) summable_zero
    filter_upwards with n
    have hs := (summable_nat_add_iff n).2 hw.abs
    refine ⟨tsum_nonneg (fun _ => abs_nonneg _), sub_nonneg.2 ?_,le_rfl,?_⟩
    · dsimp only [t,r]
      rw [← tsum_mul_left]
      exact (hs.mul_left (n:ℝ)).tsum_le_tsum (fun i =>
        mul_le_mul_of_nonneg_right (by push_cast; linarith) (abs_nonneg _))
        ((summable_nat_add_iff n).2 hu)
    · have ht : t n = |w n| + t (n+1) := tail_step hw.abs n
      have hr : r n = ((n:ℝ)+1)*|w n| + r (n+1) := tail_step hu n
      rw [Nat.cast_add_one,hr,ht]
      exact le_of_eq (by ring)
  apply Summable.of_norm_bounded hs
  intro i
  simpa only [Real.norm_eq_abs,t] using
    norm_tsum_le_tsum_norm ((summable_nat_add_iff i).2 hw).norm

/-- Signed error tail. The inner sum equals the tail of a(x³-y³). -/
def signedTail (a : ℝ) (x y : ℕ → ℝ) (n : ℕ) :=
  (∑' i, discount a x y (i+n) * (x (i+n)-y (i+n))) - (x n - y n)

theorem cubic_diff_sum (ha : 0 < a) (hx : Leading a x) (hy : Leading a y) :
    Summable (fun n => discount a x y n * (x n-y n)) := by
  apply (((hx.cubes ha).sub (hy.cubes ha)).mul_left a).congr
  intro n
  unfold discount
  ring

theorem signed_step (ha : 0 < a) (hx : Leading a x) (hy : Leading a y) (n : ℕ) :
    signedTail a x y n - signedTail a x y (n+1) = residual a x n - residual a y n := by
  rw [signedTail,signedTail,tail_step (cubic_diff_sum ha hx hy) n]
  unfold discount residual
  ring

/-- Ordered sums can converge even if absolute summability is not known. -/
theorem signed_limit (ha : 0 < a) (hx : Leading a x) (hy : Leading a y) (k : ℕ) :
    Tendsto (fun m => ∑ i ∈ Finset.range m, (residual a x (i+k)-residual a y (i+k)))
      atTop (𝓝 (signedTail a x y k)) := by
  have ht : Tendsto (signedTail a x y) atTop (𝓝 0) := by
    unfold signedTail
    simpa only [sub_zero] using
      (tendsto_sum_nat_add (fun j => discount a x y j * (x j-y j))).sub
        ((hx.zero ha).sub (hy.zero ha))
  have hh := ((tendsto_add_atTop_iff_nat k).2 ht).const_sub (signedTail a x y k)
  rw [sub_zero] at hh
  apply hh.congr'
  filter_upwards with m
  have H := Finset.sum_range_sub' (fun i => signedTail a x y (i+k)) m
  rw [zero_add] at H
  rw [← H]
  apply Finset.sum_congr rfl
  intro i _
  rw [show i+1+k=i+k+1 by omega,signed_step ha hx hy]

theorem weighted_discount (ha : 0 < a) (hx : Leading a x) (hy : Leading a y)
    (hw : Summable w) :
    Summable (fun n : ℕ => ((n:ℝ)+1)*|discount a x y n*w n|) := by
  apply summable_le_tail (hw.abs.mul_left 2)
  filter_upwards [hx.pos,hy.pos,(discount_limits ha hx hy).2.eventually_le_const
    (by norm_num : (3:ℝ)/2 < 2)] with i hp hq he
  refine ⟨by positivity,?_⟩
  have h0 : 0 ≤ discount a x y i := by unfold discount; positivity
  rw [abs_mul, abs_of_nonneg h0, ← mul_assoc]
  exact mul_le_mul_of_nonneg_right he (abs_nonneg _)

/-- Necessary and sufficient condition on the signed residual difference. -/
theorem signed_iff (ha : 0 < a) (hx : Leading a x) (hy : Leading a y) :
    Summable (fun n => |x n-y n|) ↔ Summable (fun n => |signedTail a x y n|) := by
  rw [summable_abs_iff,summable_abs_iff]
  constructor
  · intro h
    exact (weighted_tails (cubic_diff_sum ha hx hy) (weighted_discount ha hx hy h)).sub h
  intro h
  let z := fun n => x n-y n+signedTail a x y n
  have hs : Summable (fun n => |z n|) := by
    apply summable_cost (p := fun n => 4*(n:ℝ)*|z n|) ((weighted_discount ha hx hy h).mul_left 4)
    obtain ⟨h₁,h₂⟩ := discount_limits ha hx hy
    filter_upwards [h₁.eventually_lt_const zero_lt_one,
      h₂.eventually_const_lt (show (5:ℝ)/4 < 3/2 by norm_num)] with n h1 h2
    have hstep : z (n+1) = (1-discount a x y n)*z n + discount a x y n*signedTail a x y n := by
      have he := signed_step ha hx hy n
      dsimp only [z]
      unfold discount residual at *
      linarith only [he]
    have hh := (abs_add_le ((1-discount a x y n)*z n)
      (discount a x y n*signedTail a x y n))
    rw [← hstep, abs_mul, abs_of_nonneg (sub_nonneg.mpr h1.le)] at hh
    refine ⟨abs_nonneg _, by positivity, by positivity, ?_⟩
    rw [Nat.cast_add_one]
    linarith only [mul_le_mul_of_nonneg_left hh (by positivity : 0 ≤ 4*((n:ℝ)+1)),
      mul_le_mul_of_nonneg_right h2.le (abs_nonneg (z n))]
  apply ((summable_abs_iff.mp hs).sub h).congr
  intro i
  simp [z]

end FSComment
