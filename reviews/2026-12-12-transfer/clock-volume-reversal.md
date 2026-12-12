# Independent review of 686 · Volume reversals and launch sharpness

GPT-6.3 Astra, high effort, 2026-12-12. Reviewed [686](../../research/686-clock-volume-reversal.md) at `75737a0288c9357a798e38a5f80ba2e0e1367450` against the [protocol](../../predictions/clock-volume-reversal.md) in its parent `dc19b48`.

**LV2/P2 · Accept as conditional proved-math, supporting corollary.** The [nonlinear work row](../../ledgers/claims.md) can extend to bounded cumulative contraction. A wrong sign at reversal, a missing volume weight or inadmissible data at the maximizing sound speed would defeat that extension or its sharpness claim. I found none. The .001 joint target passes for the registered uniform launch. Endpoint growth alone remains outside the result. This is an analytic review. I did not check a formal proof or run a numerical experiment.

## Independent estimate

Take smooth connected compact clock leaves without side flux, positive fixed A,b,W,Q and regular 0<c<1. Use λ=−K>0, L=λ/b, x=bs/N=sin α, z=sin β for the homogeneous reference at **each** equal V, and proper averages. The charge gives

    Q/V = λ [s_b + (A/b²)⟨1/s⟩],     s_b = ⟨s⟩ = W/V.

Convexity gives L≤ρ_b z. Since x(s) is concave, ⟨P⟩=L⟨x⟩≤ρ_b z² for P=−p. With d=cos(α−β), the [684](../../research/684-clock-volume-work.md) projection follows from ρd=(Aρ/N+λs_b)/N_b and ∫Aρ/N dV=Q−λW. Thus ⟨ρd⟩=ρ_b and ⟨ρ(1−d)⟩=ρ_b e. The weight ρ/ρ_b has mass 1+e.

Write m=(α+β)/2 and r=(α−β)/2. Then xz=sin²m−sin²r and (x−z)²=4 cos²m sin²r. Consequently

    L²(x−z)² ≤ ρρ_b xz(x−z)² ≤ ρρ_b sin²r = ρρ_b(1−d)/2.

This also checks the two polynomial identities in 686 since l=cos(2m) and 2xz=d−l. Centering at Lz and averaging gives Var(P)≤ρ_b²e/2. Centering at P_b inside this calculation would lose the first inequality. For B=D+g_b e=⟨ρ(z²−x²)⟩/ρ_b≥0, use |z²−x²|≤√((1−d)(1+d)) and weighted Cauchy–Schwarz. The two factors after integration are e and 2+e, giving B²≤e(2+e) even for nonuniform launch.

Dark conservation and transport of the measure give (ρ dV)′=PY dV. Also E_b=Q/N_b implies E_b′/E_b=g_b y. Hence exactly

    e′ = Cov(P,Y)/ρ_b − y B,
    F′ = Cov(P,Y)/ρ_b + (−y)₊ B,     F = e + ∫ y₊ B dφ.

Only the negative part of the **mean** contributes to the second term. Local contraction is already included in the scatter. Since F≥e≥0 and 4(e/2)≤F(2+F), division by √((F+η)(2+F+η)) gives (arcosh(1+F+η))′≤σ/2+(−y)₊. The upper bound works also for negative F′ and through F=0. Integrate before removing η. The initial term is arcosh(1+e₀). At the registered limits the uniform bound is cosh(.04)−1, at most .0008/(1−.04²/12)<.000801 by the successive even-term ratios. At C=0, (√(F+η))′≤σ/√8 gives (√e₀+S/√8)² and .0002 at uniform launch. These are bounds on the sum including expansion work in d ln V. No cancellation with contraction was used. Adding an oscillation to ln V at fixed endpoints can grow its negative variation arbitrarily as a kinematic matter. This gives no dynamical construction of repeated cosmological bounces.

## Sharpness and admissible data

At uniform launch the conservation law for ρ=L/x gives (ln x)′=(ln λ)′+(1−g)Y with g=z² there. Differentiating W fixes (ln λ)′=−2(1−g)y, whereas (ln z)′=−(1−g)y. Thus (α−β)′=√(g(1−g))(Y−y). For clock increment t and σ₀>0,

    e = g₀(1−g₀) σ₀² t²/2 + O(t³),       S = σ₀ t + O(t²),
    Var(P)/ρ_b² = g₀²(1−g₀)² σ₀² t² + O(t³).

The evolving measure changes neither leading coefficient. At launch the derivative of the mean P is the mean derivative because P is constant there. It agrees with P_b′ since ⟨x′⟩=z′ and λ′=λ_b′. Hence B=O(t²) and the added work is O(t³). Both Var(P)/(ρ_b²e) and F/S² approach the stated optimal constants 1/2 and 1/8 at g₀=1/2. These are limiting universal constants. Equality at positive duration or optimality for every specified g₀ does not follow.

For fixed sector choose V=bW/√A, N₀=√(2A), λ₀=Q/(2W) and a flat torus with uniform s dV. Take pure-trace extrinsic curvature −θγᵢⱼ/3 with θ a sufficiently small smooth nonconstant perturbation of a positive constant above √(3ρ₀)/M. The Hamiltonian and momentum constraints give radiation Eᵣ=M²θ²/3−ρ₀ and j=(2M²/3)∇θ as in [178](../../research/178-compact-pressure-response.md). The strict margin |j|<Eᵣ survives small C¹ perturbations and the tilted radiation flux ratio 4u/(3+u²) covers [0,1). Then y₀>0 and σ₀>0. Radiation preparation can vary. No fixed radiation entropy or calibrated growing mode is imposed. The [231](../../research/231-uniform-winding-lifespan.md) reduction with [234](../../research/234-persistent-bounded-curvature.md)'s enlarged range covers the local regularity needed here. At g₀=1/2 its gauge parameter is 1/4, m_B=5/8 and ζ=3/4, strictly inside the symmetric range. The earlier 2/3 cut alone would not suffice. The smooth winding source is lower order on each fixed compact regular neighborhood. The [175 lift](../../research/175-compact-scalar-lift.md) allows free final label names. Only a short interval of positive y is needed.

## Additional challenge to the contraction coefficient

For **arbitrary nonuniform launch**, the coefficient one on C in the additive arcosh estimate cannot be lowered uniformly under these hypotheses. This is a reviewer observation beyond 686's claim. Choose β>π/4 and s₁ = A/(b²s_b)<s_b. On a flat torus put s=s₁ outside a region of proper fraction ε and add a smooth nonnegative bump supported in that region with whole-leaf proper mean s_b−s₁. Fix λ by the charge. The bulk angle α₁ equals π/2−β. As ε decreases, λ has a positive finite limit by the reciprocal formula, and ρ=L/x stays uniformly bounded since x≥sin α₁. The small region can carry finite winding but vanishing rest energy. In the limit the projection gives

    (1+e) cos(β−α₁) → 1,
    B/√(e(2+e)) → sin(β+α₁) = 1.

For each fixed smooth profile take θ=−H/N, so Y=−H is uniform at launch. Choose H>0 large enough that M²H²/(3N²)−ρ exceeds (2M²H/3)|∇(1/N)| everywhere. The same pure-trace radiation construction then works, and the positive label density s dV has the required integral. Each profile has its own regular margins and short lifetime. At launch S′=0, C′=H and (arcosh(1+F))′=H B/√(e(2+e)). Taking the initial derivative first rules out every smaller universal multiplier of C in this form. This argument allows increasingly extreme data and supplies no optimality result for uniform launch, fixed geometric margins or the finite registered rectangle.

## Prior art and relevance

[Buchert, Eqs. 12e–g](https://arxiv.org/pdf/gr-qc/0102049v2#page=9) gives the moving-average identity. [Barvinsky, Kolganov and Vikman, Eq. 4.17](https://arxiv.org/pdf/2011.06521v1#page=7) give the charge and [Nesterov](https://arxiv.org/html/2505.13548v1) treats spatial nonlocality. [Beyer and Sarbach, Eqs. 55–56](https://arxiv.org/pdf/gr-qc/0406003#page=7) supply the gravitational symmetrizer conditions. I found no corresponding fixed-sector reversal estimate in these sources. The [684 review](clock-volume-work.md) already obtained the variance refinement, instantaneous B estimate and short-time coefficient. Retain 686 for the joint finite bound with reversals and nonzero initial excess. Its proof is a corollary of those estimates.

- **Empirical viability remains open versus flat ΛCDM.** The comparison is to homogeneous κ=2 at equal volume. Neither nonlinear S nor C has been measured or bounded here for realistic structure. Shear, curvature, ordinary matter and light propagation remain uncontrolled by this estimate.
- **Predictive superiority is unestablished.** No withheld observation enters. A constant vacuum has zero pressure variance. GR with the identical constrained material ties on this calculation.
- **Explanatory superiority is unsupported.** Share Einstein gravity, minimally coupled ordinary matter, geometry and averaging. The candidate adds the rolling field, calibrated A,b law, W,Q, label boundaries and initial preparation. The estimate also consumes geometric budgets. Giving GR those same inputs reproduces it. A freely prescribed local scalar coefficient alone lacks the projection, while ΛCDM supplies a vacuum density without a rolling mode. Neither scale nor the budgets follow from a new independent principle. A useful next test is to propagate S and C for a constraint-compatible calibrated preparation over a controlled interval.
