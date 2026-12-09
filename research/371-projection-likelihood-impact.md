# 371. Does the profile error move the registered cluster likelihood controls?

**LV3/D40.** Note 368 found a 0.02809 error in a single unnormalized shear input. The comparison at 1af4c66 tests its practical significance inside the released mass likelihood, where radii, residuals and draws have different weights. The [registration](../predictions/restricted-cluster-gas.md) freezes all twelve lenses at both trained geometries and four calibration holdouts. No joint-prior cosmological score was evaluated.

Build two copies of the pinned C++ likelihood in a temporary directory with the same g++ flags and the same control driver. In one copy only, on |t|≤1/16, t=(x−1)(x+1), compute D=Σⱼ₌₀¹⁵(−t)ʲ/(2j+3) by Horner evaluation. Use H=1−tD and shear 4[ln(x/2)+H]/x²−2D. The mathematical truncation error of D there is at most (1/16)¹⁶/[35(1−1/16)] before floating-point operations. All other arguments execute the original functions. Hash-check the original source, the measured inputs and trained calibration as in the registered controls. Use both 8×16 and 8×32 Gauss–Legendre nodes on each original draw's 12-width clipped interval. The log differences below compare the two builds at the finer nodes and the final column checks both builds' joint order refinement.

| Geometry | Log offset | Scatter | Max individual absolute change | Twelve-lens change | Max absolute joint refinement |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vacuum | −0.137 | 0.0003 | 0 | 0 | 9.60e−14 |
| Vacuum | 0.083 | 0.031 | 1.78e−14 | +2.31e−14 | 5.33e−15 |
| Vacuum | −0.271 | 0.29 | 4.98e−14 | +7.28e−14 | 1.82e−12 |
| Vacuum | 0.319 | 0.71 | 5.51e−14 | +1.03e−13 | 5.31e−12 |
| Induced | −0.137 | 0.0003 | 0 | 0 | 1.65e−13 |
| Induced | 0.083 | 0.031 | 8.99e−13 | +9.02e−13 | 8.66e−13 |
| Induced | −0.271 | 0.29 | 3.02e−14 | +3.02e−14 | 1.63e−12 |
| Induced | 0.319 | 0.71 | 3.55e−15 | −3.55e−15 | 4.51e−12 |

The largest fine change occurs at Abell 2204 in the induced 0.031-scatter control. The largest single-lens refinement at either build is below 5.23×10⁻¹². Coarse fixed-node differences also pass. Values reported as zero are equal at the precision of the native calculation. All eight cases pass every registered 10⁻⁴ gate. This propagation result concerns actual evaluated nodes and original paired draws. It bounds neither the supremum error of the literal floating-point expression at unvisited masses nor the entire nuisance-prior likelihood. The [full-support numerical budget](360-joint-lens-tail-budget.md), independent integration and absolute adequacy remain open; the observational classification and frozen DESI forecast stand.

**Replay.** Run the [paired builds and controls](../experiments/cluster_projection_likelihood.py) from the repository root with the NumPy/CAMB environment of the [native replay](../reviews/2026-12-09-transfer/native-lens-floor-replay.md). The command is `python -m experiments.cluster_projection_likelihood /path/to/fgas-cosmo`, with numerical libraries restricted to one thread. It emits the individual and summed differences at both resolutions and each build's refinement for every case; the exit status tests the registered thresholds.

The [referee](../reviews/2026-12-09-transfer/exchange-spin-and-publication.md) independently reproduced all eight cases and checked all 49 release files. In the reviewed script the native binary read the catalog and shear data directly without a hash check there. The paired-build command now verifies the whole release manifest before compiling.
