# Must zero residual return at a finite rolling charge?

**LV1/D49.** The [registration](../ROADMAP.md) at 51be5a3 keeps the reviewed dust-threshold data of [note 381](381-fixed-flux-rolling-charge.md). For each finite transition volume U>0, all sufficiently small positive rolling charges K exclude zero residual on every expanding solution. The [referee](../reviews/2026-12-09-transfer/fixed-flux-rolling-charge.md) found an isolated positive-charge return in the additional limit U→0. Here the decision is existence at each fixed finite U. No likelihood, fitted charge, or numerical root scan enters. [Underlying sequestering theory and boundary terms](https://arxiv.org/abs/1903.02829v1)

Keep C=3M², D>0, U, d>0, both threshold fluxes, the exponential Euler coupling, the two mixed endpoint data and the fixed-momentum matter prescription of note 381. On the zero-residual sector set y(V)=V/√(V²+U²) and w=CV/(D+Ky). This map strictly increases from zero to infinity for each K≥0. Its inverse V(w,K) has

    V′=(D+Ky)²/[C(D+Ky³)],     Dw/C ≤ V ≤ (D+K)w/C.

For initial inverse squared expansion x>0, final value h=x+d, and θ=M²(Iᵢ−x)/8 the two outputs are

    T(x,K)=(1/3)∫ₓʰ √w V′ dw,
    F(x,K)=8[V(x,K)x⁻³ᐟ²−V(h,K)h⁻³ᐟ²]/σ̂′(θ).

Write G=T−T*, B=F−F*, where stars denote the prescribed values at the dust threshold x=x*, K=0. A common zero of G,B with x,K>0 supplies an admissible stationary expanding zero-residual history by inversion, the two flux constraints and the free matter phases. The following boundary count avoids assuming that G=0 is the graph of a single function at finite charge.

**Bottom edge.** At K=0, the four-volume is continuous at x=0, strictly increasing, and equals T* only at x*. For small K it converges uniformly to this dust curve on any compact x interval starting at zero, by the uniform bound on V′ from note 381. Near x*, G_x stays strictly positive. Thus for every sufficiently small K>0 there is one simple crossing of G from negative to positive as x increases. At this crossing B<0. To see the sign directly, temporarily eliminate D at fixed T and use the reduced flux Φ(x,0,K) of note 381. Holding D at its threshold value determines the crossing x(K). The fold gives Φ_x=0 at K=0, so the derivative of F along this crossing is Φ_K=−F* (A[y]−Bₑ[y])/D<0. Here Bₑ denotes the endpoint functional of note 381. This strict sign holds for each finite U>0. Fix a small positive bottom charge k at which both properties hold.

**Other edges.** Choose X>x* so large that dD√X/(3C)>T*. The lower bound V′≥D/C then gives G>0 on the entire right edge x=X. On the part of every integration slab with w∈[x+d/2,x+d], one has V≥Dd/(2C) and hence y≥y₀>0 with y₀=y(Dd/(2C)). There,

    V′ ≥ (D+K y₀)²/[C(D+K)].

Integrating this bound with √w≥√(d/2) over a length d/2 makes G strictly positive for all x∈[0,X] on a sufficiently large top edge K=L. L is finite for each U. Finally let x decrease to zero for k≤K≤L. The initial term in F is at least D/(C√x), while the subtracted term is at most (D+L)/(C√d), before multiplication by 8/σ̂′. That positive prefactor is bounded away from zero near x=0. Hence B>0 on the whole left edge x=ε for sufficiently small ε>0. Choose ε below the bottom crossing.

**Interior.** Map the counterclockwise boundary of [ε,X]×[k,L] to (G,B), dividing both coordinates by fixed positive scales to compare dimensionless numbers. Its image avoids the origin. It crosses the ray G=0,B<0 exactly once, on the bottom edge and transversely toward increasing G. The winding number about the origin is +1. If (G,B) had no interior common zero, its normalized direction would extend continuously over the rectangle, giving boundary winding zero. The contradiction gives at least one finite positive-charge zero-residual stationary history. It does not require differentiability or isolated roots in the interior. It does not prove that this history lies on the same connected stationary family as the dust solution for general U.

**Assessment pending independent review.** For each U separately, a near-dust interval excludes zero and at least one larger charge allows it. The proof neither fixes which charge is realized nor shows that an interval of positive charges admits cancellation. Large enough charges already violate the four-volume for all x. Bounds depend on U and do not imply a return at U=∞ or predict the small-U asymptotic coefficient. Stationarity alone gives no dynamical stability, measured abundance or absolute cosmological adequacy. Einstein gravity with the identical two multipliers, three-forms, couplings, fixed material normalization, boundary terms, fluxes and dust-threshold preparation gives the same existence result. The exact charge dependence qualifies the proposed vacuum mechanism without reducing its input count. A physical law selecting a returning charge independently of the target residual would change that explanatory comparison.
