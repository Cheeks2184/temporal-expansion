import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
The geometry step in the asymmetric energy-hole argument.  This file does
not assume the desired strip is free of spectrum.  It proves that every
hyperboloid admissible for the original open coincidence region misses a
complex neighborhood of that strip.  The theorem on analytic completion
of tubes and the translation Ward identity are separate, analytic inputs.
-/

namespace MassGap

variable {V : Type*} [NormedAddCommGroup V]

/-- The two sheets enclose the open region between a backward light cone
and a positive constant energy threshold. The parameters are real, with spatial vectors
in a normed space. For physical use take Euclidean three-space. -/
def Encloses (P m : ℝ) (p : V) (a M : ℝ) (u : V) : Prop :=
  ∀ k : V, ∀ t : ℝ, P - ‖k - p‖ < t → t < m →
    (t - a)^2 - ‖k - u‖^2 < M^2

/-- A lower sheet cannot enter through the bottom boundary. -/
theorem lower_sheet {P m a M : ℝ} {p u : V}
    (hm : P < m) (h : Encloses P m p a M u) (k : V) :
    a - Real.sqrt (M^2 + ‖k - u‖^2) ≤ P - ‖k - p‖ := by
  by_contra! hb
  have he : P - ‖k - p‖ < m := by linarith [norm_nonneg (k - p)]
  let z := min (a - Real.sqrt (M^2 + ‖k - u‖^2)) m
  have hz : P - ‖k - p‖ < z := lt_min hb he
  let t := (P - ‖k - p‖ + z) / 2
  have ht : t < z := by dsimp [t]; linarith
  have h₁ : t < a - Real.sqrt (M^2 + ‖k - u‖^2) := ht.trans_le (min_le_left _ _)
  have h₂ := h k t (by dsimp [t]; linarith) (ht.trans_le (min_le_right _ _))
  have h₃ := Real.sq_sqrt (show 0 ≤ M^2 + ‖k - u‖^2 by positivity)
  nlinarith [Real.sqrt_nonneg (M^2 + ‖k - u‖^2)]

variable [NormedSpace ℝ V]

/-- A ray with large distance to p always exists. The two choices avoid
any division by the distance between p and u. -/
private theorem far_point (p u e : V) (he : ‖e‖ = 1) (r : ℝ) (hr : 0 ≤ r) :
    ∃ k : V, ‖k - u‖ = r ∧ r ≤ ‖k - p‖ := by
  let w := r • e
  have hw : ‖w‖ = r := by simp [w, norm_smul, Real.norm_eq_abs, abs_of_nonneg hr, he]
  have htwo : 2 * r ≤ ‖u + w - p‖ + ‖u - w - p‖ := by
    have h := norm_sub_le (u + w - p) (u - w - p)
    rw [show u + w - p - (u - w - p) = w + w by abel, ← two_smul ℝ w,
      norm_smul, Real.norm_eq_abs, abs_of_pos (by norm_num : (0:ℝ) < 2), hw] at h
    exact h
  by_cases h : r ≤ ‖u + w - p‖
  · exact ⟨u + w, by simpa using hw, h⟩
  · refine ⟨u - w, ?_, by linarith⟩
    rw [show u - w - u = -w by abel, norm_neg, hw]

/-- The time center is bounded by the tip of the backward cone. -/
theorem center_le {P m a M : ℝ} {p u : V} (e : V) (he : ‖e‖ = 1)
    (hm : P < m) (h : Encloses P m p a M u) : a ≤ P := by
  by_contra! ha
  let r := M^2 / (a-P)
  have hr : 0 ≤ r := div_nonneg (sq_nonneg _) (by linarith)
  obtain ⟨k, hu, hp⟩ := far_point p u e he r hr
  have ht := lower_sheet hm h k
  rw [hu] at ht
  have hs : a - P + r ≤ Real.sqrt (M^2 + r^2) := by linarith
  have hsq := pow_le_pow_left₀ (show 0 ≤ a - P + r by linarith) hs 2
  rw [Real.sq_sqrt (by positivity)] at hsq
  have eq : r * (a-P) = M^2 := div_mul_cancel₀ _ (by linarith)
  nlinarith [sq_pos_of_pos (sub_pos.mpr ha), sq_nonneg M]

omit [NormedSpace ℝ V] in
/-- At the spatial center, the upper sheet is at least the threshold. -/
theorem upper_center {P m a M : ℝ} {p u : V}
    (hm : P < m) (h : Encloses P m p a M u) : m ≤ a + |M| := by
  by_contra! hb
  let t := (max (a + |M|) P + m) / 2
  have ht : max (a + |M|) P < t := by
    dsimp [t]
    linarith [max_lt hb hm]
  have ht' : t < m := by
    dsimp [t]
    linarith [max_lt hb hm]
  have h₁ := (le_max_right (a + |M|) P).trans_lt ht
  have h₂ := h u t (by linarith [norm_nonneg (u - p)]) ht'
  have h₃ := (le_max_left (a + |M|) P).trans_lt ht
  rw [sub_self, norm_zero] at h₂
  nlinarith [sq_abs M, abs_nonneg M]

/-- Real part of the complex mass-shell equation cannot hold in this open
tube around the middle of the gap. Here x,t are the real spatial and
temporal parts, y,s are their imaginary parts. -/
theorem misses_complex_strip {P m a M t s : ℝ} {p u x y : V}
    (e : V) (he : ‖e‖ = 1) (hP : 0 ≤ P) (hm : 2*P < m)
    (h : Encloses P m p a M u) (ht : |t| + ‖y‖ < m - 2*P) :
    (t - a)^2 - s^2 - ‖x - u‖^2 + ‖y‖^2 < M^2 := by
  have hpm : P < m := by linarith
  have hc := center_le e he hpm h
  have hu := upper_center hpm h
  have hab : |t - a| < |M| - ‖y‖ := by
    rw [abs_lt]
    constructor <;> linarith [le_abs_self t, neg_le_abs t]
  have hs := pow_lt_pow_left₀
    (show |t - a| + ‖y‖ < |M| by linarith)
    (by positivity) (by decide : (2:ℕ) ≠ 0)
  nlinarith [sq_abs M, sq_abs (t-a), mul_nonneg (abs_nonneg (t-a)) (norm_nonneg y),
    sq_nonneg s, sq_nonneg ‖x-u‖]

end MassGap
