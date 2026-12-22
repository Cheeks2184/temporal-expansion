import FSComment.Branches
import FSComment.Cells

/-!
# Direct tests of the printed constants and the two time conventions
-/
noncomputable section
open Filter Topology Set
namespace FSComment

variable {B b M C a D : ℝ} {x : ℕ → ℝ}

/-- In (10.75) the sign is correct for an increasing momentum secant on
a regular tail. Reversing the grid reverses that coefficient. -/
theorem Fifth.log_steps (h : Fifth (B*Real.log b) C x) (hM : 0 < M) (hb : 1 < b) :
    ∀ᶠ k in atTop,
      |(x (k+1)-x k)/Real.log (up M b (k+1)/up M b k) + B*x k^3| ≤
        (C/Real.log b)*x k^5 ∧
      |(x (k+1)-x k)/Real.log (down M b (k+1)/down M b k) - B*x k^3| ≤
        (C/Real.log b)*x k^5 := by
  have hl := Real.log_pos hb
  filter_upwards [h.2.2.2] with k hk
  obtain ⟨_, _, _, _, _, hd, hu⟩ := grids hM hb k
  have H : |(x (k+1)-x k)/Real.log b+B*x k^3| ≤ (C/Real.log b)*x k^5 := by
    rw [show (x (k+1)-x k)/Real.log b+B*x k^3 =
          (x (k+1)-(x k-B*Real.log b*x k^3))/Real.log b by field_simp; ring,
        abs_div, abs_of_pos hl,div_mul_eq_mul_div]
    exact div_le_div_of_nonneg_right hk.2 hl.le
  rw [hd,hu,div_neg,show ∀ u v : ℝ, -u-v = -(u+v) by intros; ring, abs_neg]
  exact ⟨H,H⟩

/-- There are actual arbitrarily small weak sample values of our comparison
curve (even inside domains where its differential hypothesis applies). -/
theorem weak_nodes (hB : 0 < B) (hb : 1 < b) :
    ∀ᶠ k in atTop,
      up 1 b k ∈ Ioo 0 (up 1 b (k+1)) ∧
      WeakLaw B 0 (1/2) (up 1 b (k+1)) (running B) ∧
      running B (up 1 b k) ≤ weakCut B 0 (1/2) := by
  have ha := mul_pos hB (Real.log_pos hb)
  have hl := (sample_leading ha zero_lt_one).zero ha
  filter_upwards [hl.eventually_le_const (cut_pos hB le_rfl
    (by norm_num : (0:ℝ) < 1/2))] with k hk
  obtain ⟨_, _, _, hp, hd, _⟩ := grids zero_lt_one hb k
  exact ⟨⟨hp,hd⟩,running_law hB _,by rw [running_sample _ hb]; exact hk⟩

/-- The matching rule (10.68) has positive witnesses in isolation, with its
own coefficient, including a zero remainder. -/
theorem quarter_witness (ha : 0 < a) (hD : 0 < D) :
    Leading (2*a) (sample (2*a) D) ∧
      Quarter a 0 (sample (2*a) D) (fun _ => 0) := by
  have hp : 0 < 2*a := by positivity
  refine ⟨sample_leading hp hD, Eventually.of_forall fun n => ?_⟩
  have h := (zero_correction hp hD n).1
  rw [gain, invSq, invSq] at h
  rw [zero_mul, abs_nonpos_iff]
  rw [show ∀ z : ℝ, 1/(4*z^2) = (1/z^2)/4 by intro z; ring,
    show 1/(4*sample (2*a) D n^2) = (1/sample (2*a) D n^2)/4 by ring]
  linarith

/-- (10.55) alone also allows square convergence. -/
theorem fast_squares : Summable (fun n => fastX n^2) := by
  apply summable_le_tail fast_summable
  filter_upwards [fast_decrement.2,
    fast_decrement.zero.eventually_le_const zero_lt_one] with n hn hle
  exact ⟨sq_nonneg _,by nlinarith [hn.1]⟩

end FSComment
