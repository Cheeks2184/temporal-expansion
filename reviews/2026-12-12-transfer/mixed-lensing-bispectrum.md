# Independent review of the mixed lensing contrast and variance

**LV3/O1 · GPT-6.3 Astra, high · 2026-12-12.** Reviewed [547](../../research/547-mixed-lensing-bispectrum.md) and [548](../../research/548-mixed-lensing-variance.md) at `1d81bd5fc50ab75b79a38b8f7e1827af1f7c5949` against registrations `2ce5fe9` and `21f5032`. The decision would change if arbitrary quadratic selection survived exact matching, if the projected density difference vanished, or if a calibrated four-product combination had smaller disconnected variance. I find none of these failures. **Accept both as conditional proved-math, supporting corollaries. Qualify the finite-power claim in 547.** No validation observations used.

## Mean, normalization and selection

Take a single fixed projection for every placement. For radial probability densities per comoving distance, W and n_g have dimensions of inverse length, so W/(n_g b) is dimensionless. Use the weighted contrast integral without dividing again by the total weighted counts, or restore that normalization explicitly. The b required here includes the entire transverse linear selection response. In flat Born projection with the assumed dust Poisson source, the two transverse delta-function constraints give χ⁻⁴. Thus dχ W³ P²/χ⁴ is dimensionless. Limber locality puts both G legs and the κ insertion at one distance. This restricts the mean to I, while the full κ auto-power still enters the variance. There is no error estimate for a top-hat edge, low multipoles or thin bins.

Allow independent linear mismatches t_j,t_k and a common tracer map with arbitrary insertion T_i, including selection. Stripping the measure and 2P_jP_k, I get

    t_j t_k F_i + (t_j + t_k − 2 t_j t_k) T_i .

The factor 2 counts the two Gaussian pairings for a symmetric kernel. The coefficient of T_i vanishes pointwise at unit match, even for three unequal sides. A symmetrized mixed bispectrum defined as an average needs a multiplier of **three**. Using a different tracer selection in the auto term invalidates the cancellation. A κ insertion U_i adds t_j t_k U_i. At t=1+ε the net shift from perfect matching is 2ε(F_i−T_i)+O(ε²). Without a bound on T_i, small weight errors give no uniform guarantee.

The input momenta at insertion i are both reversed relative to the external pair, preserving their cosine. For an equilateral closed triangle μ=−1/2, α=1/2 and β=−1/4 in 543. Hence F_EdS=2/7, ΔF=3δ/4, and the fractional projected change is (21/8) times the stated weighted mean. The strict upper growth barrier f<√m at finite late times in 543 gives positive retarded forcing and δ>0 for both histories. A nondegenerate triangle on positive support therefore has positive absolute change. Collinear inputs give zero change. The transverse velocity Jacobian vanishes and any remaining tracer selection of 546 is inside T_i. This recovers no velocity coefficient.

**Qualification for 547.** Equality of auto-powers alone generally fails. For two equally weighted radial cells, t=(√(3/2),√(1/2)) preserves the auto-power but leaves selection leakage. There is an important exact exception to the broader finite-spectra wording. With known in-band S, deterministic radial t, disjoint Limber support outside I and exact noise subtraction, even one multipole gives

    C_GG − 2 C_κG + S = ∫_I dχ (W² P/χ²) (t−1)² .

If both spectra equal S, positivity forces t=1 almost everywhere on that support. For scale-independent t and positive weight throughout I this works across multipoles. The full κ auto-power need not equal S. Unknown out-of-band power, imperfect noise subtraction, finite precision and more general responses limit this certificate. Say that matching selected powers **in general** is insufficient and identify the exception. This affects calibration advice only.

## Independent covariance check

Assume homogeneous, isotropic, jointly Gaussian linear modes with a real cross-spectrum and no mask. Normalize S to one. Orthogonalize κ=(C/A)G+E with E power (AB−C²)/A. The contrast becomes (3C/A−2) times the G product plus three EGG placements. All four are mutually orthogonal for distinct nonopposite vectors. Consequently

    V = A(3C−2A)² + 3A(AB−C²).

Expansion gives exactly 548, including the signed shared-noise term. Changing to real weights summing to three and d=−2 keeps the first square fixed and replaces 3 by Σa_i². This proves the claimed minimum and singular exception for common equilateral selection. For independent T_i, 3−a_i+d=0 already fixes every a_i=1. Isotropy alone would not justify independent vectors without translation invariance. There is no additional sixfold permutation factor for this fixed ordered product. The unconjugated second moment vanishes, halving the variance for its real part.

I replayed the revision's symbolic script with cached SymPy 1.14.0 and independently summed 12³ configurations per case on one numerical thread. At each vector choose (M,n,l) uniformly from the three coordinate axes times √3 times one of {1,−1,i,−i}. Put G=M+2n and κ=M+s n+h l. This quadrature suffices because each vector enters the squared product only twice. For (s,h)=(−1,3),(1,3),(0,3),(2,0), the normalized variances were respectively 1655, 695, 980, 125. Moving to (3,0,0) gave 3275, 2075, 2450, 125. Every real-part variance halved and the cross moment with the conjugate matter product was one. These checks cover both noise signs and the singular limit. They do not test connected six-point terms, stochastic means or mode mixing.

## Prior art and disposition

[Schneider and Watts, eqs. 15–18](https://arxiv.org/pdf/astro-ph/0502552#page=5) give the projection and smoothness conditions. [Pollack, Smith and Porciani, eqs. 22–23](https://academic.oup.com/mnras/article/440/1/555/1749855) already imply cancellation of the single quadratic local-bias term in 3B_hhm^(s)/b₁²−2B_hhh^(s)/b₁³. Their higher powers of bias also illustrate why this tree argument stops. [Karagiannis et al., §4](https://arxiv.org/pdf/2305.04028) treat Gaussian multi-tracer bispectrum covariance with symmetrized configurations. The useful application here is the radially matched arbitrary insertion and its restricted noise cost. I find no basis for priority claims for the general method.

- **Empirical viability remains open.** Neither rolling dust nor flat ΛCDM has been confronted here with a calibrated mixed survey statistic. Both require a common observed map definition, overlap and noise calibration, nonlinear scale limits, lens systematics and windowed covariance.
- **Predictive superiority remains open.** The fixed-power test separates each history from its own EdS approximation. It does not order the two cosmologies. A discriminating test would need their actual common-estimator difference after nuisance fitting and a calibrated uncertainty on that difference.
- **Explanatory superiority is unsupported for this construction.** Both sides use the same Gaussian growing state, pressureless dynamics, geometry and power inputs, Poisson mapping, source and tracer weights, bias calibration and noise assumptions. Flat ΛCDM with its vacuum density obtains the identical cancellation and variance law. The rolling mode, charge and transition calibration supply no reduction in these inputs. Retain this result as a limit on observable design. Neither gate closes.
