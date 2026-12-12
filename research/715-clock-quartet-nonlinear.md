# 715 · A nonlinear classical test at the growth-band amplitude

**LV2/P1 and P2.** [Protocol d585be1](../predictions/clock-quartet-nonlinear.md). Use [714](714-clock-quartet-survey-band.md)'s equal-variance Gaussian launch at aᵢ=10⁻¹⁰ in constant ideal radiation. Following the [classical statistical approximation](https://arxiv.org/abs/0905.3384), interpret its positive Wigner function as an ensemble of classical Cauchy data. Propagate the full fractional force of the leading local limit in [700](700-clock-quartet-trace.md). This prescription omits the nonlinear quantum terms, all metric fluctuations and the adjustment of the multiplier on compact clock leaves. In particular it allows a mean field to develop. No Fourier truncation is applied after launch.

## Initial event

Use dimensionless conformal time t=a/aᵢ and comoving distances in units of 1/(aᵢHᵢ). Write Q for the difference from the homogeneous solution, D=μ/(5H)=Dᵢt⁵ and v=tQ/Dᵢ. The initial fields d=Qᵢ/Dᵢ and u=Q̇ᵢ/μᵢ each have pointwise standard deviation below .002754. With probability at least 1−4·1024³ exp[−.023²/(2·.002754²)]>.999996 both absolute values are below .023 throughout a cubic grid of 1024 points per side. No independence assumption enters this union bound.

Each coordinate degree is at most 32. The [Bernstein trigonometric inequality](https://arxiv.org/abs/1903.10801) twice on a coordinate line bounds the second derivative by 32² times the supremum in angular coordinates. Taylor from a maximum to the nearest grid point gives a factor 1−(32π/1024)²/2. Iterating over three dimensions gives a factor above .985, hence both continuum norms are below δ=.024. In conformal distances each physical component of the dimensionless wavevector has magnitude below 7×10⁻⁶ (even using degree 32). Therefore the gradient and Hessian operator norms are bounded by Gδ and G²δ with G=.000013, by the same inequality and Euclidean summation. Only the initial data use this bandwidth.

## Propagation

Differentiating the leading potential gives force 6Hμ times (1+Q/D)^(1/5). Subtract the background and use a″=0. Then

    v″−Δv=F(t,v)=30t⁴[(1+v/t⁶)^(1/5)−1],
    v(1)=d,    v′(1)=d+5u.

On |v|≤.1t⁶, |F_v|≤7/t². Use the [Kirchhoff formula](https://www.mathematik.tu-darmstadt.de/media/analysis/lehrmaterial_anapde/hallerd/PDESkriptWiSe20.pdf#page=25) on the periodic lift. With M_r the normalized spherical mean of radius r and R=t−1, the free term is M_R d+R ∂_R M_R d+R M_R(d+5u). The source term is ∫₁ᵗ(t−s)M_{t−s}F(s,v) ds. Its kernel is positive. The free supremum is at most δ[1+(6+G)R]. The same holds for the gradient divided by G by the initial Hessian bound, and the differentiated source has the same Lipschitz majorant.

For either supremum a supersolution is A t⁶ with A=.025. Its value and slope dominate the free affine bound at launch and its second derivative 30At⁴ exceeds 7At⁴. Positive Volterra comparison gives |v|≤At⁶ and |∇v|≤GAt⁶ throughout. This closes the .1 bootstrap. The solution is smooth on this finite interval. Indeed one can extend the force smoothly outside the bootstrap strip with bounded derivatives there on the finite time range. Higher spatial derivatives obey the same linear estimate with bounded lower-order forcing by induction. The wave equation then supplies higher time derivatives.

For 1≤t≤10⁴ the free time derivative is at most δ[2G+RG²+6+6RG]<7δ. Differentiating the retarded integral costs at most

    ∫₁ᵗ 7As⁴[1+(t−s)G] ds ≤1.59At⁵.

Consequently |Q̇|/μ=|v′−v/t|/(5t⁵)<.047 and |∇_physical Q|/μ≤GAt/5≤.00065. The total rate stays positive with timelike gradient. With signature −+++ the future-directed vector is −∇ᵃq.

## Linear error

Taylor's theorem on this strip gives |F−6v/t²|≤3t⁴(v/t⁶)². The difference from the linear solution has zero data. Its supremum is bounded by A²t⁶/8 since (30−6)/8=3. Thus |Q−Q_linear|/D≤.000078125 simultaneously in position and time. This controls the entire field, including the mean and newly generated harmonics. It does not yield a relative error on each weak mode.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-nonlinear.md). This gives a classical example in which the large early Taylor coefficient of [165](165-restricted-early-interactions.md) coexists with a small nonlinear response. It is not a loop estimate. The local comparator uses the reconstructed force, the same radiation approximation and a prescribed statistical preparation. The compact law's homogeneous feedback is absent here. Flat ΛCDM needs no such preparation. No sky score, predictive or explanatory advantage follows.
