import FSComment.Mixed
import FSComment.Correction

/-! # A single polynomial update with both kinds of positive orbits -/

noncomputable section
open Filter Topology Set
namespace FSComment

def branchMap (u k : ℝ) := u - u^3 - 3/4*k^2 + k^6
def fastK (n : ℕ) := (1/2:ℝ) ^ (n+1)
def fastX (n : ℕ) := fastK n ^ 2
def slowX := euler 1 (1/2)

theorem branch_bound {u k : ℝ} (hu : 0 ≤ u) (hk : 0 ≤ k) (h1 : k ≤ 1) :
    |branchMap u k - (u-u^3)| ≤ 2*(u^5 + u*k + k^2) := by
  have h := pow_le_pow_of_le_one hk h1 (by decide : 2 ≤ 6)
  unfold branchMap
  apply abs_le.2
  constructor <;> linarith [pow_nonneg hu 5, mul_nonneg hu hk, sq_nonneg k, pow_nonneg hk 6]

theorem fast_step (n : ℕ) :
    0 < fastK n ∧ fastK n ≤ 1/2 ∧ fastK (n+1) = 1/2 * fastK n ∧
      fastX (n+1) = branchMap (fastX n) (fastK n) ∧ fastX (n+1) = fastX n / 4 := by
  have he : fastK (n+1) = 1/2 * fastK n := by
    rw [fastK, fastK, pow_succ, mul_comm]
  refine ⟨by unfold fastK; positivity, ?_, he, ?_, ?_⟩
  · simpa only [pow_one, fastK, Nat.succ_eq_add_one, zero_add] using pow_le_pow_of_le_one
      (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num) (Nat.succ_le_succ (Nat.zero_le n))
  · unfold fastX branchMap
    rw [he]
    ring
  · unfold fastX
    rw [he]
    ring

theorem fast_summable : Summable fastX := by
  apply Geometric.summable
  exact ⟨1/4, by norm_num, by norm_num, Eventually.of_forall (fun n =>
    ⟨sq_nonneg _, by rw [(fast_step n).2.2.2.2]; linarith⟩)⟩

theorem fast_decrement : Decrement 1 fastX := by
  refine ⟨zero_lt_one, Eventually.of_forall fun n => ?_⟩
  obtain ⟨hp, hb, _, _, he⟩ := fast_step n
  have hx : 0 < fastX n := pow_pos hp _
  have hx1 : fastX n ≤ 1/4 := by
    unfold fastX
    nlinarith [pow_le_pow_left₀ hp.le hb 2]
  have hv : fastX n ^ 2 ≤ 3/4 := by nlinarith
  exact ⟨hx, by linarith [mul_le_mul_of_nonneg_right hv hx.le]⟩

theorem fast_mixed : Mixed 1 (1/2) 2 fastX fastK := by
  have ht : Tendsto fastK atTop (𝓝 0) :=
    (tendsto_add_atTop_iff_nat 1).2
      (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num))
  refine ⟨zero_lt_one, ⟨by norm_num, by norm_num⟩, by norm_num,
    fast_summable.tendsto_atTop_zero, ht, ?_⟩
  filter_upwards with n
  obtain ⟨hp,hb,hk,he,_⟩ := fast_step n
  have hx : 0 < fastX n := pow_pos hp _
  refine ⟨hx, hp.le, ?_, ?_⟩
  · rw [hk]
    exact le_add_of_nonneg_right (by positivity)
  · rw [residual, he, one_mul]
    exact branch_bound hx.le hp.le (by linarith)

theorem slow_fifth : Fifth 1 0 slowX := euler_fifth zero_lt_one (by norm_num) (by norm_num)

theorem slow_step (n : ℕ) : slowX (n+1) = branchMap (slowX n) 0 := by
  simp [slowX, euler, branchMap]

theorem slow_mixed : Mixed 1 (1/2) 2 slowX (fun _ => 0) := by
  refine ⟨zero_lt_one, ⟨by norm_num, by norm_num⟩, by norm_num, slow_fifth.2.2.1,
    tendsto_const_nhds, ?_⟩
  filter_upwards [slow_fifth.leading.pos] with n hn
  refine ⟨hn, le_rfl, by simp, ?_⟩
  rw [residual, slow_step, one_mul]
  exact branch_bound hn.le le_rfl zero_le_one

theorem separate_branches :
    (¬ Summable (fun n => |slowX n-fastX n|)) ∧
    (∀ A : ℝ, ¬ ∀ᶠ n in atTop, |slowX n-fastX n| ≤ A*(slowX n^2+fastX n^2)) ∧
    (∀ a > 0, ¬ Leading a fastX) := by
  have hns : ¬ Summable slowX := slow_fifth.leading.not_l1 zero_lt_one
  have hd : ¬ Summable (fun n => |slowX n-fastX n|) := by
    intro hs
    apply hns
    apply summable_le_tail (hs.add fast_summable)
    filter_upwards [slow_fifth.leading.pos] with n hn
    exact ⟨hn.le, by linarith [le_abs_self (slowX n-fastX n)]⟩
  exact ⟨hd, fun _ h => hd (mixed_repair slow_mixed fast_mixed h),
    fun _ ha hl => hl.not_l1 ha fast_summable⟩

/-- Two different positive orbits of the same map on the zero-activity
branch meet the comparison hypotheses. -/
theorem slow_shift :
    Mixed 1 (1/2) 2 (fun n => slowX (n+1)) (fun _ => 0) ∧
    (∀ᶠ n in atTop, 0 < |slowX n - slowX (n+1)| ∧
      |slowX n - slowX (n+1)| ≤ 1*(slowX n^2 + slowX (n+1)^2)) ∧
    Summable (fun n => |slowX n - slowX (n+1)|) := by
  have h := slow_mixed
  have hs : Mixed 1 (1/2) 2 (fun n => slowX (n+1)) (fun _ => 0) := by
    refine ⟨h.coeff, h.contraction, h.bound, (tendsto_add_atTop_iff_nat 1).2 h.zero,
      tendsto_const_nhds, ?_⟩
    filter_upwards [(tendsto_add_atTop_nat 1).eventually h.bounds] with i hi using hi
  have he : ∀ᶠ n in atTop, 0 < |slowX n - slowX (n+1)| ∧
      |slowX n - slowX (n+1)| ≤ 1*(slowX n^2 + slowX (n+1)^2) := by
    filter_upwards [slow_fifth.leading.pos, h.zero.eventually_le_const zero_lt_one] with n hp h1
    have ht : slowX n - slowX (n+1) = slowX n ^ 3 := by
      rw [slow_step, branchMap]; ring
    rw [ht, abs_of_pos (pow_pos hp 3), one_mul]
    exact ⟨pow_pos hp _, (pow_le_pow_of_le_one hp.le h1 (by decide : 2 ≤ 3)).trans
      (le_add_of_nonneg_right (sq_nonneg _))⟩
  exact ⟨hs, he, mixed_repair h hs (he.mono fun _ hn => hn.2)⟩

end FSComment
