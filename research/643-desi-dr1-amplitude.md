# 643 · How much room remains for the quasar growth adjustment?

**LV3/O1.** [Retrospective protocol c643406](../predictions/desi-dr1-amplitude.md). The [DESI DR1 compression](https://arxiv.org/abs/2411.12021) and [DR16 quasar residual](581-eboss-qso-transfer.md) use different growth conventions. At fixed transfer shape a positive scale-independent factor b on the density and velocity fields multiplies both growth coordinates, with no change to their ratio or spectral slope. This is a sensitivity test of predictions in the existing compressions. It does not rerun a nonlinear tracer fit.

Whiten each [636](636-desi-dr1-shape.md) block after moving growth last. Let the preceding squared norm be D, last residual y at unity and L the final diagonal Cholesky entry. For unscaled prediction f the last coordinate becomes y+(b−1)f/L. Intersect the positive intervals given by

    |y+(b−1)f/L| ≤ √min(χ²₁, χ²_p−D),

using upper-tail .05/12 quantiles, p=4 or 3. This changes the conditional coordinate from 636. With slope marginalized the thresholds differ from the earlier five-galaxy family. Neither comparison replaces its original tests.

| DR1 coordinates | Rolling interval | ΛCDM interval | Lower / upper binding sample |
| --- | --- | --- | --- |
| All four | .90920927–1.10000764 | .90649789–1.09619383 | QSO / ELG |
| Without slope | .89073092–1.09434891 | .89245208–1.09128329 | middle LRG / ELG |

These are fine-grid, standard-filter values. Endpoint changes across the three runs stay below .000031. Both versions admit b=1. The 1.10 proposal survives only the four-coordinate rolling test, by merely .000000319 with doubled filter sampling. The decision repeats across registered grids but has no credible physical precision at that scale.

Intersect with [584](584-eboss-wigglez-amplitude.md). Both four-coordinate histories allow some common b for either prior convention. With slope removed both ΛCDM cases remain feasible. The rolling total-matter lower requirement 1.09918 exceeds the upper edge. The rolling cold-plus-baryon lower requirement 1.09440 also exceeds it at face value, but **fails the registered robustness check**. The ±.0001 stress permits signed overlap from −.0001511 to +.00004891 on the fine grid. The first replay asserted agreement and stopped there. The [driver](../experiments/desi_dr1_amplitude.py) now reports that failure and completes the vacuum cases. The ±.0001 is an imposed stress, larger than last-place rounding.

**Reproduction.** Use [636 inputs](../data/desi-dr1-galaxy.md) and module experiments.desi_dr1_amplitude with CLASS path, galaxy directory and quasar file. Substitute --archive for the executable to use [theory grids](../data/desi-dr1-amplitude.json) ordered coarse, fine, fine doubled filter, then rolling and vacuum, then the six 636 rows and qiso,qap,df,dm. Both routes check boundaries in the original covariances.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/desi-dr1-amplitude.md). No independent validation, cross-survey probability or robust model preference follows from feasibility. A common b costs an additional assumption and neither model explains it. The [primary penalties](583-eboss-qso-power.md) remain, including their precision limitations.
