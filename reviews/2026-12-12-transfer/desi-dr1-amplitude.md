# LV3/O1 · Independent review of common DR1 growth normalization

GPT-6.3 Astra, high effort, 12 December 2026. Reviewed [643](../../research/643-desi-dr1-amplitude.md), [driver](../../experiments/desi_dr1_amplitude.py) and [archive](../../data/desi-dr1-amplitude.json) at `2596481e01cb222f6f1ffae4d6f513ef49ff912a`. The [retrospective protocol](../../predictions/desi-dr1-amplitude.md) at `c643406` is an ancestor. The LV3/O1 normalization question is whether DR1 removes the freedom left by [584](../../research/584-eboss-wigglez-amplitude.md). An empty intersection stable under the specified perturbations would rule out this particular common rescaling for that screen.

**Disposition.** Accept as a conditional computed supporting corollary. Preserve the failed robustness check. The marginal rolling cb intersection remains unresolved under the protocol. The 4D rolling pass at 1.10 is reproducible to the stored precision and too close to call physically.

## Independent calculation

I checked the [five galaxy hashes](../../data/desi-dr1-galaxy.sha256) and [QSO hash](../../data/desi-dr1-qso.md). All four label arrays in each file agree on qiso, qap, df, dm and effective redshift. Each window is identity and each covariance is symmetric positive definite. I paired the six rows in increasing effective redshift. The fine-grid full scores at unity agree with [636](../../research/636-desi-dr1-shape.md) to its displayed precision. I used one numerical thread, the archived predictions and the four printed intersections in 584. I did not regenerate transfer functions, open other sky products or import the project scoring code.

For each choice of coordinates I inverted the retained covariance C to get W. In 3D I deleted the slope row and column **before** inversion to marginalize it. For residual r with growth entry b times predicted df minus observed df and growth index g, the two scores are

    F = rᵀ W r
    G = [(W r)g]² / Wgg .

Completing the square in growth gives G as the conditional contribution. I inverted the analytic chi-square survival functions at .05/12, obtaining 8.209716234513, 13.228998716929 and 15.273308367856 for 1, 3 and 4 degrees of freedom. For all 72 cases the larger of F and G after subtracting their respective cutoffs was negative at unity and positive at 0 and 3. I found both zeros by bracketing on either side of unity. Convexity excludes additional branches.

| Screen | Rolling, fine | Flat ΛCDM, fine | Active lower / upper test on all grids |
| --- | --- | --- | --- |
| 4D | .909209269–1.100007639 | .906497890–1.096193827 | QSO conditional / ELG conditional |
| 3D | .890730921–1.094348906 | .892452080–1.091283288 | LRG z=.706 full / ELG conditional |

Maximum individual endpoint ranges were .000030823 and .000000611 respectively, rounded up. Every grid gives the same decisions at 1 and 1.10. Only rolling 4D admits 1.10. Its upper ends in archive order are 1.100007864428, 1.100007638653 and 1.100000318972. On the last grid the ELG scores at 1.10 are F=9.810225842 and G=8.209689234. Increasing the unscaled ELG df by just over 2.866×10⁻⁷ with all else fixed would flip the decision. Even the observed change in the upper endpoint on doubling filter sampling exceeds the surviving margin. Grid agreement supplies no error bound at that margin.

## Overlap challenge

For DR1 [a,b] and 584 [l,u] I evaluated min(b,u+ε) − max(a,l−ε) at ε=0 and ±.0001. The following ranges include all grids and both stresses. Negative widths denote gaps.

| Screen | Rolling total | Rolling cb | ΛCDM total | ΛCDM cb |
| --- | ---: | ---: | ---: | ---: |
| 4D | .0007203 to .0009279 | .0055003 to .0057079 | .0123469 to .0125540 | .0170469 to .0172540 |
| 3D | −.0049311 to −.0047309 | −.0001511 to +.0000491 | .0074433 to .0076435 | .0121433 to .0123435 |

In 3D rolling cb the nominal fine width is −.000051093984. The outward stress gives +.000048906016 on fine and +.000049121919 on coarse. Ordinary rounding of the five-decimal lower edge alone (±.000005) cannot close the gap. The larger registered stress does. The driver correctly flags this case and continues through both vacuum comparisons. The 3D and 4D tests reuse data, change the conditional mean and variance, and use different full cutoffs. Their allowed sets need not nest. Neither replaces the conditional slope test in 636.

## Prior art, scope and judgments

[Brieden, Gil-Marín and Verde](https://arxiv.org/abs/2106.07641) develop ShapeFit. [DESI 2024 V, §4.2](https://arxiv.org/pdf/2411.12021v5) distinguishes compression from full modelling. [Alam et al., Fig. 10](https://arxiv.org/pdf/2007.08991#page=26) already study correlated SDSS pulls. I found no prior calculation of these specific fixed-history intersections. The contribution is the transfer of the earlier normalization proposal to DR1 and its sensitivity to conditioning.

**Empirical viability.** At fixed geometry, shape, fiducial normalization and growth rate, scaling both linear density and velocity by positive b multiplies power by b², preserves the rms ratio and log slope, and multiplies both the DR1 pivot amplitude and conventional fσ₈ by b. Total-matter use assumes the same scaling for all contributing species. This argument covers the compressed predictions only. Both histories pass DR1 at unity but fail the earlier quasar requirement there. Both admit a common factor across surveys in 4D for either convention. In 3D only rolling total gives a stable gap. The same packaged covariance enters once per bin. No cross-bin, cross-survey or training covariance is needed for set intersection. No calibrated combined probability, nonlinear tracer response or consistency with the [primary spectra](../../research/583-eboss-qso-power.md) follows.

**Predictive superiority.** Unsupported for either history. The proposal uses previously inspected summaries and overlapping calibration. The cutoff crossing supplies no held-out comparative score.

**Explanatory superiority.** Unsupported. Share gravity, matter, initial spectrum, transfer and estimator assumptions. Flat ΛCDM with vacuum density set by closure recovers 4D feasibility with the same freedom as rolling with its volume law, additional mode and transition scale. Each pays for a common normalization detached from primary calibration. Neither derives its value. Reopen with a physical mechanism fixing its amplitude and scale dependence and a calibrated joint test including the primary data.
