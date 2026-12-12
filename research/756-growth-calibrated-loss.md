# 756 · One primary calibration shared across growth measurements

**LV3/O2.** [Retrospective protocol 464c326](../predictions/growth-calibrated-loss.md). Use [754's conditional growth coordinates](754-growth-conditional-loss.md) with [746's crossed upper grids](746-growth-primary-refinement.md). Assume independent Gaussian block errors given the calibration. This is an explicit overlap assumption. Keep the same screened-amplitude path, multiplying growth by exp(Δτ) at −.01, 0 and .01 without changing geometry or slope. It is a diagnostic prior family on a fixed path, with no refitting or survey-response correction.

## Range over a shared prior

Write p for any common prior probability vector on the three points, T_j for model j's three positive training likelihoods, and L_j for the products of within-block conditional growth densities at each point. The geometry and slope distributions are constant along each model's path. The predictive density conditional on these coordinates is therefore

    F_j(p) = [p·(T_j L_j)] / [p·T_j].

The excess rolling loss is ln(F_vac/F_roll). Both training denominators matter. Mixing independently in each block instead redraws a global amplitude. To find extrema, fix F_roll to any attainable value. Its level set intersects the simplex along a line segment, point or the entire triangle. Along a segment F_vac lies between its endpoint values by positive denominator weighting. Hence both global extrema can be attained on edges. This is elementary [linear fractional optimization](https://onlinelibrary.wiley.com/doi/pdf/10.1002/nav.3800150308).

On each of 4096 equal subintervals per edge write the ratio as ab/(cd) with four positive affine factors. Its value is between the smallest and largest of the two endpoint ratios and (a₀b₁+a₁b₀)/(c₀d₁+c₁d₀), by expanding numerator and denominator in the nonnegative weights (1−t)²,t(1−t),t². Compare the outer log bounds with attained sample extrema. All gaps are below .0001 nat. This uses floating-point inputs and arithmetic.

## Results

Run python -B -m experiments.growth_calibrated_loss /tmp/te-dr1-gal /tmp/te-dr1-qso.h5 /tmp/te-dr16q with [the same releases](../data/desi-dr1-galaxy.md). The [driver](../experiments/growth_calibrated_loss.py) gives the following results at the doubled filter and refined primary resolution. Each named prior shows the score followed by the change from incorrectly mixing independently.

| Blocks | Prior range in nats | 1:4:1 | Equal |
|---|---:|---:|---:|
| DR16 | .502051 to .531741 | .514895 / 0 | .511227 / 0 |
| DR1 with slope | .140062 to .254716 | .194301 / +.001659 | .187919 / +.004482 |
| Seven with slope | .642217 to .786457 | .704895 / +.005960 | .689008 / +.014621 |
| DR1 without slope | .093579 to .179867 | .134900 / +.000938 | .130729 / +.002582 |
| Seven without slope | .595734 to .711608 | .646613 / +.004120 | .634283 / +.010255 |

Endpoint movements stay below .000132 with no decision changes. Every prior favors the vacuum point descriptively. Only DR1 alone stays below .5 nat. DR16's minimum exceeds .5 by just .00205, with its rounded transfer held fixed across the four comparisons. Numerical grid stability gives no such assurance against systematic changes.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/growth-calibrated-loss.md). The signs address observed predictive densities under this stipulated law. They do not establish expected loss, adequate power, absolute agreement or a held-out win. Both models require the same measurement response, primary training and prior support. Neither derives these inputs. Explanatory superiority remains unsupported.
