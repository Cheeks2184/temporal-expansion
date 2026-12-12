# 754 · Growth alone after conditioning within each survey block

**LV3/O2.** [Retrospective protocol adc0057](../predictions/growth-conditional-loss.md). Decompose [748](748-growth-paired-loss.md) with identical fixed predictions, shared block covariances and three filters. For composite conditional likelihoods see [Varin, Reid and Firth](https://www.utstat.toronto.edu/reid/research/comp_lik3.pdf). Here each growth coordinate is predicted given that block's distances and optionally slope. The repeated-sample calculation averages over those conditioning coordinates. It does not fix the geometry observations of the other correlated blocks.

Put growth last in a Cholesky whitening of each retained vector. The last whitened residual is the standardized conditional growth error by triangular substitution. Its contribution to the excess negative log score is (r²−v²)/2 for rolling and vacuum residuals. Its squared separation is (r−v)². Adding the corresponding marginal quantities recovers the full score and separation squared to within 10⁻¹¹ on every grid. The remaining unit noise projections obey 748's correlation bounds. The minimum standard deviation without cross-block information is max(0,2 max d_i−Σd_i) by the triangle inequality and a closed polygon or collinear arrangement. With a common conservative cutoff below the vacuum mean this minimum sets the worst power, which vanishes at zero variance.

Run python -B -m experiments.growth_conditional_loss /tmp/te-dr1-gal /tmp/te-dr1-qso.h5 /tmp/te-dr16q with [the archived setup](../data/desi-dr1-galaxy.md). The [driver](../experiments/growth_conditional_loss.py) reports the fine grid below. Each pair gives independent blocks then unrestricted overlap. Power uses vacuum truth at the .5 nat margin.

| Growth scores | Excess loss | Upper 95% | Guaranteed power |
|---|---:|---:|---:|
| DR16 | .51728 | .79856 | .88365 |
| DR1 with slope | .19830 | .63138 / 1.17249 | .54876 / 0 |
| DR1 without slope | .13741 | .49381 / .91180 | .71033 / 0 |
| Seven with slope | .71557 | 1.23198 / 1.97105 | .41713 / 0 |
| Seven without slope | .65468 | 1.10872 / 1.71036 | .51137 / 0 |

No correlation cap including independence meets both conditions. DR16 alone has sufficient planning power but exceeds the observed allowance. The DR1 distance-only conditioning passes the observed screen under independence while missing power. At .125 nat every upper limit fails and no power exceeds .159. Maximum grid movement is below .000221 with identical decisions. DR16 inputs are fixed throughout. At the fine grid without slope the marginal geometry loss is about −.396 nat across seven blocks, partially offsetting the growth deficit in the full comparison.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/growth-conditional-loss.md). The paired diagnostic gives no absolute validation. The DR16 discrepancy in [746](746-growth-primary-refinement.md) affects both histories. Neither comparable performance nor predictive superiority follows under the registered test. The training points, compression and nuisance treatment are supplied on both sides. Neither cosmology derives the observational response or cross-covariance. Explanatory superiority is unsupported.
