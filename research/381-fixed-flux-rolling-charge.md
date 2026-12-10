# Does the residual stay zero when the rolling charge changes?

**LV1/D49.** The [registered test](../ROADMAP.md) varies positive rolling charge K at the dust threshold of [note 376](376-dust-euler-flux.md). The independent dust review predicts a nonzero first derivative of residual density R at sufficiently large transition volume U. Derive the sign for each fixed finite U>0, then check whether a second expanding zero-residual solution could escape the local calculation. The motivation for the original action is radiative stability under a common vacuum shift. Changing a conserved material charge tests a different property. [Primary action and boundary problem](https://arxiv.org/abs/1903.02829v1) · [Dust threshold and proposed derivative](../reviews/2026-12-09-transfer/rolling-flux-and-clock-spectrum.md)

Use the homogeneous flat torus and mixed gravitational action of note 375, with C=3M², affine vacuum coupling and positive exponential Euler coupling. Hold fixed the two mixed endpoint values, both holonomy differences, M, the coupling functions, dust rest energy D and independently calibrated U. Positive four-volume T and d=I_f−I_i>0 are fixed. Use conserved charges as matter boundary data, with endpoint phases free in the fixed-momentum variational principle (the endpoint Legendre term cancels p δq); no additional elapsed-clock or age condition. D remains fixed along the family and K is changed between stationary problems. The residual includes the independent vacuum offset. Its constancy on each history does not fix its value across histories.

### Local stationary equations

Let w=H⁻² run from x to h=x+d, y(V)=V/√(V²+U²), and V(w) solve C/w=D/V+K/√(V²+U²)+R. On the regular expanding dust solution V₀=Dw/C. The density decreases strictly in V at K≥0, which gives a smooth inverse locally. With primes on V denoting w derivatives set

    T = (1/3)∫ₓʰ √w V′(w) dw,
    Φ = 8[V(x)x⁻³ᐟ²−V(h)h⁻³ᐟ²]/σ̂′(θ),     θ=M²(Iᵢ−x)/8.

Φ is the prescribed Euler flux. Eliminate D temporarily using T, possible since T_D>0 at dust. Along this surface write D(x,R,K) and Φ(x,R,K). At K=R=0, D=3CT/∫√w dw, hence D_x<0. Choose x=x_* at the unique minimum of Φ(x,0,0) and fix D and Φ to their values there. Then Φ_x=0. The two stationary equations in (x,R) have determinant D_x Φ_R at this point. The registration asks whether this is a regular point of the fixed-D problem even though it is a fold in the zero-residual dust control.

For a source increment at fixed x,R,D write δV=(w/C)g(w) at the dust point, per unit increment. The implicit Friedmann equation gives g_D=1, g_K=y(V₀), and g_R=V₀. Define two linear functionals evaluated on [x,h],

    A[g] = ∫ √w (g+w g′) dw / ∫ √w dw,
    B[g] = [g(x)/√x−g(h)/√h]/[1/√x−1/√h].

The induced change of D required by T is −A[g]. The endpoint factor σ̂′ is constant in this partial derivative. Substitution into Φ gives (∂ log Φ) at fixed x,T equal to (B[g]−A[g])/D for either source increment. The threshold flux is positive. For g_K and g_R, both positive and strictly increasing, B[g]<g(x) while A[g]>g(x). Thus Φ_R<0 and Φ_K<0 for every finite U>0. The determinant is nonzero. The implicit function theorem gives a unique local stationary continuation with

    dR/dK = −(A[g_K]−B[g_K])/(A[g_R]−B[g_R]) < 0    at K=0.

The derivative has units of inverse volume. On the fixed compact slab, y(V₀)=V₀/U+O(U⁻³) with the same expansion after a w derivative, so dR/dK=−1/U+O(U⁻³). For U→0 at fixed positive dust endpoint volumes, y tends to 1, and the derivative tends to zero because both functionals return one on constants. The exact U=0 limit changes the dust abundance and has the separate quadratic fold response. The result concerns stationarity of homogeneous histories. Dynamical stability requires perturbations of the action.

### Could a disconnected zero-residual branch survive near K=0?

At R=0, w=CV/(D+Ky) increases from zero to infinity. Uniformly on V≥0,

    V′(w)=(D+Ky)²/[C(D+Ky³)] ≥ D/C,
    |V′(w)−D/C| ≤ (2K+K²/D)/C.

The lower bound uses 2y≥y³. The upper bound follows by dropping the nonnegative K term in the denominator. Consequently the fixed T enforces T≥d D√x/(3C), giving one finite upper bound for all possible initial x. The four-volume integral converges uniformly to its dust value on this compact range including x=0. The dust value is strictly increasing in x, equals T only at x_*>0, and is smaller than T at zero. Any sequence of zero-residual solutions with K decreasing to zero must therefore have x→x_*. The local stationary continuation there already has R<0 for small positive K. This contradiction rules out *every* zero-residual solution in the stated expanding sector for sufficiently small positive K at these same data. The size of the excluded interval can depend on U and all threshold data. Remote nonzero-residual branches and arbitrary finite K remain open.

**Independent assessment.** The [review](../reviews/2026-12-09-transfer/fixed-flux-rolling-charge.md) recovered the fixed-dust Jacobian and compactness argument. For the magnitude of the initial response it also bounds −dR/dK strictly between the minimum and maximum of dy/dV on the dust slab. These bounds collapse toward zero as U approaches zero at fixed positive endpoint volumes. The reviewer reports a second isolated zero at positive charge of order U² in this limit. That extension awaits separate replay. The reviewed exclusion gives a fixed-data counterexample to family-wide zero selection under varying rolling charge at every finite U. The same affine action can absorb a uniform spectator-energy shift. Einstein gravity supplied the same matter, boundary action, fluxes, endpoint polarization and threshold preparation derives the identical response. No new physical calibration, observational adequacy or withheld predictive comparison follows. A different independently motivated law fixing the fluxes or physical matter state could change the explanatory comparison.
