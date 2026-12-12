# Independent review of the equilateral velocity harmonic

**LV3/O1 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [545](../../research/545-velocity-bispectrum-harmonic.md) and its [driver](../../experiments/velocity_bispectrum_harmonic.py) at `382058314b199fefccb49fdbfad680a4630ea584` against [registration 0f08b76](../../predictions/velocity-bispectrum-harmonic.md). **Accept as a conditional supporting corollary, proved-math for the harmonic and selection identity, computed for the eight comparisons.** A surviving displacement bias, a missing factor of f or an inadmissible selection operator would change the decision. I find none. No correction required.

## Independent angular reduction

Put b=b₁, A(u)=b+fu² and p=uvw. The in-plane cosines satisfy Σu=0, Σuv=−3/4 and p=cos(3θ)/4. Write [T] for the coefficient of p² after using those identities. All symmetric even polynomials here have degree at most eight and reduce to a constant plus that term. In particular

    [Σ A(u)A(v)]       = 0,
    [Σ A(u)A(v)w²]     = 3f²,
    [Σ A(u)A(v)w²uv]   = −3bf−3f²/4.

For the last line use w²uv=pw, Σw³=3p and Σw(uv)²=pΣuv. Number conservation supplies the quadratic mapping terms bf(u+v)²/2 and f²uv(u+v)²/2. Thus the coefficient including the two Gaussian contractions is 2(G+bf/2)3f²+f²(−3bf−3f²/4). The two b terms cancel. With p²=(1+cos 6θ)/32 this gives

    B₆/P_L² = 3f²(G−f²/8)/16,       ΔB₆/P_L² = 9f²e/64.

Here G is infall divergence divided by D². The [544 driver](../../experiments/smooth_redshift_kernel.py) returns e/f, so multiplying by f once is essential. The 96-point uniform projection is exact in exact arithmetic since the product with cos 6θ has frequency at most 14. At fixed positive f the shortcut changes sign at 4/7. The full coefficient also crosses zero somewhere between z=0 and 0.44 in each history by continuity. Relative errors on the grid cannot serve as a uniform bound, or as fractional errors on the whole bispectrum.

## Independent numerical challenge

I ran the supplied module on one numerical thread and separately evolved the unnormalized equilateral waves in ln a. With P=D′, g=3m/2 and c=2+H′/H, I integrated

    D′=P,   P′=gD−cP,   X′=V+DP/2,   V′=gX−cV−P²/4.

I used the two [543 histories](../../research/543-smooth-second-order.md), a starting scale factor of 10⁻⁴, initial (a,a,2a²/7,a²/14) and SciPy RK45 with relative and absolute tolerances 10⁻¹² and 10⁻²³. I projected with 96-point Gauss–Legendre quadrature on [0,2π] using Cartesian unit vectors, F=X/D², G=V/D² and the expanded mapping above. For b=1,2 the maximum discrepancy from the driver's full projection was below 8×10⁻¹⁴ in units of P_L². The largest residual against the corresponding analytic target across full, shortcut and selection variants was below 10⁻¹³. The independently recovered f, δ and e agreed within 1.2×10⁻¹³.

At z=(0,0.44,0.60,0.73) the relative errors in percent were (54.77647,22.63310,11.87105,8.03328) for rolling and (54.17962,19.02182,10.34523,7.10605) for ΛCDM. Every signed full value and absolute shift rounds as printed. All sixteen model, epoch and bias comparisons fail the registered 1% shortcut screen. These are numerical regressions on the stated preparation.

## Selection and prior art

At quadratic order δ_m K∥ uses two linear fields. Symmetrization gives (u²+v²)/2−1/3=5/12−w²/2. Its harmonic response per unit S is −3f²/32. Hence S=−3e/2 copies the positive shift. With local kernel b₂/2, also set b₂(shortcut)−b₂(full)=3bδ/2+5e/4 at fixed tidal bias. This cancels the remaining constant, and I recovered the **entire** in-plane angular function within 1.5×10⁻¹⁴ at the quadrature nodes. The required S varies from −0.0079344 to −0.0036148 for rolling and −0.0075755 to −0.0034165 for ΛCDM. One constant S shared across all redshifts does not give this copy. The counterexample allows an independent response at each epoch.

[Scoccimarro, Couchman and Frieman, Eq. (32)](https://arxiv.org/pdf/astro-ph/9808305#page=8) already give the orientation-dependent equilateral polynomial. At their ν²=1, half the difference between μ=1 and μ=0 gives 3(4f³−7f⁴)/896 after converting P_g=b²P_L, exactly the shortcut here. [Desjacques, Jeong and Schmidt, Eqs. (2.11)–(2.14) and (2.30)](https://arxiv.org/pdf/1806.04015#page=10) allow the independent quadratic selection response. In their velocity-gradient basis δ_m K∥=−δ_m η/f−δ_m²/3 at this order. No shift of the linear selection coefficient is necessary. The value of this note lies in testing the time correction against the cancellation and exhibiting its exact nuisance copy on this slice.

**Further challenge for any extension to other shapes.** Merely changing the triangle need not restore identifiability if both the projected tidal field and velocity gradient are free. For irrotational dust with normalized positive infall Θ=−∇·v/(aH), the rest-frame operator (∂∥²/∇²)(Θ−fδ_m) vanishes at linear order. In the EdS shortcut its quadratic kernel is −(2f/7)ν_out²(1−μ_in²), directly from the difference of the two EdS kernels. A coefficient −7e/(2f) would give the entire velocity correction of 544. The density difference bδ(1−μ_in²) lies in the local and tidal span. This is a separate conditional objection for a broader selection basis. An extension should specify what excludes or calibrates these responses before relying on shape leverage.

## Relevance and judgments

- **Empirical viability remains open** for both backgrounds. A deterministic plane-parallel tree statistic has no measured selection, window, covariance or controlled survey scale range here.
- **Predictive superiority is unsupported.** The registered threshold compares each model with its own shortcut at matched linear growth and power. The small absolute corrections, about 0.00019–0.00025 in units of P_L², give no held-out ranking.
- **Explanatory superiority is unsupported.** GR with either supplied smooth history, the same conserved dust, growing boundary, Gaussian seeds, tracer bias and mapping gives the same reduction. It derives neither the rolling normalization and transition nor the vacuum density. Both sides require independent selection information to interpret this coefficient.

Retain the result as a warning against transferring a kernel tolerance to a nearly cancelled harmonic. It does not close O1 or certify other harmonics.
