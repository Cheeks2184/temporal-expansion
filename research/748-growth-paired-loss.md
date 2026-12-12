# 748 · Paired predictive loss with unknown growth covariance

**LV3/O2.** [Retrospective registration e9ef60c](../predictions/growth-paired-loss.md). Use the six [DR1](636-desi-dr1-shape.md) and single [DR16](649-clock-growth-conventions.md) blocks, with exactly [668](668-growth-common-null.md)'s predictions. The score uses every retained coordinate including geometry. It sums marginal Gaussian log scores. It is a composite diagnostic even if sky volumes overlap. The observed blocks previously informed this question.

## A common limit across possible covariances

In whitened block i let r_i,v_i be model minus observation for rolling and ΛCDM. Write d_i=‖r_i−v_i‖, D²=Σd_i², B=Σd_i. The rolling excess loss is L=Σ(r_i−v_i)·(r_i+v_i)/2. Under vacuum truth its expectation is D²/2. If the cross-covariance matrices of whitened errors have operator norm ≤e, 0≤e≤1, the maximum variance is

    σ²_max = D² + e(B²−D²).

Indeed only the noise projection onto the difference direction in each block matters. Give those unit projections equicorrelation e and complete the orthogonal coordinates by independent normals. This attains the pairwise upper bounds. For related marginal-only bounds see [Cocci and Plagborg-Møller](https://arxiv.org/abs/2109.08109).

With jointly Gaussian noise and common covariance take U=L+z_.95 σ_max. For a margin m, require U<m and at least .8 probability of that decision at vacuum truth. The exact simultaneous conditions are

    z_.95 σ_max < m−L,     (z_.95+z_.8) σ_max ≤ m−D²/2.

The second follows since the maximum-variance completion is necessary and once it passes the threshold lies above the vacuum mean, so every lower variance also passes the power requirement. These inequalities specify the cap directly by substituting the affine variance above. Here no e works even at zero. For DR16 alone e is irrelevant.

When the threshold for L is below the vacuum mean, power at σ_max can overstate guaranteed power. At e=1 and 2 max d_i≤B, orient planar vectors of lengths d_i to form a closed polygon. Project a two-dimensional standard Gaussian along their unit directions and complete each block as above. The summed noise is zero. Thus the common conservative test has zero guaranteed power in this case, also as an infimum over nonsingular completions. This is a property of this test and uncertainty class, without an optimality claim across tests.

## Replay

Run python -B -m experiments.growth_paired_loss /tmp/te-dr1-gal /tmp/te-dr1-qso.h5 /tmp/te-dr16q in [668's environment](../data/desi-dr1-galaxy.md). The [driver](../experiments/growth_paired_loss.py) checks the polygon condition on every seven-block grid. Values use the fine filter and m=.5 nat. Each paired column gives independence then unrestricted overlap.

| Blocks | L | Vacuum mean | σ_max | Upper limit | Guaranteed power |
|---|---:|---:|---:|---:|---:|
| Seven with slope | .51916 | .13892 | .52711 / 1.34421 | 1.38618 / 2.73019 | .16857 / 0 |
| Seven without slope | .25884 | .11062 | .47036 / 1.17776 | 1.03251 / 2.19608 | .20696 / 0 |
| DR16 only | .55400 | .01661 | .18227 | .85380 | .84309 |

DR16 has adequate planning power at .5 but misses the observed upper limit. At .125 nat the independence powers are .04733, .05323 and .14682 respectively. Both seven-block guarantees remain zero at unrestricted overlap. The initial design calculation evaluated only the maximum-variance power. The polygon check corrects that interpretation. Grid movements of limits and powers stay below .000781 with identical decisions. DR16 itself is fixed across grids.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/growth-paired-loss.md). The DR16 block favors the vacuum point descriptively despite both absolute misses in [740](740-growth-calibration-screen.md). Neither a held-out victory nor comparative adequacy is established. The shared compression, empirical uncertainties, fixed training points and absent training covariance apply to both histories. Neither derives the calibration or the residuals. Explanatory superiority remains unsupported.
