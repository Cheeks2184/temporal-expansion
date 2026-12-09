# A material that counts cells without homogeneous stress

**LV1/D47 and LV2.** The [test at 27b774c](../ROADMAP.md) starts with a material whose long-wavelength restoring force arises from bending. A free field with ω proportional to k² has an independent origin in multicritical Goldstone theory. Three such compact phases could carry a reference cell while avoiding the canonical gradient energy in [the early enthalpy test](344-inhomogeneous-phase-carrier.md). A preferred time direction is needed to define spatial bending. Allow that direction to fluctuate and test the same candidate. [Griffin et al.](https://arxiv.org/abs/1308.5967) · [Jacobson](https://arxiv.org/abs/1001.4823)

## Action and stress

Use natural units and signature (−+++). Give a scalar T a timelike gradient, set u=−dT/√(−∂T·∂T), and identify orientation-preserving reparameterizations T→f(T). Let D be the intrinsic derivative on the T slices, a_μ=uᵛ∇ᵥu_μ their normal acceleration, and σ_μν their trace-free extrinsic curvature. Three scalars θᴵ have period 2π, constant shift symmetries and a common normalization by permutation symmetry. Consider Einstein gravity and minimally coupled ordinary matter with the following additional scalar Lagrangian:

    L = M²/2 [a_μa^μ − s² σ_μνσᵘᵛ]
        + (1/2)Σᴵ [F²(u·∂θᴵ)² − K(D²θᴵ)²].

All four constants are positive. M and F have mass dimension one; s and K are dimensionless. The Laplacian acts locally on a lift of the angle and is independent of the lift. This is a specified low-energy theory. A spatial two-derivative stiffness, an expansion-squared term, an additive vacuum density and further allowed couplings have been set to zero. Neither diffeomorphism invariance nor ordinary compact shifts forbid them. Polynomial-shift arguments motivating a flat Gaussian critical point do not establish those choices in the coupled gravitational theory on a torus. [Polynomial shift invariants](https://arxiv.org/abs/1412.1046)

Take compact flat spatial slices with coordinate side L₀, take T=t to be cosmic proper time and set θᴵ=2πn xᴵ/L₀ mod 2π for a fixed integer n≥1. The physical wave number of the texture is q=2πn/(aL₀). The phase map has degree n³. The four quantities a_μ, σ_μν, u·∂θ and D²θ all vanish identically, for any flat FLRW scale factor. Consequently every first variation of the additional action vanishes, including the metric variation at fixed fields and variations of the normal inside the projected derivative. The source is exactly zero on this classical configuration even after independent changes in ordinary dust. This supplies an explicit zero-stress background with spatial labels. The integer and comoving period remain preparation data. The background alone has no clock law, no dark density and no dynamics fixing the cell size.

## Dynamical time direction and longitudinal stability

Consider first the exact Minkowski solution in a fixed periodic box, neglecting gravitational fluctuations by taking the Einstein scale large with M,F,K,s fixed. Write T=t+χ, θᴵ=q xᴵ+πᴵ. To first order uⁱ=−∂ᵢχ, aᵢ=−∂ᵢχ̇ and σᵢⱼ is minus the trace-free Hessian of χ. There is no first-order tilt term in the intrinsic Laplacian of an affine φ(x)=qxᴵ: the bent slice's induced spatial metric changes quadratically in its tilt about the plane, and the background angle is time independent. Thus δ(D²θᴵ)=Δπᴵ, whereas δ(u·∂θᴵ)=π̇ᴵ−q∂ᴵχ.

For a Fourier pair at k>0, choose real sine and cosine amplitudes so the derivative couples the longitudinal phase and the foliation mode. With canonical coordinates X=Fπ_long and Y=Mkχ (common volume factor suppressed) their Lagrangian is

    2L_k = (Ẋ−√g Y)² + Ẏ² − A X² − B Y²,
    A = (K/F²) k⁴,       B = (2/3)s² k²,       g = F²q²/M².

The factor 2/3 is the squared norm of the trace-free rank-one Hessian divided by k⁴. The other two phase polarizations at this wave vector have ω²=A. The k=0 reparameterization of T is omitted. The longitudinal determinant and Hamiltonian are

    ω⁴ − (A+B)ω² + A(B−g) = 0,
    2H_k = (P_X+√g Y)² + P_Y² + A X² + (B−g)Y².

The discriminant is (A−B)²+4Ag. If B<g there is one negative squared frequency despite the positive kinetic matrix. For B>g both squared frequencies and the quadratic Hamiltonian are positive. At equality there is an additional zero-frequency mode. Nonzero Fourier variations have zero integrated linearized phase charge, so charge conservation does not discard the unstable perturbation.

At fixed physical cell period, positive quadratic energy for every nonzero mode in the cubic box requires

    n² < (2/3) s² M²/F².

Indeed the longest mode has k=q/n. A sufficiently stiff dynamical foliation therefore admits a finite, linearly stable, stress-free wound box in this decoupling test. Repeating that cell arbitrarily many times at fixed couplings necessarily introduces a growing collective mode. This distinguishes an imposed preferred time from the stated dynamical time even when both describe the identical homogeneous geometry. In an expanding universe the flat dispersion is a local approximation only when the wavelength, period or growth time, curvature and effective-theory scales actually overlap. The cosmological perturbation and finite-Planck-mass constraint equations need a separate test. No observational bounds on M/F or on a cosmological instability follow here.

**Comparison.** The construction supplies a concrete classical counterexample to extrapolating the canonical phase-energy obstruction to all dynamical reference materials. Relative to a theory that supplies stress-free labels by assumption it accounts for their vanishing homogeneous stress and predicts a finite-domain stability condition. It adds three compact bending fields, a timelike foliation, four coefficients, discarded operators, a winding state and a boundary size. Ordinary Einstein gravity with identical matter predicts the same count, stress and spectrum. Identifying these angles with the finite-gap probe twists would add its Hilbert bundle, bare mass coefficient, internal gap and an explicit coupling. Producing the restricted pressure and suppressing an independent vacuum term still require dynamics. Empirical viability remains open; the computed normal modes give a test internal to this material. Explanatory superiority over ΛCDM is unsupported. The [independent referee](../reviews/2026-12-09-transfer/bending-material-gravity.md) confirmed the stress and spectrum.
