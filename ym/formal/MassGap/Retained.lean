import MassGap.Dyadic

open Filter MeasureTheory Set
open scoped Topology

/-!
A fixed local probe need only pass at arbitrarily late integer separations.
Successful lags and prefactors are allowed to depend on the probe. The
second part permits the probe itself to depend on the desired *finite*
endpoint and tolerance, while the threshold q is kept fixed.
-/
namespace MassGap

/-- Liminf root upper bound in a form avoiding conventions at zero. -/
def LateBound (u : ℕ → ℝ) (q : ℝ) : Prop :=
  ∀ r : ℝ, q < r → ∀ c : ℝ, 0 < c → ∃ᶠ n : ℕ in atTop, u n < c * r^n

/-- Even a polynomial loss at a sparse unbounded set of lags suffices. -/
theorem polynomial_late (u : ℕ → ℝ) {q K : ℝ} (hq : 0 ≤ q) (d : ℕ)
    (hp : ∃ᶠ n : ℕ in atTop, u n ≤ K * (n : ℝ)^d * q^n) :
    LateBound u q := by
  intro r hr c hc
  have hr0 := hq.trans_lt hr
  have hv : Tendsto (fun n : ℕ => K * ((n : ℝ)^d * (q/r)^n)) atTop (𝓝 0) := by
    simpa only [mul_zero] using
      (tendsto_pow_const_mul_const_pow_of_lt_one d (div_nonneg hq hr0.le)
        ((div_lt_one hr0).mpr hr)).const_mul K
  have hlt := hv.eventually (gt_mem_nhds hc)
  refine (hp.and_eventually hlt).mono ?_
  rintro n ⟨hn, hs⟩
  refine hn.trans_lt ?_
  change K * ((n : ℝ)^d * (q/r)^n) < c at hs
  rw [div_pow, ← mul_div_assoc, ← mul_div_assoc, ← mul_assoc] at hs
  exact (div_lt_iff₀ (pow_pos hr0 n)).mp hs

/-- No positivity lower bound on u, and no lower bound on the density of
successful lags. A single strictly excessive ratio would propagate forever. -/
theorem late_ratio (u : ℕ → ℝ) {q : ℝ} (hq : 0 ≤ q)
    (hu : ∀ n, 0 ≤ u n)
    (hconv : ∀ n, u (n+1)^2 ≤ u n * u (n+2))
    (h : LateBound u q) (n : ℕ) :
    u (n+1) ≤ q * u n := by
  by_contra! hbad
  have hnext := (mul_nonneg hq (hu n)).trans_lt hbad
  have hn : 0 < u n := by
    by_contra! h0
    have hc := hconv n
    rw [le_antisymm h0 (hu n), zero_mul] at hc
    exact (not_lt_of_ge hc) (pow_pos hnext 2)
  let r := u (n+1) / u n
  have hr : q < r := (lt_div_iff₀ hn).mpr hbad
  have hr0 := hq.trans_lt hr
  have grow : ∀ k : ℕ, u n * r^k ≤ u (n+k) ∧ r * u (n+k) ≤ u (n+k+1) := by
    intro k
    induction k with
    | zero =>
      simp only [pow_zero, mul_one, Nat.add_zero, le_refl, true_and]
      exact le_of_eq (div_mul_cancel₀ _ hn.ne')
    | succ k ih =>
      have hnk := (mul_pos hn (pow_pos hr0 k)).trans_le ih.1
      constructor
      · rw [pow_succ, ← mul_assoc]
        exact (mul_le_mul_of_nonneg_right ih.1 hr0.le).trans (by
          rw [mul_comm]
          exact ih.2)
      · apply (mul_le_mul_iff_right₀ hnk).mp
        calc
          _ = r * u (n+k) * u (n+k+1) := by rw [Nat.add_succ]; ring
          _ ≤ u (n+k+1) ^ 2 := by
            rw [sq]
            exact mul_le_mul_of_nonneg_right ih.2 (hu _)
          _ ≤ _ := hconv (n+k)
  obtain ⟨m, hm, hm'⟩ := frequently_atTop.mp (h r hr (u n / r^n)
    (div_pos hn (pow_pos hr0 n))) n
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hm
  rw [pow_add, ← mul_assoc, div_mul_cancel₀ _ (pow_pos hr0 n).ne'] at hm'
  exact (not_lt_of_ge (grow k).1) hm'

theorem late_chord (u : ℕ → ℝ) {q : ℝ} (hq : 0 ≤ q)
    (hu : ∀ n, 0 ≤ u n) (hconv : ∀ n, u (n+1)^2 ≤ u n * u (n+2))
    (h : LateBound u q) (t : ℕ) :
    u t ≤ u 0 * q^t := by
  induction t with
  | zero => simp
  | succ t ih =>
    refine (late_ratio u hq hu hconv h t).trans ?_
    rw [pow_succ, ← mul_assoc, mul_comm q]
    exact mul_le_mul_of_nonneg_right ih hq

/-- A one-step inequality at even starting offsets covers odd offsets too.
In particular, this does not divide by an intermediate reflected norm
before checking whether that norm vanishes. -/
theorem even_to_all (u : ℕ → ℝ) {q : ℝ} (hq : 0 ≤ q) (hu : ∀ n, 0 ≤ u n)
    (hconv : ∀ n, u (n+1)^2 ≤ u n * u (n+2))
    (heven : ∀ n : ℕ, u (2*n+1) ≤ q * u (2*n)) (n : ℕ) :
    u (n+1) ≤ q * u n := by
  rcases Nat.even_or_odd n with ⟨k, hk⟩ | ⟨k, hk⟩
  · rw [hk, ← two_mul]
    exact heven k
  · have h := heven (k+1)
    rw [show 2*(k+1) = n+1 by rw [hk]; ring] at h
    rcases (hu (n+1)).eq_or_lt with hb | hp
    · rw [← hb]
      exact mul_nonneg hq (hu n)
    · apply (mul_le_mul_iff_left₀ hp).mp
      calc
        _ = u (n+1) ^ 2 := (sq _).symm
        _ ≤ u n * u (n+2) := hconv n
        _ ≤ u n * (q * u (n+1)) := mul_le_mul_of_nonneg_left h (hu _)
        _ = _ := by ring

/-- Independent choices at each finite pair of endpoints suffice. The
late control must hold for that same choice at arbitrarily large lags. -/
def EndpointApprox (C : ℕ → ℝ) (q : ℝ) : Prop :=
  ∀ (t : ℕ) (ε : ℝ), 0 < ε →
    ∃ u : ℕ → ℝ, (∀ n, 0 ≤ u n) ∧
      (∀ n, u (n+1)^2 ≤ u n * u (n+2)) ∧ LateBound u q ∧
      u 0 ≤ C 0 + ε ∧ C t ≤ u t + ε

/-- Throw away all the probe-dependent losses before sending ε to zero. -/
theorem endpoint_chord (C : ℕ → ℝ) {q : ℝ} (hq : 0 ≤ q)
    (h : EndpointApprox C q) (t : ℕ) :
    C t ≤ C 0 * q^t := by
  apply le_of_forall_pos_le_add
  intro δ hd
  have hden : 0 < 1 + q^t := by positivity
  let ε := δ / (1 + q^t)
  obtain ⟨u, hu, hc, hb, h0, ht⟩ := h t ε (div_pos hd hden)
  calc
    _ ≤ u t + ε := ht
    _ ≤ (C 0 + ε) * q^t + ε := by
      exact add_le_add_left ((late_chord u hq hu hc hb t).trans
        (mul_le_mul_of_nonneg_right h0 (pow_nonneg hq t))) _
    _ = C 0 * q^t + ε * (1 + q^t) := by ring
    _ = C 0 * q^t + δ := by rw [show ε * (1 + q^t) = δ from div_mul_cancel₀ _ hden.ne']

/-- Apply to the finite energy measure after the time difference, including
the multiplier (1-exp(-E))². Identification with all physical sectors
requires a separate reconstruction and completeness argument. -/
theorem endpoint_hole (μ : Measure ℝ) [IsFiniteMeasure μ] (C : ℕ → ℝ)
    {m : ℝ} (h : EndpointApprox C (Real.exp (-m)))
    (hi : ∀ n : ℕ, Integrable (fun E : ℝ => Real.exp (-E) ^ n) μ)
    (hmom : ∀ n : ℕ, (∫ E : ℝ, Real.exp (-E)^n ∂μ) ≤ C n) :
    μ (Iio m) = 0 := by
  apply dyadic_hole μ (K := C 0) (τ := 1) zero_lt_one
  · intro n
    simpa using hi (2^n)
  · intro n
    simpa using (hmom (2^n)).trans (endpoint_chord C (Real.exp_pos _).le h (2^n))

end MassGap
