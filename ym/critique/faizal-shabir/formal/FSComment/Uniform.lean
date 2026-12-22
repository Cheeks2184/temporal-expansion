import FSComment.Windows
import FSComment.Repair

/-!
# A common scalar step with vanishing, nonuniform tails

For each m ≥ 2 the two initial inverse squares are m² and m²+m. All
pointwise constants below are independent of m. There are m² terms of
order at least m⁻² even after discarding the first m terms.
-/
noncomputable section
open Filter Topology
namespace FSComment

def familyX (m : ℕ) := sample (1/2) ((m:ℝ)^2)
def familyY (m : ℕ) := sample (1/2) ((m:ℝ)^2 + m)

variable {m : ℕ}

theorem common_exact {D : ℝ} (hD : 2 ≤ D) (n : ℕ) :
    let x := sample (1/2) D
    0 < x n ∧ x (n+1)^2 * (1+x n^2) = x n^2 ∧
      x (n+1) ≤ x n - 1/4*x n^3 ∧ |residual (1/2) x n| ≤ 1/2*x n^5 := by
  intro x
  have h : 0 < D := by linarith
  have ha : (0:ℝ) < 1/2 := by norm_num
  have hx := sample_pos ha h n
  have he : x (n+1)^2 * (1+x n^2) = x n^2 := by
    dsimp only [x]
    rw [sample_sq ha h, sample_sq ha h, Nat.cast_add_one]
    ring_nf
    field_simp
    ring
  have hs := (sample_step ha hx (sample_pos ha h (n+1)) (by norm_num; exact he)).2
  have hd := profile_decrease (a := 1/2) (D := D) ha (by linarith) n
  exact ⟨hx,he, by norm_num at hd; exact hd, by norm_num at hs; exact hs⟩

theorem family_steps (hm : 2 ≤ m) (n : ℕ) :
    let x := familyX m
    let y := familyY m
    0 < y n ∧ y n ≤ x n ∧ (m:ℝ)*x n ≤ 1 ∧
      |x n-y n| ≤ x n^2 ∧ (m:ℝ)*y n^3 ≤ 2*|x n-y n| := by
  intro x y
  have hm' : (2:ℝ) ≤ m := by exact_mod_cast hm
  have hD : (2:ℝ) ≤ (m:ℝ)^2 := by nlinarith
  have hD' : (2:ℝ) ≤ (m:ℝ)^2 + m := by linarith
  have hx : 0 < x n := (common_exact hD n).1
  have hy : 0 < y n := (common_exact hD' n).1
  have h1 : x n ^ 2 * ((m:ℝ)^2+n) = 1 := by
    rw [show x = sample (1/2) ((m:ℝ)^2) from rfl,
      sample_sq (by norm_num) (by linarith)]
    norm_num
    field_simp
  have h2 : y n ^ 2 * ((m:ℝ)^2+m+n) = 1 := by
    rw [show y = sample (1/2) ((m:ℝ)^2+m) from rfl,
      sample_sq (by norm_num) (by linarith)]
    norm_num
    field_simp
  have he : (x n-y n)*(x n+y n) = m*x n^2*y n^2 := by
    linear_combination (y n)^2*h1 - (x n)^2*h2
  have hle : y n ≤ x n := by
    by_contra! h'
    have ha := mul_neg_of_neg_of_pos (sub_neg.2 h') (add_pos hx hy)
    rw [he] at ha
    exact (by positivity : 0 ≤ (m:ℝ)*x n^2*y n^2).not_gt ha
  have hsmall : (m:ℝ)*x n ≤ 1 := by
    nlinarith [mul_nonneg (sq_nonneg (x n)) (Nat.cast_nonneg (α := ℝ) n)]
  have hsmall' := (mul_le_mul_of_nonneg_left hle (Nat.cast_nonneg m)).trans hsmall
  refine ⟨hy,hle,hsmall,?_⟩
  rw [abs_of_nonneg (sub_nonneg.mpr hle)]
  constructor
  · apply le_of_mul_le_mul_right _ (add_pos hx hy)
    rw [he]
    linarith [mul_le_mul_of_nonneg_right hsmall' (by positivity : 0 ≤ x n^2*y n),
      pow_pos hx 3]
  · apply le_of_mul_le_mul_right _ (add_pos hx hy)
    have H : y n * (x n + y n) ≤ 2*x n^2 := by nlinarith
    linarith [mul_le_mul_of_nonneg_left H (by positivity : 0 ≤ (m:ℝ)*y n^2)]

theorem family_sum (hm : 2 ≤ m) :
    Summable (fun n => |familyX m n - familyY m n|) := by
  have h : (0:ℝ) < m := by exact_mod_cast (by omega : 0 < m)
  exact fifth_repair (sample_fifth (by norm_num) (by positivity))
    (sample_fifth (by norm_num) (by positivity))

theorem family_lower (hm : 2 ≤ m) {n : ℕ} (hn : n ≤ 2*m^2) :
    1 / (16*(m:ℝ)^2) ≤ |familyX m n - familyY m n| := by
  have hm' : (2:ℝ) ≤ m := by exact_mod_cast hm
  have hm0 : (0:ℝ) < m := by linarith
  have hn' : (n:ℝ) ≤ 2*(m:ℝ)^2 := by exact_mod_cast hn
  have hs : 1 / (2*(m:ℝ)) ≤ familyY m n := by
    rw [familyY,sample, ← one_div]
    exact one_div_le_one_div_of_le (by positivity)
      ((Real.sqrt_le_iff).mpr ⟨by positivity, by nlinarith⟩)
  have h := (family_steps hm n).2.2.2.2
  have h' := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) hs 3) hm0.le
  rw [show (m:ℝ)*(1/(2*m))^3 = 2*(1/(16*(m:ℝ)^2)) by field_simp; ring] at h'
  linarith

/-- Finite sums suffice to refute a uniform tail estimate. -/
theorem family_block (hm : 2 ≤ m) :
    1/16 ≤ ∑ j ∈ Finset.range (m^2), |familyX m (j+m) - familyY m (j+m)| := by
  have hm0 : (0:ℝ) < m := by exact_mod_cast (by omega : 0 < m)
  calc
    _ = ∑ _j ∈ Finset.range (m^2), 1/(16*(m:ℝ)^2) := by
      simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul, Nat.cast_pow]
      field_simp
    _ ≤ _ := Finset.sum_le_sum fun j hj => family_lower hm (by
      have h := Finset.mem_range.mp hj
      nlinarith)

theorem no_uniform_tail :
    ¬ ∀ ε : ℝ, 0 < ε → ∃ k : ℕ, ∀ m : ℕ, 2 ≤ m → ∀ r : ℕ, k ≤ r →
      (∑' j, |familyX m (j+r) - familyY m (j+r)|) < ε := by
  intro hc
  obtain ⟨k,hk⟩ := hc (1/16) (by norm_num)
  let m := k+2
  have hm : 2 ≤ m := by omega
  have hs := (summable_nat_add_iff m).mpr (family_sum hm)
  exact (hk m hm m (by omega)).not_ge ((family_block hm).trans
    (hs.sum_le_tsum _ (fun i _ => abs_nonneg _)))

end FSComment
