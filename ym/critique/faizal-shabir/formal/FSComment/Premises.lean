import FSComment.Branches
import FSComment.Comparison

/-!
# The stronger conclusions in Hypothesis 1, if granted

The numerical hypotheses below assert bounded inverse-square offsets at one
common slope. Neither a step estimate for the offsets nor a power-series
expansion of the map is required. The two activities need only be summable.
-/
noncomputable section
open Filter Topology
namespace FSComment

variable {a C D q : ℝ} {x y : ℕ → ℝ}

def Offset (a C : ℝ) (x : ℕ → ℝ) : Prop :=
  0 ≤ C ∧ ∀ᶠ n in atTop, 0 < x n ∧ |invSq (x n) - 2*a*n| ≤ C

theorem offset_witness (ha : 0 < a) (hD : 0 < D) : Offset a D (sample a D) := by
  refine ⟨hD.le, Eventually.of_forall fun n => ⟨sample_pos ha hD n, ?_⟩⟩
  rw [invSq, sample_sq ha hD, one_div_one_div, add_sub_cancel_right, abs_of_pos hD]

theorem Offset.bound (ha : 0 < a) (hx : Offset a C x) :
    ∀ᶠ n in atTop, x n ≤ sample (a/2) 1 n := by
  have hInf := (tendsto_natCast_atTop_atTop (R := ℝ)).const_mul_atTop ha
  filter_upwards [hx.2, hInf.eventually (eventually_ge_atTop (1+C))] with n hn h
  have hs := sample_pos (half_pos ha) zero_lt_one n
  have lo : 1 + 2*(a/2)*n ≤ invSq (x n) := by
    linarith [(abs_le.1 hn.2).1]
  have hp := hn.1
  have hsq : x n ^ 2 ≤ sample (a/2) 1 n ^ 2 := by
    rw [sample_sq (half_pos ha) zero_lt_one, le_div_iff₀ (by positivity)]
    rw [invSq,le_div_iff₀ (by positivity)] at lo
    rwa [mul_comm]
  nlinarith [hn.1]

theorem offset_point {u v w : ℝ} (hu : 0 < u) (hv : 0 < v)
    (huw : u ≤ w) (hvw : v ≤ w) (h : |invSq u - invSq v| ≤ C) :
    |u-v| ≤ C*w^3 := by
  have h₀ := (abs_nonneg _).trans h
  have hw := hu.trans_le huw
  have e : (invSq u - invSq v)*(u^2*v^2) = (v-u)*(u+v) := by
    unfold invSq
    field_simp
    ring
  have h₁ := congrArg abs e
  rw [abs_mul,abs_of_nonneg (show 0 ≤ u^2*v^2 by positivity),
    abs_mul,abs_of_pos (add_pos hu hv),abs_sub_comm v u] at h₁
  rw [← mul_le_mul_iff_left₀ (add_pos hu hv), ← h₁, mul_assoc]
  apply mul_le_mul h _ (by positivity) h₀
  calc
    u^2*v^2 = u^2*v*v := by ring
    _ ≤ w^2*w*(u+v) := mul_le_mul
      (mul_le_mul (pow_le_pow_left₀ hu.le huw 2) hvw hv.le (by positivity))
      (by linarith) hv.le (by positivity)
    _ = w^3*(u+v) := by ring

theorem offset_difference (ha : 0 < a) (hx : Offset a C x) (hy : Offset a D y) :
    Summable (fun n => |x n-y n|) := by
  apply summable_le_tail
    (((sample_fifth (half_pos ha) zero_lt_one).decrement.cubes).mul_left (C+D))
  filter_upwards [hx.2,hy.2,hx.bound ha,hy.bound ha] with n hn hm hu hv
  refine ⟨abs_nonneg _,offset_point hn.1 hm.1 hu hv ?_⟩
  rw [abs_le]
  constructor <;> linarith [(abs_le.1 hn.2).1,(abs_le.1 hn.2).2,
    (abs_le.1 hm.2).1,(abs_le.1 hm.2).2]

theorem offset_repair {E F : Type*} [NormedAddCommGroup E] [NormedAddCommGroup F]
    {U V : ℕ → E} {S T : ℕ → F} {L : ℝ}
    (ha : 0 < a) (hx : Offset a C x) (hy : Offset a D y)
    (hu : Summable (fun n => ‖U n‖)) (hv : Summable (fun n => ‖V n‖))
    (hL : 0 ≤ L) (ht : ∀ᶠ n in atTop, ‖S n-T n‖ ≤ L*(|x n-y n| + ‖U n-V n‖)) :
    Summable (fun n => ‖S n-T n‖) ∧
      Tendsto (fun k => ∑' j, ‖S (j+k)-T (j+k)‖) atTop (𝓝 0) := by
  refine ⟨?_, tendsto_sum_nat_add (fun j => ‖S j - T j‖)⟩
  apply summable_le_tail (((offset_difference ha hx hy).add (hu.add hv)).mul_left L)
  filter_upwards [ht] with n hn
  exact ⟨norm_nonneg _, hn.trans (mul_le_mul_of_nonneg_left
    (add_le_add_right (norm_sub_le _ _) _) hL)⟩

theorem exponential_sum {K : ℕ → ℝ} (hq : 0 ≤ q) (hq' : q < 1)
    (h : ∀ᶠ n in atTop, 0 ≤ K n ∧ K n ≤ C*q^n) : Summable K :=
  summable_le_tail ((summable_geometric_of_lt_one hq hq').mul_left C) h

/-- The fast polynomial example is deliberately an orbit-level test. -/
theorem branch_at_zero {k : ℝ} (hk : 0 < k) (hk' : k ≤ 1/2) : branchMap 0 k < 0 := by
  have h : k^4 < 3/4 := (pow_le_pow_left₀ hk.le hk' 4).trans_lt (by norm_num)
  unfold branchMap
  nlinarith [mul_lt_mul_of_pos_right h (pow_pos hk 2)]

end FSComment
