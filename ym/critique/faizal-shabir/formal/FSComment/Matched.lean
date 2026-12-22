import FSComment.Reciprocal

/-!
# Comparing two varying bare couplings

The one-step identity dissipates exactly a times the absolute scalar
difference. This yields two-sided control of the entire series, with
constants independent of both trajectories and their starting scales.
-/
noncomputable section
open Filter Topology
namespace FSComment

variable {a B J z w : ℝ} {x y K H : ℕ → ℝ}

theorem inv_product {u v : ℝ} (hu : 0 < u) (hv : 0 < v) (hp : a*u*v ≤ 1) :
    |1/u - 1/v + a*(u-v)| + a*|u-v| = |1/u - 1/v| := by
  have hl := sub_nonneg.mpr hp
  have he : 1/u - 1/v + a*(u-v) = (1-a*u*v)*(1/u-1/v) := by
    field_simp
    ring
  have hx : |u-v| = u*v*|1/u-1/v| := by
    rw [← abs_of_pos (mul_pos hu hv),← abs_mul,show u*v*(1/u-1/v)=v-u by field_simp,
      abs_sub_comm]
  rw [he,abs_mul,abs_of_nonneg hl,hx]
  ring

theorem inv_separation {u v : ℝ} (ha : 0 < a) (hu : 0 < u) (hv : 0 < v)
    (hs : a*u^2 ≤ 1) (ht : a*v^2 ≤ 1) :
    |1/u - 1/v + a*(u-v)| + a*|u-v| = |1/u - 1/v| := by
  apply inv_product hu hv
  linarith only [hs,ht,mul_nonneg ha.le (sq_nonneg (u-v))]

theorem inv_pair_error (u v r t : ℝ) :
    abs (|1/r - 1/t| - |1/u-1/v+a*(u-v)|) ≤ |invError a u r| + |invError a v t| := by
  apply (abs_abs_sub_abs_le _ _).trans
  rw [show 1/r-1/t-(1/u-1/v+a*(u-v)) = invError a u r - invError a v t by
    unfold invError; ring]
  exact abs_sub _ _

/-- Finite-horizon estimate, keeping the nonnegative terminal distance. -/
theorem Tracked.prefix (hx : Tracked a B J z x K) (hy : Tracked a B J w y H)
    (ha : 0 < a) (m : ℕ) :
    abs (|1/x m - 1/y m| + a * (∑ i ∈ Finset.range m, |x i - y i|) -
        |1/z-1/w|) ≤ B*(z+w) := by
  have h (j : ℕ) :
      abs (|1/x j - 1/y j| + a * (∑ i ∈ Finset.range j, |x i - y i|) -
        |1/z-1/w|) ≤
      (|1/x 0 - 1/z| + ∑ n ∈ Finset.range j, |invError a (x n) (x (n+1))|) +
      (|1/y 0 - 1/w| + ∑ n ∈ Finset.range j, |invError a (y n) (y (n+1))|) := by
    induction j with
    | zero =>
      simp only [Finset.range_zero,Finset.sum_empty,mul_zero,add_zero]
      apply (abs_abs_sub_abs_le _ _).trans
      rw [show 1/x 0-1/y 0-(1/z-1/w) = 1/x 0-1/z-(1/y 0-1/w) by ring]
      exact abs_sub _ _
    | succ j ih =>
      rw [Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_succ]
      have hr := inv_separation ha (hx.positive j) (hy.positive j) (hx.small j) (hy.small j)
      have he := inv_pair_error (a := a) (x j) (y j) (x (j+1)) (y (j+1))
      apply abs_le.mpr
      obtain ⟨h₁,h₂⟩ := abs_le.mp ih
      obtain ⟨h₃,h₄⟩ := abs_le.mp he
      constructor <;> linarith only [h₁,h₂,h₃,h₄,hr]
  rw [mul_add]
  exact (h m).trans (add_le_add (hx.errors m) (hy.errors m))

/-- A nonvanishing reciprocal separation costs a divergent harmonic sum. -/
theorem no_positive_floor (ha : 0 < a) (hx : Leading a x) (hy : Leading a y)
    (hs : Summable (fun n => |x n-y n|)) {ε : ℝ} (hε : 0 < ε)
    (hf : ∀ n, ε ≤ |1/x n-1/y n|) : False := by
  have hl := (hx.cross hy ha).eventually_const_lt (show 1/(4*a) < 1/(2*a) from
    one_div_lt_one_div_of_lt (by positivity) (by linarith))
  apply Real.not_summable_one_div_natCast
  apply summable_le_tail (hs.mul_left (4*a/ε))
  filter_upwards [hl,hx.pos,hy.pos,eventually_gt_atTop (0:ℕ)] with n he h₁ h₂ hn
  have h₃ : ε*(x n*y n) ≤ |x n - y n| := by
    apply (mul_le_mul_of_nonneg_right (hf n) (mul_pos h₁ h₂).le).trans
    rw [← abs_of_pos (mul_pos h₁ h₂), ← abs_mul,
      show (1/x n-1/y n)*(x n*y n) = y n-x n by field_simp, abs_sub_comm]
  refine ⟨by positivity,?_⟩
  calc
    1/(n:ℝ) ≤ 4*a*(x n*y n) := by
      rw [div_le_iff₀ (by positivity : (0:ℝ) < n)]
      linarith only [(div_lt_iff₀ (by positivity : 0 < 4*a)).mp he]
    _ ≤ _ := by
      rw [div_mul_eq_mul_div,le_div_iff₀ hε]
      linarith only [mul_le_mul_of_nonneg_left h₃ ha.le]

theorem Tracked.comparison (hx : Tracked a B J z x K) (hy : Tracked a B J w y H) (ha : 0 < a) :
    Summable (fun n => |x n-y n|) ∧
    abs (a*(∑' n, |x n-y n|) - |1/z-1/w|) ≤ B*(z+w) ∧
    (∑' n, (K n + H n)) ≤ J*(z^2+w^2) := by
  have hm (m : ℕ) :
      ∑ i ∈ Finset.range m, |x i - y i| ≤ (|1/z-1/w| + B*(z+w))/a := by
    rw [le_div_iff₀ ha]
    linarith only [(abs_le.mp (hx.prefix hy ha m)).2,abs_nonneg (1/x m-1/y m)]
  have ht := summable_of_sum_range_le (fun i => abs_nonneg (x i-y i)) hm
  refine ⟨ht, abs_le.mpr ⟨?_,?_⟩, ?_⟩
  · by_contra! h
    have hh : 0 < |1/z-1/w| - B*(z+w) - a*(∑' n, |x n-y n|) := by linarith only [h]
    apply no_positive_floor ha hx.leading hy.leading ht hh
    intro n
    have hn := ht.sum_le_tsum (Finset.range n) (fun i _ => abs_nonneg _)
    linarith only [(abs_le.mp (hx.prefix hy ha n)).1, mul_le_mul_of_nonneg_left hn ha.le]
  · linarith only [(le_div_iff₀ ha).mp (ht.tsum_le_of_sum_range_le hm)]
  · rw [hx.activity.tsum_add hy.activity, mul_add]
    exact add_le_add hx.total hy.total

/-- The sign of the reciprocal difference can change any number of times. -/
theorem total_criterion {g f : ℕ → ℝ}
    (ha : 0 < a) (hg : Tendsto g atTop (𝓝 0)) (hf : Tendsto f atTop (𝓝 0))
    (X Y K₁ K₂ : ℕ → ℕ → ℝ)
    (hx : ∀ᶠ m in atTop, Tracked a B J (g m) (X m) (K₁ m))
    (hy : ∀ᶠ m in atTop, Tracked a B J (f m) (Y m) (K₂ m)) :
    Tendsto (fun m => ∑' n, |X m n-Y m n|) atTop (𝓝 0) ↔
      Tendsto (fun m => |1/g m-1/f m|) atTop (𝓝 0) := by
  let D := fun m => ∑' n, |X m n-Y m n|
  let P := fun m => |1/g m-1/f m|
  have hl : Tendsto (fun m => B*(g m+f m)) atTop (𝓝 0) := by
    simpa using (hg.add hf).const_mul B
  have he : Tendsto (fun m => a*D m - P m) atTop (𝓝 0) := by
    apply tendsto_zero_iff_norm_tendsto_zero.mpr
    refine squeeze_zero' (Eventually.of_forall (fun _ => norm_nonneg _)) ?_ hl
    filter_upwards [hx,hy] with m h1 h2
    rw [Real.norm_eq_abs]
    exact (h1.comparison h2 ha).2.1
  change Tendsto D atTop (𝓝 0) ↔ Tendsto P atTop (𝓝 0)
  constructor
  · intro h
    have ht := (h.const_mul a).sub he
    simpa using ht
  · intro h
    have ht := (he.add h).div_const a
    simpa [ha.ne'] using ht

/-- A full (10.58) comparison in common normed spaces, from the first
entry index, with no dependence on the length of the horizon. -/
theorem Tracked.responses {E G : Type*} [NormedAddCommGroup E] [NormedAddCommGroup G]
    {U V : ℕ → E} {S T : ℕ → G} {L : ℝ}
    (hx : Tracked a B J z x (fun n => ‖U n‖))
    (hy : Tracked a B J w y (fun n => ‖V n‖))
    (ha : 0 < a) (hL : 0 ≤ L)
    (hlip : ∀ n, ‖S n-T n‖ ≤ L*(|x n-y n| + ‖U n-V n‖)) :
    Summable (fun n => ‖S n-T n‖) ∧
      (∑' n, ‖S n-T n‖) ≤ L*((|1/z-1/w|+B*(z+w))/a+J*(z^2+w^2)) := by
  obtain ⟨hd,he,hk⟩ := hx.comparison hy ha
  have hs := hx.activity.add hy.activity
  have hm := (hd.add hs).mul_left L
  have hv (n : ℕ) : ‖S n-T n‖ ≤ L*(|x n-y n| + (‖U n‖+‖V n‖)) :=
    (hlip n).trans (mul_le_mul_of_nonneg_left (add_le_add le_rfl (norm_sub_le _ _)) hL)
  have ht := Summable.of_nonneg_of_le (fun i => norm_nonneg _) hv hm
  refine ⟨ht,(ht.tsum_le_tsum hv hm).trans ?_⟩
  rw [(hd.add hs).tsum_mul_left, hd.tsum_add hs]
  apply mul_le_mul_of_nonneg_left _ hL
  apply add_le_add _ hk
  rw [le_div_iff₀ ha]
  linarith only [(abs_le.mp he).2]

/-- In shrinking families with matched reciprocals the entire response sum
vanishes. Summability on the same tail is part of the conclusion. -/
theorem response_limit {E G : Type*} [NormedAddCommGroup E] [NormedAddCommGroup G]
    {U V : ℕ → ℕ → E} {S T : ℕ → ℕ → G} {X Y : ℕ → ℕ → ℝ} {L : ℝ} {g f : ℕ → ℝ}
    (ha : 0 < a) (hL : 0 ≤ L) (hg : Tendsto g atTop (𝓝 0)) (hf : Tendsto f atTop (𝓝 0))
    (hp : Tendsto (fun m => |1/g m-1/f m|) atTop (𝓝 0))
    (hx : ∀ᶠ m in atTop, Tracked a B J (g m) (X m) (fun n => ‖U m n‖))
    (hy : ∀ᶠ m in atTop, Tracked a B J (f m) (Y m) (fun n => ‖V m n‖))
    (hlip : ∀ᶠ m in atTop, ∀ n, ‖S m n-T m n‖ ≤
      L*(|X m n-Y m n| + ‖U m n-V m n‖)) :
    (∀ᶠ m in atTop, Summable (fun n => ‖S m n-T m n‖)) ∧
    Tendsto (fun m => ∑' n, ‖S m n-T m n‖) atTop (𝓝 0) := by
  have he := (((hp.add ((hg.add hf).const_mul B)).div_const a).add
    (((hg.pow 2).add (hf.pow 2)).const_mul J)).const_mul L
  simp only [show (0:ℝ)^2 = 0 by norm_num, zero_add, mul_zero, zero_div] at he
  constructor
  · filter_upwards [hx,hy,hlip] with m h₁ h₂ hl
    exact (h₁.responses h₂ ha hL hl).1
  · refine squeeze_zero' (Eventually.of_forall (fun _ => tsum_nonneg (fun _ => norm_nonneg _)))
      ?_ he
    filter_upwards [hx,hy,hlip] with m h₁ h₂ hl
    exact (h₁.responses h₂ ha hL hl).2

end FSComment
