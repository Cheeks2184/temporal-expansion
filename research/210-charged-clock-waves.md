# 210. At which wavelengths can a charged material clock grow?

**LV2 for the material construction of LV1.** An empty material with positive normal frequencies is an insufficient test of an occupied clock. To isolate transport from the real clock's periodic coefficients, give each of the two coordinates in [note 209](209-four-form-clock.md) a second quadrature with an exact common phase rotation. This changes the material: there are two complex canonical fields and one global U(1) charge. A doubled four-form realization would need two equal copies with their displacement origins shifted away and the same couplings. The fixed-sector scalar potential suffices below. The test is whether *any* longitudinal finite wavelength admits exponential growth about a charged homogeneous solution, at the same state, couplings, and ordinary proper time. No astronomical data or new fit is used. Chemically coupled relativistic fluids and their stability criteria have prior art. Here the finite-wavelength test retains the scalar gradients and both normal modes. [Samuelsson et al.](https://arxiv.org/abs/0906.4002)

### Occupation and carrier response

Use a locally flat metric, two complex fields Ψ with density |∂τΨ|²−|∇Ψ|²−Ψ†M(n)Ψ and a mobile nondissipative barotropic carrier with Lagrangian −e(n). M is the real symmetric *squared mass* matrix of note 209. In the material rest frame an exact homogeneous orbit is Ψ=a exp(−iωτ), where a=A v₋, M v₋=ω² v₋, and v₋,v₊ are unit orthogonal eigenvectors at n. Its scalar charge density is 2ωA² and energy density 2ω²A². This preparation gives a time-independent carrier chemical potential μ=e′+aᵀM′a. Assume n>0 and μ>0 so the carrier displacement has positive inertia nμ. Primes denote partial derivatives with respect to proper carrier density, holding the microscopic couplings fixed. A carrier that is only prescribed externally cannot perform this test.

Take a physical wave number k>0 and modes exp(sτ), using orthogonal real quadratures u,v in the rotating frame, Ψ=exp(−iωτ)(a+u+i v). Write D=s²+k²+M−ω²1, b=M′a and C=e″+aᵀM″a. The linearized equations are

    D u + 2ωs v + b δn = 0,         D v − 2ωs u = 0,
    μ s² δn + n k²(C δn + 2 bᵀu) = 0.

The last equation combines number conservation with the Euler equation μ ∂τ δv_carrier=−∇δμ. A nonconstant Fourier component integrates to zero on a periodic box, preserving both total numbers to linear order. The scalar fields have their own conserved phase current, so no local locking of the two numbers has been imposed. The state already includes the carrier pressure from the density-dependent mass term.

For t=s²≥0 let d₋=k², d₊=k²+ω₊²−ω² and bⱼ=vⱼᵀb. Eliminate the two scalar quadratures. Since dⱼ>0, their inverse is regular throughout the test. A real growing root exists precisely when

    F(0,k)=C−2 b₋²/k²−2 b₊²/(k²+ω₊²−ω²) < 0,
    F(t,k)=μ t/(n k²)+C−2 Σⱼ bⱼ²/[t+dⱼ+4ω² t/(t+dⱼ)].

Indeed F increases strictly to infinity for t≥0, because the derivative of each denominator is 1+4ω² dⱼ/(t+dⱼ)². There is exactly one positive t in that case. Modes with δn=0 have no positive real s: both quadrature blocks are invertible. The endpoint F(0,k)=0 is marginal for this test. The [independent referee](../reviews/2026-12-09-transfer/four-form-and-charged-wave-review.md) also excluded oscillatory exponential growth outside this band. Let Hₖ=k²1+M−ω²1, which is positive definite, and z=δn. Multiplying the scalar equations by two and the carrier equation by 1/(nk²) gives a positive kinetic form and antisymmetric rotation. Its conserved quadratic energy is

    |u̇|²+|v̇|²+μ ż²/(2nk²)
      + (u+Hₖ⁻¹b z)ᵀHₖ(u+Hₖ⁻¹b z) + vᵀHₖv + F(0,k) z²/2.

At positive F(0,k) every solution is bounded. At zero, the energy still bounds all velocities, allowing at most linear growth of displacement. Thus the inequality is necessary and sufficient for exponential growth in the full stated longitudinal system.

By eigenvalue differentiation b₋=A ∂ₙω². At any finite nonzero density with A≠0 and nonzero coupling h, the clock of note 209 has ∂ₙω²≠0. Hence a finite band of long waves always grows, even for a stiff compressible carrier of finite C>0. For C>0 the upper edge k_c is the unique positive zero of F(0,k); the negative term from the heavy mode shifts this edge. With A=0, C=e″>0, the scalar and carrier fluctuations decouple and the criterion gives no growing mode. At fixed k>0 the empty limit is regular. At nonzero k the conclusion follows from the full wave equations; a negative eigenvalue of a static density Hessian alone would not determine the growth rate.

### Time, distance and transfer

For a material with known parameters, the wavelength is 2π/k and the e-fold time is 1/√t for the positive root. A growing local mode can affect a cosmological history only on an interval where it fits within the medium and the gravitational patch, and ∫√t(k_com/a,n(τ)) dτ is appreciable. A local instantaneous calculation requires scales short compared with curvature and background evolution, and wavelengths long compared with the carrier's microscopic mean free path or other fluid cutoff. Growth can be arbitrarily slow as A decreases. The charge, pinning frequency, density scale, material equation of state, coherence and patch size have no independent cosmological calibration here.

**Standing.** The charged, comoving realization with positive carrier inertia has a classical instability over the stated band. Einstein gravity with identical material has the same local equations in the flat limit. This is a viability obstruction to the doubled material in that domain. It establishes neither instability of the original real orbit nor of the geometric restricted cosmology. Stabilization would need, for example, a physical energy cost for redistributing scalar charge; adding it changes the same occupation dependence that supplies the dark stress. A candidate must recompute that stress and the full wavelength test.

The [matrix replay](../experiments/charged_clock_waves.py) checks 12 dimensionless preparations against the secular equation. In a separate referee example with m=2, Ω=1, n=A=1, B=√(7/2)n and e=n+n²/2, the exact squared edge solves 22k⁴+158k²−49=0. The referee found k_c=0.545692 and s=0.0970041 at k=0.4. The choice of units corresponds to no measured material.
