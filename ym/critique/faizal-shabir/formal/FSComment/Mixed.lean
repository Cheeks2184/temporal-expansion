import FSComment.Repair

/-!
# The mixed estimates in (10.65)–(10.66)

We grant convergence of a positive orbit. A comparison between the sizes of
the two coordinates is then obtained from the recurrence, not postulated.
-/

noncomputable section
open Filter Topology Set
namespace FSComment

variable {a q C A r D : ℝ} {x y K J : ℕ → ℝ}

/-- K is the norm of the irrelevant coordinate. The linear coefficient q
is the one denoted by b⁻ᵚ in (10.65). -/
structure Mixed (a q C : ℝ) (x K : ℕ → ℝ) : Prop where
  coeff : 0 < a
  contraction : 0 ≤ q ∧ q < 1
  bound : 0 ≤ C
  zero : Tendsto x atTop (𝓝 0)
  auxZero : Tendsto K atTop (𝓝 0)
  bounds : ∀ᶠ n in atTop,
    0 < x n ∧ 0 ≤ K n ∧
    K (n+1) ≤ q*K n + C*(x n^2+K n)*K n ∧
    |residual a x n| ≤ C*(x n^5 + x n*K n + K n^2)

/-- Norm passage from the vector update, including its linear coefficient. -/
theorem auxiliary_norm {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {P Q R : E} {u : ℝ} (hq : 0 ≤ q) (hstep : Q = q • P + R)
    (he : ‖R‖ ≤ C*(u^2+‖P‖)*‖P‖) :
    ‖Q‖ ≤ q*‖P‖ + C*(u^2+‖P‖)*‖P‖ := by
  rw [hstep]
  refine (norm_add_le _ _).trans ?_
  rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg hq]
  exact add_le_add_right he _

def Geometric (K : ℕ → ℝ) : Prop :=
  ∃ t : ℝ, 0 ≤ t ∧ t < 1 ∧ ∀ᶠ n in atTop, 0 ≤ K n ∧ K (n+1) ≤ t*K n

theorem Mixed.geometric (h : Mixed a q C x K) : Geometric K := by
  obtain ⟨hq, hq'⟩ := h.contraction
  have hz : Tendsto (fun n => q + C*(x n^2+K n)) atTop (𝓝 q) := by
    simpa using (((h.zero.pow 2).add h.auxZero).const_mul C).const_add q
  refine ⟨(q+1)/2, by linarith, by linarith, ?_⟩
  filter_upwards [h.bounds, hz.eventually_le_const (by linarith : q < (q+1)/2)] with n hn ht
  exact ⟨hn.2.1, hn.2.2.1.trans (by
    rw [← add_mul]
    exact mul_le_mul_of_nonneg_right ht hn.2.1)⟩

theorem Geometric.summable (h : Geometric K) : Summable K := by
  obtain ⟨t, _, ht, he⟩ := h
  have ht' := sub_pos.2 ht
  apply summable_cost (p := fun n => K n/(1-t)) (r := fun _ => 0) summable_zero
  filter_upwards [he] with i hi
  refine ⟨hi.1, div_nonneg hi.1 ht'.le, le_rfl, ?_⟩
  rw [add_zero, ← sub_div, le_div_iff₀ ht']
  linarith only [hi.2]

theorem Geometric.sqrt (h : Geometric K) : Geometric (fun n => Real.sqrt (K n)) := by
  obtain ⟨t, ht, ht', he⟩ := h
  refine ⟨Real.sqrt t, Real.sqrt_nonneg _, (Real.sqrt_lt ht zero_le_one).2
    (by simpa using ht'), ?_⟩
  filter_upwards [he] with i hi
  refine ⟨Real.sqrt_nonneg _, ?_⟩
  rw [← Real.sqrt_mul ht]
  exact Real.sqrt_le_sqrt hi.2

theorem Mixed.small_error (h : Mixed a q C x K) {n : ℕ} (hp : 0 < x n)
    (hk : 0 ≤ K n) (h1 : x n ≤ 1)
    (hr : |residual a x n| ≤ C*(x n^5 + x n*K n + K n^2)) (hdom : K n ≤ x n^4) :
    |residual a x n| ≤ 3*C*x n^5 := by
  have he : K n^2 ≤ x n^5 := by
    calc
      _ ≤ (x n ^ 4)^2 := pow_le_pow_left₀ hk hdom 2
      _ = x n ^ 8 := by ring
      _ ≤ _ := pow_le_pow_of_le_one hp.le h1 (by decide)
  have he' : x n*K n ≤ x n^5 := by
    linarith only [mul_le_mul_of_nonneg_left hdom hp.le]
  linarith only [hr, mul_le_mul_of_nonneg_left he h.bound,
    mul_le_mul_of_nonneg_left he' h.bound]

/-- If the activity ever falls below the fourth power sufficiently far
out, it stays there. Otherwise the coupling itself has a summable bound. -/
theorem Mixed.dichotomy (h : Mixed a q C x K) :
    Fifth a (3*C) x ∨ Summable x := by
  obtain ⟨t, ht, ht', he⟩ := h.geometric
  let s := (3+t)/4
  have hs : 0 < s := by unfold s; linarith
  have hs' : s < 1 := by unfold s; linarith
  have hs4 : t ≤ s^4 := by
    have ht0 : t = 4*s-3 := by unfold s; ring
    linarith only [ht0, mul_nonneg (sq_nonneg (s-1))
      (by positivity : 0 ≤ s^2+2*s+3)]
  have hz : Tendsto (fun n => a*x n^2 + 3*C*x n^4) atTop (𝓝 0) := by
    simpa using ((h.zero.pow 2).const_mul a).add ((h.zero.pow 4).const_mul (3*C))
  have htail : ∀ᶠ n in atTop, 0 < x n ∧ (K n ≤ x n^4 →
      |residual a x n| ≤ 3*C*x n^5 ∧ K (n+1) ≤ x (n+1)^4) := by
    filter_upwards [he, h.bounds, hz.eventually_le_const (sub_pos.2 hs'),
      h.zero.eventually_le_const zero_lt_one] with n hn hb hv h1
    refine ⟨hb.1, fun hc => ?_⟩
    have hr := h.small_error hb.1 hb.2.1 h1 hb.2.2.2 hc
    have hlo : s*x n ≤ x (n+1) := by
      have hd := (abs_le.1 hr).1
      unfold residual at hd
      linarith only [hd, mul_le_mul_of_nonneg_right hv hb.1.le]
    refine ⟨hr, hn.2.trans ?_⟩
    calc
      _ ≤ s^4 * x n^4 := mul_le_mul hs4 hc hn.1 (by positivity)
      _ = (s*x n)^4 := (mul_pow _ _ _).symm
      _ ≤ _ := pow_le_pow_left₀ (mul_pos hs hb.1).le hlo _
  obtain ⟨N,hN⟩ := eventually_atTop.1 htail
  by_cases enter : ∃ n ≥ N, K n ≤ x n ^ 4
  · obtain ⟨j, hj, hj'⟩ := enter
    have stay (n : ℕ) (hn : j ≤ n) : K n ≤ x n^4 := by
      induction n, hn using Nat.le_induction with
      | base => exact hj'
      | succ n hnj ih => exact ((hN n (hj.trans hnj)).2 ih).2
    refine Or.inl ⟨h.coeff, mul_nonneg (by norm_num) h.bound, h.zero, ?_⟩
    filter_upwards [eventually_ge_atTop j] with i hi
    exact ⟨(hN i (hj.trans hi)).1, ((hN i (hj.trans hi)).2 (stay i hi)).1⟩
  · right
    apply summable_le_tail h.geometric.sqrt.sqrt.summable
    filter_upwards [eventually_ge_atTop N] with n hn
    have hc : x n ^ 4 < K n := lt_of_not_ge fun hle => enter ⟨n, hn, hle⟩
    refine ⟨(hN n hn).1.le, Real.le_sqrt_of_sq_le (Real.le_sqrt_of_sq_le ?_)⟩
    linarith only [hc]

theorem Leading.not_l1 (h : Leading a x) (ha : 0 < a) : ¬ Summable x := by
  intro hs
  apply h.not_summable ha
  apply summable_le_tail hs
  filter_upwards [h.pos, (h.zero ha).eventually_le_const zero_lt_one] with n hn h1
  exact ⟨sq_nonneg _, by nlinarith⟩

/-- Even without either asserted leading equivalent, (10.68) and the mixed
updates cannot hold on one positive orbit tending to the origin. -/
theorem Mixed.not_quarter (h : Mixed a q C x K) : ¬ Quarter a A x K := by
  intro hq
  rcases h.dichotomy with hf | hs
  · exact quarter_conflict h.coeff h.zero h.auxZero hq hf.gain_limit
  · have ht := hq.gain_limit h.zero h.auxZero
    rw [show 4*a = 2*(2*a) by ring] at ht
    have ha := h.coeff
    have h2 : 0 < 2*a := by positivity
    exact (gain_leading h2 (h.bounds.mono fun _ hn => hn.1) ht).not_l1 h2 hs

theorem matched_l1 (hx : Tendsto x atTop (𝓝 0)) (hy : Tendsto y atTop (𝓝 0))
    (hp : ∀ᶠ n in atTop, 0 < y n)
    (hd : ∀ᶠ n in atTop, |x n-y n| ≤ A*(x n^2+y n^2))
    (hs : Summable x) : Summable y := by
  have hx' : Tendsto (fun n => A*x n) atTop (𝓝 0) := by simpa using hx.const_mul A
  have hy' : Tendsto (fun n => A*y n) atTop (𝓝 0) := by simpa using hy.const_mul A
  apply summable_le_tail (hs.abs.mul_left 3)
  have hx'' := hx'.abs
  rw [abs_zero] at hx''
  filter_upwards [hp, hd, hx''.eventually_le_const (by norm_num : (0:ℝ) < 1/2),
    hy'.eventually_le_const (by norm_num : (0:ℝ) < 1/2)] with n h1 he h2 h3
  have h4 := mul_le_mul_of_nonneg_right h2 (abs_nonneg (x n))
  rw [← abs_mul] at h4
  refine ⟨h1.le, ?_⟩
  linarith only [(abs_le.1 he).1, mul_le_mul_of_nonneg_right h3 h1.le, h4,
    le_abs_self (A*x n*x n), le_abs_self (x n)]

/-- Keeping the full mixed updates repairs the comparison if the printed
pointwise difference estimate is granted. It is not used as a summable bound. -/
theorem mixed_repair (hx : Mixed a q C x K) (hy : Mixed a r D y J)
    (hd : ∀ᶠ n in atTop, |x n-y n| ≤ A*(x n^2+y n^2)) :
    Summable (fun n => |x n-y n|) := by
  have hs (hx' : Summable x) (hy' : Summable y) : Summable (fun n => |x n-y n|) :=
    (hx'.sub hy').abs
  rcases hx.dichotomy with fx | sx
  · rcases hy.dichotomy with fy | sy
    · exact fifth_repair fx fy
    · have hd' : ∀ᶠ n in atTop, |y n-x n| ≤ A*(y n^2+x n^2) := by
        simpa only [abs_sub_comm (y _), add_comm (y _ ^ 2)] using hd
      exact hs (matched_l1 hy.zero hx.zero (hx.bounds.mono fun _ hn => hn.1) hd' sy) sy
  · exact hs sx (matched_l1 hx.zero hy.zero (hy.bounds.mono fun _ hn => hn.1) hd sx)

theorem regular_mixed_repair {a₁ a₂ : ℝ} (hx : Mixed a q C x K) (hy : Mixed a r D y J)
    (h₁ : 0 < a₁) (h₂ : 0 < a₂) (hl : Leading a₁ x) (hl' : Leading a₂ y) :
    Summable (fun n => |x n-y n|) :=
  fifth_repair (hx.dichotomy.resolve_right (hl.not_l1 h₁))
    (hy.dichotomy.resolve_right (hl'.not_l1 h₂))

/-- Return to the actual norm inequality (10.58), for any two common
normed spaces for activities and responses. The infinite sums are backed
by Summable, so that no default value of tsum is used. -/
theorem kernel_repair {E F : Type*} [NormedAddCommGroup E] [NormedAddCommGroup F]
    {U V : ℕ → E} {S T : ℕ → F} {L : ℝ}
    (hx : Mixed a q C x (fun n => ‖U n‖)) (hy : Mixed a r D y (fun n => ‖V n‖))
    (hd : Summable (fun n => |x n-y n|)) (hL : 0 ≤ L)
    (ht : ∀ᶠ n in atTop, ‖S n - T n‖ ≤ L*(|x n-y n| + ‖U n - V n‖)) :
    Summable (fun n => ‖S n - T n‖) ∧
      Tendsto (fun k => ∑' j, ‖S (j+k) - T (j+k)‖) atTop (𝓝 0) := by
  refine ⟨?_, tendsto_sum_nat_add (fun j => ‖S j - T j‖)⟩
  apply summable_le_tail
    ((hd.add (hx.geometric.summable.add hy.geometric.summable)).mul_left L)
  filter_upwards [ht] with n hn
  exact ⟨norm_nonneg _, hn.trans (mul_le_mul_of_nonneg_left
    (add_le_add_right (norm_sub_le _ _) _) hL)⟩

end FSComment
