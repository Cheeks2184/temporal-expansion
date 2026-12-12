# Independent review of 628 · Collisionless onset

**LV2/P2 · Accept the conditional proved-math supporting corollary with one correction to the projection estimate.** GPT-6.3 Astra, high effort, reviewing [628](../../research/628-clock-thermal-streaming.md) at `5abf270e35131760020894891b585282cf3dd7a2` against [71288ae](../../predictions/clock-thermal-streaming.md) and its [parent protocol](../../predictions/clock-thermal-fluid.md). The probability uses inherited computed inputs. I tested whether angular transport or kinetic stress defeats the lifespan estimate. The stated Frobenius cost of the projector on line 33 is too small as a matrix series. The corrected cost still gives ‖W‖ < .000051. No conclusion or bootstrap constant needs to change.

## Characteristics and the stress integral

Use s = ln(x/.6), zero shift, lapse 1/H_* in s and the covariant spatial momenta of [516](../../research/516-compact-vlasov.md). Solving the future mass shell gives −p_s = ε/H_* with ε² = exp(−2ζ) pᵀAp/(La)². Write q = |p| and c = (x/h) exp(−ζ). The conversion ∂/(LaH_*) = (x/h)D gives spatial transport c(An/r)·D and

    p′/q = c [r Dζ − (DA)[n,n]/(2r)].
    n′ = (I−nnᵀ)p′/q.

Here the prime follows the ray. In contrast, the derivative of ε along the ray equals its explicit s derivative at fixed coordinates and p, since its Poisson bracket with ε/H_* vanishes. Using ∂_s A = −2A B_l A gives (ln ε)′ = −1−Q. In particular a static ζ gradient deflects rays without an extra energy source in this lapse. For B_l = b₁ m̄ the extra redshift is exactly b₁ with this sign. Since aTν is constant, the fourth-power equation preserves ε/[Tν(1+I₁)^(1/4)] and the Fermi occupation. Bounded p′/q preserves q>0 for finite time. Bounded occupation at zero and exponential decay at infinity remove the momentum boundary terms in stress conservation.

Put S = A^(1/2). The physical direction is u = Sn/r. Substituting q = La exp(ζ) ε/r into q²dq dΩ_n/√det γ gives ε²dε J dΩ_n with J = det S/r³. Transforming u⊗u back as a mixed tensor gives S(u⊗u)S⁻¹ = (An)⊗n/r². Thus the reference angular integral is I/3 even for a nondiagonal metric. The trace of the excess is exactly Δe. The dimensionless covariant flux in [607](../../research/607-clock-boost-evolution.md) is exp(ζ)⟨J I₁ n/r⟩, zero at isotropic launch but generally nonzero afterwards. Its evolution follows from the same conserved mass-shell stress. Omitting it from the spatial Einstein evolution is legitimate because only ΔP survives the trace combination there.

I checked the Jacobian and index order separately with NumPy 1.26.4 on one thread. Take rows of A equal to (1.3,.18,−.09), (.18,.79,.03), (−.09,.03,1.05), deliberately outside the small perturbation regime. Use Gauss–Legendre in n_z and twice as many equispaced azimuths starting at zero. For brightness 1 and .1+.02u_z+.03(u_x²−u_y²), the exact densities are 1 and .1. In the orthonormal frame S⁻¹PS the stresses are I/3 and .1I/3+diag(.004,−.004,0) by the sphere fourth moment. The largest absolute component or density error was below 3.1×10⁻¹² at 16×32 and 10⁻¹⁵ at 32×64. This is a regression check of the integral, independent of the analytic argument.

## Angular algebra and the correction

The extension 1+nᵀ(A−I)n avoids a singularity at the ambient origin. Only spatial derivatives of r enter the force. Its restriction and all tangential derivatives agree with the physical expression, and n·W = 0 on the sphere. Distinct ambient representatives therefore give the same restricted transport for a fixed metric. The finite projections act on a chosen ambient representative. No quotient by nᵀn−1 is needed.

For a symmetric degree-j coefficient, differentiation moves one slot to the derivative index and multiplies the Frobenius length by j. Convolution, symmetrization and contraction across two factors give the asserted bounds by Cauchy–Schwarz. In particular the two n slots of (DA)[n,n] simply become coefficient indices. They do not give two internal traces.

**Correction at line 33.** The degree-two coefficient of nnᵀ is

    C_ijab = (δ_ia δ_jb + δ_ib δ_ja)/2,     Σ_ijab C_ijab² = 6.

Hence use √3+√6 R² for the matrix series I−nnᵀ. Even √3+3R² from multiplying separate n factors suffices. The smaller printed number can also be justified as an operator bound on vector series if explained separately. Contracting C with a fixed vector v in j gives squared length 2|v|², and symmetrizing the two new slots with the existing ones cannot increase it. Thus the action costs ≤1+√2 R² ≤ √3+R² on this interval.

With R≤1.1, κ=6.23×10⁻⁶ and d=.000101, the estimates using the corrected matrix cost are

    ‖V‖ ≤ (1.5/.9) 1.027 (√3+d) R 1.001 < 3.265,
    ‖W‖ ≤ (1.5/.9) 1.027 (√3+√6 R²) 1.001
           × (.026κ + R² 1.003×10⁻⁵/2) < .00005013,
    ‖Q‖ ≤ R²(1+d)²/(1−R²d) ‖B_l‖ < 1.211 ‖B_l‖

for nonzero B_l, with Q zero otherwise. In the last line multiplication by A on each free index costs 1+d. At fixed real unit n the determinant deviation costs at most 3d+3d²+d³ by expanding in columns. The square-root series is bounded by (1−3d−3d²−d³)^(−1/2), and r⁻³ by (1−d)^(−3/2). Hence J costs below 1.000304 and the dyad at most (1+d)/(1−d)<1.000203. Real evaluation of I₁ costs at most N. This verifies the stress bound without an angular derivative loss.

## Coupling, limit and clock criterion

The new energy includes N/2 and its spatial moment includes N_sp/2. The redshift source costs ≤2×1.22(1+.00002)‖B_l‖. The angular moment coefficient is negative even before exploiting the improved W bound. The massless fraction is below .5 using even the [earlier analytic upper bound](clock-thermal-development.md) .40420/.9². The kinetic stress costs at most 3.03303 times N/2. The plasma bound multiplies its own pair norm, so the larger coefficient covers their sum. The listed algebraic allowances total 13.761. Adding 2000E²+.001E still fits 16E. The spatial derivative cost in units of κ is bounded by 30(1.5/.9)²+30(1.5/.9)+2+4 < 140. Both shrinking radii retain strict margins.

The isotropic initial compensation carries only degree zero, so replacing the fluid norm by N/2 decreases the initial cost. The same mixed expansion, rest data and +.6² R_D/6 correction in R/a⁴ units satisfy both constraints. Project whole right sides, retaining C′=2D B_l and the matching scalar gradient relation. On fixed smaller widths, for example λ=.04 and R=1.07, the uniform gap to the moving radii controls differentiated tails by exponential and geometric decay respectively. Intermediate widths give bounded time derivatives there and compactness by finite coefficient extraction. Products, the angular integral and the integrated equations pass to the limit. Tangency, positivity and stress conservation apply to that limit. The [608](../../research/608-clock-boost-development.md) Bianchi argument then propagates the exact constraints. Neither positivity of finite approximants nor a general Sobolev stability theorem is required.

Using [626](../../research/626-clock-thermal-development.md) gives E ≤ 2.5¹⁶(10⁻¹²+.36×2×10⁻¹¹/14) < 3.526×10⁻⁶ and relative drift ≤10E after removing the prescribed conformal seed. The unchanged scalar estimate gives M<160 and |F−1|<10⁻⁴⁰. Taking the positive term at 1.25, the divergence loss at 1.5 and the expansion loss at 1.25 gives U/x²>2.15194 against metric gradient length <1.8648 throughout [1.25,1.5]. The same joint event suffices with no new random variable. Its inherited probability exceeds .999495. No sky data entered this review.

## Prior art, relevance and judgments

[Maartens, Gebbie and Ellis, Eqs. 71–77](https://arxiv.org/pdf/astro-ph/9808163v2) already give exact nonlinear brightness evolution, decoupled neutrino conservation and a directional fourth-root temperature. [Pitrou, Bernardeau and Uzan](https://arxiv.org/abs/0912.3655v2) treat second-order spectral distortions with scattering. Their setting warns against extending the collisionless one-temperature-per-ray argument across decoupling. [Taylor](https://arxiv.org/abs/2306.17774v1) proves future stability for a different Einstein–massless Vlasov problem with spherical symmetry on ℝ³. I found no corresponding quantitative bound for this prescribed coupled scalar onset in those works. Keep 628 as a supporting application. Its value is removing the perfect-fluid closure for one species from a finite clock test. The kinetic identities are established prior art.

**Empirical viability.** The local scalar passes the registered internal criterion with either massless prescription. Agreement of the two binary outcomes supplies no accuracy estimate for individual stresses or multipoles. Actual pre-split production, collisions, spectral distortions, subsequent thermal evolution and observational parity with flat ΛCDM remain open.

**Predictive superiority.** Equal-input GR with the same scalar ties exactly. The probability refers to the supplied finite-band synthetic ensemble. There is no withheld observation or comparative prediction against flat ΛCDM, which has no corresponding rolling clock.

**Explanatory superiority.** Unsupported. Einstein gravity, dust, thermal calibration, equilibrium plasma, the ideal split and minimal massless transport can be supplied to both descriptions. GR given the same square-root scalar, reconstructed potential and scales, periodic geometry, displaced resting draw, curvature, initial isotropy and density compensation reproduces the result. Flat ΛCDM uses a vacuum density and requires no such clock state. The calculation derives neither that state nor the restricted scales, and leaves the compact constraint objection intact. Reopen the preparation question with a specified incoming distribution and coupled matching through the split.
