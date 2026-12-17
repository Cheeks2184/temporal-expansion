import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.Normed.Ring.InfiniteSum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open Real
open scoped ComplexConjugate InnerProductSpace
set_option autoImplicit false

/-!
The spectral interpolation in equation (3) of proofs/log-period.md.
The two entrywise budgets are explicit hypotheses. The second comes from
the Gram matrix, since testing its synthesis operator on one Hilbert-Schmidt
coordinate bounds the norm squared of that row. No lower spectral bound,
ground state approximation or uniformly finite rank is imposed.
-/

namespace MassGap

private theorem row_sum {ι : Type*} [Fintype ι] (R : ι → ι → ℝ) (a : ι → ℝ)
    {g : ℝ} (hR : ∀ i j, 0 ≤ R i j) (hsymm : ∀ i j, R i j = R j i)
    (hrow : ∀ i, ∑ j, R i j ≤ g) :
    ∑ i, ∑ j, a i * (a j * R i j) ≤ (∑ i, a i ^ 2) * g := by
  have hfirst : ∑ i, ∑ j, a i ^ 2 * R i j ≤ (∑ i, a i ^ 2) * g := by
    rw [Finset.sum_mul]
    refine Finset.sum_le_sum fun i _ => ?_
    rw [← Finset.mul_sum]
    exact mul_le_mul_of_nonneg_left (hrow i) (sq_nonneg _)
  have hsecond : ∑ i, ∑ j, a j ^ 2 * R i j ≤ (∑ i, a i ^ 2) * g := by
    rw [Finset.sum_comm]
    convert hfirst using 1
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [hsymm]
  have hle : 2 * (∑ i, ∑ j, a i * (a j * R i j)) ≤
      (∑ i, ∑ j, a i ^ 2 * R i j) + ∑ i, ∑ j, a j ^ 2 * R i j := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun i _ => ?_
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun j _ => ?_
    nlinarith only [mul_nonneg (sq_nonneg (a i - a j)) (hR i j)]
  linarith only [hle, hfirst, hsecond]

/-- A single Hilbert coordinate obeys the absolute Gram row budget,
even when the translated probes are not linearly independent. -/
theorem gram_coordinate {ι E : Type*} [Fintype ι] [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] (v : ι → E) (e : E) (he : ‖e‖ = 1)
    {g : ℝ} (hg : 0 ≤ g) (hrow : ∀ i, ∑ j, ‖⟪v i, v j⟫_ℂ‖ ≤ g) :
    ∑ i, ‖⟪v i, e⟫_ℂ‖ ^ 2 ≤ g := by
  let c := fun i => ⟪v i, e⟫_ℂ
  let u := ∑ i, c i • v i
  let s := ∑ i, ‖c i‖ ^ 2
  have hs : 0 ≤ s := Finset.sum_nonneg fun _ _ => sq_nonneg _
  have hpair : ‖⟪u, e⟫_ℂ‖ = s := by
    have hinner : ⟪u, e⟫_ℂ = (s : ℂ) := by
      dsimp [u, s, c]
      rw [sum_inner, Complex.ofReal_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [inner_smul_left, mul_comm, Complex.mul_conj', Complex.ofReal_pow]
    rw [hinner, Complex.norm_real, Real.norm_of_nonneg hs]
  have hbound : ‖u‖ ^ 2 ≤ s * g := by
    calc
      _ = ‖⟪u, u⟫_ℂ‖ := by
        rw [inner_self_eq_norm_sq_to_K, norm_pow, RCLike.norm_ofReal,
          abs_of_nonneg (norm_nonneg _)]
      _ ≤ ∑ i, ∑ j, ‖c i‖ * (‖c j‖ * ‖⟪v i, v j⟫_ℂ‖) := by
        dsimp only [u]
        rw [sum_inner]
        refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun i _ => ?_)
        rw [inner_sum]
        refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun j _ => ?_)
        rw [inner_smul_left, inner_smul_right, norm_mul, norm_mul, RCLike.norm_conj]
      _ ≤ s * g := row_sum (fun i j => ‖⟪v i, v j⟫_ℂ‖) (fun i => ‖c i‖)
        (fun _ _ => norm_nonneg _) (fun i j => norm_inner_symm _ _) hrow
  have hsu : s ≤ ‖u‖ := by
    simpa only [he, mul_one, hpair] using norm_inner_le_norm (𝕜 := ℂ) u e
  change s ≤ g
  rcases hs.eq_or_lt with hzero | hpos
  · exact hzero.symm.trans_le hg
  · apply (mul_le_mul_iff_right₀ hpos).mp
    rw [← sq]
    exact (pow_le_pow_left₀ hs hsu 2).trans hbound


/-- Interpolate without dividing by a transfer eigenvalue. This includes
zero eigenvalues, as well as a vanishing observed coefficient. -/
theorem thermal_entry {x y d r g b W δ : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hd : 0 ≤ d) (hb : 0 ≤ b) (hw : 0 ≤ W)
    (hδ : 0 ≤ δ) (hδ' : δ ≤ 1) (hcut : W * δ = 2 * b)
    (hraw : d ≤ r) (hgram : y ^ W * d ≤ g) :
    x ^ b * y ^ (W - b) * d ≤
      (g ^ (1 - δ) * r ^ δ) * (x ^ b * y ^ b) := by
  have h1 : 0 ≤ 1 - δ := sub_nonneg.mpr hδ'
  have ht : W - b = W * (1 - δ) + b := by nlinarith
  have hn : 0 ≤ y ^ W * d := mul_nonneg (Real.rpow_nonneg hy _) hd
  calc
    _ = ((y ^ W * d) ^ (1 - δ) * d ^ δ) * (x ^ b * y ^ b) := by
        rw [ht, Real.rpow_add_of_nonneg hy (mul_nonneg hw h1) hb,
          Real.rpow_mul hy, Real.mul_rpow (Real.rpow_nonneg hy _) hd]
        conv_rhs =>
          rw [mul_assoc ((y ^ W) ^ (1 - δ)), ← Real.rpow_add_of_nonneg hd h1 hδ,
            sub_add_cancel, Real.rpow_one]
        ring
    _ ≤ _ := by
        have hleft := Real.rpow_le_rpow hn hgram h1
        have hright := Real.rpow_le_rpow hd hraw hδ
        exact mul_le_mul_of_nonneg_right
          (mul_le_mul hleft hright (Real.rpow_nonneg hd _) (Real.rpow_nonneg (hn.trans hgram) _))
          (mul_nonneg (Real.rpow_nonneg hx _) (Real.rpow_nonneg hy _))

/-- For eigenvalues t and nonnegative squared matrix-element sums D, two
one-sided bounds control the thermal pair sum. The input trace is summable
at the comparison period b. Summability of the output is a conclusion. -/
theorem thermal_pair_bound {ι : Type*} (t : ι → ℝ) (D : ι → ι → ℝ)
    {r g b W δ : ℝ} (ht : ∀ i, 0 ≤ t i) (hd : ∀ i j, 0 ≤ D i j)
    (hb : 0 ≤ b) (hw : 0 ≤ W) (hδ : 0 ≤ δ) (hδ' : δ ≤ 1)
    (hcut : W * δ = 2 * b) (hraw : ∀ i j, D i j ≤ r)
    (hgram : ∀ i j, t j ^ W * D i j ≤ g)
    (hz : Summable (fun i => t i ^ b)) :
    Summable (fun z : ι × ι => t z.1 ^ b * t z.2 ^ (W - b) * D z.1 z.2) ∧
    ∑' z : ι × ι, t z.1 ^ b * t z.2 ^ (W - b) * D z.1 z.2 ≤
      (g ^ (1 - δ) * r ^ δ) * (∑' i, t i ^ b) ^ 2 := by
  let f := fun i => t i ^ b
  have hf : 0 ≤ f := fun i => Real.rpow_nonneg (ht i) _
  have hnorm : Summable (fun i => ‖f i‖) := by
    convert hz using 1
    funext i
    exact Real.norm_of_nonneg (hf i)
  have hupper := (hz.mul_of_nonneg hz hf hf).mul_left (g ^ (1 - δ) * r ^ δ)
  have hle := fun z : ι × ι => thermal_entry (ht z.1) (ht z.2) (hd z.1 z.2)
    hb hw hδ hδ' hcut (hraw z.1 z.2) (hgram z.1 z.2)
  have hs := Summable.of_nonneg_of_le
    (fun z : ι × ι => mul_nonneg
      (mul_nonneg (Real.rpow_nonneg (ht z.1) _) (Real.rpow_nonneg (ht z.2) _))
      (hd z.1 z.2)) hle hupper
  refine ⟨hs, ?_⟩
  rw [sq, tsum_mul_tsum_of_summable_norm (f := f) (g := f) hnorm hnorm, ← tsum_mul_left]
  exact hs.tsum_le_tsum hle hupper


/-- The trace estimate in the form used with a packed family. Vectors v
carry the average over labels, and the transfer weight at the long period.
The data that must be supplied by the path integral are the coordinate
identity, the raw budget, the row bound and one summable short trace. -/
theorem packed_trace {ι κ E : Type*} [Fintype κ] [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] (v : κ → E) (e : ι → ι → E) (t : ι → ℝ)
    (D : ι → ι → ℝ) {r g b W δ : ℝ}
    (he : ∀ i j, ‖e i j‖ = 1) (ht : ∀ i, 0 ≤ t i) (hd : ∀ i j, 0 ≤ D i j)
    (hb : 0 ≤ b) (hw : 0 ≤ W) (hδ : 0 ≤ δ) (hδ' : δ ≤ 1)
    (hcut : W * δ = 2 * b) (hraw : ∀ i j, D i j ≤ r) (hg : 0 ≤ g)
    (hrow : ∀ k, ∑ l, ‖⟪v k, v l⟫_ℂ‖ ≤ g)
    (hcoord : ∀ i j, t j ^ W * D i j = ∑ k, ‖⟪v k, e i j⟫_ℂ‖ ^ 2)
    (hz : Summable (fun i => t i ^ b)) :
    Summable (fun z : ι × ι => t z.1 ^ b * t z.2 ^ (W - b) * D z.1 z.2) ∧
    ∑' z : ι × ι, t z.1 ^ b * t z.2 ^ (W - b) * D z.1 z.2 ≤
      (g ^ (1 - δ) * r ^ δ) * (∑' i, t i ^ b) ^ 2 := by
  apply thermal_pair_bound t D ht hd hb hw hδ hδ' hcut hraw _ hz
  intro i j
  rw [hcoord]
  exact gram_coordinate v (e i j) (he i j) hg hrow

end MassGap
