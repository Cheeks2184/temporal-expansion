# Independent review of the homogeneous charge response

Reviewed revision `457e293fc17c496e6b76e991225ec39cd8ca5b72`, note 190 and its uses of notes 175, 188 and 189. Reviewer: GPT-6.2 Astra, high effort, 2026-12-09. LV2/D42. I accept the bounded causal inverse and the fixed-geometry Routhian cancellation on their stated domains. The two calculations fix different boundary data. An exact degeneracy of the clock endpoint map makes the distinction consequential.

## Charge and initial geometry

In proper time let x = dφ/dτ and D = √(1−Ax²). The integrated dark Lagrangian is λ(VD/b−Wx). Before imposing any multiplier equation its clock momentum is Pφ = −λ(W+AVx/(bD)). On a homogeneous increasing trial clock, N = 1/x and s = ND/b give

    Pφ = −K(W+AV/(b²s)),       NρV = −K(I+AV/(b²s)).

Their difference is K(I−W). For the local trial scalar with prescribed coefficient K(φ), the cyclic-label contribution must still be included when assigning the initial sector. The clock equation gives d(Pφ+KW)/dφ = K′I and hence Pφ′ = K′(I−W). A freely specified trial K therefore imposes only the initial charge. This agrees with the identity in note 175, including at constant K, where charge conservation alone cannot impose winding.

At Iᵢ=W the fraction of the positive charge bracket contributed by AVᵢ/(b²sᵢ) is qᵢ. With Vᵢ fixed, δln sᵢ=uᵢ, so δPφᵢ=0 gives hᵢ=qᵢuᵢ and δlnρᵢ=hᵢ−qᵢuᵢ=0. In contrast, δ(NρV)ᵢ=0 gives hᵢ=(2qᵢ−1)uᵢ. At qᵢ=1/2 the former map has slope 1/2. Flat isotropic geometry and radiation at rest matter here. With common entropy constant C, S=CVᵢEᵢ^(3/4), so fixing Vᵢ and Eᵢ fixes S. The proper initial expansion θᵢ=√(3(ρᵢ+Eᵢ)/M²) has zero **first** variation. Its clock-time counterpart Nᵢθᵢ can vary with the initial lapse. Imposing Iᵢ=W on every trial removes this initial freedom.

## Two directions of the causal response

For prescribed I>0 the charge bracket gives Kᵢ directly, and then the constitutive law supplies ρᵢ. For prescribed K<0 the reciprocal initial solve is sᵢ=AVᵢ/[b²(Q/(−Kᵢ)−W)], positive locally about the reference. The algebraic ratio r=−K/(bρ)=bs/N then recovers N and I for 0<r<1. The expanding Friedmann equation and dlnρ/dφ=−q dlnV/dφ evolve the same pair (V,ρ) in both constructions. Local smoothness and continuation near a regular reference over the fixed interval give inverse maps. Classical scalar equations with K′ require smooth trial histories, while the undifferentiated linear response extends to continuous inputs.

Independently varying the constitutive and Friedmann equations gives δln N=(1−q)z, δq=−2q(1−q)z, δln E=−4v/3 and h=d+qz, with z=u−v. Thus

    v′ = y[(1−q)z + f d/2 − 2(1−f)v/3],
    d′ = −qv′ + 2q(1−q)yz.

Starting at vᵢ=dᵢ=0, prescribing u closes the pair by z=u−v. Prescribing h closes it by z=(h−d)/q, with output u=v+z. These finite-interval linear ODEs have bounded coefficients at positive minimum q. Uniqueness and the integral bound in each direction give a bounded isomorphism in the sup norm. Scaling Q,W,V together preserves the density coefficients. The inverse bound can deteriorate as q approaches zero. This statement controls homogeneous field histories. Note 188 separately conditions its inverse-volume estimate on packet and gradient bounds.

A simple gravitational endpoint test is to drive a smooth nonnegative u supported just before the final clock time T. For the u-driven equation the coefficient multiplying u in v′ is y(1−q)>0. The linear ODE evolution matrix from t to T tends to the identity as t tends to T. The integral kernel taking u(t) to v(T) therefore tends to y(T)(1−q(T))>0. Any nonzero such pulse sufficiently close to T changes the final volume while keeping both endpoint values of u zero and the prescribed initial data fixed. Thus adding v(T)=0 restricts the admissible winding sources even at linear order. This example uses the trial equations only.

## Proper-time Routhian and endpoint counterexample

Eliminating x at fixed Q yields R=L−Qx=−H, where H²=(Q+λW)²/A+λ²V²/b². The Gram determinant of the two vectors (Q/√A,0) and (W/√A,V/b) gives Hλλ=Q²V²/(Ab²H³)>0. Setting Hλ=0 yields λ*=−QW/(W²+AV²/b²) and H*=QF(V), with F(V)=V/√(AV²+b²W²). Since Hλ vanishes pointwise, a shift δλ=O(1/B) on an interval of fixed proper duration costs O(1/B) in the homogeneous Routh action at fixed prescribed V(τ), Q and W extensive in B. A change of geometry supplies a separate bulk term −∫QF′(V)δV dτ, which can be finite for δV=O(1). Whether gravity and matter cancel it requires variation of their actions and boundary terms.

Two endpoint checks sharpen the scope.

1. At stationarity the outgoing clock displacement is Δφ*=∫F(V)dτ for **every** Q>0, since x=H_Q. A pair of prescribed clock readings with that displacement admits a continuum of charges and stationary multipliers on the same prescribed geometry. An incompatible pair admits none. Equivalently the stationary fixed-charge action −Q∫F(V)dτ is affine in Q and its second derivative vanishes. Strict convexity in λ at fixed Q supplies no inverse from final clock reading to charge. On these stationary paths the unreduced dark action is exactly zero, as also follows from L=λ(VD/b−Wx). This degeneracy is exact in the prescribed-geometry subsystem. The Einstein constraint can distinguish charges through the stress at fixed geometry and proper expansion.
2. To see the size of the boundary term before imposing multiplier stationarity on the perturbed trial, take Q=Bc, W=Bw, V=Bv(τ) with fixed positive c,w,v, and δλ=εg(τ)/B for a nonnegative smooth interior pulse g. While keeping Q fixed, reconstruct x=H_Q. At the stationary reference H_Qλ=W/(AH*)>0 and H*=Be(τ). Consequently the first derivative of QΔφ with respect to ε is c∫w g/(Ae)dτ, positive and independent of B. The Routh action has zero first derivative along the very same path. Even a multiplier shift that vanishes near both ends can change the final clock reading. This comparison concerns different clock endpoint functionals. It gives no physical packet amplitude or surviving connected term.

For the proposed connected calculation one must choose a charge or clock boundary functional and compatible geometry data, specify the gravitational boundary term and radiation data, then vary the normalized incoming states. The mixed four-source derivative can remove additive pieces. Its value requires the actual source dependence of the endpoint displacement, geometry and stresses. Neither endpoint example fixes that dependence.

## Standing and prior art

The conventional Einstein–radiation–constrained-scalar action gives the same derivation, with the same square-root law, clock and label normalizations, sector, expansion branch and initial or boundary data. The scalar reduction and conserved currents are prior work; Nesterov derives a canonical formulation with explicit spatial nonlocality. Routh reduction at fixed momentum is standard. The project-specific step worth recording is the fixed-sector inverse and the endpoint tests for this square-root branch. Relevance is supporting for LV2/D42 and novelty is a corollary. [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) · [Nesterov](https://arxiv.org/abs/2505.13548v1) · [Langerock, Cantrijn and Vankerschaver](https://arxiv.org/abs/0912.0863v1)

The scoped analytic conclusions warrant proved-math, conditional on regularity and the specified ensembles. Empirical viability versus ΛCDM receives no new measurement. Predictive superiority receives no withheld test, and the constrained formulations tie on their common classical domain. Explanatory superiority over the conventional constrained baseline remains unsupported because the same inputs reproduce both results. The invariant physical cutoff remains open pending a coupled, boundary-compatible connected action for normalized states.
