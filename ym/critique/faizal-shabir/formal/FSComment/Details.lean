import FSComment.Additive
import FSComment.Alternation
import FSComment.Article
import FSComment.Cancellation
import FSComment.Checks
import FSComment.Envelope
import FSComment.Mesh
import FSComment.Rows
import FSComment.Uniform

/-! Direct statements for supplementary calculations. The scheme and smoothness
checks develop experiments E3–E4 in the independent review (28032ae). -/
noncomputable section
open Filter Topology Set
namespace FSComment

theorem scheme_obstruction {M B c C δ A : ℝ} {x y s : ℕ → ℝ} {f : ℝ → ℝ}
    (hM : 0 < M) (hd : Decrement c x) (hw : WeakLaw B C δ M f)
    (hy : Tendsto y atTop (𝓝 0)) (hp : ∀ᶠ n in atTop, 0 < y n)
    (he : ∀ᶠ n in atTop, |x n - y n| ≤ A * y n ^ 3)
    (hs : ∀ᶠ n in atTop, s n ∈ Ioc 0 M) :
    ¬ Tendsto (fun n => y n / f (s n)) atTop (𝓝 1) := by
  intro hr
  apply no_ratio hd hM hw hs
  have h := (scheme_ratio hy hp he).mul hr
  rw [one_mul] at h
  refine h.congr' ?_
  filter_upwards [hp] with n hn
  field_simp

theorem sample_bounds {a D : ℝ} (ha : 0 < a) (hD : 0 < D) (n : ℕ) :
    let z := sample a D n
    let w := sample a D (n+1)
    w^2*(1+2*a*z^2) = z^2 ∧ 0 < z-w ∧ z-w ≤ a*z^3 ∧ |w-(z-a*z^3)| ≤ 2*a^2*z^5 := by
  intro z w
  have hz : 0 < z := sample_pos ha hD _
  have hw : 0 < w := sample_pos ha hD _
  have he : w^2*(1+2*a*z^2) = z^2 := by
    unfold w z
    rw [sample_sq ha hD, sample_sq ha hD, Nat.cast_add_one]
    field_simp
    ring
  obtain ⟨hlt,hr⟩ := sample_step ha hz hw he
  refine ⟨he,sub_pos.mpr hlt,?_,hr⟩
  apply le_of_mul_le_mul_left _ (add_pos hz hw)
  linarith [mul_nonneg (by positivity : 0 ≤ a*z^2)
    (mul_nonneg (sub_nonneg.mpr hlt.le) (by positivity : 0 ≤ z+2*w))]

theorem node_deficit {B b : ℝ} (hB : 0 < B) (hb : 1 < b) {m j : ℕ}
    (hm : 1 ≤ m) (hj : j ≤ m) :
    let a := B*Real.log b
    let p : ℝ := ↑(m*(m+1))
    let r := sample a (height a m) j / running B (node b m j)
    r^2 = (1+2*a*(p-j))/(1+2*a*(p+j)) ∧ 1-r ≤ 1-r^2 ∧ 1-r^2 ≤ 2*j/p := by
  intro a p r
  have ha : 0 < a := mul_pos hB (Real.log_pos hb)
  have hp : 0 < p := by unfold p; positivity
  have hd := height_bound ha hm
  have hj' : j ≤ m*(m+1) := hj.trans (Nat.le_mul_of_pos_right _ (Nat.succ_pos _))
  have hv : running B (node b m j) = sample a 1 (m*(m+1)-j) := by
    rw [node_formula hb hj,running_sample B hb]
  have hr : 0 < r := div_pos (sample_pos ha (by linarith) _)
    (by rw [hv]; exact sample_pos ha zero_lt_one _)
  have he : r^2 = (1+2*a*(p-j))/(1+2*a*(p+j)) := by
    unfold r
    rw [div_pow,hv,sample_sq ha (by linarith),sample_sq ha zero_lt_one,Nat.cast_sub hj',
      one_div,one_div,inv_div_inv]
    congr 1
    unfold height p
    ring
  have h1 : r^2 ≤ 1 := by
    rw [he,div_le_iff₀ (by positivity)]
    linarith [show 0 ≤ a*j by positivity]
  refine ⟨he,by nlinarith,?_⟩
  rw [he,sub_div' (by positivity)]
  field_simp
  linarith [show 0 ≤ a*(j:ℝ)^2 by positivity, Nat.cast_nonneg (α := ℝ) j]

/-- On the same windows: compact coverage with rate, exact endpoint drift,
and eventual failure of the final endpoint test for every fixed A. -/
theorem moving_windows {B b A : ℝ} (hB : 0 < B) (hb : 1 < b) (hA : 0 ≤ A)
    {S : Set ℝ} (hS : IsCompact S) (hs : S ⊆ Ioo 0 1) :
    let a := B*Real.log b
    ∀ᶠ m : ℕ in atTop,
      let x := sample a (height a m)
      let v := running B (node b m m)
      (∀ s ∈ S, ∃ j < m, s ∈ Ico (down 1 b (j+1)) (down 1 b j) ∧
        |x j / running B (b^(m*(m+1))*s) - 1| ≤ 2/((m:ℝ)+1)) ∧
      invSq (x m)-invSq v = 4*a*m ∧ ¬ (|x m-v| ≤ A*v^3 ∧ A*v^2 ≤ 1/2) := by
  intro a
  have ha : 0 < a := mul_pos hB (Real.log_pos hb)
  have hi := (tendsto_natCast_atTop_atTop (R := ℝ)).const_mul_atTop
    (by positivity : 0 < 4*a)
  filter_upwards [window_compacts hB hb hS hs zero_lt_one, eventually_ge_atTop 1,
    hi.eventually (eventually_gt_atTop (6*A))] with m hc hm hbig
  have he := (window_ratio hB hb hm (j := m) le_rfl).2
  refine ⟨?_,he,?_⟩
  · intro s h
    obtain ⟨j,hj,hc'⟩ := (hc s h).1
    refine ⟨j,hj,hc',window_cell hB hb hj ?_⟩
    have hb0 : 0 < b := by linarith
    have hd (k : ℕ) : node b m k = b^(m*(m+1))*down 1 b k := by unfold node down; ring
    rw [hd,hd]
    exact ⟨mul_le_mul_of_nonneg_left hc'.1 (by positivity),
      mul_lt_mul_of_pos_left hc'.2 (by positivity)⟩
  · rintro ⟨h,h'⟩
    have hw := window_interval hB hb hm
    exact hbig.not_ge (he ▸ (le_abs_self _).trans
      (endpoint_cost (hw.pos _ (left_mem_Icc.mpr hw.lt.le)) hA h' h))

theorem smooth_open_tail {B M b L : ℝ} {x : ℕ → ℝ} {f d : ℝ → ℝ} (h : SmoothTail B M b L x f d) :
    ∃ u₀ : ℝ, (∀ u ∈ Ioi u₀, HasDerivAt f (d u) u) ∧ ContinuousOn d (Ioi u₀) ∧
      ContinuousOn (deriv f) (Ioi u₀) := by
  obtain ⟨u₀, h₀⟩ := eventually_atTop.1 h.regular
  have hd : ∀ u ∈ Ioi u₀, HasDerivAt f (d u) u := fun u hu => (h₀ u (le_of_lt hu)).2.1
  have hc : ContinuousOn d (Ioi u₀) :=
    fun u hu => (h₀ u (le_of_lt hu)).2.2.1.continuousWithinAt
  exact ⟨u₀, hd, hc, hc.congr fun u hu => (hd u hu).deriv⟩

theorem leading_series {a A : ℝ} {x : ℕ → ℝ} (ha : 0 < a) (h : Leading a x)
    (k : ℕ) (y : ℕ → ℝ) (hA : 0 < A) :
    Tendsto (fun n : ℕ => (n:ℝ)*x n^2) atTop (𝓝 (1/(2*a))) ∧
    Tendsto (fun m => ∑ j ∈ Finset.range m, x (j+k)^2) atTop atTop ∧
    Tendsto (fun m => ∑ j ∈ Finset.range m, A*(x (j+k)^2+y (j+k)^2)) atTop atTop ∧
    Tendsto (logCost (fun n => x n^2) k) atTop (𝓝 (1/(2*a))) :=
  ⟨h.scaled ha,h.all_tails ha k,h.majorant ha y hA k,h.log_cost ha k⟩

theorem coincident_readout (x : ℕ → ℝ) (n : ℕ) :
    |readout (x n) 0 - readout (x n) 0| = 0 := by simp

/-- Only a common envelope with summable cubes and a *relative* offset are used. -/
theorem relative_offset {x y w : ℕ → ℝ} {C : ℝ} (hs : Summable (fun n => w n^3))
    (h : ∀ᶠ n in atTop, 0 < x n ∧ 0 < y n ∧ x n ≤ w n ∧ y n ≤ w n ∧
      |invSq (x n)-invSq (y n)| ≤ C) : Summable (fun n => |x n-y n|) := by
  apply summable_le_tail (hs.mul_left C)
  filter_upwards [h] with n hn
  exact ⟨abs_nonneg _,offset_point hn.1 hn.2.1 hn.2.2.1 hn.2.2.2.1 hn.2.2.2.2⟩

theorem branch_coordinates {x k : ℝ} (hx : 0 ≤ x) (hk : 0 ≤ k) (h : k ≤ 1) :
    |branchMap x k - (x-x^3)| ≤ 2*(x^5+x*k+k^2) ∧
    0 ≤ k/2 ∧ k/2 ≤ (1/2+2*(x^2+k))*k :=
  ⟨branch_bound hx hk h,by positivity,by linarith [mul_nonneg (add_nonneg (sq_nonneg x) hk) hk]⟩

theorem family_bounds {m : ℕ} (hm : 2 ≤ m) (n : ℕ) :
    ∀ x ∈ ({familyX m, familyY m} : Set (ℕ → ℝ)), 0 < x n ∧
      x (n+1)^2*(1+x n^2) = x n^2 ∧ x (n+1) ≤ x n - 1/4*x n^3 ∧
      |residual (1/2) x n| ≤ 1/2*x n^5 := by
  have hm' : (2:ℝ) ≤ m := by exact_mod_cast hm
  intro x hx
  rcases hx with rfl | hx
  · exact common_exact (D := (m:ℝ)^2) (by nlinarith) n
  · rw [Set.mem_singleton_iff.mp hx]
    exact common_exact (D := (m:ℝ)^2+m) (by nlinarith) n

theorem log_bounds {n : ℕ} (hn : 0 < n) :
    1-1/((n:ℝ)+1) ≤ (n:ℝ)*(Real.log ↑(n+1)-Real.log n) ∧
      (n:ℝ)*(Real.log ↑(n+1)-Real.log n) ≤ 1 := by
  constructor
  ·
    have hp : 0 < (n:ℝ) := by positivity
    have hq : 0 < (n:ℝ)+1 := by positivity
    have hl := Real.log_le_sub_one_of_pos (div_pos hp hq)
    rw [Real.log_div hp.ne' hq.ne'] at hl
    have hb := mul_le_mul_of_nonneg_left hl hp.le
    rw [show (n:ℝ)*(n/(n+1)-1) = 1/((n:ℝ)+1)-1 by field_simp; ring] at hb
    rw [Nat.cast_add_one]
    linarith only [hb]
  ·
    have hp : 0 < (n:ℝ) := by positivity
    have hq : 0 < (n:ℝ)+1 := by positivity
    have hl := Real.log_le_sub_one_of_pos (div_pos hq hp)
    rw [Real.log_div hq.ne' hp.ne'] at hl
    rw [Nat.cast_add_one]
    apply (mul_le_mul_of_nonneg_left hl hp.le).trans_eq
    field_simp
    ring

theorem reserve {a : ℝ} {x y : ℕ → ℝ} (ha : 0 < a) (hx : Leading a x)
    (hy : Leading a y) :
    ∀ᶠ n : ℕ in atTop, |x n-y n| ≤ 4*(n:ℝ)*|x n-y n| -
      4*((n:ℝ)+1)*|x (n+1)-y (n+1)| + 4*((n:ℝ)+1)*|residual a x n-residual a y n| := by
  obtain ⟨h₁,h₂⟩ := discount_limits ha hx hy
  filter_upwards [h₁.eventually_lt_const zero_lt_one,
    h₂.eventually_const_lt (show (5:ℝ)/4 < 3/2 by norm_num)] with n hn hn'
  linarith only [mul_le_mul_of_nonneg_left (discounted_step a x y n hn.le)
      (show 0 ≤ 4*((n:ℝ)+1) by positivity),
    mul_le_mul_of_nonneg_right hn'.le (abs_nonneg (x n-y n))]

theorem signed_transform (a : ℝ) (x y E : ℕ → ℝ) (n : ℕ)
    (he : E n - E (n+1) = residual a x n-residual a y n) :
    let D := fun i => x i-y i
    let d := discount a x y n
    D (n+1) = (1-d)*D n + (residual a x n-residual a y n) ∧
    D (n+1)+E (n+1) = (1-d)*(D n+E n)+d*E n := by
  unfold discount residual at *
  dsimp
  constructor
  · ring
  · linear_combination -he

/-- A one-sided recursion with positive 1/(n+1) forcing permits zero discrepancy. -/
theorem upper_only (q : ℕ → ℝ) (c α : ℝ) (hc : 0 < c) (ha : 0 < α) :
    (∀ n : ℕ, (0:ℝ) ≤ q n * 0 + c/((n:ℝ)+1)) ∧
    ¬ Tendsto (fun _ : ℕ => (0:ℝ)) atTop (𝓝 (c/α)) := by
  refine ⟨fun n => by rw [mul_zero,zero_add]; positivity,fun h => ?_⟩
  exact (div_pos hc ha).ne' (tendsto_nhds_unique h tendsto_const_nhds)


/-- Exact change from high to low momentum in the one-loop equation. -/
theorem one_loop {u v B : ℝ} {f : ℝ → ℝ} (h : WeakInterval B 0 u v f) :
    invSq (f u) - invSq (f v) = -2*B*Real.log (v/u) := by
  have hu := h.lo
  have huv := h.lt
  have hv := hu.trans huv
  have hc : ContinuousOn (fun t => invSq (f t)) (Icc u v) := by
    simpa only [invSq, one_div, Pi.inv_def, Pi.pow_apply] using
      (h.cont.pow 2).inv₀ (fun t ht => pow_ne_zero _ (h.pos t ht).ne')
  have hd (t : ℝ) (ht : t ∈ Ioo u v) :
      HasDerivAt (fun s => invSq (f s)) (-2*deriv f t / f t ^ 3) t := by
    obtain ⟨d, hd, _⟩ := h.law _ ht
    have hp := h.pos t (Ioo_subset_Icc_self ht)
    have hh := (hd.pow 2).inv (by simpa using pow_ne_zero 2 hp.ne')
    have H : -2*deriv f t / f t ^ 3 = -(↑(2:ℕ)*f t^(2-1)*d)/(f t^2)^2 := by
      rw [hd.deriv]
      norm_num
      field_simp
    rw [H]
    simpa only [Pi.inv_def, Pi.pow_apply, invSq, one_div] using hh
  have hl : ContinuousOn Real.log (Icc u v) :=
    continuousOn_id.log (fun _ ht => (hu.trans_le ht.1).ne')
  obtain ⟨t, ht, he⟩ := exists_ratio_hasDerivAt_eq_ratio_slope _ _ huv hc hd Real.log
    (fun t => t⁻¹) hl (fun _ ht => Real.hasDerivAt_log (hu.trans ht.1).ne')
  have ht0 := hu.trans ht.1
  have hp := h.pos t (Ioo_subset_Icc_self ht)
  obtain ⟨d, htd, hd'⟩ := h.law _ ht
  rw [htd.deriv, ← Real.log_div hv.ne' hu.ne'] at he
  have hd0 := abs_nonpos_iff.mp (by simpa using hd' : |t*d+B*f t^3| ≤ 0)
  have hh : (-2*d / f t^3)*t = 2*B := by
    field_simp
    linarith
  have key : Real.log (v/u)*(2*B) = invSq (f v) - invSq (f u) := by
    rw [← hh,← mul_assoc, he, mul_assoc, inv_mul_cancel₀ ht0.ne', mul_one]
  linarith

theorem squared_update (x a r : ℝ) :
    (x-a*x^3+r)^2 = x^2 - 2*a*(x^2)^2 + a^2*(x^2)^3 + 2*(x-a*x^3)*r + r^2 := by ring

theorem geometric_conflict {x : ℕ → ℝ} {a C q : ℝ} (ha : 0 < a) (hx : Leading a x)
    (hq : 0 ≤ q) (hq' : q < 1) :
    ¬ ∀ᶠ n in atTop, x n ≤ C*q^n := by
  intro h
  apply hx.not_l1 ha
  exact exponential_sum hq hq' ((hx.pos.and h).mono fun _ hn => ⟨hn.1.le,hn.2⟩)

/-- Consequence of the *quoted expansion*, without importing SGF's theorem. -/
theorem log_cancellation {a b K L : ℝ} {x : ℕ → ℝ} (ha : 0 < a)
    (h : ∀ᶠ n : ℕ in atTop, |invSq (x n)-2*a*n -
      (3*a^2-2*b)/(2*a)*Real.log ((n:ℝ)+1)| ≤ K)
    (h' : ∀ᶠ n : ℕ in atTop, |invSq (x n)-2*a*n| ≤ L) :
    2*b = 3*a^2 := by
  by_contra hn
  let c := (3*a^2-2*b)/(2*a)
  have hc : 0 < |c| := abs_pos.mpr (div_ne_zero (sub_ne_zero.mpr (Ne.symm hn)) (by positivity))
  have ht := Real.tendsto_log_atTop.comp
    (tendsto_atTop_add_const_right _ 1 (tendsto_natCast_atTop_atTop (R := ℝ)))
  obtain ⟨n,h₁,h₂,h₃⟩ := (h.and (h'.and
    ((ht.const_mul_atTop hc).eventually (eventually_gt_atTop (K+L))))).exists
  have hb := (abs_sub _ _).trans (add_le_add h₂ h₁)
  rw [sub_sub_cancel,abs_mul] at hb
  exact h₃.not_ge ((mul_le_mul_of_nonneg_left (le_abs_self _) hc.le).trans
    (hb.trans_eq (add_comm L K)))

theorem signed_absolute {x y : ℕ → ℝ} {a : ℝ} (ha : 0 < a)
    (hx : Leading a x) (hy : Leading a y) (hs : Summable (fun n => |signedTail a x y n|)) :
    Summable (fun n => |residual a x n - residual a y n|) := by
  have ht := summable_abs_iff.mp hs
  simp_rw [← signed_step ha hx hy]
  exact summable_abs_iff.mpr (ht.sub ((summable_nat_add_iff 1).mpr ht))


theorem relative_majorant {x y w : ℕ → ℝ} {C L : ℝ} {E : Type*} [NormedAddCommGroup E]
    {U V : ℕ → E} (hs : Summable (fun n => w n^3))
    (h : ∀ᶠ n in atTop, 0 < x n ∧ 0 < y n ∧ x n ≤ w n ∧ y n ≤ w n ∧
      |invSq (x n)-invSq (y n)| ≤ C)
    (hu : Summable (fun n => ‖U n‖)) (hv : Summable (fun n => ‖V n‖)) :
    Summable (fun n => L*(|x n-y n| + ‖U n-V n‖)) := by
  have hd : Summable (fun n => ‖U n-V n‖) :=
    summable_le_tail (hu.add hv) (.of_forall fun n => ⟨norm_nonneg _, norm_sub_le _ _⟩)
  exact ((relative_offset hs h).add hd).mul_left L

open scoped Matrix.Norms.L2Operator

/-- Here both individual increments are identically zero. Keeping the
terminal difference is essential even when every partial cost is zero. -/
theorem terminal_difference (k : ℕ) :
    let S := fun (u : ℝ) (n : ℕ) => pairValue (transfer (u*mesh n)^(2^n))
    let Δ := fun u n => S u n - S u (n+1)
    (∀ u n, Δ u n = 0) ∧
      (∀ K, S 1 K-S 2 K = Real.exp (-1)-Real.exp (-2)) ∧
      (∀ K, (∑ i ∈ Finset.range K, |Δ 1 (i+k)-Δ 2 (i+k)|) = 0) ∧
      0 < |S 1 k - S 2 k| := by
  intro S Δ
  have he (u : ℝ) (n : ℕ) : S u n = Real.exp (-u) := by
    dsimp [S]
    rw [unit_time,transfer_pair]
  have hd (u : ℝ) (n : ℕ) : Δ u n = 0 := by simp only [Δ,he,sub_self]
  refine ⟨hd,fun K => by rw [he,he],fun K => by simp [hd],?_⟩
  rw [he,he]
  exact abs_pos.mpr (sub_pos.mpr (two_rates k).2.2.2.2.2).ne'

/-- Apply the changing-start theorem itself to the two rows. The limit
also has a direct computation in row_discrepancy. -/
theorem row_comparison (a ρ : ℝ) (ha : 0 < a) (hρ : 0 < ρ) :
    (∀ i, rowK i 1 0 = rowStart i ^ 2 ∧ rowK i 2 0 = 2*rowStart i ^ 2 ∧
      rowK i 1 0 < rowK i 2 0) ∧
    Tendsto (fun i => ∑' n, ‖transfer (rowK i 1 n) - transfer (rowK i 2 n)‖) atTop (𝓝 0) := by
  constructor
  · intro i
    simp only [rowK, zero_add, one_mul, (row_small.1 i).2]
    exact ⟨trivial,trivial,by linarith [mesh_pos i]⟩
  have h := bare_limits (E := ℝ) (G := Two) (a := a) (q := 1/2) (C := 0) (ρ := ρ) (D := 2) (F := 0)
    (z := rowStart) (w := rowStart)
    (x := fun i => euler a (rowStart i)) (y := fun i => euler a (rowStart i))
    (K := fun i n => ‖rowK i 1 n‖) (H := fun i n => ‖rowK i 2 n‖)
    ha (by norm_num) (by norm_num) le_rfl hρ (by norm_num) le_rfl row_small.2 row_small.2
    (.of_forall fun i => ⟨(row_small.1 i).1, row_entry a ρ i zero_le_one (by norm_num)⟩)
    (.of_forall fun i => ⟨(row_small.1 i).1, row_entry a ρ i (by norm_num) le_rfl⟩)
  exact (h.2.2 (fun i n => rowK i 1 n) (fun i n => rowK i 2 n)
    (fun i n => transfer (rowK i 1 n)) (fun i n => transfer (rowK i 2 n)) 1 rfl rfl zero_le_one
    (.of_forall fun i n => row_lip i _ _ zero_le_one (by norm_num) n) (by simp)).2

theorem shifted_ratio {a : ℝ} {x : ℕ → ℝ} (h : Leading a x) (ha : 0 < a) :
    Tendsto (fun n => shifted x n / x n) atTop (𝓝 1) := by
  have ht := (h.zero ha).const_add 1
  rw [add_zero] at ht
  apply ht.congr'
  filter_upwards [h.pos] with n hn
  simp only [shifted]
  field_simp

theorem family_shift {m : ℕ} (hm : 2 ≤ m) :
    (∀ n, familyY m n = familyX m (n+m)) ∧
    |1/familyX m 0-1/familyY m 0| = Real.sqrt ((m:ℝ)^2+m)-m ∧
    1/3 ≤ |1/familyX m 0-1/familyY m 0| := by
  have h : (2:ℝ) ≤ m := by exact_mod_cast hm
  have hm' := Nat.cast_nonneg (α := ℝ) m
  have hl : (m:ℝ)+1/3 ≤ Real.sqrt ((m:ℝ)^2+m) := by
    nlinarith [Real.sq_sqrt (show 0 ≤ (m:ℝ)^2+m by positivity),Real.sqrt_nonneg ((m:ℝ)^2+m)]
  constructor
  · intro n
    simp only [familyY, familyX, sample, Nat.cast_add]
    ring_nf
  · have he : |1/familyX m 0-1/familyY m 0| = Real.sqrt ((m:ℝ)^2+m)-m := by
      simp only [familyX, familyY, sample, Nat.cast_zero, mul_zero, add_zero,
        one_div, inv_inv, Real.sqrt_sq hm']
      rw [abs_of_nonpos (by linarith)]
      ring
    exact ⟨he,by rw [he]; linarith⟩

end FSComment
