# 583 · Does a normalization increase survive the primary spectra?

**LV3/O1.** [Retrospective protocol 85686f6](../predictions/eboss-qso-power.md). The [quasar diagnostic](582-eboss-qso-radius.md) allows arbitrary growth increases. At fixed linear transfer multiply A_s by b². This scales σ and its derivative by b for fixed reionization history. For the optical-depth variation use b only as a nominal growth scaling, since transfer itself can change. A primary penalty above six already defeats the joint requirement. This calculation does not rescore quasar data at shifted optical depth.

Use both refined [153 coordinates](../data/induced-primary-fits.json), including fitted gain. Preserve the training helium prescription and neutrino masses. Recompute lensed TT, TE, EE including the change in lensing at fixed τ or τ+ln b. The latter preserves the leading screened amplitude A_s exp(−2τ). The likelihood calculation itself uses the spectra. BAO and supernova terms do not enter. Use [PR3 archives and terms](../data/primary-planck.json), the [primary matching build](../data/class-growth.json) and [likelihood implementation](../experiments/primary_planck.py). Run python -m experiments.eboss_qso_power /path/to/class /path/to/planck on one thread. The [driver](../experiments/eboss_qso_power.py) ends with an expected assertion failure for the fixed-τ refinement. The first run stopped after rolling, then the driver was changed to report both models before raising. The vacuum run was executed separately. The refined baselines reproduce the archived components within .00257.

| History | b | Fixed τ penalty coarse / fine | Shifted τ | Shifted penalty coarse / fine | Fine shifted Plik, TT low, EE low |
| --- | ---: | ---: | ---: | ---: | --- |
| Rolling | 1.08 | 11439.51 / 11433.43 | .13441 | 54.81 / 54.39 | −10.23, 4.68, 59.94 |
| Rolling | 1.10 | 18213.28 / 18204.42 | .15276 | 77.06 / 76.54 | −8.54, 6.75, 78.32 |
| ΛCDM | 1.08 | 11442.37 / 11435.66 | .13357 | 56.30 / 55.91 | −8.65, 4.74, 59.82 |
| ΛCDM | 1.10 | 18216.84 / 18207.35 | .15191 | 79.28 / 78.62 | −6.48, 6.83, 78.27 |

All fixed-τ moves miss the registered absolute movement tolerance of five (6.08–9.49), despite the same large penalty decision on both grids. Retain those magnitudes as unconverged. All shifted moves clear numerical controls and exceed six, and both shifted 1.10 cases also exceed the .15 training prior and the [SimAll simulation range](https://backend.orbit.dtu.dk/ws/portalfiles/portal/222143996/aa36386_19.pdf#page=12) through .14. Treat these two as diagnostics only. The low multipole polarization penalty dominates the shifted comparison. The training data already determined these points. This is not a new independent likelihood.

**Judgments.** Conditional computed supporting corollary. The two prescribed amplitude paths offer no demonstrated repair. The numerical failure prevents a full precision pass. The result does not profile the optical depth or other parameters and supplies no predictive or explanatory advantage over flat ΛCDM. [Independent review](../reviews/2026-12-12-transfer/eboss-qso-power.md)
