# Independent review of 566 · Integrability of the growing tangent

**LV2/P2 · Accept as a conditional proved-math supporting corollary.** GPT-6.3 Astra, high effort, reviewing [566](../../research/566-clock-growing-lift.md) at `074faa9ad9f6376c8df6cff72ad49ca2fa3fc43d` against the [registration](../../predictions/clock-growing-lift.md). The [564 ledger result](../../ledgers/claims.md) assumes a smooth family. A compact compatibility condition, a second spatial derivative in the reduced evolution or a lifespan shrinking to zero with amplitude would defeat its application in [565](../../research/565-clock-growing-acceleration.md). I found no such obstruction for the specified dust freedom and fixed finite Fourier input. This review concerns the existence of the family, independently of the numerical signs in 565.

## Compact constraints and the Taub objection

A torus translation X is a Killing field of the background. Integrating the **exact** momentum constraint by parts on the perturbed slice gives

    ∫ j_i X^i dV = −(M_P²/2) ∫ (K^{ij}−K γ^{ij}) (ℒ_X γ)_{ij} dV.

The right side need not vanish for a general perturbation. At first order its integral is zero by periodicity and constant background coefficients. At second order one must retain the second variation of the matter current on the left. In particular, at comoving dust density d>0 the differential of the map from rest density and covariant velocity to (E,j_i) is (δd,d δu_i). Even a constant velocity variation spans the translation projections and costs zero mass at first order. A vacuum Taub condition obtained by deleting this freedom would test a different data space. There is no need to assume that the quadratic gravitational integral vanishes for every wave superposition.

Indeed, with m=√(E²−γ^{ij}j_i j_j), the inverse is Γ=E/m, u_i=j_i/m, ρ_rest=m²/E. This gives stress j_i j_j/E and conserved coordinate mass density √γ m. Strict timelikeness holds on an open neighborhood of positive comoving dust. Under K_ij → K_ij−hγ_ij, j is unchanged and E changes by M_P²(−2hK+3h²), giving mass derivative 6M_P²HV. The scalar adjustments are triangular. Fix initial V by metric scaling, W by a lapse constant with derivative ∫N/(b√(N²−A)) dV, Q by λ with derivative −∫N²/(b²s) dV for s=√(N²−A)/b, then mass by h. All four first-order residuals vanish by absence of the zero Fourier mode. The resulting exact solutions of the constraints have the required tangent by invertibility of the dust map. This argument allows changes of circulation between solutions. It does not prove integrability on a prescribed fluid orbit, with a velocity potential imposed to all orders, or at H=0 or d=0.

## Derivative count and duration

With p_i=u_i, Γ²=1+γ^{ij}p_i p_j and B=√γ m, the particle Hamiltonian in zero shift is NΓ. Thus

    w^i = Nγ^{ij}p_j/Γ,
    (∂_t+w^j∂_j)p_i = −Γ ∂_i N − N p_j p_k ∂_i γ^{jk}/(2Γ),
    ∂_t B = −∂_i(B w^i).

The last line differentiates velocity, even at zero background tilt. This is a real derivative cost. It takes only one derivative of the extended state. Ricci and the lapse Hessian differentiate the promoted gradients once. Differentiating the metric and lapse laws costs one derivative of K_ij, and the spatially uniform multiplier rate has zero spatial derivative. No time derivative of that rate or second derivative of p is required. The [231](../../research/231-uniform-winding-lifespan.md) lapse law is used here independently of that note's radiation symmetrizer and sound-speed margin.

I checked the contraction in weighted variables v_k=e^(−Lt+r(t)|k|) U_k. The natural complete space is continuous ℓ¹-valued v with (L+c|k|)v in time-integrated ℓ¹. The diagonal kernel e^(−(L+c|k|)(t−s)) bounds the supremum and integrated pieces separately by the input plus integrated forcing. Its strong continuity follows by finite-mode approximation in ℓ¹. For D=U−V, the potentially dangerous product obeys

    ∫ e^(−Lt) |(A(U)−A(V)) ∂V|_r dt
        ≤ C e^(LT) ‖D‖ ‖V‖/c ≤ C η ‖D‖/c.

The other two costs are C/c and C/L. Analytic functions of the state, including the ratio of means, have radius-independent local bounds by the Fourier algebra and the compact background margins. One can therefore fix c,L first, then shrink the ball by e^(−LT). The primitive at U=0 costs at most twice the initial norm, so the stated quarter-radius condition suffices. Although solving the nonlinear initial constraints generates infinitely many modes, the input and its needed derivatives are finite polynomials before the analytic operations. At any already chosen finite r(0) they can be made small enough for all inverse and square-root series and the finite-dimensional implicit solves. This order of choices establishes a common prescribed T. A single high harmonic already costs e^((1+cT)|k|) before polynomial derivative factors. No useful survey amplitude follows.

On a small complex ε disk these operations are holomorphic with the real branches continued from the background. The derivative maps into the integrated source space and multiplication there by a bounded analytic coefficient is continuous. Uniform contraction on that disk gives holomorphic dependence of the fixed point at fixed clock time. On a strictly smaller strip all finite spatial derivatives are controlled. Repeated time differentiation there, spending a little strip width for each finite order, gives the joint smoothness needed for the equal-volume Taylor expansion. Analyticity of an arbitrary smooth time reparametrization is unnecessary.

## Return to the compact action

The promoted-gradient discrepancies obey homogeneous equations by differentiation. The lapse law gives normal energy conservation and D_i p_dark=−(ρ_dark+p_dark)D_i ln N gives the spatial equation even before imposing the ADM constraints. The particle equations conserve dust stress. Thus the ADM residuals obey homogeneous Bianchi propagation with principal terms −2N div(momentum) and −N grad(Hamiltonian)/2. On the smooth periodic slab the energy with relative weights 1 and 4 cancels the principal cross terms by parts. Bounded lower-order terms and zero initial residuals imply zero throughout.

An independent charge check uses k=λ′/λ and θ=−K. Then (ln s)′=N²k/A+Nθ and (dV)′=Nθ dV. Differentiating under the integral gives

    W′ = ∫ s (N² k/A + 2Nθ) dV,
    Q = −λ ∫ N²/(b²s) dV,       Q′ = −λ W′.

The prescribed k kills both rates exactly. To check parameter dependence of the [175 lift](../../research/175-compact-scalar-lift.md) directly, take unit periodic coordinates with reference form W dy¹dy²dy³. Write f=s√γ/W, f₁₂=∫f dx³, f₁=∫f₁₂ dx². Choose y¹,y²,y³ as cumulative integrals from zero to x¹,x²,x³ of f₁, f₁₂/f₁, f/f₁₂ respectively, holding earlier coordinates fixed. Each winds once, is periodic in earlier coordinates, and has positive diagonal derivative. Their triangular determinant is f. This yields smooth degree-one labels depending analytically on ε at fixed t, with free endpoint maps. Time derivatives disappear from the spacetime Jacobian because the clock is t. The spatial label equations hold for λ(t), and dark conservation with timelike clock enforces the reduced scalar equation. Fixing independent label maps at both ends would require another check.

Finally, the linear equations in the same zero-shift chart preserve Fourier support. The chosen nonzero modes agree by linear uniqueness and give δV(t)=0. Since V′ at the background is 3NHV>0, matching volume changes time only at order ε². Use the slightly extended slab for the final endpoint, and the exactly matched initial volume at the first endpoint. This supplies the smooth families needed in 564–565 for each finite set separately. It gives no nonlinear preparation at a=0 and no exchange of the small-amplitude and large-wave-number limits.

## Prior art, relevance and judgments

[Moncrief's compact vacuum analysis](https://pubs.aip.org/aip/jmp/article-abstract/17/10/1893/459936/Space-time-symmetries-and-linearization-stability) motivates the symmetry objection. [D’Eath](https://www.sciencedirect.com/science/article/pii/0003491676902463) treated perturbed Robertson–Walker data and evolution, with decay at infinity in the flat existence result. [Bao, Marsden and Walton, pp. 341–342](https://www.cds.caltech.edu/~marsden/bib/1985/02-BaMaWa1985/BaMaWa1985.pdf#page=23) explicitly distinguish constraint elimination with fluid freedom from variations confined to a coadjoint orbit. [Caflisch](https://www.math.ucla.edu/~caflisch/Pubs/Pubs1990-1994/CauchyKowalewskiBullAMS1990.pdf) and [Moser](https://doi.org/10.1090/S0002-9947-1965-0182927-5) supply analytic and volume-form precedents. The useful specialization is compatibility of the fixed compact charges and dust mass with the full finite growth interval. Retain it as support for the volume response. P2 remains open for calibrated amplitudes and crossing.

**Empirical viability.** No absolute growth, distance or lensing measurement tests this infinitesimal existence result against flat ΛCDM. **Predictive superiority.** GR with identical constrained rolling material, dust and preparations has the same family. Flat ΛCDM has no such preferred clock and no shared observable was scored. **Explanatory superiority.** The proof removes a mathematical existence assumption while retaining Einstein gravity, the calibrated law and scales, clock branch, compact sector, dust freedom and selected linear initial state. The equal-input GR description inherits the proof. No independent physical input of ΛCDM has been derived.
