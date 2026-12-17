import MassGap.Retained
import Mathlib.Analysis.InnerProductSpace.Basic

open Filter Set
open scoped InnerProductSpace Topology
set_option autoImplicit false

/-!
The operator step of the retained-band argument. A dense family has
approximants in the retained space at unbounded times. No spectral
projection or spectral gap of the transfer is assumed in this lemma.
-/
namespace MassGap

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- Norms along a symmetric transfer orbit are logarithmically convex.
This works also at zeros and for nonpositive symmetric operators. -/
theorem orbit_convex (T : E →L[ℂ] E)
    (hs : ∀ v w, ⟪T v, w⟫_ℂ = ⟪v, T w⟫_ℂ) (v : E) (n : ℕ) :
    ‖(T ^ (n+1)) v‖ ^ 2 ≤ ‖(T ^ n) v‖ * ‖(T ^ (n+2)) v‖ := by
  have hstep (m : ℕ) : (T ^ (m+1)) v = T ((T ^ m) v) := by
    rw [pow_succ', mul_apply_eq_comp]
  rw [hstep (n+1), hstep n]
  have h := norm_inner_le_norm (𝕜 := ℂ) ((T ^ n) v) (T (T ((T ^ n) v)))
  rw [← hs, inner_self_eq_norm_sq_to_K, norm_pow, RCLike.norm_ofReal,
    abs_of_nonneg (norm_nonneg _)] at h
  exact h

/-- In the application Q is the orthogonal projection onto the complement
of the coarser space. No uniform prefactor or common sequence is required.
Every approximant may be different. -/
theorem retained_complement (T Q : E →L[ℂ] E)
    (hs : ∀ v w, ⟪T v, w⟫_ℂ = ⟪v, T w⟫_ℂ)
    (hc : ∀ v, Q (T v) = T (Q v))
    (hQ : ∀ v, ‖Q v‖ ≤ ‖v‖)
    (D : Set E) (hd : Dense D) {q : ℝ} (hq : 0 ≤ q)
    (hfit : ∀ v ∈ D, ∃ K : ℝ, ∃ d : ℕ, ∃ᶠ n : ℕ in atTop,
      ∃ w : E, Q w = 0 ∧ ‖(T ^ n) v - w‖ ≤ K * (n : ℝ)^d * q^n) :
    ∀ v : E, ‖T (Q v)‖ ≤ q * ‖Q v‖ := by
  have hclosed : IsClosed {v : E | ‖T (Q v)‖ ≤ q * ‖Q v‖} :=
    isClosed_le (T.continuous.comp Q.continuous).norm
      (continuous_const.mul Q.continuous.norm)
  suffices h : D ⊆ {v : E | ‖T (Q v)‖ ≤ q * ‖Q v‖} from
    fun v => (closure_minimal h hclosed) (hd v)
  intro v hv
  obtain ⟨K, d, hf⟩ := hfit v hv
  have comm (n : ℕ) : (T ^ n) (Q v) = Q ((T ^ n) v) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ', mul_apply_eq_comp, mul_apply_eq_comp, ih, hc]
  have hlate : LateBound (fun n => ‖(T ^ n) (Q v)‖) q := by
    apply polynomial_late _ (K := K) hq d
    apply hf.mono
    rintro n ⟨w, hw, err⟩
    calc
      ‖(T ^ n) (Q v)‖ = ‖Q ((T ^ n) v - w)‖ := by rw [map_sub, hw, sub_zero, comm n]
      _ ≤ _ := (hQ _).trans err
  have hr := late_ratio _ hq (fun _ => norm_nonneg _) (orbit_convex T hs (Q v)) hlate 0
  simpa using hr

end MassGap
