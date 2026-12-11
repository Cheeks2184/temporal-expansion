# 485 · Different angular cuts for the two galaxy populations

**LV3/O1.** [Farren et al.](https://arxiv.org/abs/2309.05659) use two samples with different redshift support. Relax the common multipole limit of [477](477-unwise-linear-cuts.md) while retaining each population's consecutive bands starting at 52. This retrospective design check was [registered at ee33e7e](../predictions/unwise-asymmetric-cuts.md). The validation vector remains blinded.

Select the marginal covariance in Blue then Green order before applying 399/(398−n−m), with n and m the retained counts. Each singleton's attainable band values form the interval between the extrema on its bias and magnification rectangle. Replace that pair of columns by the corresponding coordinate vector with the interval as coefficient bounds before whitening. The two populations have separate coefficients. This reduction is exact even with nonzero cross covariance. Use the same convex vertex test, face enumeration and 10% off-grid box as in [477](477-unwise-linear-cuts.md). The [extended solver](../experiments/unwise_linear_cuts.py) reproduces the old CSV byte for byte without the asymmetric switch.

Only these [four cuts](../data/unwise-asymmetric-cuts.csv) have positive residual dimension and pass the separate 0.5 central and box screens for both Takahashi and HMcode.

| Blue, Green counts | Shape dimension | Central T / H | Worst T / H | Box |
|---|---:|---:|---:|---:|
| 1,3 | 1 | 0.114 / 0.079 | 0.550 / 0.606 | 0.383 |
| 1,4 | 2 | 0.263 / 0.209 | 1.133 / 1.147 | 0.391 |
| 2,3 | 1 | 0.236 / 0.199 | 0.826 / 0.845 | 0.476 |
| 2,4 | 2 | 0.328 / 0.272 | 1.262 / 1.261 | 0.485 |

The surviving contrasts have zero Blue weight because its columns span its retained coordinates. No shape-preserving cut passes the all-vertex rule. The [independent reconstruction](../reviews/2026-12-11-transfer/unwise-asymmetric-cuts.md) recovered all 98 rows and showed sensitivity to the bounds on the reference coefficients. Test Green alone with those directions removed completely and a combined allowance.

**Judgments.** Conditional computed supporting corollary at the fixed vacuum reference. Neither empirical adequacy nor predictive superiority follows from these synthetic comparisons. The same selection and covariance are available to both cosmologies and explain no new physical input.
