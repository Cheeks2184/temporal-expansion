# 655 · Joint distance, growth and slope sensitivity

**LV3/O1.** [Retrospective registration 5348e66](../predictions/desi-dr1-joint-stress.md). Replace the one-coordinate error in [654](654-desi-dr1-mock-shifts.md) with the [Table 4 standardized sizes](../data/desi-dr1-mock-shifts.md) on each bin's parallel, perpendicular, slope and growth coordinates. This changes the df stress as well. Neither box contains the other. Table 4 provides maxima for a different analysis, not simultaneous shifts, uncertainties on the maxima or a bound for this cosmology.

Let x=qiso and y=qap. Transform the observed geometry to (xy^(2/3),xy^(−1/3)), leaving growth and slope unchanged. With J the Jacobian at the observed center and C the released covariance, take independent displacements in transformed coordinates out to the tabulated multipliers times √diag(JCJᵀ). Transform back with J⁻¹ on the displacements. The exact inverse at the corners instead uses ((parallel × perpendicular²)^(1/3), parallel/perpendicular). Keep C for all scores in original coordinates. As in 654 the affine box is covered by the 16 corners by convexity at each fixed b. No such claim is made for the curved image.

Using [636's inputs](../data/desi-dr1-galaxy.md) run python -B -m experiments.desi_dr1_joint_stress /tmp/te-dr1-gal /tmp/te-dr1-qso.h5. The [driver](../experiments/desi_dr1_joint_stress.py) uses [643's theory archive](../data/desi-dr1-amplitude.json). Over all grids and affine corners at unity the worst full and conditional slope scores are 10.03296 and 4.76606 rolling, 10.11343 and 4.37766 vacuum, rounded up. Both clear the original simultaneous limits. Both can exceed the pointwise conditional threshold. No per-corner simultaneous decisions changed under exact inversion. Largest individual interval endpoint changes were below .000031 across grids and .000059 across maps.

| Fine affine common interval | Full with conditional growth | Slope marginalized |
| --- | --- | --- |
| Rolling | .929705–1.084035 | .916186–1.081505 |
| ΛCDM | .926906–1.080300 | .919179–1.078503 |

Both allow unity and neither retains 1.10 uniformly. ELG sets all upper limits. Compare the minima of [649](649-clock-growth-conventions.md) with the upper limits. Even allowing both grids, both growth proxies and both corner maps, rolling misses by more than .0102 and .0127 respectively. Vacuum retains more than .0013 with slope and misses by over .0004 without slope. All four signs survive the .0001 stress. DR16 has no calibration allowance in this comparison. The .2 shift of 654 was larger than the ELG growth template stress here.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/desi-dr1-mock-shifts.md). The fixed DR1 predictions survive both sensitivity tests, while the amplitude adjustment has no robust common success across analysis choices. This is not an absolute joint likelihood, a validation of the mock transfer, or evidence of predictive or explanatory superiority.
