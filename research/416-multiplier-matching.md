# 416. Which multiplier matching terms preserve the two-scale density family?

**LV2/P4.** The [registered test](../predictions/restricted-multiplier-matching.md) asks how the base action responds to a zero-derivative coefficient. A scalar term −εU(λ) in the Lagrangian per unit proper four-volume respects the diffeomorphism, clock-shift and spatial volume-preserving relabelling symmetries of the calibrated action. It changes the auxiliary equation to P−Z=εU′. This comparison concerns a possible local matching action with the same fields. If the volume constraint is imposed as an exact restriction of the measure, its quantum treatment must be specified separately. Calculations of nonlinear multiplier terms in other constrained theories motivate testing them here. They do not supply a beta function for this model. [Álvarez et al.](https://doi.org/10.1103/PhysRevD.108.026013) · [Base action and charges](130-covariant-family.md)

## Response at fixed charge

Use proper time of minimally coupled matter, prescribed physical volume V>0, winding W>0, physical clock momentum Q>0 and the regular increasing-clock root. The [homogeneous Routhian](190-homogeneous-charge-response.md) is minus the stationary value of

    Hε(λ)=H₀(λ)+V εU(λ),     H₀(λ)=√[(Q+λW)²/A + λ²V²/b²].

Adding a velocity-independent proper density leaves the clock momentum map at fixed λ unchanged. At ε=0 the unique stationary multiplier is λ₀=−q y² with q=Q/W, y=[1+AV²/(b²W²)]^(−1/2). The dark density is ρ₀=ρ⋆ y, ρ⋆=Q/(bW). The strictly positive curvature H₀″=Q²V²/(Ab²H₀³) gives a local stationary branch for small ε at each finite V. The derivative of its density Hε/V at ε=0 is exactly U(−q y²). Differentiating the multiplier argument separately would double-count the stationary response.

On any nontrivial open V interval the tangent space of the vacuum offset, amplitude and transition is span{1,y,y³}. Indeed varying ln[A/(b²W²)] changes y by −(y−y³)/2. Thus for one charge sector the only absorbable first-order shapes in this subclass satisfy U(λ)=c₀+c₁√(−λ)+c₃(−λ)^(3/2) on the corresponding negative λ interval, with sector-dependent constants allowed in this necessity test. Analyticity through λ=0 on a connected domain containing that interval would leave only a constant from this list. Local smoothness on the finite rolling interval by itself permits all three. For U=λ² the first-order shape q²y⁴ is independent of the three tangent directions by polynomial identity on an open interval. Comparing four volumes with y=(1,2,3,4)/5 and weights (3,−8,7,−2) gives weighted y⁴ equal to −70/625, whereas 1,y,y³ give zero. The readings use fixed physical volumes, charge sector and matter metric. Reparametrizing λ leaves the stationary physical density unchanged.

## Exact finite matching budget

Write εU=gλ² with g≥0 and [g]=[energy density]/[λ]². H₀+Vgλ² is strictly convex for finite V,Q. Its derivative is negative at −Q/W and positive at zero, so its unique stationary point lies on the specified λ<0, Q+λW>0 branch. The stationary value is bounded below by min H₀ and above by the full Hamiltonian evaluated at λ₀. Hence at identical tree parameters

    0 ≤ ρ_g(V)−ρ₀(V) ≤ g q²y⁴,
    0 ≤ [ρ_g(V)−ρ₀(V)]/ρ₀(V) ≤ (g q²/ρ⋆) y³.

For g>0 both inequalities are strict at finite V. This is a sufficient error budget for the homogeneous background before any refit, with no additional field or initial condition. It is not a bound on g from data. For flat Friedmann evolution at fixed ordinary densities the change in H² is the density change divided by 3M². An EFT with an unconstrained g needs either matching information or propagation of its uncertainty. Neither an estimate of the natural size nor kinetic or higher-derivative control follows from convexity.

**Judgments.** Empirical and predictive status versus flat ΛCDM remains open. The counterexample to two-scale closure is conditional on permitting the local term. The exact base action is still the g=0 candidate. Matched GR supplied with the same material, constants A,b, conserved Q and W, boundary ensemble and g yields the identical equations. No saving in the explanatory comparison. A calculation of the base measure and the constraint Ward identities, or of an on-shell matched observable with the complete running included, could decide whether the coefficient is physically required. A bare off-shell λ two-point function alone would not decide this question.

The [standalone replay](../experiments/multiplier_matching.py) checks the four moments using rational arithmetic and independently minimizes the fixed-charge energy for 12 finite (V,g) choices. Run `python3 -m experiments.multiplier_matching`.

The [independent derivation](../reviews/2026-12-10-transfer/plane-evolution-and-multiplier-matching.md) eliminates λ before the velocity and recovers the same bound. On the positive branch dρ_g/dg=λ_g² decreases strictly at fixed Q,V, so the upper bound is sharp to first order as g approaches zero. The [finite homogeneous quantum test](418-homogeneous-clock-measure.md) considers the measure on prescribed geometry.
