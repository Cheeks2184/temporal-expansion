import FSComment.Conventions
import FSComment.Threshold
import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Quantifiers and nonempty tests for the local comparisons
-/
noncomputable section
open Filter Topology Set
namespace FSComment

variable {B b M a c : ℝ} {x : ℕ → ℝ}

theorem integer_steps (hB : 0 < B) {r : ℕ} (hr : 2 ≤ r) (h₁ : Leading B x) :
    ¬ Leading (B * Real.log r) x := by
  intro h₂
  have hb : (1:ℝ) < r := by exact_mod_cast (by omega : 1 < r)
  have he := raw_index hB hb h₁ h₂
  have he' : (r:ℝ) = Real.exp 1 := by rw [← he,Real.exp_log (by linarith)]
  have hlo : 2 < r := by exact_mod_cast (show (2:ℝ) < r by rw [he']; exact Real.exp_one_gt_two)
  have hhi : r < 3 := by exact_mod_cast (show (r:ℝ) < 3 by rw [he']; exact Real.exp_one_lt_three)
  omega

/-- Changing the cubic to a positive coarse step cannot keep a positive
orbit weak for arbitrarily many iterations. -/
theorem positive_run {m : ℕ} (hc : 0 < c) (h₀ : 0 < x 0)
    (hstep : ∀ j < m, x j + c*x j^3 ≤ x (j+1)) :
    x 0 + (m:ℝ)*c*x 0^3 ≤ x m := by
  induction m with
  | zero => simp
  | succ m ih =>
    have hl := ih (fun j hj => hstep j (by omega))
    have hx : x 0 ≤ x m := by linarith [show 0 ≤ (m:ℝ)*c*x 0^3 by positivity]
    rw [Nat.cast_add_one]
    linarith only [hl,hstep m (by omega),
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ h₀.le hx 3) hc.le]

/-- A contracting coordinate gives no general reverse contraction. -/
theorem reverse_linear {k q : ℝ} (hk : 0 < k) (hq : 0 < q) (hq' : q < 1) :
    0 < q*k ∧ q*k < k ∧ k = (q*k)/q ∧ ∀ θ : ℝ, θ ≤ 1 → θ*(q*k) < k := by
  have hh := mul_lt_of_lt_one_left hk hq'
  exact ⟨mul_pos hq hk,hh,by field_simp,fun _ ht =>
    (mul_le_of_le_one_left (mul_pos hq hk).le ht).trans_lt hh⟩

/-- A fixed nonzero coefficient and two actual distinct Euler orbits
witness the comparison hypotheses for every real exponent. -/
theorem power_witness (ha : 0 < a) (p : ℝ) :
    ∃ u v : ℕ → ℝ, u 0 ≠ v 0 ∧ PowerLaw a p 0 u ∧ PowerLaw a p 0 v ∧
      ∀ n, 0 < v n ∧ v n < u n := by
  obtain ⟨z,hz,h0⟩ := euler_start ha
  let u := euler a z
  have hu := euler_fifth ha hz h0
  have hu' (n : ℕ) : 0 < u n := (euler_small ha hz h0 n).1
  have hd (n : ℕ) : u (n+1) < u n := sub_lt_self _ (mul_pos ha (pow_pos (hu' n) _))
  refine ⟨u,fun n => u (n+1),(hd 0).ne',?_,?_,fun n => ⟨hu' _,hd _⟩⟩
  · refine ⟨ha,le_rfl,hu.2.2.1,Eventually.of_forall hu',?_⟩
    filter_upwards with n
    simp [residual,u,euler]
  · refine ⟨ha,le_rfl,(tendsto_add_atTop_iff_nat 1).2 hu.2.2.1,
      Eventually.of_forall (fun n => hu' (n+1)),?_⟩
    filter_upwards with n
    simp [residual,u,euler]

/-- A one-step instance of the finite-length theorem exists for all B,b.
Take the first step of the m=2 moving window. It runs from b⁶ down to b⁵. -/
theorem matched_step (hB : 0 < B) (hb : 1 < b) :
    let a := B*Real.log b
    let M := b^(2*(2+1):ℕ)
    let u := down M b 1
    let f := running B
    let x := sample a (height a 2)
    WeakInterval B 0 u M f ∧
    0 < x 0 ∧ 0 < x 1 ∧ x 1 ≤ x 0 - a/2*x 0^3 ∧
    x 0 = f M ∧ 2*a*f M^2 ≤ 1/2 ∧
    |x 1-f u| ≤ 2*a*f u^3 ∧ 2*a*f u^2 ≤ 1/2 ∧ 3*(B*Real.log (M/u))*f u^2 ≤ 1 := by
  intro a M u f x
  have ha : 0 < a := mul_pos hB (Real.log_pos hb)
  have hb0 : 0 < b := by linarith
  have hM : 0 < M := by unfold M; positivity
  have hg : StrictAnti (node b 2) := grid_anti hM hb
  have ht : node b 2 2 < u := hg (by decide : 1 < 2)
  have lt : u < M := by
    unfold u down
    rw [pow_one]
    exact div_lt_self hM hb
  have hl := window_interval hB hb (m := 2) (by decide)
  have hw : WeakInterval B 0 u M f :=
    ⟨hl.lo.trans ht,lt,fun _ hj => hl.pos _ ⟨ht.le.trans hj.1,hj.2⟩,
      hl.cont.mono (fun _ hj => ⟨ht.le.trans hj.1,hj.2⟩),
      fun _ hj => hl.small _ ⟨ht.trans hj.1,hj.2⟩,
      fun _ hj => hl.law _ ⟨ht.trans hj.1,hj.2⟩⟩
  have hd := height_bound ha (by decide : 1 ≤ 2)
  have hp : 0 < height a 2 := by linarith
  have hu : 0 < f u := hw.pos _ (left_mem_Icc.2 lt.le)
  have hv : 0 < f M := hw.pos _ (right_mem_Icc.2 lt.le)
  have h1 : 0 < x 1 := sample_pos ha hp 1
  have h0 : x 0 = f M := by
    have hM' : M = up 1 b (2*(2+1)) := by simp [M,up]
    dsimp only [f,x]
    rw [hM',running_sample B hb]
    simp [sample,height,a]
  have hlow : f M < f u := hw.order hB (left_mem_Icc.2 lt.le) (right_mem_Icc.2 lt.le) lt
  have hdec : x 1 ≤ x 0 - a/2*x 0^3 := profile_decrease ha hd 0
  have hx0 : 0 < x 0 := sample_pos ha hp 0
  have hu' : f u = sample a 1 5 := by
    change running B (node b 2 1) = _
    rw [node_formula hb (by decide : 1 ≤ 2),running_sample B hb]
  have hsmall : 4*a*f u^2 ≤ 1 := by
    rw [hu',sample_sq ha zero_lt_one,← mul_div_assoc, div_le_iff₀ (by positivity)]
    norm_num
    linarith
  have hlog : B*Real.log (M/u) = a := by
    rw [show M/u=b by unfold u down; rw [pow_one]; field_simp]
  refine ⟨hw,hx0,h1,hdec,h0,?_,?_,by linarith,by rw [hlog];linarith [mul_pos ha (pow_pos hu 2)]⟩
  · linarith [mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hv.le hlow.le 2) ha.le]
  · have he : invSq (x 1) - invSq (f u) = 4*a*↑(1:ℕ) :=
      (window_ratio hB hb (by decide : 1 ≤ 2) (by decide : 1 ≤ 2) (j := 1)).2
    have hlt : x 1 < f u := by linarith [show 0 < a/2*x 0^3 by positivity]
    have hg' := inverse_gain (c := (f u-x 1)/f u^3) hu h1 (by field_simp; linarith)
    rw [abs_of_neg (sub_neg.mpr hlt)]
    rw [he,Nat.cast_one,← mul_div_assoc,div_le_iff₀ (by positivity)] at hg'
    linarith

end FSComment
