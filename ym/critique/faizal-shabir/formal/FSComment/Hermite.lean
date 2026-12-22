import FSComment.Profile

/-!
# An actual C¹ interpolation, in units of one logarithmic step

The endpoint derivatives are prescribed by the cubic field itself. We
interpolate the small residual and the change of slope separately.
-/
noncomputable section
open Filter Topology Set
namespace FSComment

def blend (s : ℝ) := s^2*(3-2*s)
def bend (s : ℝ) := s^2*(s-1)

def arc (a x y s : ℝ) :=
  x - a*x^3*s + (y-x+a*x^3)*blend s + a*(x^3-y^3)*bend s

def slope (a x y s : ℝ) :=
  -a*x^3 + (y-x+a*x^3)*(6*s*(1-s)) + a*(x^3-y^3)*(s*(3*s-2))

theorem arc_ends (a x y : ℝ) :
    arc a x y 0 = x ∧ arc a x y 1 = y ∧
    slope a x y 0 = -a*x^3 ∧ slope a x y 1 = -a*y^3 := by
  simp only [arc,blend,bend,slope]
  exact ⟨by ring,by ring,by ring,by ring⟩

theorem arc_deriv (a x y s : ℝ) : HasDerivAt (arc a x y) (slope a x y s) s := by
  have h := hasDerivAt_id' s
  have hb : HasDerivAt blend (6*s*(1-s)) s := by
    refine ((h.pow 2).mul ((h.const_mul 2).const_sub 3)).congr_deriv ?_
    simp only [Pi.pow_apply]
    ring
  have hc : HasDerivAt bend (s*(3*s-2)) s := by
    refine ((h.pow 2).mul (h.sub_const 1)).congr_deriv ?_
    simp only [Pi.pow_apply]
    ring
  unfold arc slope
  refine ((((h.const_mul (a*x^3)).const_sub x).add
    (hb.const_mul (y-x+a*x^3))).add (hc.const_mul (a*(x^3-y^3)))).congr_deriv ?_
  ring

theorem basis_bounds {s : ℝ} (hs : s ∈ Icc (0:ℝ) 1) :
    |blend s| ≤ 1 ∧ |bend s| ≤ 1 ∧ |6*s*(1-s)| ≤ 2 ∧ |s*(3*s-2)| ≤ 2 := by
  obtain ⟨h,h'⟩ := hs
  have hp := sub_nonneg.mpr h'
  have h₁ : 0 ≤ 3-2*s := by linarith
  have h₂ := mul_nonneg (sq_nonneg (1-s)) (show 0 ≤ 1+2*s by linarith)
  have h₃ := mul_nonneg (sq_nonneg s) hp
  have h₄ := mul_nonneg h hp
  have h₅ := sq_nonneg (2*s-1)
  unfold blend bend
  rw [abs_le,abs_le,abs_le,abs_le]
  constructor
  · constructor <;> linarith only [h₂, mul_nonneg (sq_nonneg s) h₁]
  constructor
  · constructor <;> linarith only [h₃, h₂, sq_nonneg s, mul_nonneg (sq_nonneg s) h]
  constructor
  · constructor <;> linarith only [h₄,h₅]
  · constructor <;> linarith only [h₄, h', sq_nonneg s]

/-- A local fifth-order residual gives control on the entire unit interval,
including both endpoints. The error constant is independent of the cell. -/
theorem arc_control {a C x y s : ℝ} (ha : 0 < a) (hC : 0 ≤ C)
    (hx : 0 < x) (hy : 0 < y) (he : |y-(x-a*x^3)| ≤ C*x^5)
    (hc : C*x^2 ≤ a) (hu : 6*a*x^2 ≤ 1) (hs : s ∈ Icc (0:ℝ) 1) :
    let p := arc a x y s
    |p-x| ≤ 3*a*x^3 ∧ x/2 ≤ p ∧ p ≤ 2*x ∧
    |slope a x y s + a*p^3| ≤ 32*(2*C+33*a^2)*p^5 := by
  intro p
  have he' : |y-x+a*x^3| ≤ C*x^5 := by
    rwa [show y-x+a*x^3 = y-(x-a*x^3) by ring]
  have hcx : C*x^5 ≤ a*x^3 := by
    linarith only [mul_le_mul_of_nonneg_right hc (pow_nonneg hx.le 3)]
  have hxy : y ≤ x := by linarith only [(abs_le.mp he').2,hcx]
  have hl : x-y ≤ 2*a*x^3 := by linarith only [(abs_le.mp he').1,hcx]
  have hd : |a*(x^3-y^3)| ≤ 6*a^2*x^5 := by
    rw [abs_of_nonneg (mul_nonneg ha.le (sub_nonneg.mpr (pow_le_pow_left₀ hy.le hxy 3)))]
    have hb : x^3-y^3 ≤ 3*x^2*(x-y) := by
      linarith only [mul_nonneg (sq_nonneg (x-y)) (show 0 ≤ 2*x+y by positivity)]
    linarith only [mul_le_mul_of_nonneg_left hb ha.le,
      mul_le_mul_of_nonneg_left hl (show 0 ≤ 3*a*x^2 by positivity)]
  obtain ⟨hb,hb',hg,hg'⟩ := basis_bounds hs
  have cost {m r u v : ℝ} (hm : |m| ≤ u) (hr : |r| ≤ v) :
      |m*r| ≤ u*v := by
    rw [abs_mul]
    exact mul_le_mul hm hr (abs_nonneg _) ((abs_nonneg _).trans hm)
  have hp : |p-x| ≤ 3*a*x^3 := by
    rw [show p-x = -a*x^3*s+(y-x+a*x^3)*blend s+a*(x^3-y^3)*bend s by
      dsimp [p,arc]; ring]
    apply (abs_add_le _ _).trans
    apply (add_le_add (abs_add_le _ _) le_rfl).trans
    have h₀ : |-a*x^3| ≤ a*x^3 := by rw [neg_mul, abs_neg, abs_of_pos (by positivity)]
    have hs' : |s| ≤ 1 := by rw [abs_of_nonneg hs.1]; exact hs.2
    linarith only [cost h₀ hs', cost he' hb, cost hd hb', hcx,
      mul_le_mul_of_nonneg_right hu (show 0 ≤ a*x^3 by positivity)]
  have hu' := mul_le_mul_of_nonneg_right hu hx.le
  have hp₀ : x/2 ≤ p := by linarith only [(abs_le.mp hp).1,hu']
  have hp₁ : p ≤ 2*x := by linarith only [(abs_le.mp hp).2,hu',hx]
  have hp' : 0 < p := (half_pos hx).trans_le hp₀
  have hd' : |p^3-x^3| ≤ 21*a*x^5 := by
    have h₀ : |p^2+p*x+x^2| ≤ 7*x^2 := by
      rw [abs_of_pos (by positivity)]
      linarith only [pow_le_pow_left₀ hp'.le hp₁ 2,mul_le_mul_of_nonneg_right hp₁ hx.le]
    rw [show p^3-x^3=(p-x)*(p^2+p*x+x^2) by ring]
    linarith only [cost hp h₀]
  refine ⟨hp,hp₀,hp₁,?_⟩
  rw [show slope a x y s + a*p^3 = (y-x+a*x^3)*(6*s*(1-s)) +
    a*(x^3-y^3)*(s*(3*s-2)) + a*(p^3-x^3) by unfold slope; ring]
  apply (abs_add_le _ _).trans
  apply (add_le_add (abs_add_le _ _) le_rfl).trans
  have ha' : |a| ≤ a := (abs_of_pos ha).le
  linarith only [cost he' hg, cost hd hg', cost ha' hd',
    mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx.le
      (show x ≤ 2*p by linarith only [hp₀]) 5) (show 0 ≤ 2*C+33*a^2 by positivity)]

end FSComment
