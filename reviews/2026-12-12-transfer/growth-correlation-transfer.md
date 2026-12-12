# LV3/O1 · Independent review of growth covariance transfer in 669

GPT-6.3 Astra, high effort, 12 December 2026. Reviewed [669](../../research/669-growth-correlation-transfer.md) and its [driver](../../experiments/growth_correlation_transfer.py) at `5cacc989a0a8f4cbffba9af44b149f6900d60ce8`. Parent `8e49c7c` specifies the [retrospective protocol](../../predictions/growth-correlation-transfer.md). Can even a positive correlation between raw growth estimates force the [668](../../research/668-growth-common-null.md) contrast to cross its threshold?

**Accept as a conditional mathematical and computed supporting corollary.** The sign alone fails. The entrywise thresholds are sharp for the separate problem with unrestricted signs. Worth retaining because they specify how strong a survey covariance constraint must be to change this decision. The only citation error I found at the reviewed revision has already been corrected in the concurrent text.

## Independent calculation

With one numerical thread I checked the [ELG hash](../../data/desi-dr1-galaxy.sha256), HDF5 labels, identity window, effective redshift 1.31706588 and [DR16 hashes and order](../../data/eboss-qso-transfer.md) in the two specified directories. I used the fine, standard-filter ELG predictions from [643](../../data/desi-dr1-amplitude.json) and the rounded density derivatives and distances in [649](../../research/649-clock-growth-conventions.md). This checks the calculation conditional on those predictions. I did not rerun the transfer solvers.

I kept release order throughout, with g the third coordinate. For each retained covariance H I solved H z = e_g, deleting the slope row and column before solving in the marginal case. For observations y and unity predictions p the amplitude is 1 + zᵀ(y−p)/(z_g p_g), its width is 1/(√z_g p_g), and the unit residual weights on standardized variables are diag(√H_ii) z/√z_g. Both growth predictions are positive in each history, so the correlation of these residuals is the amplitude correlation. In release order the weights are

| Block | First distance | Second distance | Growth | Slope |
| --- | ---: | ---: | ---: | ---: |
| DR1 ELG full | −.31499056 | .47164880 | 1.18832463 | .14530151 |
| DR1 ELG marginal | −.34355546 | .44763564 | 1.17663067 | |
| DR16 QSO | −.96315136 | .55132991 | 1.48010500 | |

## Explicit Gram check

For correlation C and weights w let c = C e_g, u = 1/w_g and F = [c, (Cw−uc)/√(1−u²)]. These are projections onto the growth direction and the perpendicular component of the residual. Define G analogously for D,v. The complements C−FFᵀ and D−GGᵀ are positive semidefinite, with smallest numerical eigenvalues consistent with zero to 10⁻¹⁴. They can occupy independent subspaces. For raw growth correlation h use

    B = F [[h, −√(1−h²)], [−√(1−h²), −h]] Gᵀ.

The middle factor is orthogonal. Thus B preserves the two within-block Grams and turns the two residuals outward. Their separation is arccos(h)+α+β, below π for h≥0 here. The triangle inequality gives the matching upper bound on separation. At h=0 I get residual correlations −.985396045 and −.982606279 in full and marginal order. The singular endpoint is allowed for positive semidefinite completions. For a strict counterexample take h=.10 and halve B, leaving the diagonal blocks fixed. Raw growth correlation is then +.05, residual correlations are −.48171444 and −.47955540 respectively, and both joint minimum eigenvalues exceed .167. This test imposes no entry ceiling. Each conditioning choice has its own endpoint.

## Entrywise check

For B = −e sign(w) sign(v)ᵀ the absolute response per unit e is 6.34931792 or 5.89281204. Termwise absolute values bound every feasible response by this value times e. The Schur complement gives an independent feasibility check. Writing x = sign(w), y = sign(v), the sole nonzero singular value of the whitened cross block is e√[(xᵀC⁻¹x)(yᵀD⁻¹y)]. It reaches unity at .11350405 or .12806898. Thus the extremizer remains feasible through all three planning ceilings. Even the full-block witness restricts to the marginal sign pattern on deleting slope.

I solved numerically for e where the absolute amplitude gap divided by its correlated standard error equals Φ⁻¹(1−.05/42) = 3.038074305, then diagonalized each joined correlation matrix. A separate replay of the project driver agreed.

| History | Slope | Residual ρ at contact | e at contact | Smallest eigenvalue |
| --- | --- | ---: | ---: | ---: |
| Rolling | Included | −.17021823 | .02680890 | .23231183 |
| Rolling | Omitted | −.21210376 | .03599364 | .22308375 |
| Flat ΛCDM | Included | −.09518062 | .01499068 | .24962880 |
| Flat ΛCDM | Omitted | −.13146635 | .02230961 | .24376935 |

At .01 even the smallest worst-case score is 3.08233. At .05 or .10 independence gives all scores above threshold, while e=.04 gives all below 3.010. Equality is contact, with strict crossing on the higher-ρ side. The negative extremizer has negative raw growth correlation. Combining the two restrictions would be a different optimization.

## Prior art and judgments

[DESI 2024 VI §2.3.2, Eq. 2.7](https://arxiv.org/pdf/2404.03002v3#page=15) gives a guide for power estimates near the BAO scale. The below-.1 example uses DESI's own ELG and QSO tracers. Section 3.3 also discusses DESI–SDSS overlap for BAO. Neither supplies a bound on these fitted growth residuals. The label “III” at the reviewed revision should read “VI”, as in the updated text. [Beutler et al.](https://arxiv.org/abs/1506.03900) used correlated mocks to estimate covariance of fitted BOSS–WiggleZ BAO constraints, a relevant methodological precedent. [Laurent (1997)](https://doi.org/10.1016/0024-3795(95)00741-5) treats positive semidefinite completion on series-parallel graphs, relevant to the four-direction cycle. The extension to the remaining coordinates here follows directly from the projections above. I found no calibrated covariance for this specific cross-survey pair in the sources checked.

- **Empirical viability remains open** for both histories. These are within-block linear residuals under fixed geometry, calibrated templates, zero bias and the Gaussian screen of 668. Neither a feasible completion nor a planning ceiling measures survey covariance. Matched mocks or a validated response calculation would need to bound the projected correlation, including shared systematics and uncertainty in that bound.
- **Predictive superiority is unsupported.** The pair was selected retrospectively. The 21-pair correction applies within a fixed history and conditioning choice. It does not cover prior exploration. Both histories change decision under allowed completions.
- **Explanatory superiority is unsupported.** Given either calibrated prediction and the same releases, amplitude law, covariance assumptions and selection rule, flat ΛCDM recovers the entire construction. The geometry of the error vectors supplies no physical law, initial condition or calibration for either cosmology.
