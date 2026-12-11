# 487 · Do the Green shape contrasts separate the two primary fits?

**LV3/O1.** The two [486](486-unwise-shape-only.md) cuts preserve shape information. Evaluate the [registered](../predictions/unwise-shape-leverage.md) reciprocal test at fab09e2 with the nominal primary fits and the [446](446-unwise-signed-transfer.md) synchronous matter and Weyl convention. CLASS supplies both the geometry and the primordial-normalized transfer functions. Use the peak of the tabulated visibility function for the last-scattering distance. Interpolate the logarithms of the absolute powers over z and log k after checking the signs, then restore signs. Apply the [467](467-unwise-joint-source-allowance.md) kernels, transfer, pixel window, 512-node distance rules, k≤10/Mpc and marginal Green covariance at both resolutions.

With X the reference design, Y the other design, and Z the unit covariance weights of 486 annihilating X, compare ‖Z(Y−X)x‖ at common bias and count-slope coordinates x. Convexity puts the maximum at a vertex. Reversing the reference changes the statistic. Each row uses a single set of weights on both predictions.

| Reference | Bands | Central | Maximum |
|---|---:|---:|---:|
| ΛCDM | 3 | 0.011783 | 0.021463 |
| ΛCDM | 4 | 0.011788 | 0.021474 |
| κ=2 | 3 | 0.011930 | 0.021728 |
| κ=2 | 4 | 0.011937 | 0.021744 |

[All eight rows](../data/unwise-shape-leverage.csv) pass the transfer checks. Maximum fractional column change is below 9.19×10⁻⁷ on refinement and vacuum disagreement with CAMB below 0.000814. Norm changes are below 7.24×10⁻⁷. Both cuts miss the 0.5 separation screen in both directions. The [review](../reviews/2026-12-11-transfer/unwise-shape-leverage.md) recovers the projections and checks the original fixed CAMB weights, giving maxima below 0.02146. It does not repeat native transfer generation. [Driver](../experiments/unwise_shape_leverage.py)

**Judgments.** Conditional computed supporting corollary. These tests have little linear sensitivity to the difference between the fixed histories. Neither a constraint on arbitrary weights nor a bound on rolling nonlinear errors follows. Empirical adequacy and predictive comparison remain open. Both fits use the same transfer machinery and supply external tracer calibration. Neither explains its value. Retain the blind and test what fully known amplitudes could contribute.
