# 669 · Why positive tracer overlap does not fix the growth comparison

**LV3/O1.** [Retrospective protocol 8e49c7c](../predictions/growth-correlation-transfer.md). Use only the [668](668-growth-common-null.md) ELG and DR16 QSO pair, retaining the threshold for 21 contrasts. [DESI 2024 VI, Eq. 2.7](https://arxiv.org/pdf/2404.03002#page=15) estimates correlations of **power estimates** near the BAO scale. Its below-.1 example concerns DESI's own ELG and QSO samples and the authors caution against precise combinations based on this guide. Neither the sample pair nor the statistic is the cross-survey residual here.

## Angles

Represent standardized raw coordinates by unit vectors with inner products equal to their correlations. In each block put growth last. For correlation matrix C and lower Cholesky L, the last row w of L⁻¹ gives the normalized residual as a linear combination of raw unit vectors. It makes angle α=arccos((Cw)_last) with the raw growth direction, writing w as a column in this product. Use D,v,β for the other block.

If the two raw growth estimates are nonnegatively correlated their angle cannot exceed π/2. The two residual directions therefore make angle at most π/2+α+β by the spherical triangle inequality. This is below π in both cases. The bound is attained by placing the two raw directions orthogonally in one plane and rotating the residuals outward through α and β. Each block embeds isometrically by placing its other independent directions in fresh dimensions. This gives a positive semidefinite completion, approximable by positive definite ones by mixing with independent blocks. Minimum residual correlations are −.98540 with slope and −.98261 without. Even requiring slightly positive raw growth correlation leaves substantial room for negative residual correlation.

## How small must every raw cross correlation be?

For the raw cross-correlation matrix B the standardized residual correlation is wᵀBv. If every entry has magnitude at most e, then the largest absolute response is bounded by e‖w‖₁‖v‖₁. The negative extremizer B=−e sign(wvᵀ) must also pass the joint matrix positivity test. The [driver](../experiments/growth_correlation_transfer.py) checks this at the first possible e for contact with each negative threshold from 668. It uses the fine standard model archive in the same environment. Run python -B -m experiments.growth_correlation_transfer /tmp/te-dr1-gal /tmp/te-dr16q. Marginalizing slope here means restricting the raw covariance to the three retained coordinates.

| Model | Slope | Required residual ρ | Smallest e | Minimum joint eigenvalue |
| --- | --- | ---: | ---: | ---: |
| Rolling | Included | −.17022 | .026809 | .2323 |
| Rolling | Omitted | −.21210 | .035994 | .2231 |
| ΛCDM | Included | −.09518 | .014991 | .2496 |
| ΛCDM | Omitted | −.13147 | .022310 | .2438 |

The amplification factors are 6.34932 and 5.89281 with and without slope. A .01 entry ceiling forces the threshold crossing for both histories in both tests. At .05 and .10 the decision depends on covariance. Both independence and a slightly enlarged negative extremizer are feasible. The sign restriction of the first test is separate from this entrywise test. The matrices are examples consistent with the published within-bin statistics, not survey mocks.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/growth-correlation-transfer.md). Recovering even one calibrated lower bound on the residual correlation from matched mocks could change the decision. A small overlap estimate for typical Fourier modes cannot be substituted. No robust rejection, independent validation or predictive or explanatory advantage follows.
