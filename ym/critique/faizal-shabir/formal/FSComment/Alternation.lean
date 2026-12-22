import FSComment.Interpolation
import FSComment.Windows
import FSComment.Dynamics
import FSComment.Premises

/-! # Leading order and a cubic decrement do not give the step law

The index increments alternate between three and one on a finer sample grid.
Both the offset from the affine reciprocal square and the step size are
controlled. No choice of a constant cubic coefficient works at every step.
-/
noncomputable section
open Filter Topology
namespace FSComment

def altIndex (n : ℕ) := 2*n + n%2
def alternating (a : ℝ) (n : ℕ) := sample (a/2) (1+2*a) (altIndex n)

variable {a B M b : ℝ}

theorem alternating_value (a : ℝ) (n : ℕ) :
    alternating a n = sample a (1+2*a + a*((n%2:ℕ):ℝ)) n := by
  unfold alternating altIndex sample
  push_cast
  ring_nf

theorem alternating_inverse (ha : 0 < a) (n : ℕ) :
    invSq (alternating a n) = 1+2*a+2*a*n + a*((n%2:ℕ):ℝ) := by
  rw [alternating_value, profile_inverse ha (by positivity)]
  ring

theorem alternating_leading (ha : 0 < a) : Leading a (alternating a) := by
  have h₀ := sample_leading ha (show 0 < 1+2*a by positivity)
  have h₁ := sample_leading ha (show 0 < 1+2*a+a by positivity)
  intro U hU
  change ∀ᶠ n in atTop, alternating a n * Real.sqrt (2*a*n) ∈ U
  have e₀ : ∀ᶠ n in atTop, sample a (1+2*a) n * Real.sqrt (2*a*n) ∈ U := h₀ hU
  have e₁ : ∀ᶠ n in atTop, sample a (1+2*a+a) n * Real.sqrt (2*a*n) ∈ U := h₁ hU
  filter_upwards [e₀, e₁] with n hn hn'
  rw [alternating_value]
  rcases (show n%2=0 ∨ n%2=1 by omega) with h|h
  · rw [h, Nat.cast_zero, mul_zero, add_zero]; exact hn
  · rw [h, Nat.cast_one, mul_one]; exact hn'

theorem alternating_decrement (ha : 0 < a) :
    ∀ n, 0 < alternating a n ∧
      alternating a (n+1) ≤ alternating a n - a/4 * alternating a n^3 := by
  intro n
  have hm : ((altIndex n+1:ℕ):ℝ) ≤ (altIndex (n+1):ℝ) := by
    exact_mod_cast (show altIndex n+1 ≤ altIndex (n+1) by unfold altIndex; omega)
  have hs := profile_decrease (half_pos ha) (show 4*(a/2) ≤ 1+2*a by linarith) (altIndex n)
  rw [show a/2/2=a/4 by ring] at hs
  refine ⟨sample_pos (half_pos ha) (by positivity) _, le_trans ?_ hs⟩
  unfold alternating sample
  rw [← one_div, ← one_div]
  apply one_div_le_one_div_of_le (by positivity)
  exact Real.sqrt_le_sqrt (add_le_add_right (mul_le_mul_of_nonneg_left hm (by positivity)) _)

theorem alternating_data (ha : 0 < a) :
    Decrement (a/4) (alternating a) ∧ Leading a (alternating a) ∧
    Offset a (1+3*a) (alternating a) ∧
    Tendsto (fun n => alternating a n / sample a (1+2*a) n) atTop (𝓝 1) := by
  have hl := alternating_leading ha
  refine ⟨⟨by positivity, Eventually.of_forall (alternating_decrement ha)⟩,hl,
    ⟨by positivity, Eventually.of_forall fun n => ⟨(alternating_decrement ha n).1,?_⟩⟩,?_⟩
  · have hm : ((n%2:ℕ):ℝ) ≤ 1 := by exact_mod_cast (show n%2 ≤ 1 by omega)
    rw [alternating_inverse ha]
    exact abs_le.mpr ⟨by nlinarith [show 0 ≤ ((n%2:ℕ):ℝ) by positivity],by nlinarith⟩
  · have h := hl.div (sample_leading ha (show 0 < 1+2*a by positivity)) one_ne_zero
    rw [div_one] at h
    apply h.congr'
    filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
    have hp : 0 < Real.sqrt (2*a*n) := by positivity
    exact mul_div_mul_right _ _ hp.ne'

theorem alternating_gains (ha : 0 < a) (n : ℕ) :
    gain (alternating a) (2*n) = 3*a ∧ gain (alternating a) (2*n+1) = a := by
  simp only [gain, alternating_inverse ha, show (2*n)%2=0 by omega,
    show (2*n+1)%2=1 by omega, show (2*n+1+1)%2=0 by omega]
  push_cast
  constructor <;> ring

theorem alternating_no_speed (ha : 0 < a) (v : ℝ) :
    ¬Tendsto (speed (alternating a)) atTop (𝓝 v) := by
  intro hv
  have hl := alternating_leading ha
  have h := speed_to_gain hl.pos (hl.zero ha) hv
  obtain ⟨N,hN⟩ := eventually_atTop.1
    ((h.eventually_const_lt (show 2*v-a < 2*v by linarith)).and
      (h.eventually_lt_const (show 2*v < 2*v+a by linarith)))
  have he := (hN (2*N) (by omega)).2
  have ho := (hN (2*N+1) (by omega)).1
  rw [(alternating_gains ha N).1] at he
  rw [(alternating_gains ha N).2] at ho
  linarith

theorem alternating_obstruction (hB : 0 < B) (hM : 0 < M) (hb : 1 < b) :
    let x := alternating (B*Real.log b)
    (¬∃ L f d, SmoothTail B M b L x f d) ∧
    (∀ C : ℝ, 0 ≤ C → ¬(∀ᶠ n in atTop,
      |(x (n+1)-x n)/Real.log (up M b (n+1)/up M b n) + B*x n^3| ≤ C*x n^5)) := by
  intro x
  have hl := Real.log_pos hb
  have ha := mul_pos hB hl
  have hn : ¬∃ C, Fifth (B*Real.log b) C x := by
    rintro ⟨C,h⟩
    exact alternating_no_speed ha _ h.speed_limit
  refine ⟨mt (smooth_iff hB hM hb).mpr hn,?_⟩
  intro C hC he
  apply hn
  have ht : Leading (B*Real.log b) x := alternating_leading ha
  refine ⟨C*Real.log b,ha,by positivity,ht.zero ha,?_⟩
  filter_upwards [he,ht.pos] with n h hpos
  obtain ⟨_,_,_,_,_,_,hu⟩ := grids hM hb n
  rw [hu, show (x (n+1)-x n)/Real.log b+B*x n^3 =
        (x (n+1)-(x n-B*Real.log b*x n^3))/Real.log b by field_simp; ring,
      abs_div,abs_of_pos hl,div_le_iff₀ hl] at h
  exact ⟨hpos, by linarith only [h]⟩

end FSComment
