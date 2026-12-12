# Independent review of the regular dust growing bound

**LV2/P2 · 2026-12-12 · GPT-6.3 Astra, high effort.** I examined [541](../../research/541-acoustic-growing-bound.md) at `c2d3daf2dd2cb34ce0dad270e7dfea6a44df4c6d` against [registration f496a27](../../predictions/acoustic-growing-bound.md). **Accept as a conditional proved-math supporting corollary.** All three absolute errors pass 0.01 for every fixed K≥150 throughout 0<a≤1, with constants independent of K. Worth recording because it removes a finite zero launch and covers horizon entry in this auxiliary universe. No correction required. Retain the analytic condition on the full state.

## Selection and a challenge to weaker initial conditions

In N=ln a, the limiting dust exponents are 1 and −3/2. The dark polynomial is λ²+(21/2)λ+18. At exponent 1 the dark rows give 10D₁+(9/2)z₁=1 and D₁=(5/2)z₁. Thus

    (M,P,D,z)/a → (1,1,5/59,2/59).

This also gives the dust-frame S₁=D₁−3z₁=−1/59 in [109](../../research/109-finite-growth.md). The constant coefficient vanishes since the limiting matrix is invertible. For j≥2 its resolvent at j has bounded norm and falls as 1/j. In the weighted absolute coefficient sum the convolution on the tail is a contraction for sufficiently small radius at each fixed K. Ordinary linear continuation then reaches a=1. No common series radius is needed. In particular E=O_K(a) starts strictly within the square-root bootstrap.

I tried adding the slower divergent dark mode λ=(−21+√153)/4≈−2.158. No positive integer shift of λ hits another exponent, so its Frobenius series exists. Its dust rows vanish through shift eight since f=O(a⁹) and the limiting eigenvector is purely dark. Consequently its dust contribution is O(a^(λ+9)) and its normalized potential contribution O(a^(λ+8)). Arbitrary multiples preserve both dust limits and the limiting potential while violating regularity of D and z. This defeats selection from the dust normalization or finite potential alone. It does not satisfy the registered analytic boundary.

## Relative velocity and constraints

From [539](../../research/539-acoustic-dust-feedback.md), A/ℋ²=f, B/ℋ²=b and (ln ℋ)′=1−n. Subtracting the Euler equations removes Φ and gives z′=−nz+xD. In D′ the divergence gives P−q²z and the momentum correction gives −3bz. The dust correction is +3fz. Differentiating −k²u_m/ℋ gives (n−2)P−q²Φ, so the Poisson constraint adds bM+fD. Since B/H₀²=0.465/a, Φᵢ=−0.465/K² and W=Φ/Φᵢ as stated.

Independently, eliminating P with f′/f=2n−3+9x gives

    M″+(2−n)M′ = bM+f[(1+3x)D−3(1−9x)z],
    D′ = M′−9xD−(q²+3n)z.

These reproduce [513](../../research/513-finite-mode-copy.md) with its C=D and V=z. The change from b to n occurs only after substituting the dust derivative. The velocity tested in 541 is P/a, distinct from M′/a.

## Energy and constants

From [534](../../research/534-acoustic-phase-band.md), (ln x)′=−6(1−x), b′/b=2n−3 and (ln(a³H²))′=3−2n≥0. Thus q²≥K²a and R′=(2n−2)R−9b. The coefficient bounding (f/b)/a⁹ is (69/31)√(20/17)·3/17≈0.426040<0.428, giving f≤0.642a⁹. For the normalized dust pair the signed row sums are 0 and n−3+b≤0. Its homogeneous infinity norm propagator is nonexpansive even at early times.

Put Y=√(R/x)(z−P/R) and ω=√(Rx). Direct differentiation gives

    D′ = −9xD−ωY,
    Y′ = ωD−[1−3(1−x)+9b/(2R)]Y−[bM+fD+9bP/R]/ω.

The opposite off-diagonal signs cancel in the energy. The damping rates are at least 7.65 and 0.55. Cauchy–Schwarz gives the stated scalar inequality, including the upper right derivative at zero by the norm of the forcing. In the bootstrap f|D|≤(0.642·5/150)a^(19/2) and 9b/R≤3. Integration against (t/a)^0.55 d ln t divides a square-root source by 1.05. The resulting coefficient of √a/K is at most (4.5·1.01+0.642·5/150)/(1.05√0.85)≈4.717101<4.74. Also |z|≤|P|/R+√(x/R)E≤6.01/K².

For the dust difference the past endpoint drops out by equal normalization and contractivity. The two integrands are bounded by 0.642 times 5t^8.5/K and 18.03t⁸/K² respectively, in d ln t. Their integrated sum at K=150 and a=1 is below 0.002581955. This closes the 1.01 bootstrap together with the strict energy improvement.

For the direct Weyl source, the geometric mean of the two bounds on 9b/R gives √40.5/(K√a). After division by ω the P contribution is bounded by a constant in time, hence the divisor 0.55. The coefficients inside the final 1/K are at most

    (1.5·1.01+0.642·5/150)/(1.05√0.85) < 1.587105,
    1.01√40.5/(0.55·150√0.85) < 0.084506.

Using the note's looser rounding gives 0.00259+0.428(1.59+0.085)/150=0.007369333…<0.0074. I checked all six rounding inequalities with single-threaded rational arithmetic, squaring positive expressions for radicals. The last margin is exactly 23/750000. These calculations check the constants, with the continuum claim resting on the inequalities.

## Prior art, relevance and judgments

[Ballesteros and Lesgourgues, §§3–4](https://arxiv.org/pdf/1004.5509) analyze rest pressure, gauge dependence and matter-era growing solutions. Their constant-w matter formulas cannot simply be evaluated at w→−1 here because the adiabatic derivative tends to −3. [Sapone and Kunz](https://arxiv.org/pdf/0909.0007) analyze the scale dependence of dark clustering across the sound horizon. In this project 109 already selects the regular mode and 513 bounds a prepared large-k expansion on a compact interval. The useful addition is a uniform tolerance for the specified time-dependent law from the singular dust endpoint, without an assumed subhorizon launch.

- **Empirical viability remains open** against flat ΛCDM. The formal dust past, β=0 and two shear-free species omit radiation, free streaming, physical initial transfer, a momentum domain and survey response. No observation was scored.
- **Predictive superiority is unsupported.** The smooth approximation passes the registered absolute tolerances on the identical background. This is an internal test. A scalar with identical stress and data ties the transfer.
- **Explanatory superiority is unsupported.** Supply both accounts with Einstein gravity, minimally coupled dust, the rounded expansion, one rolling scalar with the same pressure and rest response, and analytic growing data. Conservation and the constraints give the same bound. Regularity fixes two incoming coefficients under that prescription. It does not derive the prescription, the charge or the transition scale. Flat ΛCDM has no rolling state to initialize.
