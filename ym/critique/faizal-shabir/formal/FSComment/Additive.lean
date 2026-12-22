import FSComment.Premises
import Mathlib.Analysis.Analytic.Constructions

/-!
# Tests of the additive estimates with analytic maps

All maps here are real analytic on the entire plane. They model numerical
inequalities alone. In particular neither a polymer representation nor
admissibility for a particular blocking transformation is asserted.
-/
noncomputable section
open Filter Topology
namespace FSComment

variable {a q z : ℝ}

/-- This map has mixed error a*x*k and a whole curve of fixed points. -/
def feedback (a : ℝ) (p : ℝ × ℝ) : ℝ × ℝ :=
  (p.1-a*p.1^3+a*p.1*p.2, p.1^2)

theorem feedback_analytic (a : ℝ) (p : ℝ × ℝ) : AnalyticAt ℝ (feedback a) p := by
  have hx : AnalyticAt ℝ (fun p : ℝ × ℝ => p.1) p := analyticAt_fst
  have hk : AnalyticAt ℝ (fun p : ℝ × ℝ => p.2) p := analyticAt_snd
  have hc : AnalyticAt ℝ (fun _ : ℝ × ℝ => a) p := analyticAt_const
  exact ((hx.sub (hc.mul (hx.pow 3))).add ((hc.mul hx).mul hk)).prod (hx.pow 2)

theorem feedback_bounds (ha : 0 < a) (hq : 0 ≤ q) (x k : ℝ) :
    |(feedback a (x,k)).2| ≤ q*|k|+x^2 ∧
    |(feedback a (x,k)).1-(x-a*x^3)| ≤ a*(|x|^5+|x| *|k|+|k|^2) := by
  simp only [feedback, abs_of_nonneg (sq_nonneg x), add_sub_cancel_left, abs_mul, abs_of_pos ha]
  constructor
  · exact le_add_of_nonneg_left (by positivity)
  · rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left (by linarith [pow_nonneg (abs_nonneg x) 5, sq_nonneg |k|]) ha.le

theorem feedback_fixed (ha : 0 < a) (hz : 0 < z) :
    feedback a (z,z^2) = (z,z^2) ∧
    |z| *(1-a/2*z^2) < |(feedback a (z,z^2)).1| := by
  have he : feedback a (z,z^2) = (z,z^2) := by simp [feedback]; ring
  rw [he,abs_of_pos hz]
  exact ⟨rfl,by nlinarith [mul_pos ha (pow_pos hz 3)]⟩

/-- The scalar Euler update ignores the second coordinate. Both maps
can start at the very same point (z,0), as opposed to only matching z. -/
def sourceMap (a d : ℝ) (p : ℝ × ℝ) : ℝ × ℝ :=
  (p.1-a*p.1^3, d*(p.1-a*p.1^3)^2)

theorem source_analytic (a d : ℝ) (p : ℝ × ℝ) : AnalyticAt ℝ (sourceMap a d) p := by
  have hx : AnalyticAt ℝ (fun p : ℝ × ℝ => p.1) p := analyticAt_fst
  have hu := hx.sub ((analyticAt_const (v := a)).mul (hx.pow 3))
  exact hu.prod ((analyticAt_const (v := d)).mul (hu.pow 2))

theorem source_bound {x k d : ℝ} (ha : 0 < a) (hq : 0 ≤ q)
    (h : a*x^2 ≤ 1/2) (hd : |d| ≤ 1) :
    |(sourceMap a d (x,k)).1| ≤ |x| *(1-a/2*x^2) ∧
    |(sourceMap a d (x,k)).2| ≤ q*|k|+x^2 := by
  have h₀ := mul_nonneg ha.le (sq_nonneg x)
  have he : |x-a*x^3| = |x| *(1-a*x^2) := by
    rw [show x-a*x^3=x*(1-a*x^2) by ring,abs_mul, abs_of_nonneg (by linarith : 0 ≤ 1-a*x^2)]
  have hh : |x-a*x^3| ≤ |x| := by
    rw [he]
    exact mul_le_of_le_one_right (abs_nonneg _) (by linarith)
  simp only [sourceMap,abs_mul,abs_pow]
  constructor
  · rw [he]
    exact mul_le_mul_of_nonneg_left (by linarith) (abs_nonneg _)
  · apply le_add_of_nonneg_of_le (by positivity)
    simpa only [one_mul, sq_abs] using mul_le_mul hd (pow_le_pow_left₀ (abs_nonneg _) hh 2)
      (sq_nonneg _) zero_le_one

def generated (a z : ℝ) : ℕ → ℝ
  | 0 => 0
  | n+1 => euler a z (n+1)^2

theorem source_orbit (a z : ℝ) (n : ℕ) :
    let x := euler a z
    let k := generated a z
    (x 0,k 0) = (z,0) ∧
    sourceMap a 0 (x n,0) = (x (n+1),0) ∧
    sourceMap a 1 (x n,k n) = (x (n+1),k (n+1)) := by
  simp [sourceMap,generated,euler]

theorem source_failure (ha : 0 < a) (hz : 0 < z) (h : a*z^2 ≤ 1/2)
    (hq : 0 ≤ q) (hq' : q < 1) :
    let x := euler a z
    let k := generated a z
    ComparisonData a q x x k ∧ ¬ Summable k ∧
    ∀ j, Tendsto (fun m => ∑ i ∈ Finset.range m,
      |readout (x (i+j)) (k (i+j)) - readout (x (i+j)) 0|) atTop atTop := by
  intro x k
  have hf := euler_fifth ha hz h
  have hl : Leading a x := hf.leading
  have hd := left_control ha hf.decrement
  have he : ∀ᶠ n in atTop, k n = x n ^ 2 := by
    filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
    cases n with
    | zero => omega
    | succ => rfl
  have hnn (n : ℕ) : 0 ≤ k n := by cases n <;> simp [k,generated,sq_nonneg]
  have hnk : ¬ Summable k := fun hk => hl.not_summable ha (hk.congr_atTop he)
  have hb (n : ℕ) : |k (n+1)| ≤ q * |k n| + x n ^ 2 := by
    have hh := (source_bound (x := x n) (k := k n) (d := 1) ha hq
      (euler_small ha hz h n).2 (by simp)).2
    rw [(source_orbit a z n).2.2] at hh
    exact hh
  refine ⟨⟨ha,⟨hq,hq'⟩,hl,hl,hd,hd,?_,?_,hb,?_, fun _ => readout_lip ..⟩,hnk,?_⟩
  · simpa using ((hl.zero ha).pow 2).congr' (he.mono fun _ e => e.symm)
  · intro n
    rw [sub_self,abs_zero]
    positivity
  · intro n
    rw [sub_zero,sub_zero]
    linarith [hb n,sq_nonneg (x n)]
  · intro j
    simp only [readout,add_zero,add_sub_cancel_left,abs_of_nonneg (hnn _)]
    exact (not_summable_iff_tendsto_nat_atTop_of_nonneg (fun n => hnn (n+j))).1
      (fun hj => hnk ((summable_nat_add_iff j).1 hj))

end FSComment
