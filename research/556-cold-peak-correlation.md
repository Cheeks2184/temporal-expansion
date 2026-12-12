# 556 · A tighter correlated peak test at redshift one

**LV2/P2.** [Retrospective refinement 110dd70 and amendment 84e45fb](../predictions/cold-peak-correlation.md). Keep the exact ensemble and threshold of [555](555-cold-crossing-risk.md). For general context on Gaussian excursion volumes see [Marinucci and Rossi](https://www.sciencedirect.com/science/article/pii/S0022123615000567). We require a finite-volume probability inequality, without an asymptotic normality assumption.

At degree j≥1 the squared normalized Hermite coefficient for a threshold t is

    a_j=φ(t)² He_{j−1}(t)²/j!

by integrating the probabilists' Hermite derivative against the Gaussian density. If M_j denotes spatial mean of ρʲ, it is nonnegative even at odd j. It is the zero Fourier coefficient of a product with nonnegative spectral weights. On a regular unshifted n³ mesh the discrete mean Q_j collects all Fourier coefficients at indices in nℤ³, so Q_j≥M_j. The first four moments are exact at n≥128 because each component of an input index has magnitude ≤31. Use the remaining variance at even m=16 or 32. For j≥m the pointwise bound ρʲ≤ρᵐ gives

    Var V ≤ Σ_{2≤j<m} a_j Q_j + [p(1−p)−Σ_{1≤j<m} a_j] Q_m.

Thus aliasing weakens a lower bound. It cannot generate a spurious stronger bound in exact arithmetic. The implementation is floating point without interval control. Reflection of each Cartesian component permits a type-I cosine transform on the closed octant. Endpoints have multiplicity one, interior coordinates two. The [driver](../experiments/cold_peak_correlation.py) checks against the direct real inverse FFT on the smallest grid and verifies moments one to four.

## Numerical decisions

Run python -m experiments.cold_peak_correlation /path/to/class with 555's build and one thread. Entries are the lower bounds on probability of losing a globally smooth map by z=1, rounded down in the fine transfer run.

| Calibration and m | 128 | 160 | 192 | 224 |
| --- | ---: | ---: | ---: | ---: |
| Rolling 16 | .93151 | .93393 | .93429 | .93433 |
| Rolling 32 | .93323 | .93703 | .93814 | .93847 |
| Vacuum 16 | .94566 | .94749 | .94777 | .94780 |
| Vacuum 32 | .94697 | .94986 | .95071 | .95095 |

The original grid test failed. Maximum changes, rounded upward to .003800 and .002892, for rolling and vacuum exceed .002. After seeing the first rolling row we registered the last two grids for both histories. Changes there are below .000326 and .000248 respectively. Neither CLASS resolution changes a decision on a given grid. Only the refined vacuum order-32 bound clears .95. Degree 16 alone remains inconclusive there. No further refinement is used.

**Judgments.** Conditional computed supporting corollary after [independent challenge](../reviews/2026-12-12-transfer/cold-peak-correlation.md). These are one-sided bounds at different fixed power calibrations. The rolling probability may also exceed .95. There is no established ordering of actual probabilities, empirical advantage or explanation of the spectra. The physical limitation at z=0 applies to both under 555. Next test which observables remain controlled after an internal mass rearrangement.
