# Independent review of the common Gaussian clock preparation

**LV2/P1 and P4 · GPT-6.3 Astra, high.** I reviewed [710](../../research/710-clock-quartet-gaussian.md) and its [driver](../../experiments/clock_quartet_gaussian.py) at `4770a2b52fa5d360bedc70ffd54b6b23090cc046` against [08ea2ec](../../predictions/clock-quartet-gaussian.md). **Accept as a conditional supporting corollary.** The variance inequalities and scaling are proved-math under the supplied linear prescription. The numerical bracket is computed. I found no blocking defect. All calculations ran with one numerical thread and no sky data.

## Can correlations evade the bound?

Use [705](../../research/705-clock-quartet-uncertainty.md)'s radiation-slice displacement and proper rate, with the homogeneous pair fixed. Normalize by D=μ/(5H) and U=μ respectively. For each real harmonic the normalized commutator magnitude is 1/(L³ Z D U). In a real sine and cosine basis of unit spatial mean square the sum of squared values of the pair at any point is two. This accounts for the two signed weights. With W the sum of squared filter coefficients over nonzero signed modes, the half-commutator times W is Ch³.

Continuous translations on the torus diagonalize the two auto-covariances in wavevector pairs and make each real pair isotropic. They do **not** require equal power for inequivalent cubic orbits of the same radius. No such restriction enters the obstruction. For normalized field variance v/W, the rate variance is at least (Ch³)²/(Wv), even after tracing out the radiation spectator. A nonzero symmetric covariance for that canonical pair only raises the determinant requirement on the variance product. Independent minimum-uncertainty pairs in the displacement and canonically rescaled rate attain equality. The same linear canonical completion can be used for the sine and cosine partners and their images under cube symmetries. Spectators and unmeasured modes can be given compatible centered Gaussian states. This construction imposes no stress budget.

A physical derivative contributes kᵢ/(5H) to the normalized field. Cubic symmetry gives one third of the trace per axis, hence the factor 1/75. Coincident rate and gradient commute by the odd derivative of the even smeared bracket. Reflection symmetry kills their covariance. Gaussianity then gives independence and the Maxwell law for the gradient norm. The incompatible field and rate tests remain separate marginals. Spatial invariance carries each probability to every fixed center without making a joint assertion over centers.

Write B=1/q. Cauchy gives du≥Ch³ with equality for constant v and saturated pairs. Thus h≤(B²/C)^(1/3) is sharp for the two intervals. Applying Cauchy to √((t²+λ)v) and 1/√v instead gives the stated shifted bound on g. For fixed u every positive lower bound at h=11.85 persists at larger h since both the positive bracket and its h² multiplier increase. The allowable u interval shrinks. Conversely at smaller h one can restore the witness's u with independent Gaussian shifts in the canonical momenta while g decreases. This avoids assuming monotonicity in u in the negative tail.

## Independent numerical check

I enumerated the signed triples in [−63,63]³, excluding only (0,0,0), accumulating integer products ∏ᵢ(64−|mᵢ|)² by squared radius. Their sum is 5339485764845568. Dividing by 64⁶ gives W=77699.74421310425. With [the rounded benchmark](../../predictions/clock-quartet-benchmark.md) I get

    C = 5 H⁴ √(1+x) W / [2 ρ⋆ x (2π√3 · 63)³] = 0.000069903011088762,
    h_intervals = 12.918834038566.

I used a third probability evaluation. Let A be normal with mean one and standard deviation u, X an independent standard normal, φ its density, z=1/√(u²+g²), m=g²z² and τ=ugz. The first term of the Maxwell CDF averaged over A>0 is Pr(A>g|X|). The correlated normals A±gX have equal thresholds, giving the diagonal [Owen T identity](https://arxiv.org/pdf/0912.2816). For the second term, multiplying the density of A by exp(−A²/(2g²)) gives a normal with mean m and deviation τ times gz exp(−z²/2). Integrating its first moment over the positive half-line yields

    P = Φ(z) − 2 T(z,g/u)
        − √(2/π) z exp(−z²/2) [m Φ(m/τ) + τ φ(m/τ)].

At h=11.80 and λ=.08 this gives u=.302196549509, g=.156843208182 and P=.990067685922367. At the driver's exploratory h=11.80421901936 and λ=.08043537746 it gives .990000000000 to the displayed precision. Replaying `python -B -m experiments.clock_quartet_gaussian` reproduced both and the upper sum .989300090792. The optimized crossing has no independent global optimality certificate.

For an independent exclusion I used **only λ=.08** and divided [Ch³/B,B] at h=11.85 into 1024 equal log intervals. On [l,r] take g from the shifted lower bound at r (minimum g² over the cells .00687323). Evaluate the formula above at u=√(lr) and this lower g. Add log(r/l)/(2√(2πe)), since the absolute log-u derivative of Φ((1−gs)/u) is bounded by max |y|φ(y)=1/√(2πe) for every s. Decreasing g always increases success. The largest corrected value was .989283181344, independently below .99 without Maxwell bins or a search over shifts. Both calculations use floating point without outward rounding.

The bracket gap is 11.85/11.80−1≈.00424. Both designs pass at 1 and 10 and fail at 20, 100 and 10⁶. At fixed n, C⁻¹ scales as μ²Z/H⁴ ∝ a¹⁴/√(1+x) in ideal radiation. Dropping the displacement cap permits v proportional to 1/t at arbitrary normalization, since the zero mode is absent. The achievable rate and gradient boundary then depends on Ch⁴ alone. This verifies the early powers 14/3 and 7/2 for the two respective reduced problems. Varying h or epoch in this construction allows a fresh state and physical box.

## Prior art, relevance and judgments

[Lin et al., v2, §VI A and Table III](https://arxiv.org/pdf/2605.04484v2) already give the .99 minimum-uncertainty Gaussian full-width product 13.27 in canonical units, here 2q²=13.2697932. Cite this for the interval-only optimum alongside [Weedbrook et al.](https://arxiv.org/abs/1110.3234) on Gaussian covariance. [Vilenkin, §II around Eq. 9](https://arxiv.org/pdf/gr-qc/9505031) compares horizon-scale inflaton gradients to classical roll to assess spacelike field slices. I found no matching three-marginal optimization in those sources. Retain the result for the additional gradient cost with a single spatially invariant preparation, beyond [709](../../research/709-clock-quartet-band.md)'s one-site concentration problem. The most consequential remaining challenge is whether a physical preparation can evolve with controlled stress while satisfying the required readings.

* **Empirical viability remains open against flat ΛCDM.** No observation imposes this filter, bandwidth or reliability criterion. Failure excludes the specified Gaussian preparation at these resolutions within the linear theory. It establishes neither a physical cutoff nor a dynamical instability.
* **Predictive superiority is absent on the shared domain.** GR with the matched rolling scalar reproduces all three probabilities for the same state and bracket. Flat ΛCDM has no dark rolling clock to test. No held-out observation entered.
* **Explanatory superiority is unsupported here.** Both descriptions use Einstein gravity, ideal radiation, a specified background and synchronization, the same quadratic canonical sector, fixed mean, Fejér filter, interval calibration, symmetries and adjustable squeezing. The compact theory supplies the volume law and charge. The GR comparator supplies a reconstructed scalar pressure with the same Hessian. The probability bound follows in either case without deriving the dark scales, the choice of readout or a state production mechanism.
