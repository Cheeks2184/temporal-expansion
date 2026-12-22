import FSComment.Transfer

/-!
# Rate-independent activity test for the two-state example

The optional test uses the zero activity in both orbits. It accommodates
any prescribed multiplier q in [0,1), including 1/4. Only the numerical
comparison of the selected pair of kernels is claimed.
-/
noncomputable section
open Filter Topology Matrix
open scoped Matrix.Norms.L2Operator
namespace FSComment

def commonX (a : ℝ) := sample a (8*a)

variable {a q : ℝ}

theorem mesh_ratio (ha : 0 < a) (n : ℕ) :
    (4/5:ℝ)*commonX a n ≤ commonX a (n+1) := by
  have hD : 0 < 8*a := by positivity
  have h0 : 0 < commonX a n := sample_pos ha hD _
  have h1 : 0 < commonX a (n+1) := sample_pos ha hD _
  have hs : ((4/5:ℝ)*commonX a n)^2 ≤ commonX a (n+1)^2 := by
    rw [mul_pow, commonX,sample_sq ha hD,sample_sq ha hD,Nat.cast_add_one]
    field_simp
    linarith [mul_nonneg ha.le (Nat.cast_nonneg (α := ℝ) n)]
  nlinarith

/-- The mesh decays faster than the cubic difference in two consecutive
samples. The explicit lower bound suffices for the Lipschitz test. -/
theorem mesh_cubic (ha : 0 < a) (n : ℕ) :
    mesh n * commonX a 0 ^ 3 ≤ commonX a n ^ 3 := by
  induction n with
  | zero => simp [mesh]
  | succ n ih =>
    have hD : 0 < 8*a := by positivity
    have h0 : 0 < commonX a n := sample_pos ha hD _
    have h1 : 0 < commonX a (n+1) := sample_pos ha hD _
    have he := mesh_ratio ha n
    rw [mesh_half]
    linarith only [ih,pow_pos h0 3,pow_le_pow_left₀ (by positivity) he 3]

theorem zero_activity (ha : 0 < a) (hq : 0 ≤ q) (hq' : q < 1) (i : ℕ) :
    Mixed a q (2*a^2) (fun n => commonX a (n+i)) (fun _ => 0) := by
  have hf := sample_fifth ha (show 0 < 8*a by positivity)
  refine ⟨ha, ⟨hq,hq'⟩,by positivity,(tendsto_add_atTop_iff_nat i).2 hf.2.2.1,
    tendsto_const_nhds,?_⟩
  filter_upwards [(tendsto_add_atTop_nat i).eventually hf.2.2.2] with n hn
  refine ⟨hn.1,le_rfl,by simp,?_⟩
  rw [residual,show n+1+i=n+i+1 by omega]
  simpa [commonX] using hn.2

theorem zero_activity_test (ha : 0 < a) :
    let x := commonX a
    let L := 2/(a*x 0^3)
    0 < L ∧ ∀ n : ℕ,
      a/2*x n^3 ≤ x n-x (n+1) ∧ |x n-x (n+1)| ≤ a*x n^3 ∧
      ‖transfer (1*mesh n)-transfer (2*mesh n)‖ ≤ L*|x n-x (n+1)| := by
  intro x L
  have hD : 0 < 8*a := by positivity
  have hx (n : ℕ) : 0 < x n := sample_pos ha hD _
  have h0 := hx 0
  refine ⟨by unfold L; positivity, fun n => ?_⟩
  have hn := hx n
  have hd : x (n+1) ≤ x n - a/2 * x n ^ 3 := profile_decrease ha (by linarith) n
  have he : invSq (x (n+1)) - invSq (x n) = 2*a := (zero_correction ha hD n).1
  have hc := inverse_gain (c := (x n-x (n+1))/x n^3)
    hn (hx (n+1)) (by field_simp; linarith)
  rw [he, ← mul_div_assoc, div_le_iff₀ (by positivity)] at hc
  rw [abs_of_nonneg (by linarith [show 0 < a/2*x n^3 by positivity] : 0 ≤ x n-x (n+1))]
  refine ⟨by linarith, by linarith, (two_rates n).2.2.1.trans ?_⟩
  unfold L
  rw [div_mul_eq_mul_div,le_div_iff₀ (by positivity)]
  have hb : mesh n * x 0 ^ 3 ≤ x n ^ 3 := mesh_cubic ha n
  linarith only [hd,mul_le_mul_of_nonneg_left hb ha.le]

end FSComment
