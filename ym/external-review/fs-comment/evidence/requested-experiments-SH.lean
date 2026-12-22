/-
UNTESTED scratch experiments for the S/H audit (written by static analysis only;
lake/lean were not run). Paste below the imports in a file inside `formal/` and run
`lake env lean <file>`. Lemma names from Mathlib may need small adjustments.
-/
import FSComment
open Filter Topology Set
namespace FSComment

-- E1. Direct axiom check on the principal S/H declarations.
#print axioms scale_direction
#print axioms down_no_ratio
#print axioms step_failure
#print axioms compact_pair
#print axioms WeakInterval.both_signs
#print axioms Fifth.log_steps
#print axioms finite_length
#print axioms matched_step
#print axioms window_cell
#print axioms window_compacts
#print axioms smooth_iff
#print axioms alternating_data
#print axioms alternating_obstruction
#print axioms printed_series
#print axioms Leading.log_cost
#print axioms scalar_counter
#print axioms activity_counter
#print axioms zero_difference
#print axioms activity_cost
#print axioms unbounded_correction
#print axioms quarter_vs_leading
#print axioms quarter_witness
#print axioms source_failure
#print axioms feedback_fixed
#print axioms offset_repair

-- E2. Paper, after eq. (window): "It does not meet a common endpoint matching bound
-- for unbounded m."  Assembled from finite_length + window_interval + profile_decrease.
example {B b A : ℝ} (hB : 0 < B) (hb : 1 < b) (hA : 0 ≤ A) {m : ℕ} (hm : 1 ≤ m)
    (h₀ : |sample (B*Real.log b) (height (B*Real.log b) m) 0 - running B (b^(m*(m+1)))|
        ≤ A * running B (b^(m*(m+1)))^3)
    (hs₀ : A * running B (b^(m*(m+1)))^2 ≤ 1/2)
    (h₁ : |sample (B*Real.log b) (height (B*Real.log b) m) m - running B (node b m m)|
        ≤ A * running B (node b m m)^3)
    (hs₁ : A * running B (node b m m)^2 ≤ 1/2) :
    2*(B*Real.log b)*m ≤ 12*A := by
  have ha : 0 < B*Real.log b := mul_pos hB (Real.log_pos hb)
  have hD := height_bound ha hm
  have hb0 : (0:ℝ) < b := by linarith
  have hM : (0:ℝ) < b^(m*(m+1)) := by positivity
  have key := finite_length (x := sample (B*Real.log b) (height (B*Real.log b) m))
    (c := B*Real.log b/2) hM hb hA (window_interval hB hb hm)
    (fun j _ => sample_pos ha (by linarith) j)
    (fun j _ => profile_decrease ha hD j) h₀ hs₀ h₁ hs₁
  linarith [key]

-- E3. SmoothTail really is "C¹ on an open momentum tail" (not merely pointwise data).
example {B M b L : ℝ} {x : ℕ → ℝ} {f d : ℝ → ℝ} (h : SmoothTail B M b L x f d) :
    ∃ u₀ : ℝ, (∀ u ∈ Ioi u₀, HasDerivAt f (d u) u) ∧ ContinuousOn d (Ioi u₀) ∧
      ContinuousOn (deriv f) (Ioi u₀) := by
  obtain ⟨u₀, h₀⟩ := eventually_atTop.1 h.regular
  have hd : ∀ u ∈ Ioi u₀, HasDerivAt f (d u) u := fun u hu => (h₀ u (le_of_lt hu)).2.1
  have hc : ContinuousOn d (Ioi u₀) :=
    fun u hu => (h₀ u (le_of_lt hu)).2.2.1.continuousWithinAt
  exact ⟨u₀, hd, hc, hc.congr fun u hu => (hd u hu).deriv⟩

-- E4. Paper, after S1: a same-scale cubic scheme change "cannot recover the proposed
-- fixed descending comparison".  Composition of scheme_ratio and no_ratio.
example {M B c C δ A : ℝ} {x y s : ℕ → ℝ} {f : ℝ → ℝ}
    (hM : 0 < M) (hd : Decrement c x) (hw : WeakLaw B C δ M f)
    (hy : Tendsto y atTop (𝓝 0)) (hp : ∀ᶠ n in atTop, 0 < y n)
    (he : ∀ᶠ n in atTop, |x n - y n| ≤ A * y n ^ 3)
    (hs : ∀ᶠ n in atTop, s n ∈ Ioc 0 M) :
    ¬ Tendsto (fun n => y n / f (s n)) atTop (𝓝 1) := by
  intro hr
  apply no_ratio hd hM hw hs
  have h := (scheme_ratio hy hp he).mul hr
  rw [one_mul] at h
  refine h.congr' ?_
  filter_upwards [hp] with n hn
  rw [div_mul_div_comm, mul_comm (y n), mul_div_mul_right _ _ hn.ne']

-- E5. Paper, eq. (sample): "0 < z - w ≤ a z^3" for every D > 0 (only the strict
-- order and the fifth-order residual are exported by sample_step).
example {a D : ℝ} (ha : 0 < a) (hD : 0 < D) (n : ℕ) :
    0 < sample a D n - sample a D (n+1) ∧
      sample a D n - sample a D (n+1) ≤ a * sample a D n ^ 3 := by
  have hn := sample_pos ha hD n
  have hn1 := sample_pos ha hD (n+1)
  have he : invSq (sample a D (n+1)) - invSq (sample a D n) = 2*a :=
    (zero_correction ha hD n).1
  have hc := inverse_gain (c := (sample a D n - sample a D (n+1)) / sample a D n ^ 3)
    hn hn1 (by field_simp; linarith)
  rw [he, ← mul_div_assoc, div_le_iff₀ (by positivity)] at hc
  have hlt : sample a D (n+1) < sample a D n := by
    by_contra! hl
    have := inverse_gain (c := 0) hn1 hn (by simpa using hl)
    linarith
  exact ⟨by linarith, by linarith⟩

-- E6. H2 third row as the paper words it ("d_n = 0 identically").
example {a D : ℝ} (n : ℕ) :
    |readout (sample a D n) 0 - readout (sample a D n) 0| = 0 := by simp

-- E7. Nonvacuity of compact_pair's weak-branch hypothesis and of finite_length (m = 1)
-- are already witnessed by weak_nodes and matched_step; print them for the record.
#check @weak_nodes
#check @matched_step

end FSComment
