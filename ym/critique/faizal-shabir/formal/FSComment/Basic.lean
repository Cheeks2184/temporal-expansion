import Mathlib.Analysis.PSeries
import Mathlib.Analysis.Asymptotics.SpecificAsymptotics
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.NormNum
/-!
# Common conventions for the scalar estimates in §10.2

All conclusions insensitive to finite prefixes are formulated on tails.  In
particular no asymptotic formula is evaluated by dividing by the index zero.
-/

open Filter Topology Set
namespace FSComment

/-- The four-dimensional coefficient printed in (10.57) and Theorem 10.7. -/
noncomputable def beta (N : ℕ) : ℝ := 11 * N / (48 * Real.pi ^ 2)

theorem beta_pos {N : ℕ} (hN : 2 ≤ N) : 0 < beta N := by
  have : 0 < N := by omega
  unfold beta
  positivity

/-- The one-sided tail estimate in (10.55). -/
def Decrement (c : ℝ) (x : ℕ → ℝ) : Prop :=
  0 < c ∧ ∀ᶠ n in atTop, 0 < x n ∧ x (n+1) ≤ x n - c * x n ^ 3

/-- (10.63) with coefficient a, or (10.74) with a = β₀ log b. -/
def Leading (a : ℝ) (x : ℕ → ℝ) : Prop :=
  Tendsto (fun n : ℕ => x n * Real.sqrt (2 * a * n)) atTop (𝓝 1)

/-- A comparison by an eventually nonnegative real majorant. -/
theorem summable_le_tail {f g : ℕ → ℝ} (hg : Summable g)
    (hle : ∀ᶠ i in atTop, 0 ≤ f i ∧ f i ≤ g i) : Summable f := by
  obtain ⟨k, hk⟩ := eventually_atTop.1 hle
  have H (i : ℕ) := hk (i + k) (Nat.le_add_left _ _)
  exact (summable_nat_add_iff k).1
    (Summable.of_nonneg_of_le (fun i => (H i).1) (fun i => (H i).2)
      ((summable_nat_add_iff k).2 hg))

/-- A summable budget and a nonnegative reserve pay a nonnegative cost. -/
theorem summable_cost {f r p : ℕ → ℝ} (hr : Summable r)
    (h : ∀ᶠ i in atTop, 0 ≤ f i ∧ 0 ≤ p i ∧ 0 ≤ r i ∧
      f i ≤ p i - p (i + 1) + r i) : Summable f := by
  obtain ⟨k, hk⟩ := eventually_atTop.1 h
  have H (i : ℕ) := hk (i + k) (Nat.le_add_left _ _)
  have hs := (summable_nat_add_iff k).2 hr
  apply (summable_nat_add_iff k).1
  apply summable_of_sum_range_le (c := p k + ∑' i, r (i + k)) (fun i => (H i).1)
  intro n
  calc
    _ ≤ ∑ i ∈ Finset.range n, (p (i+k) - p (i+1+k) + r (i+k)) := by
      apply Finset.sum_le_sum
      intro i _
      simpa only [show i+1+k = i+k+1 by omega] using (H i).2.2.2
    _ = p k - p (n+k) + ∑ i ∈ Finset.range n, r (i+k) := by
      rw [Finset.sum_add_distrib, Finset.sum_range_sub' (fun i => p (i+k)), zero_add]
    _ ≤ _ := add_le_add (sub_le_self _ (H n).2.1)
      (hs.sum_le_tsum _ (fun i _ => (H i).2.2.1))

theorem Decrement.cubes {c : ℝ} {x : ℕ → ℝ} (h : Decrement c x) :
    Summable (fun n => x n ^ 3) := by
  have hc := h.1
  apply summable_cost (p := fun i => x i / c) (r := fun _ => 0) summable_zero
  filter_upwards [h.2] with n hn
  refine ⟨pow_nonneg hn.1.le _, div_nonneg hn.1.le hc.le, le_rfl, ?_⟩
  rw [add_zero, ← sub_div, le_div_iff₀ hc]
  linarith [hn.2]

theorem Decrement.zero {c : ℝ} {x : ℕ → ℝ} (h : Decrement c x) :
    Tendsto x atTop (𝓝 0) := by
  refine tendsto_order.2 ⟨fun a ha => h.2.mono (fun i hi => ha.trans hi.1), ?_⟩
  intro b hb
  filter_upwards [h.cubes.tendsto_atTop_zero.eventually (gt_mem_nhds
    (show 0 < b ^ 3 by positivity))] with n hn
  exact lt_of_not_ge fun hbn => (not_le.mpr hn) (pow_le_pow_left₀ hb.le hbn 3)

end FSComment
