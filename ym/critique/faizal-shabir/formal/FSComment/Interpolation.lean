import FSComment.Glue
import FSComment.Step

/-!
# A differentiable replacement for the step function in Theorem 10.7

In the variable μ the derivative is classical, including at the grid nodes.
Every estimate below is uniform on one whole tail, not just along the nodes.
-/
noncomputable section
open Filter Topology Set
namespace FSComment

def logStep (M b u : ℝ) := (Real.log u - Real.log M) / Real.log b

/-- The auxiliary d is the classical derivative everywhere on a momentum tail,
and is continuous there. No smoothness outside that tail is imposed. -/
structure SmoothTail (B M b L : ℝ) (x : ℕ → ℝ) (f d : ℝ → ℝ) : Prop where
  nonneg : 0 ≤ L
  zero : Tendsto f atTop (𝓝 0)
  nodes : ∀ᶠ n in atTop, f (up M b n) = x n
  regular : ∀ᶠ u in atTop, 0 < f u ∧ HasDerivAt f (d u) u ∧
    ContinuousAt d u ∧ |u*d u+B*f u^3| ≤ L*f u^5

variable {B M b L C : ℝ} {x : ℕ → ℝ} {f d : ℝ → ℝ}

theorem log_nodes (hM : 0 < M) (hb : 1 < b) (n : ℕ) :
    logStep M b (up M b n) = n := by
  have hp : 0 < b := by linarith
  rw [logStep,up, Real.log_mul hM.ne' (pow_pos hp n).ne', Real.log_pow,
    add_sub_cancel_left,mul_div_cancel_right₀ _ (Real.log_pos hb).ne']

theorem Fifth.interpolate (h : Fifth (B*Real.log b) C x) (hM : 0 < M) (hb : 1 < b) :
    let a := B*Real.log b
    let f := spline a x ∘ logStep M b
    let d := fun u : ℝ => velocity a x (logStep M b u)*(u⁻¹/Real.log b)
    SmoothTail B M b (32*(2*C+33*a^2)/Real.log b) x f d := by
  intro a f d
  have hl := Real.log_pos hb
  have hC := h.2.1
  have ht : Tendsto (logStep M b) atTop atTop := by
    unfold logStep
    simp only [sub_eq_add_neg]
    exact (tendsto_atTop_add_const_right _ (-Real.log M)
      Real.tendsto_log_atTop).atTop_div_const hl
  obtain ⟨hz,he⟩ := h.spline_control
  refine ⟨by positivity,hz.comp ht,?_,?_⟩
  · filter_upwards with n
    rw [show f (up M b n) = spline a x (logStep M b (up M b n)) from rfl,
      log_nodes hM hb, (spline_node a x n).1]
  · filter_upwards [eventually_gt_atTop (0:ℝ),ht.eventually (eventually_ge_atTop 1),
      ht.eventually he] with u hu hs hr
    have hg : HasDerivAt (logStep M b) (u⁻¹/Real.log b) u :=
      ((Real.hasDerivAt_log hu.ne').sub_const (Real.log M)).div_const (Real.log b)
    obtain ⟨hv,hv'⟩ := spline_smooth a x hs
    refine ⟨hr.1,hv.comp u hg,?_,?_⟩
    · exact (hv'.comp hg.continuousAt).mul
        ((continuousAt_id.inv₀ hu.ne').div_const (Real.log b))
    · rw [show u*d u + B*f u^3 = (velocity a x (logStep M b u) +
          a*(spline a x (logStep M b u))^3) / Real.log b by
            dsimp [d,f,a]; field_simp, abs_div,abs_of_pos hl,
          div_mul_eq_mul_div]
      exact div_le_div_of_nonneg_right hr.2 hl.le

theorem SmoothTail.step (h : SmoothTail B M b L x f d)
    (hB : 0 < B) (hM : 0 < M) (hb : 1 < b) :
    Fifth (B*Real.log b) (L*Real.log b + 9/2*(B*Real.log b)^2) x := by
  have hu : Tendsto (up M b) atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt hb).const_mul_atTop hM
  have hl := Real.log_pos hb
  have hL := h.nonneg
  have hz : Tendsto x atTop (𝓝 0) := (h.zero.comp hu).congr' h.nodes
  have hm : Tendsto (fun u => L*f u^2) atTop (𝓝 0) := by
    simpa using (h.zero.pow 2).const_mul L
  have hn : Tendsto (fun n => 3*(B*Real.log b)*x n^2) atTop (𝓝 0) := by
    simpa using (hz.pow 2).const_mul (3*(B*Real.log b))
  obtain ⟨u₀,h₀⟩ := eventually_atTop.1
    (h.regular.and (hm.eventually_le_const (half_pos hB)))
  refine ⟨by positivity,by positivity,hz,?_⟩
  filter_upwards [hu.eventually (eventually_ge_atTop u₀), h.nodes,
    (tendsto_add_atTop_nat 1).eventually h.nodes,
    hn.eventually_le_const zero_lt_one] with n hu₀ hx hy hsmall
  obtain ⟨_,_,_,hp,ht,_,he⟩ := grids hM hb n
  have hi : WeakInterval B L (up M b n) (up M b (n+1)) f :=
    ⟨hp,ht,fun _ hv => (h₀ _ (hu₀.trans hv.1)).1.1,
      fun _ hv => (h₀ _ (hu₀.trans hv.1)).1.2.1.continuousAt.continuousWithinAt,
      fun _ hv => (h₀ _ (hu₀.trans hv.1.le)).2,fun v hv =>
        ⟨d v,(h₀ _ (hu₀.trans hv.1.le)).1.2.1,(h₀ _ (hu₀.trans hv.1.le)).1.2.2.2⟩⟩
  have hv := (hi.both_signs hB hL (by rw [he,hx];exact hsmall)).2.1
  rw [he,hx,hy] at hv
  exact ⟨hx ▸ (h₀ _ hu₀).1.1,hv⟩

/-- An exact interpolation theorem on the increasing grid. -/
theorem smooth_iff (hB : 0 < B) (hM : 0 < M) (hb : 1 < b) :
    (∃ C, Fifth (B*Real.log b) C x) ↔ (∃ L f d, SmoothTail B M b L x f d) := by
  constructor
  · rintro ⟨_,h⟩
    exact ⟨_,_,_,h.interpolate hM hb⟩
  · rintro ⟨_,_,_,h⟩
    exact ⟨_,h.step hB hM hb⟩

end FSComment
