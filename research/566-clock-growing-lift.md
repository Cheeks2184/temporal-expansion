# 566 · Lifting a finite scalar tangent through a compact growth interval

**LV2/P2.** [Protocol d6dad39](../predictions/clock-growing-lift.md). The [growing response](565-clock-growing-acceleration.md) presupposes an actual family of solutions. Fix a three-torus, one regular expanding homogeneous solution of the dark clock plus single dust, and a closed interval from a_i>0 to today. Enlarge slightly while retaining positive dust, expansion, regular lapse and physical spatial metric. Specify any finite real sum of nonzero scalar modes of [541](541-acoustic-growing-bound.md) with the required initial Einstein constraints, expressed on the clock slices in a fixed spatial chart. We seek the tangent at zero amplitude only. The method uses analytic regularity, as in [Caflisch on abstract Cauchy–Kowalevski methods](https://www.math.ucla.edu/~caflisch/Pubs/Pubs1990-1994/CauchyKowalewskiBullAMS1990.pdf). It does not assert dust hyperbolicity in an ordinary Sobolev norm.

## Exact data without an inverse elliptic operator

At the initial clock value add ε times the metric and covariant extrinsic curvature variations to their homogeneous values. Rescale the spatial metric by a constant to fix initial V, a change of order ε² since all inputs have zero mean. Add the lapse perturbation and adjust by a spatial constant so that ∫√(N²−A) dV/b=W. Its derivative with respect to that constant is positive at the background. The adjustment starts at second order. Set λ by fixed Q using [170](170-restricted-charge-variance.md). Its linear variation vanishes. Allow one uniform adjustment δH of the expansion by adding −δH times the current metric to K_ij.

The Hamiltonian and momentum constraints determine precisely the residual dust energy E and flux j after subtracting the normal dark fluid. With K=tr K_ij in the convention of 562,

    E=M_P²(R+K²−K_ij K^ij)/2−ρ_dark,
    j_i=M_P²(D_j K^j_i−D_i K).

In a small neighborhood E>|j|, so the normal-frame three-velocity is j/E, the rest density E−|j|²/E and the conserved mass integral ∫√(E²−|j|²) dV. Its derivative with respect to δH is 6M_P²H V at zero. Solve for the prescribed homogeneous mass by the implicit function theorem. Again δH starts at second order. All operations are real analytic for fixed regular data. Because the first variations satisfy the constraints, these dust fields have exactly the prescribed first variations. No average momentum was imposed independently. Dust is permitted the higher-order flux required by the constraint. Fixing its local density, enforcing an exactly irrotational dust velocity at every order, or prescribing the entire nonlinear matter state could obstruct this construction.

## A common interval at small amplitude

Use zero shift, t the calibrated clock. Take the ADM metric and extrinsic curvature equations with the [231 lapse and multiplier equations](231-uniform-winding-lifespan.md). Add spatial derivatives of metric and lapse as variables with equations obtained by spatial differentiation. The Ricci tensor and Hessian of N then require only one derivative of this extended state. For example the lapse source uses only N, trace K and the ratio of two coordinate integrals of analytic state functions, whose denominator is strictly positive. Its derivative in space does not differentiate that ratio. For dust use the three covariant spatial components of the unit four-velocity and the conserved mass per coordinate volume. The positive normal Lorentz factor is √(1+γⁱʲu_i u_j). The geodesic equation is transport with coordinate velocity Nγⁱʲu_j/Γ and algebraic source (metric and lapse derivatives already in the state). Mass obeys continuity with this same velocity. There is no division by a sound speed.

Subtract the homogeneous solution and denote the perturbation by U, including the spatially constant multiplier. The linear-in-spatial-derivatives system has the form

    ∂_t U = Σ A_j(t,U) ∂_j U + F(t,U),     F(t,0)=0.

Use the sum of absolute Fourier coefficients weighted by exp(r|k|) and summed over components, written |·|_r. This is a Banach algebra. Projection to a spatial average has norm one. By convergent power series around the spatially constant regular background, the matrices are bounded and the matrices and F Lipschitz on a common small ball, with constants independent of r≥0. This includes inverses, square roots and the global ratio. Time is restricted to the fixed expanded interval. Treat complex extensions by analytic continuation of the real formulas, without complex conjugation.

Here is an explicit contraction argument. Set initial time to zero, duration T, r(t)=1+c(T−t) and use the norm

    ‖U‖ = sup_t e^(−Lt)|U(t)|_r(t)
           + ∫₀ᵀ e^(−Lt)[L|U|_r(t)+c ||∇|U|_r(t)] dt,

where the last spatial seminorm inserts |k| once. Use weighted continuous Fourier sequences with this finite norm. For the direct time primitive of a source G with initial value U_i the norm is at most twice

    |U_i|_r(0) + ∫₀ᵀ e^(−Lt)|G(t)|_r(t) dt.

Indeed the weighted mode propagator is exp[−(L+c|k|)(t−s)], whose supremum is one and whose time integral times L+c|k| is at most one. On a radius δ ball with e^(LT)δ≤η inside the analytic neighborhood, the integral source difference is at most

    C[(1+η)/c + 1/L] ‖U−V‖.

For the coefficient difference multiplying ∂V use the unweighted supremum of the difference times the weighted derivative integral of V. Choose c,L large enough for contraction factor below 1/2 including the factor two, then δ small enough, then |U_i|_r(0)<δ/4. Finite trigonometric input achieves this for sufficiently small |ε| even after the nonlinear initial operations, since r(0) is finite. The resulting fixed point is spatially analytic, with classical derivatives on smaller strips, and analytic in ε by uniform convergence of analytic iterates. There is no uniform lower bound on allowed amplitude as frequency, box or duration varies.

## Returning to the original equations

Spatial derivative constraints propagate by differentiation of the evolution equations. The lapse equation enforces normal dark energy conservation, while the relation between p and N enforces its Euler equation. Dust obeys its own conservation law. The ADM constraints therefore propagate by the contracted Bianchi identity (the zero initial constraint solution is unique, also by the same linear analytic estimate). The multiplier rate preserves W by [178](178-compact-pressure-response.md). The [compact lift](175-compact-scalar-lift.md) supplies the labels with free endpoint maps and preserves Q. No injective dust map is required as an independent input. Smooth velocity over the fixed interval gives an invertible characteristic flow.

The first variation solves the linear system with the specified initial fields, hence equals the chosen finite-mode solution in this slicing. Equal physical volume selects a smooth nearby time by positive background expansion. The first-order total-volume perturbation is zero throughout by translation invariance, so this retiming begins at order two. This proves the family assumption used in 564–565 for each fixed interval and wave set. It supplies no nonlinear regularity at a=0 and no lower bound remotely comparable to an observational amplitude.

**Judgments.** Conditional proved-math supporting corollary after [independent verification](../reviews/2026-12-12-transfer/clock-growing-lift.md). A finite-time existence statement removes a possible nonlinear integrability obstruction at zero amplitude. It cannot override the [calibrated crossing test](555-cold-crossing-risk.md). GR supplied with the same matter law and charges reproduces it. Flat ΛCDM requires no rolling material. Neither survey performance nor a new origin of the physical inputs follows.
