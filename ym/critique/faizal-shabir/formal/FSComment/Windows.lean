import FSComment.Intervals

/-! # A change of quantifiers that removes the ratio contradiction -/

noncomputable section
open Filter Topology Set
namespace FSComment

variable {a D B b : ℝ}

theorem profile_inverse (ha : 0 < a) (hD : 0 < D) (j : ℕ) :
    invSq (sample a D j) = D + 2*a*j := by
  rw [invSq, sample_sq ha hD, one_div_one_div]

theorem profile_decrease (ha : 0 < a) (hD : 4*a ≤ D) (j : ℕ) :
    sample a D (j+1) ≤ sample a D j - a/2 * sample a D j ^ 3 := by
  have hp : 0 < D := by linarith
  have h := sample_pos ha hp j
  have he : sample a D (j+1)^2 * (1+2*a*sample a D j^2) = sample a D j^2 := by
    rw [sample_sq ha hp, sample_sq ha hp, Nat.cast_add_one]
    field_simp
    ring
  have hs := (le_abs_self _).trans
    (sample_step ha h (sample_pos ha hp (j+1)) he).2
  have hl : 4*a * sample a D j ^ 2 ≤ 1 := by
    rw [sample_sq ha hp, ← mul_div_assoc, div_le_iff₀ (by positivity)]
    linarith [show 0 ≤ 2*a*j by positivity]
  linarith [mul_le_mul_of_nonneg_right hl (show 0 ≤ a * sample a D j ^ 3 by positivity)]

/-- A family of windows with the first scale escaping to infinity. -/
def height (a : ℝ) (m : ℕ) := 1 + 2*a*((m*(m+1) : ℕ) : ℝ)
def node (b : ℝ) (m j : ℕ) := down (b ^ (m*(m+1))) b j

theorem height_bound (ha : 0 < a) {m : ℕ} (hm : 1 ≤ m) : 4*a ≤ height a m := by
  have hm' : (2:ℝ) ≤ ((m*(m+1) : ℕ) : ℝ) := by
    exact_mod_cast show 2 ≤ m*(m+1) by nlinarith
  unfold height
  nlinarith

theorem node_formula (hb : 1 < b) {m j : ℕ} (hj : j ≤ m) :
    node b m j = up 1 b (m*(m+1)-j) := by
  have hb0 : 0 < b := by linarith
  have hj' : j ≤ m*(m+1) := hj.trans (Nat.le_mul_of_pos_right m (Nat.succ_pos m))
  rw [node, down, up, one_mul, div_eq_iff (by positivity : b^j ≠ 0), ← pow_add,
    Nat.sub_add_cancel hj']

theorem window_interval (hB : 0 < B) (hb : 1 < b) {m : ℕ} (hm : 1 ≤ m) :
    WeakInterval B 0 (node b m m) (b^(m*(m+1))) (running B) := by
  have hp : 1 < node b m m := by
    rw [node_formula hb le_rfl, up, one_mul]
    apply one_lt_pow₀ hb
    have : m < m*(m+1) := by nlinarith
    omega
  have hb0 : 0 < b := by linarith
  have hlt : node b m m < b^(m*(m+1)) := by
    exact div_lt_self (by positivity : 0 < b ^ (m*(m+1))) (one_lt_pow₀ hb (by omega : m ≠ 0))
  have hw := running_law hB (b^(m*(m+1)))
  have sub : Icc (node b m m) (b^(m*(m+1))) ⊆ Ioc 0 (b^(m*(m+1))) :=
    fun _ ht => ⟨by linarith [ht.1], ht.2⟩
  refine ⟨zero_lt_one.trans hp, hlt, fun t ht => hw.pos t (sub ht), hw.cont.mono sub,
    fun _ _ => by linarith, ?_⟩
  intro t ht
  have ht' := hp.trans ht.1
  have ht0 := zero_lt_one.trans ht'
  refine ⟨_, running_smooth hB ht', ?_⟩
  rw [show t * (-B * running B t ^ 3 / t) + B * running B t ^ 3 = 0 by
    field_simp
    ring, abs_zero, zero_mul]

/-- On every such window the two running values approach one another in
relative terms uniformly over the nodes. Their inverse squares separate. -/
theorem window_ratio (hB : 0 < B) (hb : 1 < b) {m j : ℕ} (hm : 1 ≤ m) (hj : j ≤ m) :
    let a := B * Real.log b
    let u := sample a (height a m) j
    let v := running B (node b m j)
    |u / v - 1| ≤ 2 / ((m:ℝ)+1) ∧ invSq u - invSq v = 4*a*j := by
  intro a u v
  have ha : 0 < a := mul_pos hB (Real.log_pos hb)
  have hd := height_bound ha hm
  have hD : 0 < height a m := by linarith
  have hj' : j ≤ m*(m+1) := hj.trans (Nat.le_mul_of_pos_right m (Nat.succ_pos m))
  have hv : v = sample a 1 (m*(m+1)-j) := by
    unfold v
    rw [node_formula hb hj, running_sample B hb]
  have hv0 : 0 < v := hv.symm ▸ sample_pos ha zero_lt_one _
  have hu0 : 0 < u := sample_pos ha hD _
  have hu : invSq u = height a m + 2*a*j := profile_inverse ha hD j
  have he : invSq u - invSq v = 4*a*j := by
    rw [hu, hv, profile_inverse ha zero_lt_one, height, Nat.cast_sub hj']
    ring
  refine ⟨?_, he⟩
  have hc : (1 - (u/v)^2) * invSq u = 4*a*j := by
    rw [← he]
    unfold invSq
    field_simp
  have hp : 0 < invSq u := by unfold invSq; positivity
  have hr : u/v ≤ 1 := by
    have hsq : 0 ≤ 1 - (u/v)^2 :=
      nonneg_of_mul_nonneg_left (hc.ge.trans' (by positivity)) hp
    nlinarith [sq_nonneg (u/v-1)]
  rw [abs_of_nonpos (sub_nonpos.2 hr), neg_sub]
  calc
    _ ≤ 1 - (u/v)^2 := by nlinarith [div_pos hu0 hv0]
    _ ≤ _ := by
      apply le_of_mul_le_mul_right _ hp
      rw [hc, div_mul_eq_mul_div, le_div_iff₀ (by positivity), hu, height,
        Nat.cast_mul, Nat.cast_add_one]
      have hjm : (j:ℝ) ≤ m := by exact_mod_cast hj
      linarith [mul_le_mul_of_nonneg_left hjm
        (show 0 ≤ 4*a*((m:ℝ)+1) by positivity), show 0 ≤ a*j by positivity]

theorem window_error_zero : Tendsto (fun m : ℕ => 2 / ((m:ℝ)+1)) atTop (𝓝 0) := by
  simpa only [Nat.cast_add_one] using
    (tendsto_add_atTop_iff_nat 1).2 (tendsto_const_div_atTop_nhds_zero_nat (2:ℝ))

end FSComment
