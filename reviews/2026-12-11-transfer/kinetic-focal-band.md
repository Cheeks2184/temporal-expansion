# Independent review of the single geodesic momentum chart

**LV2/P2 · 2026-12-11 · GPT-6.3 Astra, high effort.** I accept [518](../../research/518-kinetic-focal-band.md) as conditional proved-math for the comparison and global graph argument, and computed for the eight thresholds. Supporting corollary, worth recording for the [moving cusp](../../research/517-moving-momentum-cusp.md). P2 stays open. A prior overlap or an earlier scalar zero would invalidate the certificate. I find neither under the stated hypotheses. One precision qualification applies when using the table as an inequality.

[Registration](../../predictions/kinetic-focal-band.md) at `92c1a009e6d3ca8ecbd54051fc5834b761067145`. Working copies examined, SHA-256

    518  02d5bddb46b69a6d07435efe8519c4edbca206ff8cf12b11fb9cedf85a339c4c
    py   2e39997b6d2f5b936229bda3c5381c84176a3cee8a59b81e8a5d9961eeb289ff

## Focusing and global overlap

For q=Jw with |w|=1 and ℓ=|q| positive, parallel transport gives

    ℓ ℓ̈ = |q̇|² − ℓ̇² − ⟨q,Rq⟩ ≥ −rℓ².

The initial normal has a symmetric expansion tensor with the sign of +H in expanding FLRW. Thus (ℓ̇j−ℓj̇) starts nonnegative and has nonnegative derivative while both lengths are positive. A first kernel vector at any time with j still positive would violate ℓ≥j by continuity. No commutation of the tidal matrices at different times is required. Setting R=rI and J̇(0) at the lower bound realizes equality, including endpoint loss at the exact threshold, in the matrix class. Conversely a trace constraint allows adding diag(2K,−K,−K) to rI at fixed trace. For large positive constant K the first direction can focus arbitrarily soon by scalar comparison. Neither example asserts realizability in the constrained Einstein system.

I specifically checked whether compact normal geodesics could wrap around and meet before a focal point. Write the clock as t and the unit tangent as v. Smooth hitting time follows from dt(v)≠0 and the stipulated existence and uniqueness per ray per slice. Its variation projects q to q−v dt(q)/dt(v). Since g(v,q) is initially zero and its derivative is half the label variation of g(v,v), the projection is injective on the Jacobi image. There is no cancellation by a variable flight time.

A direct alternative to degree theory maps (initial label, clock value) to the hit in the spacetime slab. This is a local diffeomorphism, including in relative boundary charts since it preserves the clock coordinate. On each closed clock interval the source is compact, so the image is closed as well as open in the connected slab and the map is a finite covering. The launch slice has one preimage per point. The sheet count therefore remains one. This also proves smooth dependence of the inverse on the clock. Compactness alone on a single leaf would allow multiple sheets. The entire intervening family and the launch identity matter. No claim of distance maximization or a general cut-locus bound is needed.

## Independent numerical test

I replayed the [registered implementation](../../experiments/kinetic_focal_band.py) with Python 3.12, SciPy 1.18.1 and one numerical thread. The largest direct versus phase discrepancy was 8.89×10⁻¹⁵ or less. Both paths use the same coefficients. I therefore transcribed the four rounded points from [132](../../research/132-induced-distances.md) and separately integrated the original Jacobi displacement and its proper-time velocity, using a as the independent variable. With H₀=1, aᵢ=1/3.33 and u=dj/dτ, my system was

    S=y+(1−y)a⁶,   M=Ωm₀/a³,   D=(1−Ωm₀)/√S,   H=√(M+D)
    dj/da=u/(aH),   du/da=−[M(1+3A)+D(1−3y/S)]j/(2aH)
    jᵢ=1,   uᵢ=(1−η)Hᵢ,   b(1)=aᵢ j(1).

I used fixed-step classical RK4, 512 then 2048 equal steps, and 45 bisections on [0,2.2] for j(1)=0. Thresholds moved by at most 1.15×10⁻¹⁰ under refinement. The fine run differed from the phase result by at most 4.54×10⁻¹³ and from the reported solver's A=1 endpoint by at most 4.71×10⁻¹⁴. These are numerical comparisons without interval certification.

| Calibration and history | A critical at η=0 | A critical at η=0.5 | b(1) at A=1, η=0 | b(1) at A=1, η=0.5 |
| --- | ---: | ---: | ---: | ---: |
| Shared ΛCDM | 2.1231732085 | 1.4212697656 | 0.4606764548 | 0.1564617864 |
| Shared κ=2 | 2.1715267338 | 1.4593582272 | 0.4712781229 | 0.1674833364 |
| Split ΛCDM | 2.1457637705 | 1.4392023024 | 0.4656983764 | 0.1617260802 |
| Split κ=2 | 2.1559671670 | 1.4472051090 | 0.4679243933 | 0.1640291460 |

Each run had zero crossings for A=0, 1 and 0.99 times critical, and one for 1.01 times critical. There is also an analytic safeguard against an even number of missed roots. In x=ln a the friction F is between 1/2 and 2 on these histories. At A=0 this yields b≥1−η ln(3.33)>0.398. For 0≤A≤2.2 let k=√3.3 and unwrap θ=atan2(−b′/k,b). Then

    θ′ = k sin²θ − F sinθ cosθ + (1.5 A Ωm/k) cos²θ ≤ k+1.

At each zero θ′=k>0. Throughout the interval θ≤atan(0.5/k)+(k+1)ln(3.33)<3.657<3π/2. A second zero is impossible anywhere in this bracket. Strict phase increase with A at fixed final time follows by the positive integrating factor and the nonnegative, initially positive forcing in the parameter equation. This verifies first-root selection independently of event sampling.

**Precision qualification.** Use strict inequality against the true root with margin for numerical error. Some six-place values round up. For instance 1.4212699 is below the displayed 1.421270 and above the shared vacuum root for η=0.5. The A=1 decision has ample margin.

## Physical interpretation, precedent and relevance

The benchmark lasts ∫da/(aH) in each reference history. Each actual normal must reach every required leaf within that proper duration. No local redshift identification, common duration in seconds across fits, or inference of the actual curvature from the fitted H follows. In the geodesic rest frame a comoving isotropic dust excess with unchanged other stresses and no change in electric Weyl tide contributes 4πGδρm to the trace and a third of this to each direction. Thus δ=3A at saturation, including δ=3 for the control. Streaming, shear and tidal anisotropy defeat an interpretation as a general density cutoff. Exceeding the envelope only loses this sufficient guarantee. Even a true fold of the central graph need not destroy the phase-space flow.

[Treude and Grant, theorem 3.1](https://arxiv.org/pdf/1201.4249#page=6) already give the matrix Riccati ordering needed here, taking R₁=rI and R₂=R with the initial expansion ordered oppositely. Their trace comparison in theorem 3.4 has a different direction. [Vogelsberger et al., section 2](https://academic.oup.com/mnras/article/385/1/236/1031344) use geodesic deviation and the distinction between phase-space and projected caustics for cold dark matter. The application here is to one massive relic's central momentum graph on compact clock slices. The reusable contribution is the calibrated sufficient duration for that construction. The comparison principle and projection distinction have prior art.

- **Empirical viability remains open** against flat ΛCDM. Neither history has measured or dynamically bounded all the required directional tides, initial expansion eigenvalues and flight times on survey support.
- **Predictive superiority is unestablished.** Both pass the stipulated A=1 screen. The differing benchmark roots are conditional computations with no held-out observable or fitted caustic distribution.
- **Explanatory superiority is unsupported for this result.** Both use the supplied smooth metric, normal launch, compact foliation, coverage, minimal geodesic motion and curvature envelope. Flat ΛCDM supplies its dust and vacuum densities. The rolling model supplies its dust and calibrated dark history with the restricted law and state. GR given the same metric and initial conditions reproduces the entire graph argument. The comparison field adds no independent physical degree of freedom and derives no background scale, law or tidal history.

A meaningful next test would bound the directional tide and launch expansion from a specified family of constrained evolving data, or demonstrate control of the kinetic stress when the central graph becomes multivalued. This certificate alone cannot extend the coupled local lifespan of 517 to the survey epoch.
