import FSComment.Mixed
import FSComment.Correction

/-!
# Small entry with the auxiliary coordinate controlled by the coupling

The step assumptions are local. They are imposed only at actual inputs
in a small box. The conclusion proves that these inputs stay in range.
The proof never assumes convergence, a lower decay rate or a leading law.
-/
noncomputable section
open Filter Topology Set
namespace FSComment

variable {a q C t s A R : ℝ} {x K : ℕ → ℝ}

/-- Sufficient numerical choices for a small invariant region. -/
structure Safe (a q C t s A R : ℝ) : Prop where
  ha : 0 < a
  hq : 0 ≤ q
  hC : 0 ≤ C
  ht : 0 ≤ t
  ht1 : t < 1
  hs : 0 < s
  hs1 : s < 1
  h4 : t < s^4
  hA : 0 ≤ A
  price : 2*C ≤ A*(1-t)
  hR : 0 < R
  hR1 : R ≤ 1
  small : C*R^2 ≤ a/2
  shrink : q + C*(R^2 + R) ≤ t
  slow : (3*a/2)*R^2 + 2*C*R ≤ 1-s

theorem safe_exists (ha : 0 < a) (hq : 0 ≤ q) (hq' : q < 1) (hC : 0 ≤ C)
    {radius : ℝ} (hRad : 0 < radius) :
    ∃ t s A R, 0 < t ∧ R ≤ radius ∧ Safe a q C t s A R := by
  let t := (1+q)/2
  let s := (7+t)/8
  let A := 2*C/(1-t)
  have ht : 0 ≤ t := by dsimp [t]; linarith
  have ht' : t < 1 := by dsimp [t]; linarith
  have hqt : q < t := by dsimp [t]; linarith
  have hs : 0 < s := by dsimp [s]; linarith
  have hs' : s < 1 := by dsimp [s]; linarith
  have hs4 : t < s^4 := by
    have ht0 : t = 8*s-7 := by dsimp [s]; ring
    linarith only [hs',ht0,mul_nonneg (sq_nonneg (s-1))
      (by positivity : 0 ≤ s^2+2*s+3)]
  have hA : 0 ≤ A := div_nonneg (by positivity) (sub_pos.mpr ht').le
  have hind : Tendsto (fun r : ℝ => r) (𝓝[>] 0) (𝓝 0) := tendsto_nhdsWithin_of_tendsto_nhds
    tendsto_id
  have H : ∀ᶠ r : ℝ in 𝓝[>] 0, 0 < r ∧ r ≤ 1 ∧ C*r^2 ≤ a/2 ∧
      q+C*(r^2+r) ≤ t ∧ (3*a/2)*r^2+2*C*r ≤ 1-s := by
    have h₁ : Tendsto (fun r : ℝ => C*r^2) (𝓝[>] 0) (𝓝 0) := by
      simpa using (hind.pow 2).const_mul C
    have h₂ : Tendsto (fun r : ℝ => q+C*(r^2+r)) (𝓝[>] 0) (𝓝 q) := by
      simpa using (((hind.pow 2).add hind).const_mul C).const_add q
    have h₃ : Tendsto (fun r : ℝ => (3*a/2)*r^2+2*C*r) (𝓝[>] 0) (𝓝 0) := by
      simpa using ((hind.pow 2).const_mul (3*a/2)).add (hind.const_mul (2*C))
    filter_upwards [self_mem_nhdsWithin,hind.eventually_le_const zero_lt_one,
      h₁.eventually_le_const (half_pos ha),h₂.eventually_le_const hqt,
      h₃.eventually_le_const (sub_pos.mpr hs')] with r hr h1 h2 h3 h4
    exact ⟨hr,h1,h2,h3,h4⟩
  obtain ⟨r,hr0,hr,h1,h2,h3,h4⟩ := ((hind.eventually_le_const hRad).and H).exists
  exact ⟨t,s,A,r,lt_of_le_of_lt hq hqt,hr0,ha,hq,hC,ht,ht',hs,hs',hs4,hA,
    le_of_eq (div_mul_cancel₀ (2*C) (sub_pos.mpr ht').ne').symm,hr,h1,h2,h3,h4⟩

/-- Local scalar and norm inequalities with no assertion outside the box. -/
def LocalStep (a q C R : ℝ) (x K : ℕ → ℝ) : Prop :=
  ∀ n, 0 < x n → x n ≤ R → 0 ≤ K n → K n ≤ R →
    0 ≤ K (n+1) ∧ K (n+1) ≤ q*K n+C*(x n^2+K n)*K n ∧
    |residual a x n| ≤ C*(x n^5+x n*K n+K n^2)

/-- Price the transient forcing by the drop in K. -/
theorem Safe.step (h : Safe a q C t s A R) (hl : LocalStep a q C R x K)
    {n : ℕ} (hp : 0 < x n) (hk : 0 ≤ K n) (hx : K n ≤ x n) (hb : x n+A*K n ≤ R) :
    s*x n ≤ x (n+1) ∧ 0 ≤ K (n+1) ∧ K (n+1) ≤ t*K n ∧ K (n+1) ≤ x (n+1) ∧
      x (n+1)+A*K (n+1) ≤ x n+A*K n - (a/2)*x n^3 := by
  have hC := h.hC
  have ha := h.ha
  have hA := h.hA
  have hu : x n ≤ R := by linarith [mul_nonneg hA hk]
  have hkR := hx.trans hu
  obtain ⟨hkn,hkstep,hres⟩ := hl n hp hu hk hkR
  have hkg : K (n+1) ≤ t*K n := by
    apply hkstep.trans
    rw [← add_mul]
    exact mul_le_mul_of_nonneg_right ((add_le_add_right
      (mul_le_mul_of_nonneg_left (add_le_add (pow_le_pow_left₀ hp.le hu 2) hkR) hC) _).trans
        h.shrink) hk
  have hsq := pow_le_pow_left₀ hp.le hu 2
  have hr : |residual a x n| ≤ a/2*x n^3+2*C*x n*K n := by
    have hh : C*x n^2 ≤ a/2 := (mul_le_mul_of_nonneg_left hsq hC).trans h.small
    apply hres.trans
    linarith only [mul_le_mul_of_nonneg_right hh (pow_nonneg hp.le 3),
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hx hk) hC]
  obtain ⟨hlo,hhi⟩ := abs_le.mp hr
  unfold residual at hlo hhi
  have hu' : 3*a/2*x n^2+2*C*K n ≤ 1-s :=
    (add_le_add (mul_le_mul_of_nonneg_left hsq (by positivity))
      (mul_le_mul_of_nonneg_left hkR (by positivity))).trans h.slow
  have hx' : s*x n ≤ x (n+1) := by
    linarith only [hlo,mul_le_mul_of_nonneg_right hu' hp.le]
  have hts := h.h4.le.trans (pow_le_of_le_one h.hs.le h.hs1.le (by decide : 4 ≠ 0))
  refine ⟨hx',hkn,hkg,hkg.trans ((mul_le_mul hts hx hk h.hs.le).trans hx'),?_⟩
  have hu1 := hu.trans h.hR1
  linarith only [hhi, mul_le_mul_of_nonneg_left hkg hA,
    mul_le_mul_of_nonneg_right h.price hk,
    mul_le_mul_of_nonneg_left hu1 (show 0 ≤ 2*C*K n by positivity)]

theorem Safe.orbit (h : Safe a q C t s A R) (hl : LocalStep a q C R x K)
    (hp : 0 < x 0) (hk : 0 ≤ K 0) (hx : K 0 ≤ x 0) (hb : x 0+A*K 0 ≤ R) (n : ℕ) :
    0 < x n ∧ 0 ≤ K n ∧ K n ≤ x n ∧ x n + A*K n ≤ R := by
  induction n with
  | zero => exact ⟨hp,hk,hx,hb⟩
  | succ n ih =>
    obtain ⟨hs,hk',_,hle,hcost⟩ := h.step hl ih.1 ih.2.1 ih.2.2.1 ih.2.2.2
    exact ⟨(mul_pos h.hs ih.1).trans_le hs,hk',hle,
      hcost.trans ((sub_le_self _ (mul_nonneg (half_pos h.ha).le
        (pow_nonneg ih.1.le _))).trans ih.2.2.2)⟩

theorem Safe.regular (h : Safe a q C t s A R) (hl : LocalStep a q C R x K)
    (hp : 0 < x 0) (hk : 0 ≤ K 0) (hx : K 0 ≤ x 0) (hb : x 0+A*K 0 ≤ R) :
    Mixed a q C x K ∧ Geometric (fun n => K n / x n ^ 4) ∧ Fifth a (3*C) x := by
  have ha := h.ha
  have hA := h.hA
  have ho := h.orbit hl hp hk hx hb
  have H (n : ℕ) := h.step hl (ho n).1 (ho n).2.1 (ho n).2.2.1 (ho n).2.2.2
  have hc : Summable (fun n => x n ^ 3) := by
    apply summable_cost (p := fun n => (x n+A*K n)/(a/2)) (r := fun _ => 0) summable_zero
    filter_upwards with n
    have hn := (ho n).1
    have hn' := (ho n).2.1
    refine ⟨by positivity,by positivity,le_rfl,?_⟩
    rw [add_zero,← sub_div, le_div_iff₀ (by positivity)]
    linarith only [(H n).2.2.2.2]
  have hz : Tendsto x atTop (𝓝 0) := by
    refine tendsto_order.2 ⟨fun _ hl => Eventually.of_forall fun n =>
      hl.trans (ho n).1,?_⟩
    intro b hb'
    filter_upwards [hc.tendsto_atTop_zero.eventually_lt_const
      (pow_pos hb' 3)] with n hn
    exact lt_of_not_ge fun hbn => hn.not_ge (pow_le_pow_left₀ hb'.le hbn 3)
  have hr : Geometric (fun n => K n/x n^4) := by
    have hs := h.hs
    refine ⟨t/s^4, div_nonneg h.ht (by positivity), (div_lt_one (by positivity)).2 h.h4, ?_⟩
    filter_upwards with n
    have hn := (ho n).1
    have hk' := (ho n).2.1
    refine ⟨by positivity,?_⟩
    rw [div_mul_div_comm,← mul_pow]
    exact div_le_div₀ (mul_nonneg h.ht hk') (H n).2.2.1 (by positivity)
      (pow_le_pow_left₀ (by positivity) (H n).1 4)
  have hm : Mixed a q C x K := by
    refine ⟨ha, ⟨h.hq, ?_⟩,h.hC,hz,?_,?_⟩
    · have hC := h.hC
      have hR := h.hR
      linarith [h.shrink, h.ht1,show 0 ≤ C*(R^2+R) by positivity]
    · exact squeeze_zero (fun n => (ho n).2.1) (fun n => (ho n).2.2.1) hz
    · filter_upwards with n
      obtain ⟨hn,hn',hle,hr⟩ := ho n
      have hR : x n ≤ R := by linarith [mul_nonneg hA hn']
      exact ⟨hn, hn', (hl n hn hR hn' (hle.trans hR)).2⟩
  refine ⟨hm,hr,ha,mul_nonneg (by norm_num) h.hC,hz,?_⟩
  filter_upwards [hr.summable.tendsto_atTop_zero.eventually_le_const zero_lt_one,
    hm.bounds,hz.eventually_le_const zero_lt_one] with n hn hb' h1
  have hv := hb'.1
  exact ⟨hv,hm.small_error hv hb'.2.1 h1 hb'.2.2.2 ((div_le_one (by positivity)).1 hn)⟩

/-- The estimates for entry after Lemma 10.5, when available in the
coordinates of the mixed recurrence, suffice at small enough input. -/
theorem small_bare_entry {D B : ℝ} (hA : 0 ≤ A) (hR : 0 < R) (hD : 0 ≤ D) (hB : 0 ≤ B) :
    ∃ δ > 0, ∀ g u k : ℝ, 0 < g → g ≤ δ → 0 ≤ k → k ≤ D*g^2 → |u-g| ≤ B*g^3 →
      0 < u ∧ k ≤ u ∧ u + A*k ≤ R := by
  have hg : Tendsto (fun r : ℝ => r) (𝓝[>] 0) (𝓝 0) := tendsto_nhdsWithin_of_tendsto_nhds
    tendsto_id
  have h₁ : Tendsto (fun r : ℝ => B*r^2) (𝓝[>] 0) (𝓝 0) := by
    simpa using (hg.pow 2).const_mul B
  have h₂ : Tendsto (fun r : ℝ => D*r) (𝓝[>] 0) (𝓝 0) := by
    simpa using hg.const_mul D
  have h₃ : Tendsto (fun r : ℝ => (2+A)*r) (𝓝[>] 0) (𝓝 0) := by
    simpa using hg.const_mul (2+A)
  obtain ⟨δ,hδ,h1,h2,h3⟩ := ((eventually_mem_set.mpr
    (self_mem_nhdsWithin : Ioi (0:ℝ) ∈ 𝓝[>] 0)).and
    ((h₁.eventually_le_const (by norm_num : (0:ℝ) < 1/2)).and
    ((h₂.eventually_le_const (by norm_num : (0:ℝ) < 1/2)).and (h₃.eventually_le_const hR)))).exists
  refine ⟨δ,hδ,?_⟩
  intro g u k hp hd _ hk hu
  have he := (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hp.le hd 2) hB).trans h1
  have hle := (mul_le_mul_of_nonneg_left hd hD).trans h2
  have hk' : k ≤ g/2 := by linarith [mul_le_mul_of_nonneg_right hle hp.le]
  obtain ⟨hlo,hhi⟩ := abs_le.mp hu
  have hcost := mul_le_mul_of_nonneg_right he hp.le
  exact ⟨by linarith,by linarith, by
    linarith [mul_le_mul_of_nonneg_left (show k ≤ g by linarith) hA,
      mul_le_mul_of_nonneg_left hd (show 0 ≤ 2+A by positivity)]⟩

/-- Joint implication of cubic bare matching, a quadratic bound on the
initial activity, and *local* homogeneous estimates in the very same chart. -/
theorem from_bare {B D radius : ℝ} (ha : 0 < a) (hq : 0 ≤ q) (hq' : q < 1)
    (hC : 0 ≤ C) (hR : 0 < radius) (hD : 0 ≤ D) (hB : 0 ≤ B) :
    ∃ δ > 0, ∀ (g : ℝ) (u k : ℕ → ℝ), 0 < g → g ≤ δ → 0 ≤ k 0 →
      k 0 ≤ D*g^2 → |u 0-g| ≤ B*g^3 → LocalStep a q C radius u k →
        (∀ n, 0 < u n ∧ u n ≤ radius ∧ 0 ≤ k n ∧ k n ≤ u n) ∧
        Mixed a q C u k ∧ Geometric (fun n => k n / u n ^ 4) ∧
          Fifth a (3*C) u ∧ Leading a u := by
  obtain ⟨t,s,A,R,_,hr,h⟩ := safe_exists ha hq hq' hC hR
  obtain ⟨δ,hδ,init⟩ := small_bare_entry h.hA h.hR hD hB
  refine ⟨δ,hδ,?_⟩
  intro g u k hg hg' hk hk' hu hl
  obtain ⟨hp,hku,hb⟩ := init g _ _ hg hg' hk hk' hu
  have H : LocalStep a q C R u k := fun n hn hn' hkn hkn' =>
    hl n hn (hn'.trans hr) hkn (hkn'.trans hr)
  obtain ⟨hm,hgk,hf⟩ := h.regular H hp hk hku hb
  refine ⟨?_,hm,hgk,hf,hf.leading⟩
  intro n
  obtain ⟨hn,hkn,hle,hh⟩ := h.orbit H hp hk hku hb n
  exact ⟨hn,by linarith [mul_nonneg h.hA hkn],hkn,hle⟩

/-- Nonempty tests for arbitrarily small bare inputs and any allowed error
constant, with activity zero. The scalar recursion is exact. -/
theorem bare_witness {B D radius g : ℝ} (hC : 0 ≤ C) (hD : 0 ≤ D) (hB : 0 ≤ B)
    (a q : ℝ) (hg : 0 < g) :
    (0:ℝ) ≤ D*g^2 ∧ |euler a g 0-g| ≤ B*g^3 ∧
      LocalStep a q C radius (euler a g) (fun _ => 0) := by
  refine ⟨by positivity,?_,?_⟩
  · simp only [euler, sub_self,abs_zero]
    positivity
  · intro n h _ _ _
    simp only [residual,euler, mul_zero, zero_pow, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true,
      sub_self,abs_zero,add_zero]
    exact ⟨le_rfl,le_rfl, by positivity⟩

end FSComment
