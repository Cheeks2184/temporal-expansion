import FSComment.Entry

/-!
# Uniform control at small bare input

The drift in reciprocal (not inverse-square) coordinates is a times the
coupling.  The total absolute error in this drift is small even if the
onset of the fifth-order expansion is not uniform over the starting data.
-/
noncomputable section
open Filter Topology
namespace FSComment

variable {a q C t s A R z D F ρ : ℝ} {x K : ℕ → ℝ}

def invError (a u v : ℝ) : ℝ := 1/v - 1/u - a*u

/-- Pointwise error, before telescoping. -/
theorem invError_bound {u v k : ℝ} (ha : 0 < a) (hC : 0 ≤ C)
    (hs : 0 < s) (hu : 0 < u) (hk : 0 ≤ k) (hku : k ≤ u)
    (hweak : a*u^2 ≤ 1) (hv : s*u ≤ v)
    (hr : |v - (u-a*u^3)| ≤ C*(u^5+u*k+k^2)) :
    |invError a u v| ≤ ((a^2+2*C)*u^3 + 4*C*(k/u))/s := by
  have hv' := (mul_pos hs hu).trans_le hv
  have hId : invError a u v * (u*v) = a^2*u^5 - (1+a*u^2)*(v-(u-a*u^3)) := by
    unfold invError
    field_simp
    ring
  have h₁ : |invError a u v| * (u*v) ≤ (a^2+2*C)*u^5 + 4*C*(u*k) := by
    rw [← abs_of_pos (mul_pos hu hv'), ← abs_mul, hId]
    apply (abs_sub _ _).trans
    rw [abs_of_nonneg (by positivity : 0 ≤ a^2*u^5),abs_mul,
      abs_of_nonneg (by positivity : 0 ≤ 1+a*u^2)]
    have hl := mul_le_mul (show 1+a*u^2 ≤ 2 by linarith) hr
      (abs_nonneg _) (by norm_num)
    linarith only [hl,mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hku hk) hC]
  apply (le_div_iff₀ hs).2
  apply le_of_mul_le_mul_right _ (pow_pos hu 2)
  calc
    _ = |invError a u v| * (u*(s*u)) := by ring
    _ ≤ |invError a u v| * (u*v) := mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_left hv hu.le) (abs_nonneg _)
    _ ≤ _ := h₁.trans (le_of_eq (by field_simp))

theorem Safe.weak (h : Safe a q C t s A R) : a*R^2 ≤ 1 := by
  linarith only [h.slow,h.hs,mul_nonneg h.hC h.hR.le]

/-- Telescoping potential for both parts of the reciprocal error. -/
def capital (a C t s A u k : ℝ) : ℝ :=
  ((a^2 + 2*C)/(a/2) * (u+A*k) + (4*C)/(1-t/s)*(k/u))/s

theorem Safe.ratio (h : Safe a q C t s A R) : t/s < 1 := by
  rw [div_lt_one h.hs]
  exact h.h4.trans_le (pow_le_of_le_one h.hs.le h.hs1.le (by decide : 4 ≠ 0))

theorem Safe.capital_pos (h : Safe a q C t s A R) {u k : ℝ}
    (hu : 0 < u) (hk : 0 ≤ k) : 0 ≤ capital a C t s A u k := by
  have ha := h.ha
  have hC := h.hC
  have hs := h.hs
  have hA := h.hA
  have ht := sub_pos.mpr h.ratio
  unfold capital
  positivity

theorem Safe.inv_step (h : Safe a q C t s A R) (hl : LocalStep a q C R x K)
    {n : ℕ} (hp : 0 < x n) (hk : 0 ≤ K n) (hx : K n ≤ x n) (hb : x n+A*K n ≤ R) :
    |invError a (x n) (x (n+1))| ≤ capital a C t s A (x n) (K n) -
      capital a C t s A (x (n+1)) (K (n+1)) := by
  obtain ⟨hsx,_,htk,_,hcost⟩ := h.step hl hp hk hx hb
  have hr : x n ≤ R := by linarith [mul_nonneg h.hA hk]
  have hweak := (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hp.le hr 2) h.ha.le).trans h.weak
  apply (invError_bound h.ha h.hC h.hs hp hk hx hweak hsx (hl n hp hr hk (hx.trans hr)).2.2).trans
  have ht := sub_pos.mpr h.ratio
  have hc := h.hC
  have ha := h.ha
  have h₁ : (a^2+2*C)*x n^3 ≤
      (a^2+2*C)/(a/2) * ((x n+A*K n) - (x (n+1)+A*K (n+1))) := by
    rw [div_mul_eq_mul_div,le_div_iff₀ (by positivity : 0 < a/2)]
    linarith only [mul_le_mul_of_nonneg_left (show a/2*x n^3 ≤
      x n+A*K n-(x (n+1)+A*K (n+1)) by linarith only [hcost])
      (by positivity : 0 ≤ a^2+2*C)]
  have h₂ : 4*C*(K n/x n) ≤
      (4*C)/(1-t/s) * (K n/x n-K (n+1)/x (n+1)) := by
    have hv : K (n+1)/x (n+1) ≤ (t/s)*(K n/x n) := by
      rw [div_mul_div_comm]
      exact div_le_div₀ (mul_nonneg h.ht hk) htk (mul_pos h.hs hp) hsx
    rw [div_mul_eq_mul_div,le_div_iff₀ ht]
    linarith only [mul_le_mul_of_nonneg_left hv (by positivity : 0 ≤ 4*C)]
  unfold capital
  rw [← sub_div]
  apply div_le_div_of_nonneg_right _ h.hs.le
  linarith only [h₁,h₂]

/-- Only the initial estimates and local step law are data. -/
structure Bare (a q C ρ D F z : ℝ) (x K : ℕ → ℝ) : Prop where
  lower : 0 ≤ K 0
  upper : K 0 ≤ D*z^2
  scalar : |x 0-z| ≤ F*z^3
  step : LocalStep a q C ρ x K

/-- Controls for one sequence, with constants independent of its starting scale. -/
structure Tracked (a B J z : ℝ) (x K : ℕ → ℝ) : Prop where
  positive : ∀ n, 0 < x n
  small : ∀ n, a*x n^2 ≤ 1
  leading : Leading a x
  activity : Summable K
  total : (∑' n, K n) ≤ J*z^2
  errors : ∀ m, |1/x 0-1/z| +
    ∑ n ∈ Finset.range m, |invError a (x n) (x (n+1))| ≤ B*z

/-- The constants start with a bound on the initial potential. -/
def budget (a C t s A D F : ℝ) : ℝ :=
  2*F + ((a^2+2*C)/(a/2)*(2+A) + 4*C/(1-t/s)*(2*D))/s

theorem Safe.initial (h : Safe a q C t s A R)
    {u k : ℝ} (hD : 0 ≤ D) (hF : 0 ≤ F) (hz : 0 < z)
    (hm : F*z^2 ≤ 1/2) (hd : D*z ≤ 1/2)
    (hk' : k ≤ D*z^2) (hu : |u-z| ≤ F*z^3) :
    |1/u-1/z| + capital a C t s A u k ≤ budget a C t s A D F * z := by
  obtain ⟨hl,hh⟩ := abs_le.mp hu
  have hzo := mul_le_mul_of_nonneg_right hm hz.le
  have h₀ : z/2 ≤ u := by linarith only [hl,hzo]
  have hp : 0 < u := (half_pos hz).trans_le h₀
  have h₁ : |1/u-1/z| ≤ 2*F*z := by
    rw [show 1/u-1/z = (z-u)/(u*z) by field_simp,abs_div,abs_sub_comm,
      abs_of_pos (mul_pos hp hz),div_le_iff₀ (mul_pos hp hz)]
    apply hu.trans
    linarith only [mul_le_mul_of_nonneg_right h₀ (show 0 ≤ F*z^2 by positivity)]
  have h₂ : u+A*k ≤ (2+A)*z := by
    have h₃ : k ≤ z := by linarith only [hk',mul_le_mul_of_nonneg_right hd hz.le,hz]
    linarith only [hh,hzo,hz,mul_le_mul_of_nonneg_left h₃ h.hA]
  have h₃ : k/u ≤ 2*D*z := by
    rw [div_le_iff₀ hp]
    linarith only [hk',mul_le_mul_of_nonneg_left h₀ (mul_nonneg hD hz.le)]
  have ha := h.ha
  have hC := h.hC
  have hs := h.hs
  have ht := sub_pos.mpr h.ratio
  unfold budget capital
  rw [add_mul _ (_ / _), div_mul_eq_mul_div (_+_) s z, add_mul _ (_ * (2*D)),
    mul_assoc _ (2+A),mul_assoc _ (2*D)]
  exact add_le_add h₁ (div_le_div_of_nonneg_right (add_le_add
    (mul_le_mul_of_nonneg_left h₂ (by positivity))
    (mul_le_mul_of_nonneg_left h₃ (by positivity))) hs.le)

theorem Safe.tracked (h : Safe a q C t s A R) (hr : R ≤ ρ)
    (hD : 0 ≤ D) (hF : 0 ≤ F) (hz : 0 < z)
    (hm : F*z^2 ≤ 1/2) (hd : D*z ≤ 1/2)
    (hB : Bare a q C ρ D F z x K) (hp : 0 < x 0)
    (hx : K 0 ≤ x 0) (hi : x 0 + A*K 0 ≤ R) :
    Tracked a (budget a C t s A D F) (D/(1-t)) z x K := by
  have hl : LocalStep a q C R x K := fun n h₁ h₂ h₃ h₄ =>
    hB.step n h₁ (h₂.trans hr) h₃ (h₄.trans hr)
  have ho := h.orbit hl hp hB.lower hx hi
  have hf := (h.regular hl hp hB.lower hx hi).2.2
  refine ⟨fun n => (ho n).1, ?_, hf.leading, ?_, ?_, ?_⟩
  · intro n
    obtain ⟨hn,hk,_,hb⟩ := ho n
    exact (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hn.le
      (show x n ≤ R by linarith [mul_nonneg h.hA hk]) 2) h.ha.le).trans h.weak
  · exact (h.regular hl hp hB.lower hx hi).1.geometric.summable
  · have ht := sub_pos.mpr h.ht1
    apply Real.tsum_le_of_sum_range_le (fun i => (ho i).2.1)
    intro n
    have he (j : ℕ) : K j ≤ K j/(1-t) - K (j+1)/(1-t) := by
      obtain ⟨hn,hk,hx',hb⟩ := ho j
      rw [← sub_div,le_div_iff₀ ht]
      linarith only [(h.step hl hn hk hx' hb).2.2.1]
    apply (Finset.sum_le_sum (s := Finset.range n) (fun i _ => he i)).trans
    rw [Finset.sum_range_sub' (fun j => K j/(1-t)), div_mul_eq_mul_div]
    exact (sub_le_self _ (div_nonneg (ho n).2.1 ht.le)).trans
      (div_le_div_of_nonneg_right hB.upper ht.le)
  · intro m
    apply le_trans _ (h.initial hD hF hz hm hd hB.upper hB.scalar)
    apply add_le_add le_rfl
    have he (n : ℕ) := h.inv_step hl (ho n).1 (ho n).2.1 (ho n).2.2.1 (ho n).2.2.2
    apply (Finset.sum_le_sum (s := Finset.range m) (fun i _ => he i)).trans
    rw [Finset.sum_range_sub' (fun i => capital a C t s A (x i) (K i))]
    exact sub_le_self _ (h.capital_pos (ho m).1 (ho m).2.1)

/-- One threshold and both constants work for every small bare input. -/
theorem uniform_entry (ha : 0 < a) (hq : 0 ≤ q) (hq' : q < 1) (hC : 0 ≤ C)
    (hρ : 0 < ρ) (hD : 0 ≤ D) (hF : 0 ≤ F) :
    ∃ δ B J : ℝ, 0 < δ ∧ 0 ≤ B ∧ 0 ≤ J ∧
      ∀ z : ℝ, 0 < z → z ≤ δ → ∀ x K, Bare a q C ρ D F z x K → Tracked a B J z x K := by
  obtain ⟨t,s,A,R,_,hr,h⟩ := safe_exists ha hq hq' hC hρ
  obtain ⟨δ,hδ,init⟩ := small_bare_entry h.hA h.hR hD hF
  have hlim := tendsto_id.mono_left (nhdsWithin_le_nhds (s := Set.Ioi (0:ℝ)) (a := 0))
  have h₁ : Tendsto (fun r : ℝ => F*r^2) (𝓝[>] 0) (𝓝 0) := by
    simpa using (hlim.pow 2).const_mul F
  have h₂ : Tendsto (fun r : ℝ => D*r) (𝓝[>] 0) (𝓝 0) := by
    simpa using hlim.const_mul D
  obtain ⟨ε,hε,hε',h1,h2⟩ := ((eventually_mem_set.mpr
    (self_mem_nhdsWithin : Set.Ioi (0:ℝ) ∈ 𝓝[>] 0)).and ((hlim.eventually_le_const hδ).and
      ((h₁.eventually_le_const (by norm_num : (0:ℝ) < 1/2)).and
       (h₂.eventually_le_const (by norm_num : (0:ℝ) < 1/2))))).exists
  have hs := h.hs
  have ht := sub_pos.mpr h.ht1
  have hts := sub_pos.mpr h.ratio
  have hA := h.hA
  refine ⟨ε,budget a C t s A D F,D/(1-t),hε,?_,by positivity,?_⟩
  · unfold budget
    positivity
  intro z hz hze u k hb
  obtain ⟨hp,hk,hi⟩ := init z (u 0) (k 0) hz (hze.trans hε') hb.lower hb.upper hb.scalar
  exact h.tracked hr hD hF hz
    ((mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hz.le hze 2) hF).trans h1)
    ((mul_le_mul_of_nonneg_left hze hD).trans h2) hb hp hk hi

end FSComment
