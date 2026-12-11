# 477 · Large-scale cuts and the loss of independent lensing shape information

**LV3/O1.** Can we use the linear prediction by restricting the [470 comparison](470-unwise-nonlinear-nuisance-shape.md) to the first n cross bands of each sample? This is a [retrospective design test](../predictions/unwise-linear-cuts.md) at fe27989 on previously seen theory templates, with the sky data still blinded. Use the same linear and nonlinear prescriptions, four-dimensional box and central targets. For each n first take the marginal 2n×2n covariance block and then apply 399/(398−2n), following the [release convention of 467](467-unwise-joint-source-allowance.md). Use the same selection on the 10% off-grid box. Report that sufficient bound separately. Only a witness, not a loose upper bound, could demonstrate an off-grid failure.

For n=1 the first solve with four redundant columns reached the optimizer iteration cap. Each sample's linear image on its two independent bounded coefficients is exactly an interval. Map the four-dimensional box onto the product of these two intervals before whitening and solve in two dimensions. Verify the solution by enumeration of faces as for the other cuts. All full-size refits reproduce to 10⁻⁷. [Driver](../experiments/unwise_linear_cuts.py) · [All distances](../data/unwise-linear-cuts.csv)

| n per sample | Last ℓ | Dimension outside nuisance span | Central Takahashi / HMcode | Worst Takahashi / HMcode | Off-grid sufficient bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 101 | 0 | 0 / 0 | 0.023 / 0.038 | 0.369 |
| 2 | 151 | 0 | 0.192 / 0.170 | 0.701 / 0.722 | 0.470 |
| 3 | 201 | 2 | 0.507 / 0.494 | 2.020 / 2.094 | 0.537 |
| 4 | 251 | 4 | 0.973 / 0.966 | 3.699 / 3.793 | 0.583 |
| 7 | 401 | 10 | 2.709 / 2.685 | 9.083 / 9.138 | 1.065 |

At 0.5 the largest common central pass is n=2 and the largest worst-target pass is n=1. Both also meet the separate off-grid sufficient condition. Neither leaves a nonzero linear contrast orthogonal to all four response columns. Bounded coefficients can still constrain the amplitudes. For n=3 the central split is close to threshold and only descriptive of these fixed designs. All larger cuts miss both central screens. No tested common prefix preserves an independent linear shape contrast while passing both central comparisons.

**Judgments.** Conditional computed supporting corollary. This does not rank κ=2 and ΛCDM on observed data. No κ=2 nonlinear fit was attempted. The design and priors are shared inputs and yield no explanatory preference. A properly calibrated independent bias prior, another observable or an adequate nonlinear prediction changes the question. Do not tune cuts to the validation data.

[Independent review](../reviews/2026-12-11-transfer/unwise-linear-cuts.md) reproduced all 14 rows. The recorded one-band Takahashi vertex is one of four tied maxima.
