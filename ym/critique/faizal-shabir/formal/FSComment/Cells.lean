import FSComment.Windows
import FSComment.Step

/-! # Half-open cells. Every statement keeps the sample momentum explicit. -/

noncomputable section
open Filter Topology Set
namespace FSComment

variable {B M b c t : ℝ} {x : ℕ → ℝ}

theorem grid_anti (hM : 0 < M) (hb : 1 < b) : StrictAnti (down M b) :=
  strictAnti_nat_of_succ_lt fun k => (grids hM hb k).2.1

/-- Order on two covered cells needs the decrement only between them. -/
theorem cell_order {u v : ℝ} {i j : ℕ} (hM : 0 < M) (hb : 1 < b) (hc : 0 ≤ c)
    (hu : u ∈ Ico (down M b (i+1)) (down M b i))
    (hv : v ∈ Ico (down M b (j+1)) (down M b j)) (huv : u ≤ v)
    (h : ∀ k, j ≤ k → k < i → 0 < x k ∧ x (k+1) ≤ x k - c*x k ^ 3) :
    x i ≤ x j := by
  have hij : j < i+1 := (grid_anti hM hb).lt_iff_gt.1 ((hu.1.trans huv).trans_lt hv.2)
  have H (n : ℕ) (hjn : j ≤ n) (hni : n ≤ i) : x n ≤ x j := by
    induction n, hjn using Nat.le_induction with
    | base => exact le_rfl
    | succ n hjn ih =>
      obtain ⟨hp,hd⟩ := h n hjn hni
      exact hd.trans ((sub_le_self _ (by positivity)).trans (ih (by omega)))
  exact H i (by omega) le_rfl

theorem cell_cover {s : ℝ} {m : ℕ} (h : s ∈ Ico (down 1 b m) 1) :
    ∃ j < m, s ∈ Ico (down 1 b (j+1)) (down 1 b j) := by
  induction m with
  | zero =>
    have := h.1
    simp [down] at this
    exact (h.2.not_ge this).elim
  | succ m ih =>
    by_cases hc : s < down 1 b m
    · exact ⟨m, Nat.lt_succ_self m, h.1, hc⟩
    · obtain ⟨j, hj, hs⟩ := ih ⟨le_of_not_gt hc, h.2⟩
      exact ⟨j, by omega, hs⟩

theorem window_cell (hB : 0 < B) (hb : 1 < b) {m j : ℕ} (hj : j < m)
    (ht : t ∈ Ico (node b m (j+1)) (node b m j)) :
    let a := B * Real.log b
    |sample a (height a m) j / running B t - 1| ≤ 2/((m:ℝ)+1) := by
  intro a
  have hm : 1 ≤ m := by omega
  have ha : 0 < a := mul_pos hB (Real.log_pos hb)
  have hD := height_bound ha hm
  have hp : 0 < height a m := by linarith
  have hw := window_interval hB hb hm
  have hb0 : 0 < b := by linarith
  have hanti : StrictAnti (node b m) := grid_anti (by positivity) hb
  have hnode (k : ℕ) (hk : k ≤ m) :
      node b m k ∈ Icc (node b m m) (b ^ (m*(m+1))) :=
    ⟨hanti.antitone hk, (grids (by positivity : 0 < b ^ (m*(m+1))) hb k).2.2.1⟩
  have hl := hnode (j+1) hj
  have hr := hnode j hj.le
  have hmem : t ∈ Icc (node b m m) (b ^ (m*(m+1))) :=
    ⟨hl.1.trans ht.1, ht.2.le.trans hr.2⟩
  have hu := hw.pos t hmem
  have h₁ := (hw.order hB).antitoneOn hl hmem ht.1
  have h₂ := (hw.order hB).antitoneOn hmem hr ht.2.le
  have hx := sample_pos ha hp j
  have he := (profile_decrease ha hD j).trans (sub_le_self _ (by positivity))
  have hlo := div_le_div₀ hx.le he hu h₁
  have hhi := div_le_div_of_nonneg_left hx.le (hw.pos _ hr) h₂
  have hn := (abs_le.1 (window_ratio hB hb hm (j := j+1) hj).1).1
  have hn' := (abs_le.1 (window_ratio hB hb hm hj.le).1).2
  exact abs_le.2 ⟨by linarith only [hlo,hn], by linarith only [hhi,hn']⟩

/-- Uniform relative agreement is possible on fixed compact subsets of the
*rescaled* coordinate s. The physical comparison point b^(m(m+1)) s changes. -/
theorem window_compacts (hB : 0 < B) (hb : 1 < b) {S : Set ℝ}
    (hS : IsCompact S) (hsub : S ⊆ Ioo 0 1) {ε : ℝ} (hε : 0 < ε) :
    let a := B * Real.log b
    ∀ᶠ m in atTop, ∀ s ∈ S,
      (∃ j < m, s ∈ Ico (down 1 b (j+1)) (down 1 b j)) ∧
      ∀ j < m, s ∈ Ico (down 1 b (j+1)) (down 1 b j) →
        |sample a (height a m) j / running B (b^(m*(m+1)) * s) - 1| < ε := by
  intro a
  rcases S.eq_empty_or_nonempty with he | he
  · simp [he]
  obtain ⟨z,hz,hmin⟩ := hS.exists_isMinOn he continuousOn_id
  filter_upwards [(down_zero 1 hb).eventually_lt_const (hsub hz).1,
    window_error_zero.eventually_lt_const hε] with m hm he'
  intro s hs
  refine ⟨cell_cover ⟨(hm.trans_le (hmin hs)).le, (hsub hs).2⟩, ?_⟩
  intro j hj ht
  apply lt_of_le_of_lt (window_cell hB hb hj ?_) he'
  have hb0 : 0 < b := by linarith
  have hd (k : ℕ) : node b m k = b^(m*(m+1))*down 1 b k := by
    unfold node down
    ring
  rw [hd,hd]
  exact ⟨mul_le_mul_of_nonneg_left ht.1 (by positivity), mul_lt_mul_of_pos_left ht.2
    (by positivity)⟩

end FSComment
