# Does the distance-fit improvement survive primary Planck spectra?

**D40. With DES-Dovekie’s published common magnitude calibration, the lapse fluid improves the joint PR3 primary-CMB, DESI and supernova χ² over flat ΛCDM by 7.240.** The registered decision threshold was six. Two independent starts agree within 0.056 in total score for vacuum and 0.015 for lapse. An independently implemented likelihood replay gives 7.24014371 at the saved coordinates. The Planck spectra alone favor vacuum at these joint optima by 1.248. The supernovae supply most of the joint improvement. [Registered comparison](../predictions/primary-planck.md) · [Independent decision report](../reviews/2026-12-08-primary-fit/primary-decision.md)

| Joint-fit contribution | Vacuum | Lapse | Vacuum minus lapse |
|---|---:|---:|---:|
| Plik_lite high-ℓ TTTEEE | 586.717 | 588.031 | −1.313 |
| Commander low-ℓ TT | 22.422 | 22.236 | +0.186 |
| SimAll low-ℓ EE | 396.323 | 396.444 | −0.121 |
| Shared absolute calibration prior | 0.083 | 0.102 | −0.018 |
| DESI DR2 | 12.537 | 10.791 | +1.745 |
| DES-Dovekie | 1634.922 | 1628.161 | +6.762 |
| **Total** | **2653.005** | **2645.765** | **+7.240** |

These contributions are evaluated at the joint optima. Fitting a data block on its own answers a different question. The native Planck distance prior was removed in full. The new CMB block uses lensed TT, TE and EE with one calibration prior, the native EE lookup and the release’s foreground marginalization. The corrected CLASS halo calculation uses the actual lapse history, its derived sound speed and standard adiabatic ordinary matter. The drag ruler and distances are calculated in each cosmology. The bounded early entropy result was evaluated at the previous geometry optimum and leaves arbitrary additional primordial stress open. [Instrument controls](120-primary-calibration.md) · [Scalar matching](121-primary-entropy.md) · [Halo modification](123-halo-history.md)

| Fitted coordinate | Vacuum | Lapse |
|---|---:|---:|
| h | 0.68310 | 0.66816 |
| ω_b | 0.022499 | 0.022533 |
| ω_c | 0.117887 | 0.117444 |
| ln(10¹⁰ A_s) | 3.04416 | 3.04458 |
| n_s | 0.97026 | 0.97137 |
| τ | 0.05656 | 0.05723 |
| A_Planck | 1.00072 | 1.00080 |
| (y₀, κ) | vacuum endpoint | (0.61847, 6.0) |

The upper κ boundary is active. The angular acoustic scale strongly correlates the density parameters, h and the late expansion history. High-ℓ amplitude responds approximately to A_s exp(−2τ)/A_Planck²; fields with different gains and τ can give similar primary spectra. Low EE and the gain prior enter separately. An independent-coordinate search probes these correlations. The project’s χ² threshold supplies no significance or odds for a temporal origin. [Saved coordinates, separate starts and component scores](../data/primary-fits.json) · [Joint evaluator](../experiments/primary_joint.py)

Refining the spectral grid and refitting gives a lapse gain of 7.193. Remapping by linear Weyl power gives 7.174. Those changes are smaller than the 1.240 nominal distance to six, despite the failed absolute vacuum transfer in note 122. The CPL comparison reaches χ²≈2640.96, about 12.05 below vacuum. The first two directly polished CPL runs ended about 0.14 apart, above the 0.1 target. Subsequent paired-derivative searches from the two start families give 2640.95794 and 2641.02109, a 0.06315 spread within the 0.1 tolerance. The common-magnitude CPL gain is about 12.05. [Saved search vectors](../data/primary-lowz-fits.json). These are finite numerical searches, without a proof of global optimality. [Vacuum transfer](122-primary-transfer.md) · [Numerical search](../experiments/primary_search.py) · [Exact-coordinate replay](../experiments/replay_primary_fit.py)

The primary decision is conditional on the common supernova magnitude and PR3 foreground model. The geometry-only gain falls to 0.225 with a free low-redshift magnitude. A recalibrated sky reduction and a two-intercept joint search are distinct sensitivity tests. A conventional minimally coupled scalar with matched stress also reproduces these observables. [Nearby calibration](124-lowz-calibration.md) · [Registered two-intercept primary fit](../predictions/primary-lowz.md) · [Same-sky foreground substitution](../predictions/primary-npipe.md)
