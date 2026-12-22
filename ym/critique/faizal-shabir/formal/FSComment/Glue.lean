import FSComment.Hermite

/-!
# The cubic pieces give one curve, also at the lattice nodes

All differentiability statements here are classical. At an integer we glue
the two within-derivatives and check continuity of the common derivative.
-/
noncomputable section
open Filter Topology Set
namespace FSComment

def spline (a : ℝ) (x : ℕ → ℝ) (t : ℝ) :=
  arc a (x ⌊t⌋₊) (x (⌊t⌋₊+1)) (t-⌊t⌋₊)
def velocity (a : ℝ) (x : ℕ → ℝ) (t : ℝ) :=
  slope a (x ⌊t⌋₊) (x (⌊t⌋₊+1)) (t-⌊t⌋₊)

variable {x : ℕ → ℝ} {t a C : ℝ} {n : ℕ}

theorem spline_node (a : ℝ) (x : ℕ → ℝ) (n : ℕ) :
    spline a x n = x n ∧ velocity a x n = -a*x n^3 := by
  rw [spline,velocity,Nat.floor_natCast,sub_self]
  exact ⟨(arc_ends ..).1,(arc_ends ..).2.2.1⟩

theorem spline_cell (a : ℝ) (x : ℕ → ℝ) (ht : t ∈ Icc (n:ℝ) (n+1)) :
    spline a x t = arc a (x n) (x (n+1)) (t-n) ∧
    velocity a x t = slope a (x n) (x (n+1)) (t-n) := by
  rcases lt_or_eq_of_le ht.2 with hv | hv
  · have hf := (Nat.floor_eq_iff ((Nat.cast_nonneg _).trans ht.1)).mpr ⟨ht.1,hv⟩
    rw [spline,velocity,hf]
    exact ⟨rfl,rfl⟩
  · have he : t = ((n+1:ℕ):ℝ) := by simpa using hv
    rw [show t-(n:ℝ)=1 by linarith,he,(spline_node a x (n+1)).1,
      (spline_node a x (n+1)).2]
    exact ⟨(arc_ends ..).2.1.symm,(arc_ends ..).2.2.2.symm⟩

theorem cell_deriv (a : ℝ) (x : ℕ → ℝ) (ht : t ∈ Icc (n:ℝ) (n+1)) :
    HasDerivWithinAt (spline a x) (velocity a x t) (Icc (n:ℝ) (n+1)) t ∧
    ContinuousWithinAt (velocity a x) (Icc (n:ℝ) (n+1)) t := by
  have hd : HasDerivAt (fun v : ℝ => arc a (x n) (x (n+1)) (v-n))
      (slope a (x n) (x (n+1)) (t-n)) t := by
    simpa [Function.comp_def] using (arc_deriv a (x n) (x (n+1)) (t-n)).comp t
      ((hasDerivAt_id' t).sub_const (n:ℝ))
  have hc : ContinuousAt (fun v : ℝ => slope a (x n) (x (n+1)) (v-n)) t := by
    unfold slope
    fun_prop
  rw [(spline_cell a x ht).2]
  exact ⟨hd.hasDerivWithinAt.congr_of_mem (fun _ h => (spline_cell a x h).1) ht,
    hc.continuousWithinAt.congr_of_mem (fun _ h => (spline_cell a x h).2) ht⟩

theorem spline_smooth (a : ℝ) (x : ℕ → ℝ) (ht : 1 ≤ t) :
    HasDerivAt (spline a x) (velocity a x t) t ∧ ContinuousAt (velocity a x) t := by
  have hf := Nat.floor_le (zero_le_one.trans ht)
  have hu := Nat.lt_floor_add_one t
  have h := cell_deriv a x (t := t) (n := ⌊t⌋₊) ⟨hf,hu.le⟩
  rcases lt_or_eq_of_le hf with hh | hh
  · have hn := Icc_mem_nhds hh hu
    exact ⟨h.1.hasDerivAt hn,h.2.continuousAt hn⟩
  · have hp := (Nat.one_le_floor_iff t).mpr ht
    obtain ⟨k,hk⟩ : ∃ k : ℕ, ⌊t⌋₊ = k+1 := ⟨⌊t⌋₊-1,by omega⟩
    have he : (k:ℝ)+1 = t := by simpa [hk] using hh
    have hl := cell_deriv a x (t := t) (n := k) ⟨by linarith,he.ge⟩
    have hn : Icc (k:ℝ) (k+1) ∪ Icc (⌊t⌋₊:ℝ) (⌊t⌋₊+1) ∈ 𝓝 t := by
      apply mem_of_superset (Ioo_mem_nhds (show (k:ℝ) < t by linarith) hu)
      intro z hz
      rcases le_total z t with hn' | hn'
      · exact Or.inl ⟨hz.1.le,hn'.trans he.ge⟩
      · exact Or.inr ⟨hf.trans hn',hz.2.le⟩
    exact ⟨(hl.1.union h.1).hasDerivAt hn,(hl.2.union h.2).continuousAt hn⟩

theorem Fifth.spline_control (h : Fifth a C x) :
    Tendsto (spline a x) atTop (𝓝 0) ∧
    ∀ᶠ t in atTop, 0 < spline a x t ∧
      |velocity a x t + a*(spline a x t)^3| ≤ 32*(2*C+33*a^2)*(spline a x t)^5 := by
  obtain ⟨ha,hC,hz,he⟩ := h
  have hc : Tendsto (fun n => C*x n^2) atTop (𝓝 0) := by
    simpa using (hz.pow 2).const_mul C
  have hu : Tendsto (fun n => 6*a*x n^2) atTop (𝓝 0) := by
    simpa using (hz.pow 2).const_mul (6*a)
  have hf := tendsto_nat_floor_atTop (α := ℝ)
  have hall : ∀ᶠ t : ℝ in atTop, 0 < spline a x t ∧ spline a x t ≤ 2*x ⌊t⌋₊ ∧
      |velocity a x t + a*(spline a x t)^3| ≤ 32*(2*C+33*a^2)*(spline a x t)^5 := by
    filter_upwards [eventually_ge_atTop (0:ℝ),hf.eventually he,
      hf.eventually ((tendsto_add_atTop_nat 1).eventually he),
      hf.eventually (hc.eventually_le_const ha),
      hf.eventually (hu.eventually_le_const zero_lt_one)] with t ht hx hy h₁ h₂
    have hs : t-⌊t⌋₊ ∈ Icc (0:ℝ) 1 :=
      ⟨sub_nonneg.mpr (Nat.floor_le ht),by linarith only [Nat.lt_floor_add_one t]⟩
    have hb := arc_control ha hC hx.1 hy.1 hx.2 h₁ h₂ hs
    exact ⟨(half_pos hx.1).trans_le hb.2.1,hb.2.2.1,hb.2.2.2⟩
  refine ⟨?_,hall.mono fun _ ht => ⟨ht.1,ht.2.2⟩⟩
  have hlim : Tendsto (fun t : ℝ => 2*x ⌊t⌋₊) atTop (𝓝 0) := by
    simpa [Function.comp_def] using (hz.comp hf).const_mul 2
  exact squeeze_zero' (hall.mono fun _ ht => ht.1.le) (hall.mono fun _ ht => ht.2.1) hlim

end FSComment
