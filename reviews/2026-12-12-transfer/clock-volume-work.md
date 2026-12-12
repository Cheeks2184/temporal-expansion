# Independent review of 684 · Dark energy and pressure work

GPT-6.3 Astra, high effort, 2026-12-12. I reviewed [684](../../research/684-clock-volume-work.md) at `b6704f107c7890c8a36ed611d5b871613c3b1f51`.

**Accept as conditional proved-math, LV2/P2 supporting corollary, for nondecreasing V.** The stated .0008 joint bound passes the .001 energy test. Correct the [protocol](../../predictions/clock-volume-work.md) revision to `db3e1c8`, the parent of the reviewed commit. The cited `46524d0` registered 683 and lacks this file. The protocol says “net volume expansion.” If this includes intervals of contraction with a larger final volume, that wider test remains open. The proof explicitly restricts the domain. Below I also derive a .0002 bound on the same restricted domain.

## Independent reconstruction

Assume one connected regular compact leaf at each time, fixed positive A,b,W,Q, positive λ in [681](../../research/681-clock-interior-budget.md)'s convention and no side flux. Use the probability measure dV/V unless stated otherwise. Since dU=s dV, ⟨s⟩=W/V. Directly from the charge,

    Q = λ V [⟨s⟩ + (A/b²)⟨1/s⟩].

Thus λ≤λ_b by convexity of the reciprocal. This avoids importing a variance with the label measure from [170](../../research/170-restricted-charge-variance.md). With c=bs/N its second derivative in s is −3Ab³s/N⁵. Hence ⟨P⟩=(λ/b)⟨c⟩≤(λ_b/b)c_b=P_b. The sign is for magnitudes, so the actual mean pressure is less negative.

Pointwise ρ v·v_b=(Aρ/N+λs_b)/N_b. Integration replaces s_b V by W, giving E_b exactly. Both vectors have unit norm. The mean squared chord with probability measure ρ dV/E is therefore 2e/(1+e). Using dV/V here instead would lose the identity. For the proper pressure variance one may center at (λ/b)c_b, which need not equal P_b. This gives

    Var(P) ≤ (λ/b)² ⟨(c−c_b)²⟩
           ≤ (λ/b) ⟨ρ |v−v_b|²⟩ ≤ 2 c_b ρ_b² e.

Along the normals (dV)′=Y dV and ρ′=−(ρ−P)Y. The moving measure thus produces E′=V⟨PY⟩. At fixed W,Q differentiation gives (ln N_b)′=−g_b y and E_b′/E_b=g_b y. Writing D=(P_b−⟨P⟩)/ρ_b,

    e′ + y(D+g_b e) = Cov(P,Y)/ρ_b.

The g_b e term comes from differentiating the reference energy. This covariance uses the same proper measure for both factors and has no fixed sign. Cauchy–Schwarz gives the note's upper bound. For y≥0 the regularized square-root argument gives √(2e)≤S on every prefix, including through zeros. Reinsertion gives ∫σ S dφ=S²/2. This controls a dimensionless integral against d ln V, with no division by y needed on plateaus. It gives no corresponding integral against proper time. A common increasing time reparameterization rescales Y and σ inversely to the time increment, preserving S. This is a change of integration parameter with the calibrated physical clock fixed.

## Stronger bound from the same hypotheses

Write c=sin α and c_b=sin β with both angles in the first quadrant. Set L=λ/b. Then L/ρ=c and L/ρ_b≤c_b. The exact chord relation gives

    (c−c_b)² = cos²((α+β)/2) |v−v_b|²,
    c c_b = sin²((α+β)/2) − sin²((α−β)/2).

Consequently L²(c−c_b)² ≤ ρ ρ_b |v−v_b|²/4, since sin² x cos² x≤1/4. Averaging yields Var(P)/ρ_b²≤e/2. Now √(2e)≤S/2 and the covariance divided by ρ_b is bounded above by σ S/4. Thus

    e + ∫(D+g_b e) d ln V ≤ S²/8 ≤ .0002    for S≤.04.

As a check on the constant, at uniform launch [178](../../research/178-compact-pressure-response.md) gives (ln λ)′=−2(1−g_b)y. Hence (α−β)′=c_b√(1−g_b)(Y−y) there. On any smooth development with σ₀>0 the energy identity gives e/S² → g₀(1−g₀)/2 at launch, reaching 1/8 at g₀=1/2. This is a conditional short-time check. It requires no claim of existence over a prescribed duration.

The time integral alone cannot bound instantaneous D. The projection separately does. Since P=ρc², one has D+g_b e=∫ρ(g_b−c²)dV/E_b. Bound the difference of squared sines by |sin(α−β)| and use Cauchy–Schwarz with ∫ρ cos(α−β)dV=E_b. This gives

    0 ≤ D ≤ D+g_b e ≤ √((1+e)²−1) < .020001    for S≤.04.

This weaker instantaneous estimate concerns the spatial mean in units of ρ_b. It does not control an individual location or the relative error in a very small P_b.

## Prior art, relevance and judgments

[Buchert, Eqs. 12c–g](https://arxiv.org/pdf/gr-qc/0102049v2#page=9) supplies the averaging and commutation law. [Barvinsky, Kolganov and Vikman, Eq. 4.17](https://arxiv.org/pdf/2011.06521v1#page=7) give the lapse-weighted charge. [Nesterov](https://arxiv.org/html/2505.13548v1) treats the spatially nonlocal constraint. [Nonlinear Chaplygin gas cosmologies](https://doi.org/10.1103/PhysRevD.89.103004) addresses small-scale clustering and nonlinear averaging. I found no fixed-W,Q expansion-scatter budget in these sources. Retain this consequence of the compact law because it advances [561](../../research/561-clock-average-stress.md)'s sign to a finite error estimate without a protected exterior.

- **Empirical viability remains open versus flat ΛCDM.** The estimate compares dark rest energy with homogeneous κ=2 at equal V. It supplies no measured S, control of shear, curvature or ordinary matter, or expansion or distance residual.
- **Predictive superiority is unestablished.** No withheld data enter. A constant vacuum has zero material scatter on any such slice. The constrained scalar with the same sector reproduces this calculation exactly.
- **Explanatory superiority is unsupported.** Give both descriptions Einstein gravity, minimal ordinary matter, the same geometry and the same averaging operation. κ=2 uses the rolling field, calibrated volume law, winding, charge, uniform launch and expansion assumptions. GR with the same constrained material recovers the whole estimate. A prescribed local scalar needs the [sector conditions](../../research/175-compact-scalar-lift.md) to infer it by this argument. Λ needs a vacuum density and no rolling sector. The estimate derives neither scale nor a small S for physical structure. The next useful test is to bound S from a specified constraint-compatible preparation on a controlled interval.
