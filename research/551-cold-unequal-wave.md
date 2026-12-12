# 551 · The unequal pair can fail despite a convergent solution

**LV2/P2.** [Registration 4ac8ee7](../predictions/cold-unequal-wave.md). Use two real cosines with |q|/|p|=5 in the smooth cold model of [550](550-cold-sum-wave.md). Change the dot product in the recursion to the Gram matrix with diagonal 1,25 and off-diagonal 5μ. Each registered angle is realizable on a periodic lattice with a suitable reciprocal cell. The weighted norm now uses K=5 in units of |p|. Thus the seed costs 6A instead of 2A. The cubic control is the real amplitude at 3p. This geometry matches [463](463-nonparallel-cold-kernel.md) but neither the finite launch nor the scale-dependent history of that calculation is imposed.

## Degree twelve

Run python -m experiments.cold_unequal_wave. The [driver](../experiments/cold_unequal_wave.py) encloses the full minus exact second-order cosine divided by A. It uses the computed mode length divided by 5 to undo the shell norm for each omitted tail. At A=0.1 the total inflated low-order bound is below 0.670. The tail certificate is below 2.95×10⁻⁷. Both histories and all evaluation times up to today are covered when the linear amplitudes at evaluation are fixed as stated.

| μ | Density at p+q | Normalized infall at p+q |
| ---: | --- | --- |
| −1/2 | [.000140,.000197] | [.000206,.000258] |
| 0 | [−.000175,−.000114] | [−.000244,−.000196] |
| +1/2 | [−.003463,−.003334] | [−.003264,−.003132] |

The positive-angle correction **exceeds in magnitude** 0.0025 in both components. The perpendicular and negative-angle corrections clear it. For every angle both third harmonics lie in [.01117,.01120], also above the allowance. This is consistent with the [reviewer's alternative majorant](../reviews/2026-12-12-transfer/all-order-cold-growth.md). The two opposite angular choices have equal shell bounds by reflection, while interchanging the sum and difference wave.

At A=0.2 the low-order total is above 1.43. The simple tail test cannot close: the seed alone costs 1.2, so raising the truncation cannot restore 1−2γP>0 with these weights. The displayed finite polynomial in the driver for that amplitude has no certified remainder. A different enclosure is needed.

**Judgments.** Conditional proved-math supporting corollary after [independent review](../reviews/2026-12-12-transfer/cold-unequal-wave.md). The failure concerns an assigned budget for dropping higher orders of a Newtonian surrogate common to both histories. It is separate from the accuracy of the EdS approximation within order two. It provides neither a cosmological exclusion, a direct power-spectrum error nor explanatory preference. The larger amplitude remains unresolved.
