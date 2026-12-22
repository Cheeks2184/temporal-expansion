import FSComment.LogCost
import FSComment.Comparison

/-! # The comparison sequence in (10.56) and after (10.59)

The rate is for the iterated upper bound itself. An activity satisfying only
the inequality can be smaller, as allowed by the examples in Comparison.
-/
noncomputable section
open Filter Topology
namespace FSComment

variable {q u d C a b : ℝ} {r x y : ℕ → ℝ}

def envelope (q u : ℝ) (r : ℕ → ℝ) (k : ℕ) : ℕ → ℝ
  | 0 => u
  | n+1 => q * envelope q u r k n + r (n+k)

theorem envelope_formula (q u : ℝ) (r : ℕ → ℝ) (k m : ℕ) :
    envelope q u r k m =
      q^m*u + ∑ j ∈ Finset.range m, q^j*r (m-1-j+k) := by
  induction m with
  | zero => simp [envelope]
  | succ n ih =>
    rw [envelope,ih,Finset.sum_range_succ',pow_succ',mul_add,Finset.mul_sum]
    rw [Nat.add_sub_cancel,Nat.sub_zero,pow_zero,one_mul, mul_assoc,add_assoc]
    rw [add_right_inj,add_left_inj]
    apply Finset.sum_congr rfl
    intro j _
    rw [show n-(j+1) = n-1-j by omega, pow_succ',mul_assoc]

theorem envelope_bound (hq : 0 ≤ q) {k : ℕ} {p : ℕ → ℝ} (hu : p k ≤ u)
    (hp : ∀ n ≥ k, p (n+1) ≤ q*p n + r n) (m : ℕ) :
    p (m+k) ≤ envelope q u r k m := by
  induction m with
  | zero => simpa [envelope] using hu
  | succ n ih =>
    rw [envelope, Nat.succ_add]
    exact (hp (n+k) (Nat.le_add_left _ _)).trans
      (add_le_add_left (mul_le_mul_of_nonneg_left ih hq) _)

/-- The shifted geometric response to r has the same scale and a factor
1/(1-q). The only limiting hypothesis is the rate on the input. -/
theorem envelope_rate (hq : 0 ≤ q) (hq' : q < 1) (hu : 0 ≤ u)
    (hr : ∀ n, 0 ≤ r n) (hd : Tendsto (fun n : ℕ => (n:ℝ)*r n) atTop (𝓝 d))
    (k : ℕ) :
    let P := envelope q u r k
    (∀ n, 0 ≤ P n) ∧ Tendsto P atTop (𝓝 0) ∧
    Tendsto (fun n : ℕ => (n:ℝ)*P n) atTop (𝓝 (d/(1-q))) ∧
    Tendsto (logCost P 0) atTop (𝓝 (d/(1-q))) := by
  intro P
  have he (n : ℕ) : P (n+1) = q*P n + r (n+k) := rfl
  have hp (n : ℕ) : 0 ≤ P n := by
    induction n with
    | zero => exact hu
    | succ n ih =>
      rw [he]
      exact add_nonneg (mul_nonneg hq ih) (hr _)
  obtain ⟨hz,hs⟩ := shifted_rate hd k
  have ht : Tendsto (fun n => r (n+k)) atTop (𝓝 0) := hz.comp (tendsto_add_atTop_nat k)
  have hp0 := forced_zero hq hq' ht (p := P)
    (Eventually.of_forall fun n => ⟨hp n,(he n).le⟩)
  have hl := (hp0.const_mul q).add (hs.add ht)
  rw [mul_zero, zero_add, add_zero] at hl
  have hc := (hl.sub_const d).abs
  rw [sub_self,abs_zero] at hc
  have hlim : Tendsto (fun n : ℕ => (n:ℝ)*P n) atTop (𝓝 (d/(1-q))) := by
    apply tendsto_iff_dist_tendsto_zero.mpr
    simp only [Real.dist_eq]
    apply forced_zero hq hq' hc
    filter_upwards with n
    refine ⟨abs_nonneg _,?_⟩
    have hpos := sub_pos.mpr hq'
    rw [he,Nat.cast_add_one,
      show (n+1:ℝ)*(q*P n + r (n+k)) - d/(1-q) =
         q*(n*P n - d/(1-q)) + (q*P n + (n*r (n+k)+r (n+k))-d) by
           field_simp; ring]
    exact (abs_add_le _ _).trans_eq (by rw [abs_mul,abs_of_nonneg hq])
  exact ⟨hp,hp0,hlim,log_cost hlim 0⟩

theorem combined_input (ha : 0 < a) (hb : 0 < b) (hx : Leading a x) (hy : Leading b y)
    (C : ℝ) :
    Tendsto (fun n : ℕ => (n:ℝ)*(C*(x n^2+y n^2))) atTop (𝓝 (C*(1/(2*a)+1/(2*b)))) := by
  apply (((hx.scaled ha).add (hy.scaled hb)).const_mul C).congr'
  filter_upwards with n
  ring

theorem activity_cost (ha : 0 < a) (hb : 0 < b) (hx : Leading a x) (hy : Leading b y)
    (hq : 0 ≤ q) (hq' : q < 1) (hu : 0 ≤ u) (hC : 0 < C) (k : ℕ) :
    let r := fun n => C*(x n^2+y n^2)
    let P := envelope q u r k
    let D := C*(1/(2*a)+1/(2*b))/(1-q)
    0 < D ∧ Tendsto P atTop (𝓝 0) ∧
    Tendsto (fun n : ℕ => (n:ℝ)*P n) atTop (𝓝 D) ∧ Tendsto (logCost P 0) atTop (𝓝 D) ∧
    Tendsto (fun m => ∑ j ∈ Finset.range m, P j) atTop atTop := by
  intro r P D
  have hpos := sub_pos.mpr hq'
  have hD : 0 < D := by unfold D; positivity
  obtain ⟨_,hp,ht,hl⟩ := envelope_rate (r := r) hq hq' hu (fun n => by unfold r; positivity)
    (combined_input ha hb hx hy C) k
  refine ⟨hD,hp,ht,hl,?_⟩
  have hg := Real.tendsto_log_atTop.comp (tendsto_natCast_atTop_atTop (R := ℝ))
  apply tendsto_atTop_mono' atTop _ (hg.const_mul_atTop (half_pos hD))
  filter_upwards [hl.eventually_const_lt (half_lt_self hD),eventually_gt_atTop (1:ℕ)] with m hm hm'
  simp only [logCost, Nat.add_zero] at hm
  exact ((lt_div_iff₀ (Real.log_pos (show 1 < (m:ℝ) by exact_mod_cast hm'))).1 hm).le

end FSComment
