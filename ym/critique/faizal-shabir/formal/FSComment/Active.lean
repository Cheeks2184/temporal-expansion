import FSComment.Article

/-! Two polynomial maps saturate all three scalar error orders with positive
coefficients. Their activity update is nonlinear even in the first step. -/
noncomputable section
open Filter Topology
namespace FSComment

def active (c z : ℝ) : ℕ → ℝ × ℝ
  | 0 => (z+z^3,z^2)
  | n+1 =>
    let (x,k) := active c z n
    (x-x^3+c*(x^5+x*k+k^2), k/2+c*(x^2+k)*k)

def ax (c z : ℝ) (n : ℕ) := (active c z n).1
def ak (c z : ℝ) (n : ℕ) := (active c z n).2

theorem active_eq (c z : ℝ) (n : ℕ) :
    let x := ax c z
    let k := ak c z
    residual 1 x n = c*(x n^5+x n*k n+k n^2) ∧
    k (n+1) = k n/2+c*(x n^2+k n)*k n := by
  simp only [residual, ax, ak, active, one_mul, add_sub_cancel_left, and_self]

theorem active_bare {c z : ℝ} (hc : 0 < c) (hc' : c ≤ 1) (hz : 0 < z) :
    Bare 1 (1/2) 1 1 1 1 z (ax c z) (ak c z) := by
  refine ⟨sq_nonneg z,by simp [ak,active],by simp [ax,active,abs_of_pos (pow_pos hz 3)],?_⟩
  intro n hx _ hk _
  obtain ⟨hr,he⟩ := active_eq c z n
  rw [hr,he,abs_of_nonneg (by positivity),one_mul,one_mul]
  have ht := mul_le_mul_of_nonneg_right hc' (show 0 ≤ (ax c z n^2+ak c z n)*ak c z n by positivity)
  exact ⟨by positivity, by linarith only [ht], mul_le_of_le_one_left (by positivity) hc'⟩

theorem active_strict {c z : ℝ} (hc : 0 < c) (hz : 0 < z)
    (hp : ∀ n, 0 < ax c z n) (n : ℕ) :
    0 < ak c z n ∧ 0 < residual 1 (ax c z) n ∧ ak c z n/2 < ak c z (n+1) := by
  have hk (i : ℕ) : 0 < ak c z i := by
    induction i with
    | zero => exact pow_pos hz 2
    | succ i ih =>
      rw [(active_eq c z i).2]
      positivity
  have h := hk n
  have hx := hp n
  rw [(active_eq c z n).1, (active_eq c z n).2]
  exact ⟨h,by positivity,lt_add_of_pos_right _ (by positivity)⟩

/-- Distinct starts as small as desired. R4 keeps both maps in the box
and R5 applies to the resulting infinite sequences with a uniform constant. -/
theorem active_pair :
    ∃ δ B : ℝ, 0 < δ ∧ 0 ≤ B ∧ ∀ z w : ℝ, 0 < z → z < w → w ≤ δ →
      let x := ax 1 z
      let y := ax (1/2) w
      let k := ak 1 z
      let l := ak (1/2) w
      Bare 1 (1/2) 1 1 1 1 z x k ∧ Bare 1 (1/2) 1 1 1 1 w y l ∧ x 0 < y 0 ∧
      (∀ n, 0 < x n ∧ 0 < y n ∧ 0 < k n ∧ 0 < l n ∧
        0 < residual 1 x n ∧ 0 < residual 1 y n ∧ k n/2 < k (n+1) ∧ l n/2 < l (n+1)) ∧
      Summable (fun n => |x n-y n|) ∧
      abs ((∑' n, |x n-y n|) - |1/z-1/w|) ≤ B*(z+w) := by
  obtain ⟨δ,B,J,hδ,hB,_,h⟩ := uniform_entry (a := 1) (q := 1/2) (C := 1)
    (ρ := 1) (D := 1) (F := 1) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  refine ⟨δ,B,hδ,hB,?_⟩
  intro z w hz hzw hw x y k l
  have hw' := hz.trans hzw
  have hx := active_bare zero_lt_one le_rfl hz
  have hy := active_bare (c := 1/2) (by norm_num) (by norm_num) hw'
  have tx := h z hz (hzw.le.trans hw) x k hx
  have ty := h w hw' hw y l hy
  obtain ⟨hs,hb,_⟩ := tx.comparison ty zero_lt_one
  refine ⟨hx,hy,add_lt_add_of_lt_of_le hzw (pow_le_pow_left₀ hz.le hzw.le 3),
    ?_,hs,by simpa only [one_mul] using hb⟩
  intro n
  obtain ⟨hk,hr,hk'⟩ := active_strict zero_lt_one hz tx.positive n
  obtain ⟨hl,hu,hl'⟩ := active_strict (c := 1/2) (by norm_num) hw' ty.positive n
  exact ⟨tx.positive n,ty.positive n,hk,hl,hr,hu,hk',hl'⟩

end FSComment
