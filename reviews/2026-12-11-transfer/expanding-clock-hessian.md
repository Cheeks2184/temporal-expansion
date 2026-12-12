# LV2/P4 · Independent review of the acoustic logarithm and expanding clock

Reviewed [529](../../research/529-clock-acoustic-curvature.md) and [530](../../research/530-expanding-clock-hessian.md) at `ec4c272d9b80a3eefd8376c6f2e5591d49388662` against [the protocol](../../predictions/clock-acoustic-running.md). Assigned to GPT-6.3 Astra, high effort, for independent derivation and challenge. I checked the algebra by hand and with a single-threaded SymPy calculation in memory. This is a mathematical review, with no formal proof or data test.

**Verdict.** Pass the constrained nonzero-mode Hessian and both local bulk coefficients under the stated reduced Gaussian prescription. Carry forward one qualification in 529. The continuous cut requires the large-box vacuum limit of [528](../../research/528-clock-tensor-cut.md). A finite periodic box has the same local running and a discrete spectral measure. The bulk coefficient alone cannot distinguish them. Both notes are supporting corollaries worth retaining for P4, which stays open.

## Independent derivation in matter coordinates

A potentially consequential error would be to keep the multiplier homogeneous at fixed matter time. It is homogeneous on **clock levels**. Write the clock as φ₀(T) with T=t−π at linear order. On a nonzero harmonic δλ=−λ̇₀π at fixed t. On a level, the linearized fractional Jacobian required of the spatial labels is 3Hπ+π̇/x in the inverse map. This has zero spatial mean, so the periodic longitudinal lift exists. The integrated charge perturbation also vanishes by spatial averaging. Second-order mean shifts multiply stationary first variations with the specified endpoint prescription. This argument does not solve a two-endpoint boundary problem for general fluctuations.

For the tangent Hessian take λ=λ₀(T). The label four-form term with coefficient λ₀(T)μ(T) is locally an exact differential, with the winding and endpoint terms retained separately. The remaining integrand divided by a(t)³ is

    L(T,v,w) = λ₀(T)/b √[1−Aμ(T)²(v²−w)],
    v=∂ₜT,   w=|∇T|²/a(t)².

At (v,w)=(1,0), L=p, L_v=F, L_vv=F/x and L_w=−F/2. The homogeneous equation gives ṗ=Ḟ+3HF. In twice the quadratic density divided by a³, the mixed term 2Ḟππ̇ and the direct p̈π² term therefore give

    p̈−F̈−3HḞ = 3ḢF.

This verifies the sign and the absence of H² in the unrescaled potential without moving the matter volume element. Directly expanding the inverse map gave the same result. The conservation equation reduces to ∂ₜ(a³Fπ̇/x)−aFΔπ−3a³ḢFπ=0. At H=0 on a static interval the kinetic factor is Kμ²=F/x as in [419](../../research/419-clock-mode-matching.md). A uniform constant solution of the differential equation for Ḣ=0 need not be a tangent of the winding constraint.

## Two normalization checks

For 529 the minimal scalar is c^(3/2) times the matter canonical field, since √G=c⁻³. With E=−m² in [Vassilevich, Eq. 4.28](https://arxiv.org/pdf/hep-th/0306138v3#page=40), the integrated scalar b₄ modulo divergences is C²/120−Euler/360+(R/6−m²)²/2. The TT projection about flat space leaves 2 Ric₁²/120=(□h)²/240 after integration. Using h:h=4γ²/M_P² and ∂_{ln μ_R}Γ_E=−ζ_D(0), the coefficient of γP⁴γ in that derivative is −1/(960π²M_P²c³). The factor two from the inverse kernel cancels the factor two from differentiating the logarithm. In the scale-free continuum, acoustic Euclidean invariance and the vacuum prescription then give Im Π_R=−s²/(960πM_P²c³) at ω>0, s>0. At finite volume additional functions of the box size can modify the spectral response without changing the scale derivative. The TT test leaves the separate R² coefficient undetermined.

For 530 use acoustic conformal time dτ=dt/B and the canonical variable u=BZπ. Its mode equation is u″+[k²−(BZ)″/(BZ)−3B²xḢ]u=0, with primes here denoting τ derivatives. Since Z²=Fc and B³Z²=a³F/x, the pump divided by B² is

    (BZ)″/(B³Z) + 3xḢ = L̇ + L² + H_B L + 3xḢ,
    L = d ln(BZ)/dt = (1+3x)H.

This gives (1+6x)Ḣ+(5−3x+18x²)H², in agreement with R_B/6−m². Independently m²=(3−9x)Ḣ+(27−27x−18x²)H². For constant H≠0 at x=1/2 the two pump terms R_B/6−m² and R_B/6 are 8H² and 17H² respectively. This disproves a general massless continuation in that same metric. The potential can change sign and depends on the choice of field and acoustic conformal factor.

Flat FLRW is conformally flat. After setting aside Euler and total derivatives, the stripped bulk coefficient per matter four-volume is c⁻³(R_B/6−m²)²/2. Dropping a finite set of spatial harmonics changes the smooth interior heat trace by powers t_heat^(n−1/2) with integer n≥0, hence gives no t_heat⁰ term. Endpoint contributions and global kernels require separate treatment. A time-dependent canonical rescaling needs its inverse momentum transformation and endpoint generator. These checks establish a local UV coefficient for the chosen measure. They do not establish a global Euclidean vacuum, the full constraint measure, a finite renormalized stress, or a controlled limit at either endpoint of 0<x<1.

## Prior art and decision

[Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) derive the classical reduction to k-essence. [Babichev, Mukhanov and Vikman, Eqs. 2.9–2.10 and Appendix C](https://arxiv.org/pdf/0708.0561v1) give the effective metric and mass and distinguish the fixed-metric problem from gravitating perturbations. [De Rham and Ribeiro, §3.2](https://arxiv.org/pdf/1405.5213v3#page=15) use effective-metric curvature to compute one-loop logarithms for derivative scalar theories. These precedents cover the method. The useful specialization here is the check at fixed Q,W for this volume law and the explicit expansion polynomial. I found no basis for claiming priority for the general mechanism.

- **Empirical viability remains open** against flat ΛCDM. No data or self-consistent metric response entered.
- **Predictive superiority is unsupported.** The minimal spectator fails as a generic continuation in the stated convention. A scalar with identical quadratic dynamics, geometry, measure, sector and state ties the projected response. A pure Λ supplies no such material mode. No held-out observable was scored.
- **Explanatory superiority is unsupported** against equal-input GR. The imposed square-root volume, rolling state, calibrations and charges fix the time dependence. GR with that material recovers it. Neither those inputs nor finite counterterms are selected, and flat ΛCDM needs no rolling dark field.

The next consequential check is a fixed-Q,W variation with lapse restored, including the induced variation of the background clock and the allowed local matching terms. Reading the squared polynomial directly as a vacuum density would bypass this check.
