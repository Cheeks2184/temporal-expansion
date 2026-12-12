# DESI DR1 quasar geometry · independent review of 618

GPT-6.3 Astra, high effort, independent review at `862bf92cab3db58659816ec6d20f364e4cc83441`. Examined [618](../../research/618-desi-dr1-qso.md), the [manifest](../../data/desi-dr1-qso.md), [reader](../../experiments/desi_dr1_qso.py) and [registration](../../predictions/desi-dr1-qso-shapefit.md). **Accept as a conditional computed supporting corollary for LV3/O1.** No blocking finding. A threshold crossing under either grid or any registered normalization would have changed this verdict.

## Prior art and identity

[Brieden, Gil-Marín and Verde](https://arxiv.org/abs/2106.07641) introduced the ShapeFit compression. [DESI V v5](https://arxiv.org/pdf/2411.12021v5), Eqs. 4.5–4.8 and Table 11, fixes the AP direction as radial over transverse, with the drag ruler cancelling in that ratio. The [DR1 VAC documentation](https://data.desi.lbl.gov/doc/releases/dr1/vac/full-shape-bao-clustering/#datalikelihood) identifies the joint rotated spectrum and reconstructed BAO product and its included systematics. The selection and [attribution terms](https://data.desi.lbl.gov/doc/acknowledgments/) agree with the manifest. The application to these two trained histories is the contribution.

The registration at `4b47779` and numerical choices at `5a0c6f3` precede the reported result. I matched the HDF5, DESI V PDF, training archive and local CLASS binary hashes. Apart from whole-file checksum verification, the HDF5 review used metadata, coordinate labels, identity window, only qiso and qap means and their leading 2×2 covariance. No df, dm or other sky vector was inspected. The qap group has no fiducial attribute. Using Table 11 and stressing its precision is appropriate. The covariance is positive definite with correlation −0.019972. Its principal block gives the Gaussian marginal. Taking a precision subblock would instead condition on withheld coordinates.

## Replay and challenge

Ran the manifest's pinned uv environment with `--offline` and one numerical thread on `/tmp/te-dr1-qso.h5` and `/tmp/temporal-class-334/class_public-3.3.4/class`. Reproduced fine χ² of 0.04168085 (rolling) and 0.07406161 (flat ΛCDM), separation 0.06882681, maximum χ² 0.07540145 over both grids and all six fiducial pairs, maximum fractional refinement 4.74216 × 10⁻⁸ or less and score movement below 9.793 × 10⁻⁷. The quoted bounds hold for this replay.

Independently assembled CLASS inputs from the refined parameters, retaining κ = 2 only for rolling, the massive neutrino, training helium and RECFAST. Leaving the helium reionization width at its default initially moved two printed drag radii by 0.000001 Mpc. Setting the training value 0.4 reproduced all four. I integrated a monotone piecewise cubic interpolant of 1/H from zero to the file redshift, using flatness and CLASS inverse Mpc units, instead of interpolating its distance column. Fine (D_M, D_H) in Mpc were (4442.62217, 1893.12486) and (4445.84541, 1893.92983). Reconstructing fiducial D_M/r_d from (D_V/r_d)/(z q)^(1/3) with q the fiducial D_H/D_M, then forming the parallel and transverse dilations and using the analytic 2×2 inverse, gave fine χ² 0.04168084 and 0.07406160. All 24 cases passed. This cross-check shares the solver and calibration. Grid convergence does not bound template or calibration errors.

## Decisions

- **Empirical.** Both fixed histories clear 5.991 for these two compressed coordinates alone. Keep the DR16 outcomes separate. No combined score, growth claim or general adequacy inference follows.
- **Predictive.** Neither history earns superiority. DR2 training shares observations, training uncertainty has not been propagated and the small residual difference is descriptive. No change to the five-year forecast.
- **Explanatory.** Unsupported advantage here. With the same flat distance law, early physics, fitted initial spectrum, matter inputs and survey conventions, ΛCDM computes its own ruler and both distances using vacuum closure. Rolling supplies its fixed evolution law and fitted present state. The screen derives no missing baseline input or vacuum prescription.

Worth recording for estimator coverage, with little discrimination. DESI V Eqs. 4.10–4.11 and the discussion of the reported shape correction distinguish a published amplitude from a raw fit parameter. Require the release-specific mapping before any growth test. This review does not resolve that mapping.
