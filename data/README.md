# Observations and provenance

## Inputs used in calculations

**PTB-2021.** The committed ZIP is the original 28 October 2021 release by R. Lange, N. Huntemann, J. M. Rahm, C. Sanner, H. Shao, B. Lipphardt, Chr. Tamm, S. Weyers and E. Peik, Physikalisch-Technische Bundesanstalt, under CC BY 4.0. It includes the original metadata. The release was downloaded without changes. The project transforms its ratio table into fractional offsets, fits and a figure. The manifest identifies each column, the publisher's SHA-256, version, direct download and missing covariance. To check acquisition, run `python3 -m experiments.ptb_clock --verify-upstream`. The E3/E2 fit uses Fig. 2. A separate sampling diagnostic uses the Fig. 3 dates and statistical errors. [Manifest](ptb-2021.json) · [Deposit](https://doi.org/10.7795/720.20211028) · [License](https://creativecommons.org/licenses/by/4.0/)

**NIST-2008.** A transcription of the endpoints' published fit summary is sufficient for the separate-laboratory comparison. The manifest records ratio orientation, absolute versus fractional uncertainty, theoretical sensitivities, source page, systematic limitation and preprocessing. It contains factual values only. The dataset stays distinct from other inferences that reuse Rosenband in Lange's analysis of mass ratios. [Manifest](rosenband-2008.json) · [Original publication](https://doi.org/10.1126/science.1154622)

**GW/GRB-2017.** Abbott et al., ApJL 848 L13, published 16 October 2017. The experiment uses the reported offset between inferred gamma-ray onset and GW coalescence. The gamma rays arrived later by 1.74 ± 0.05 s. The trigger and onset times differ. Use the report's §4.1 low-redshift approximation, 26 Mpc distance (lower endpoint of a 90% GW-inferred interval) and assumed 0–10 s emission lag. Enter those summary inputs in the propagation replay. There is no joint distance/lag likelihood in this endpoint calculation. The ±0.05 s refers to timing, not to uncertainty on the assumed source lag. No detector data, figures or article files are redistributed. [Publication](https://doi.org/10.3847/2041-8213/aa920c) · [Replay](../experiments/propagation.py)

## Indexed evidence

These are bibliographic records of published observations. No raw releases, covariances or license grants for redistribution are assumed. The locators below reproduce the summary extraction. Additional fits require the underlying instrument or population likelihood.

| Record and version | Instrument-level observation | Published inference and reuse limits |
| --- | --- | --- |
| Lange extension, 2023, PRL 130, 253001 | Extended Yb E3/E2 series plus a second E3/Sr comparison | Combined secular alpha slope $1.8(2.5)\times10^{-19}$ per year reuses the 2016–2020 observations. Do not pool with PTB-2021 as independent. See supplemental secular fit. [Article and supplement](https://doi.org/10.1103/PhysRevLett.130.253001) |
| DES, White et al., arXiv v2, 20 August 2024, MNRAS 533 | Multiband flux versus observer time and redshifts for 1,504 Type Ia supernovae | Width exponent 1.003 ± 0.005 statistical ± 0.010 systematic. Flux-scatter minimization and stacked-template width fitting share data. Evolution of intrinsic widths, bandpass matching and stretch selection affect interpretation. No independent lapse parameter in this statistic. [§§4–6 and Appendix A](https://arxiv.org/abs/2406.05050v2) · [Journal DOI](https://doi.org/10.1093/mnras/stae2008) |
| Zheng et al., 12 August 2023, Nat. Commun. 14, 4886 | Differential frequency of five Sr ensembles at distinct heights | In the authors' sign convention the measured gradient is (−12.4 ± 0.7 statistical ± 2.5 systematic) × 10⁻¹⁹/cm. Weak-field prediction uses the measured height and local gravity. This probes a spatial comparison. See Fig. 3 and systematic budget. [Journal DOI](https://doi.org/10.1038/s41467-023-40629-8) |
| Nagel et al., 1 September 2015, Nat. Commun. 6, 8174 | Beat frequency of rotating, orthogonal microwave cavities | Orientation-dependent relative shift (9.2 ± 10.7) × 10⁻¹⁹ at the authors' **95%** convention. Fits constrain specific combinations of photon and matter responses. Photon-sector interpretation fixes electron-sector conventions. Use modulation analysis and Table 1 before translating a new model. [Journal DOI](https://doi.org/10.1038/ncomms9174) |

CMB, BAO and BBN are potential later tests of a specified dynamical cosmology. A parameter posterior already conditioned on a baseline cosmology cannot independently replace the underlying observations in a competing theory.

**PTB secular projection.** The [summary manifest](ptb-secular.json) records the published Table II slopes, theoretical coefficients and data columns used by the sampling diagnostic. Both slopes share the optical E3 transition. The fit projection and date-only diagnostic reuse PTB-2021 and provide no independent replication.

**SF6-2008.** The molecular-clock [manifest](sf6-2008.json) records the Fig. 3 SF6/Cs slope and its separately reported statistical and systematic errors. Only the factual summary enters the analysis. Its comparison with PTB assumes constant rates over noncontemporaneous observing periods. No joint covariance or distribution for the uncontrolled systematic is supplied. [Shelkovnikov et al.](https://doi.org/10.1103/PhysRevLett.100.150801)

**Blondin-2008.** The [machine-readable transcription](blondin-2008.json) contains the 13 high-redshift rate estimates in Table 3, the input PDF SHA-256 and extraction instructions. The observations are multi-epoch spectra. Rates are inferred from comparison with nearby spectral templates. The 22 low-redshift comparison rows remain outside this fit. The authors give marginal rate uncertainties. Shared template and redshift errors have no published joint covariance in the table. Replay with `python3 -m experiments.supernova_aging`. [Original publication](https://doi.org/10.1086/589568)

**ESPRESSO right region.** The [Fe II manifest](espresso-feii.json) records the pinned fit inputs, hashes, selection, Fig. 10 vector-bar extraction and atomic theory ranges. Six marginal statistical errors weight a design calculation. No joint profile covariance was reconstructed.

**Yukawa limiting speeds.** The [model replay](../experiments/yukawa.py) uses Eqs. 18 and 48 of Anber & Donoghue, arXiv:1102.0789v2 (PDF SHA-256 `46b33eb09d810174b2e54c71e39970be96b9acfa7f1cf92bb345d4557d8ed67d`). The scale ratios, coupling and small boundary splits are illustrative, with no observational input. Only derived equations and project code are redistributed. [Primary source](https://arxiv.org/pdf/1102.0789v2)

**GW170817 host distance.** The [SBF and timing manifest](ngc4993.json) records the preferred F110W distance, its two error components, heliocentric host spectroscopy and timing source. Stellar luminosity calibration and source lag enter independently. The waveform amplitude distance is unused in this test. The 2025 TRGB recalibration reuses the same imaging and also places the host at about 41 Mpc. [Jensen et al., §3.5](https://arxiv.org/abs/2502.15935v2)

**Dust timing calculation.** The [same host manifest](ngc4993.json) includes Hjorth et al.'s model-corrected cosmological redshift and uncertainty. The [dust replay](../experiments/disformal_dust.py) uses its central value for an explicit epoch-transfer scenario. It adds no independent observational sample.

**UVES blue iron.** The [manifest](uves-fe1611.json) identifies the v0.2-alpha release, Git blob, FITS coordinate mapping and individual SHA-256 digests. The [2,232-byte subset](uves-fe1611.bin) concatenates three verbatim big-endian FITS slices from Kotuš, Murphy & Carswell, licensed CC BY 4.0. Each block can be independently retrieved using the inclusive HTTP byte range in the manifest and checked before concatenation in flux, error, status order. The combined spectrum differs from the four sub-spectra used in the published fit. No interpixel covariance or continuum model was added. [Deposit](https://doi.org/10.5281/zenodo.51715) · [License](https://creativecommons.org/licenses/by/4.0/)

**UVES 1611 epoch spectra.** The [CSV](uves-1611-epochs.csv) retains native centers, marginal errors, normalized flux, status and contributor counts in the fit window plus one neighbor on each side, converted from FITS binary64 to decimal text. The [manifest](uves-1611-epochs.json) pins the release, each complete FITS hash, array indices, bin spacing and subset hash. Table 2 and the archived fit supply the Gaussian widths. Only 327 in-window rows enter the benchmark. Authored by Kotuš, Murphy & Carswell, adapted under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Deposit](https://doi.org/10.5281/zenodo.51715)

**Local dust characteristics.** The particle action and independent principal tensor are Eqs. (4) and (7) of Koivisto, Mota & Zumalacárregui, arXiv:1205.3167v2. PDF SHA-256 `626c35857c431b0664dbaf659b2c9432f71af8273b5510dc01efb45d2ef6493c`. Only the project derivation is redistributed. No observational timing enters the three-speed theorem. [Primary source](https://arxiv.org/pdf/1205.3167v2)

**Proton clocks.** The [manifest](proton-clocks.json) records Fischer's H/Cs and Kobayashi's KRb/Cs secular slopes and the two published H₂⁺ spin-averaged frequencies for the same line, with primary-source hashes. These are factual transcriptions. The published fits supply measurements and error components. The PTB-corrected projections and epoch requirements are project calculations. Source PDFs and scan data are not redistributed.

**Stored-ion clocks.** The [manifest](lithium-beam.json) records the ESR frequency pair, the historical and updated primitive calibrations, checksums and original sources, and the separate TSR two-velocity geometric means. Only factual numerical summaries and project calculations are redistributed. Each optical anchor contributes to both rest frequencies. The ESR calibration scenarios share the same forty spectra.

**Winding clocks.** The [analytic and numerical examples](../research/18-winding-clocks.md) contain no observational input. The lapse and return-map calculations use dimensionless scale factors, specified comoving lengths and a calibrated observer's proper time. The replay sets c and the reference time to one. Primary references include Harris arXiv:1412.7742v3, Bansal et al. arXiv:gr-qc/0503070v1, Meusburger arXiv:0811.4155v2 and Jarczyk et al. DOI 10.4064/ap-60-2-119-135. Only project equations and code are redistributed.

**Acceleration stability.** The [counterexample](../research/19-winding-stability.md) specifies the full metric family, local calibration, stress reconstruction and norms. The figure plots analytic upper bounds and one exact acceleration difference. No survey selection or cosmological parameter fit enters.

**Bounded variation of deceleration.** The [return-interval replay](../experiments/return_interval.py) uses a specified example and hypothetical joint measurement errors. It splits numerical quadrature at a physical clipping point and inverts each monotone envelope. No source redshift, cosmological fit or empirical equation-of-state constraint is input.

**Positive-pressure characteristics.** The [fluid example](../experiments/fluid_cones.py) specifies a fixed equation of state in units with coupling $D=-1$. The scalar principal tensor can be compared with §IV.A of Zumalacárregui et al., arXiv:1210.8016v2 (PDF SHA-256 `eb1444c8c53dbf5303b0dd85108cde55d5595ac610bfdb2f6818ea336d6d0b08`). Gleyzes et al., arXiv:1504.05481v1, Appendix B, treat the coupled matter modes in a broader class (PDF SHA-256 `14cd56cc30e69206d13a933559a1c155ed83ebcc736e4ed1a85712eb173ba971`). Only original derivations and replay code are redistributed. No observational sample enters.

**Rotating resonators.** The [measurement manifest](rotating-cavities.json) pins the original Berlin/Perth site fit summaries, response multipliers, units and source PDF digests, plus an independent later sapphire campaign. The 2007 combined table and earlier analysis of the same Perth beats are excluded from the inputs. Only factual summaries and project calculations are redistributed.

**Calcium projection.** The [manifest](calcium-anisotropy.json) records the isolated 2014 ion measurement, the published row-selection inputs, four reported loadings and the reordered marginal correlation block from Herrmann's complete Berlin regression. Each PDF is pinned by SHA-256. The original [cavity inputs](rotating-cavities.json) enter only through their separate site estimates. No raw spectroscopy, PDF or figure is redistributed.

**Joint return calibration.** The [circumference replay](../experiments/calibrated_circumference.py) solves the duration condition independently at each endpoint and verifies the circumference by quadrature. Inputs are theoretical, with the emission Hubble scale normalized out. No astronomical path, prior fit or measured uncertainty enters.

**Lattice beat clock.** The [carrier replay](../experiments/lattice_beat.py) uses synthetic rest gaps, one specified acoustic scale and exact lower-branch velocities. Primary background PDF SHA-256 values are arXiv:1612.06870v2 (`f3e4bcde6a59a57d02581002b7bcd8fbb6376295688adce3c010589e353fba90`), arXiv:gr-qc/0510125v2 (`f61b00b5b752d15fe4baff557271760dcd62e7e849ac166579ce8b888b512b09`), arXiv:1809.01517v3 (`53234faf5b9b0041f134b7d6929de1d5343d9bf140b0924d05e35bf099a4c7ec`). Only project calculations are redistributed. No measured beat or lattice spacing is input.

**Boulder optical ratios.** The [manifest](boulder-ratios.json) includes the dated campaign estimates, absolute printed uncertainties, atomic sensitivities and source hashes. The early covariance comes from the BIPM input file for the same measurements, the later one from the collaboration posterior. No adjusted frequency recommendations or raw time series enter.

**External Sr comparisons.** [Inputs and document hashes](external-clock-ratios.json) use the printed ratio and absolute standard uncertainty from Dawel v2 Eq. 2 and Hou v2 Eq. 1. They enter as separate metrology estimates at distinct dates. The PDFs remain upstream.

**Pressureful history.** The [symbolic certificate](../experiments/pressure_certificate.py) uses exact integer coefficients, with no sampled grid or new astronomical data. Its observational transfer reuses the [NGC 4993 manifest](ngc4993.json).

**Past material boundary.** The [numerical control](../experiments/material_past.py) uses an exact theoretical Bianchi I family. In units k=M=B=1 it checks the isotropic limit and both signs of a radiation shear. Primary regularity papers arXiv:1803.07085v2 and arXiv:2305.01676v2 have PDF SHA-256 hashes 5cc2ca609c78107f95c3633c34555a2b5433c298eff018413ecb1e699b02c84c and d833a3855d2581817e4e80756b65273c24679ec25064f9bfce7a34daee657efd. No measured past boundary enters.

**Finite packet readout.** The [calculation](../experiments/packet_clock.py) uses synthetic rest gaps, one spatial bandwidth, a finite grid of site crossings and a prescribed phase-error bound. It evaluates deterministic enclosures for all spectral densities meeting the stated preparation assumptions.

**Tidal response.** [Table V transcription](wuhan-tide.json) and PDF hashes retain the reported regression errors separately from the absolute ratio. The optional figure replay reads two original vector pages from the v2 source archive, with SHA-256 d088e94a0d47e6e898b3ff99f491e3c8f1d82af70fa4c60beb1b39a69ab3a0b7 and 2a28a60a43d6662414777704180160a40cf312c662abe6e076da77fbce679fc4. No plotted observations or restricted tide-model grids are redistributed.

**Shear threshold.** The [oblique-ray replay](../experiments/shear_chart.py) integrates the exact directional scale factors for two synthetic equations of state. Its small-scale mixed coefficient has an independent leading-order check. The Bianchi I prior-art PDF arXiv:2105.05642v2 has SHA-256 ffc3f852d591293f9fdfaaf1f1b33a96d93dbbb333ae1ff7cf2b4437d392180e. No raw data enter.

**European tides.** The [manifest](european-tide.json) attributes the validity mask to Pizzocaro et al., Zenodo v1, CC BY 4.0 and gives daily-file and mask hashes. The [Stahl v1 source](https://arxiv.org/src/2610.39635v1) has 4,530,795 bytes and SHA-256 cf262ff311b167210bcda8de14cb6314d1e44197e0695c3a372599cee2e1a41b. It includes raster figures and a placeholder for the PTB data DOI. Only the printed amplitude summaries are from that paper.

**Charged shear.** The [unsquared-root replay](../experiments/charged_shear.py) uses synthetic positive and negative orientation-adjusted charges at three fixed pressures. Bisection on the outer branch and differentiation of the exact constraint give a check independent of the asymptotic expansion. The primary curvature criterion and hash are in the preceding shear-threshold entry.

**Stationary ring.** The [numerical replay](../experiments/stationary_ring.py) uses synthetic lapse and optical densities and an independent finite difference for curvature. Harris arXiv:1412.7742v3 PDF SHA-256 cfd5303e1ae872b841e127f3539649f75a45de87a6f04e9ff53542d87b0c9618.

**Chain precursors.** The [rational replay](../experiments/chain_precursor.py) uses a synthetic threshold A/10⁶, no measurement archive, and exact odd/even partial sums. The Lean package uses its existing pinned compiler and no new dependencies.

**Released European ratios.** The [433 bin means](npl-ptb-bin-means.txt) are a CC BY 4.0 derivative of Pizzocaro et al. The [manifest](european-tide.json) records source members, units and SHA-256. Run the harmonic experiment with `--verify-zip PATH` to replay extraction.

**Near-critical pressure.** The [conservation replay](../experiments/critical_density.py) uses synthetic high-density equations of state and an independently integrated density law. No observational fit enters D17. The Bianchi I curvature reference is the pinned v2 source in the shear-threshold entry.

**Exact UTC phases.** The [projected ratios by date](npl-ptb-repeat-scores.json) are additive contributions for the full-sample equal-second fit, derived under CC BY 4.0 from Pizzocaro et al. Verify with `python3 -m experiments.repeated_phase --verify-zip PATH`. [Manifest](european-tide.json)

**Reciprocal lattice detector.** The [rational enclosure](../experiments/resonant_detector.py) uses a synthetic finite-energy release, fixed dimensionless horizon and bounded length-gauge error. Prior art for the mass-in-mass dynamics is [Huang and Sun](https://doi.org/10.1088/1367-2630/11/1/013003).

**Ring precision.** [Periodic witness pairs](../experiments/ring_precision.py) use a synthetic 2π-second optical period and normalized derivative budgets. No observation is fitted.

**Extremal reference clock.** The [synthetic replay](../experiments/extremal_clock.py) evaluates the periodic shared-label constructions at a 2π-second period and three predetermined budgets. The derivative bounds follow from the written argument. No observational data enter.

**Exceptional material rays.** The [dimensionless replay](../experiments/exceptional_ray.py) uses the synthetic oscillatory law of D17 with zero charge, ε=0.3 and shear eigenvalues ±0.7,0. Its finite quadrature checks the analytic coefficients. No observed density or tidal data enter.

**Local energy measurements.** The [energy replay](../experiments/lattice_energy.py) uses synthetic dimensionless initial conditions, index-space integer recurrences and rational time integrals. Absolute thresholds are design choices. No observed heat data enter.

**Annual solar transfer.** The [source manifest](annual-clocks.json) records the phase, period, signed potential coefficients, reported errors and overlapping PTB update. The two [PTB tables](ptb-2021.json) are used under CC BY 4.0. External reductions are factual published summaries with no redistribution of article figures or tables.

**SN1987A dispersion.** The [1987 Kamiokande and inverse-beta records](sn1987a-kamiokande.json) retain separate lepton readings and inferred incident energies. Source versions, rights, column units and archival hashes accompany the event list. Event 6 is retained for audit and excluded by the published hit cut.

**IMB clock comparison.** The [two-version manifest](sn1987a-imb.json) gives event triggers, time tags, assumed-IBD energies and uncertainties with original table references. The older reconstructed values use the same hash-identified Fermilab paper as Kamiokande. Bratton Table I is separately reproduced by collaboration author Svoboda on slide 20 (29,067,131-byte PDF, SHA-256 00680494ba9718036f6a5ae9c333665a705753f6faac8c70f7a6ab015c709c6a). Only factual numbers are retained.

**Kinetic scalar cones.** The [vacuum and convex-action replay](../experiments/kinetic_cones.py) uses normalized synthetic kinetic densities. The matched vacuum and varying-action family are analytical controls; no population or clock measurements enter.

**Two variable-cone paths.** The [dimensionless path replay](../experiments/two_cone_paths.py) fixes two synthetic emission scale factors and approaches the exact bounds at three constant negative decelerations. No observed event is assigned either scale factor.

**Unequal reception epochs.** The [calculation](../experiments/unequal_epochs.py) uses synthetic scale-factor intervals. The [candidate audit](../research/50-unequal-receptions.md) cites the individual GCN circulars and dated primary papers for the reported trigger times, redshifts, follow-up photometry and search coverage. Only factual summaries are reproduced. Neither candidate is used as a fitted observation.

**Caged lattice.** The [exact hopping check](../experiments/rhombic_cage.py) uses a synthetic half-flux rhombic Hamiltonian and an illustrative 1/20 bond imbalance. The published photonic images are qualitative prior evidence for the mechanism and are not used to set numerical thresholds.

**Restricted lattice readout.** The [synthetic controls](../experiments/hidden_channel.py) use exact integer hopping coefficients, an illustrative detector imbalance of 1/1000 and cell sizes 1, 2, 3 and 5. No photonic intensity data enter the calculation.

**Joint path geometry.** The [three-window replay](../experiments/joint_paths.py) uses exact rational scale-factor endpoints, computes the rational discrepancy and verifies the limiting bin integrals numerically. The [figure](../research/joint-paths.png) uses synthetic endpoints.

**PTB orbit sampling.** The [JPL range manifest](ptb-solar-ranges.json) retains the eleven original RG numbers in au, query settings, returned solution version, UTC conversion, full-response digest and data-use terms. Public-domain JPL planetary ephemerides are attributed to NASA/JPL Solar System Dynamics. The separate PTB release is CC BY 4.0.

The [seasonal calibration](../experiments/seasonal_slope.py) reuses only the eleven DE441 ranges and campaign dates. Its example coupling and error budgets are design parameters.

The [competing-clock replay](../experiments/competing_clocks.py) uses two synthetic metrics and regular finite station grids. No astronomical clock location or station calibration is assumed.

**Driven-front controls.** The [exact pulse replay](../experiments/driven_front.py) uses synthetic rational rotations on the infinite line. No observed site populations or device timing enter B14.

**Xiao-2020.** Published momentum-space spin contrast, Fig. 5(c), four periods and ten noisy realizations. The ±10% refers to applied mixing angles. The approximate blue bar at m=4 is a visual reading, with no digitized event list or inferred uncertainty distribution. The file [arXiv v1 PDF](https://arxiv.org/pdf/2009.09643v1) has SHA-256 35f879c2e785f8df60f6388527fedb596aa8d0cfdfc9bb50a65f114c777df5f7. Factual settings only are reproduced. No publication artwork is redistributed. [Journal version](https://doi.org/10.1140/epjd/e2020-10019-6)

**Winding precision.** The [two-length calculation](../experiments/winding_precision.py) uses a synthetic golden-ratio length pair and calibrated coasting reference. The printed tolerances are uniform analytic bounds. No identified cosmological winding or observed uncertainty is used.

**Mukherjee-2018.** Sebabrata Mukherjee, Heriot-Watt University, 2017–2018 measurements, Sept 2018 release. The dataset record marks this file CC BY. The [losslessly compressed table](mukherjee-fig1.txt.gz) preserves all 2,452,080 original bytes upon decompression, SHA-256 bd85bf3cb7a357891f60d57640b37d0088da363812e867012473d666c24282d0. Original filename Fig1e_i_41873760_870nm.txt. The [project reduction](../experiments/waveguide_counts.py) ranks baseline-subtracted counts over specified codes and interprets the pixel registration retrospectively. Per-pixel pass and throughput calibrations are absent from this table. [Release and license](https://researchportal.hw.ac.uk/en/datasets/data-supporting-state-recycling-and-time-resolved-imaging-in-topo/) · [Original file](https://pure.hw.ac.uk/ws/files/23157652/Fig1e_i_41873760_870nm.txt)

**B0218+357 repeats.** The [summary manifest](b0218-delays.json) records the two delay magnitudes, one-standard-error conventions, pinned paper versions and PDF checksums. Only factual values are reproduced. The old and new radio fits share observations. The 2012–13 LAT and 1996–97 VLA series are separate campaigns with no published joint covariance. [Cheung et al.](https://doi.org/10.1088/2041-8205/782/2/L14) · [Biggs and Browne](https://doi.org/10.1093/mnras/sty565)

**Seasonal contrast comparison.** The [coverage replay](../experiments/seasonal_contrasts.py) uses the previously indexed PTB ZIP and DE441 point-date ranges. The slope limit 10⁻²⁰/day is a hypothetical residual laboratory calibration. No new covariance or exposure series was released for this calculation.

**Spingola-2016.** The [22 GHz table](b0218-vlba.json) transcribes the dates, both resolved flux densities and both quoted errors in mJy for all sixteen Table 1 epochs. The v1 source tar and original member digests are recorded; no article files or artwork are redistributed. The experiment treats dates as point samples. The paper reports absolute flux calibration uncertainty but no paired differential covariance. [Primary paper and table](https://doi.org/10.1093/mnras/stw136) · [Pinned source](https://arxiv.org/src/1601.03591v1)

The [complete delay-set replay](../experiments/lens_delay_set.py) uses the same sixteen published VLBA point pairs and no additional observational inputs. Its rational boundary witnesses are project-derived.

**Finite-slab clock control.** The [legal-word and bump replay](../experiments/winding_slab.py) uses synthetic lengths 1 and √2 and synthetic log-time coverage. No astronomical winding sample is input.

**Finite-cadence winding returns.** The [staggered-grid replay](../experiments/winding_cadence.py) uses synthetic lengths, launch times, anchors and smoothness priors. All inputs are generated locally.

**BC214 observation times and light curve.** The [manifest](bc214-products.json) records the primary vector member, chart registration, sixteen plotted values and cap sizes, query and SHA-256 of the [target-window CSV](bc214-target-windows.csv). The UTC envelopes cover target records in nineteen K-band files for sixteen sessions. Only factual metadata and coordinates are included. [Primary paper](https://doi.org/10.1093/mnras/stw136) · [NRAO documentation](https://science.nrao.edu/facilities/vla/archive/scripted-access-to-the-nrao-archive)

**Autonomous detector control.** The [spin and compact-pulse replay](../experiments/positive_click.py) uses synthetic probabilities and mean energies. No detector counts enter this calculation.

**PTB E3/Sr exposure series (2021).** [Dörscher, Huntemann, Schwarz, Lange, Benkler, Lipphardt, Sterr, Peik and Lisdat](https://doi.org/10.7795/720.20210126), PTB, 28 January 2021. The [4,998-byte original member](ptb-e3-sr.tsv.gz) is reproduced unchanged in a lossless gzip container under [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/). The [manifest](ptb-e3-sr.json) records checksums and the complete ZIP provenance. The 94-row selection and singular-value calculations are project inferences.

**E3/Sr orbital template.** The [solar manifest](e3-sr-solar-ranges.json) records kernel provenance, the separate Horizons DE441 check and all queried center ranges. The [compressed four-day blocks](e3-sr-range-blocks.json.gz) contain the project-derived squared heliocentric range coefficients from DE440s. No satellite navigation or local laboratory redshift measurement enters this model.

**Coordinated winding pulses.** The [146-pulse synthetic control](../experiments/coordinated_returns.py) generates two known dimensionless path lengths, coasting launch dates and alternative histories offline. No sky measurements enter the schedule.

**Local current receiver.** The [offline calculation](../experiments/local_current.py) uses synthetic compact tent profiles, analytic mean-energy normalization, and independent Fourier quadrature. Its probabilities are ideal predictions.

**Herald-conditioned photon counts and scope traces.** Thiele and Lamberty, [Zenodo release](https://doi.org/10.5281/zenodo.15148487), 4 April 2025, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [manifest](thiele-gate.json) identifies all inputs. The [derived subset](thiele-gate-subset.json.gz) retains the central count windows and half-sample sums of one duplicated waveform collection. Axis interpretation, selection and aggregation are project work.

**Spectral uniqueness control.** The [spectral cutoff calculation](../experiments/spectral_cutoff.py) uses analytic Fourier coefficients of a synthetic compact waveform and Parseval normalization. It requires no external files.

**Eccentric Galileo clock design.** The [derived orbital columns](galileo-clock-rank.json) identify the compressed and decompressed CODE daily orbit, spacecraft, frame, epochs and differencing order. [CODE product series](https://doi.org/10.7892/boris.75882.1) · [IGS MGEX public-use statement](https://igs.org/mgex/). The replay uses no clock estimates.

**Common Galileo arc, 2016.** Derived from ESA geodetic data (GREAT repro3 orbit and Earth orientation) and CODE MGEX. The [source manifest and derived features](galileo-common-orbits.json) give product identifiers, checksums, units and array order. [ESA data terms](https://gssc.esa.int/tou1/) · [CODE dataset](https://doi.org/10.48620/97775).

**Controlled aluminum clocks.** The [record of Fig. 2 coordinates and Fig. 3 height comparison](chou-clock-controls.json) pins the NIST-hosted original and extracted image. Only project-derived graphical coordinates and published numerical facts are included. [Chou et al.](https://doi.org/10.1126/science.1192720)

**Strontium RF shifts.** The [two original files and optical source manifest](lindvall/README.md) distinguish the 24 frequency comparisons, seven associated fits and the independent PTB optical calibration.

**Finite-time continuation.** The [dimensionless continuation replay](../experiments/continuation.py) uses no observational data. Its inputs are explicit synthetic bounds on energy, time and probability.

**Designed redshift returns.** The [translated-word experiment](../experiments/coordinated_frequency.py) generates its own nonlinear calibration-preserving history and solves each return to check the finite difference. The inputs are synthetic.

**Marginal tail bound.** The [cutoff and continuation replay](../experiments/marginal_continuation.py) uses only specified dimensionless moment and accuracy inputs. The finite ceilings are calculated guarantees.

**Local marginal-tail receiver.** The [spatial integral bounds](../experiments/local_tail.py) use a synthetic coherent pulse and a fixed triangular smear. No photon counts are inputs.

**Calcium thermal comparisons.** The [manifest and graphical coordinates](calcium-thermal.json) pin both author manuscripts, signed clock budgets, the shared cold reference and all 39 graphical bars. The two clock differences have opposite sign conventions.

**Exponential-budget receiver.** The [rectangle-edge quadrature](../experiments/exponential_receiver.py) uses specified synthetic times and precision. A finite sampled frequency maximum checks the estimated decay. The uniform bound follows from the proof.

**Anchor-free return experiment.** The [clock offset and ripple replay](../experiments/unanchored_returns.py) uses prescribed synthetic path lengths, unit reference time and a bounded conformal-rate derivative.

**DES reference clocks.** [Release manifest and sufficient statistics](des-widths.json) pin twelve width and flux-scatter products at the analysis commit. Download those named files into one directory and run python3 -m experiments.des_widths --verify-dir DIR to reconstruct all recorded aggregates.

**DES epoch width fits.** The [three input hashes and attribution](des-epoch-width.json) cover the legacy survey photometry, metadata and the analysis roster. The [i subset](des-1303317-i.json.gz) and [g subset](des-1282736-g.json.gz) retain project-normalized reference flux and phase, and target flux, phase and error. See the manifest for upstream credit and CC BY 4.0 terms.

**DES passband mixing.** Both compressed epoch records now retain the contributing event, observer band, heliocentric redshift and observer-frame phase for each reference point. The [epoch manifest](des-epoch-width.json) records the 30 archived trial values used for the single-stack reproduction check.

**Untimed finite return schedule.** The [paired word check](../experiments/unanchored_schedule.py) uses an explicit nonlinear conformal history and solves each true edge as a diagnostic. Receptions do not enter the proposed data vector.

**Rolling-potential backgrounds.** The [dimensionless replay](../experiments/potential_cones.py) evaluates specified initial data derived in [note 90](../research/90-rolling-potential.md). It uses the existing fluid characteristic implementation. No sky data, fitted parameters or external downloads enter this calculation.

**Logarithmic potential slope.** The [bracket calculation](../experiments/log_slope_gap.py) evaluates necessary and example-based thresholds for the dimensionless initial data in [note 91](../research/91-log-slope-gap.md), with no external input.

**DES event holdout.** The [replay](../experiments/des_held_out.py) consumes only the i reference subset above, SHA-256 `62988d22605f7686b3af6345cd566e4e2a5af58abbe2cf4e7ff24525964a13c4`. Fold assignments use the recorded event IDs. No new survey release or independent photometry enters this comparison.

**Strontium thermal contrast.** [Measurement manifest](sr-thermal-contrast.json) gives six project-extracted vector bars from Steinel et al., with axis calibration and SHA-256 of the final CC BY 4.0 PDF. Ten project-derived rows pair the measured Sr/SI monthly column in the Lindvall et al. CC BY 4.0 release with the nominal E1 shifts and published Sr statistical errors. The sources and the checksum of each input are recorded. The paper gives a covariance prescription but the complete numeric matrix was unavailable. [Steinel et al.](https://doi.org/10.1103/PhysRevLett.131.083002) · [Lindvall et al. release](https://doi.org/10.5281/zenodo.17070662)

**GW170817 common-cone reception.** The [sharp lag calculation](../research/98-common-cone-flight.md) reuses only the [NGC 4993 manifest](ngc4993.json). The burst and HST endpoint ceilings represent different transfers of the same data.

**DESI DR2 radial distances.** Two released distance estimates and their marginal covariance enter the registered R2 contrast. The manifest identifies the upstream revision, hashes, rows, units and license. [Manifest](desi-dr2-radial.json) · [Analysis](../research/99-desi-expansion.md)

**Local gravity and cosmic-ray bounds.** [Note 102](../research/102-local-disformal.md) uses the published lunar-ranging drift and the original Galactic cosmic-ray bound as separate conditional estimates. No raw tracking, ray-event data or joint likelihood is used. [Note 101](../research/101-lapse-fluid.md) reuses the DESI ratio retrospectively.

**DESI DR2 and DES-Dovekie.** [Full BAO shape comparison](../research/103-mixed-bao.md) uses both original DESI likelihood tables, reproduced in this repository with DESI attribution and the terms in the [manifest](desi-dr2-radial.json). The [joint comparison](../research/104-mixed-distances.md) uses the packed precision for 1,820 supernovae. [Acquisition manifest](des-dovekie.json). The calibrated distance vector and the project’s earlier stretch analysis share DES observations. They never enter a common likelihood.

**Planck 2018 distance priors.** [Numerical manifest](planck-distance.json) identifies the primary compression paper, the SHA-256 of its v1 PDF, the three correlated coordinates, asymmetrical-error treatment and the separate Appendix rounding check. The archive contains no Planck maps. [Matched replay and failed transfer](../research/105-calibrated-distances.md)

**Native Planck distances.** ESA/Planck and the Planck Collaboration, PR3 baseline TT,TE,EE+lowE, from NASA/IPAC IRSA. The [manifest](planck-native.json) pins the 65,362,284-byte ZIP, selected members, weighted moments and split-chain controls. No raw chains are redistributed. [Exact thermodynamic replay](../research/106-native-planck.md)

**Timescape comparison.** Reuses the full DESI DR2 covariance. [Note 107](../research/107-timescape-tracker.md) uses the primary Wiltshire PDF (SHA-256 e37321e9d6021c6f5eb6bc5084ad331f4fca9dc0bc426097d1c5ce5ce7b2a8aa), the December certXiv PDF (8c06e1f93f2f4f2e363672590539b47375f710897ac7c1f9391d29291e086688) and the prior public script at fb3a4da (4862c2cf9c4f2deed71e9306445adf6ee270300a68b49eb62f7c7b4ffe450f12). Only factual results and the project implementation are redistributed.

**Everpresent Λ.** Romain Simon's versioned reproduction archive supplies a discrete expansion history and an ensemble summary. The [manifest](everpresent-ensemble.json) distinguishes these numerical references from the project’s unselected draws and the DESI Collaboration’s measured distance vector.

**Planck PR3 primary spectra.** The [three externally cached native archives](primary-planck.json) provide foreground-marginalized joint high-ℓ TTTEEE, Commander TT and SimAll EE. Only the version, checksums and project calculation are stored here.

**Determinant tension.** The [apparatus and cosmology manifest](determinant-tension.json) transcribes the applied fields in two independent laboratories and the published flat ΛCDM central parameters. The stress settings and cosmological upper envelope are project choices. External fields, gaps and voltage are distinct from molecular effective fields, EDMs and polarizabilities. No joint likelihood is used. [Decision and field coverage](../research/142-one-tension.md)

**PR4 CamSpec.** The [release and cache manifest](../reviews/2026-12-08-primary-fit/npipe-foreground-profile.md) records the archive, fixture, reference spectra and derived inverse hashes, likelihood version, nuisance settings and native scores. Raw collaboration products are obtained from the linked upstream release. The project distributes its calculations.

**PR4 temperature contrast.** The [release manifest and numerical outputs](pr4-temperature-null.json) record the two registered diagnostics and the foreground parameters at three project search points. Raw spectra and covariance remain in the external release. The replay verifies all three extracted members against the pinned archive before forming the projected covariance.

**PR4 precision.** The [physical-coordinate controls](pr4-precision.json) record all six likelihood blocks with identical nuisance settings at neighboring vacuum points, together with grouped spectrum-precision runs. These are numerical solver tests on the same release, selected retrospectively from a nonfinal optimization point.

**PR4 fit coordinates.** The [joint search checkpoint](pr4-joint-fits.json) records the lead and independent vacuum, lapse and CPL search endpoints, physical-h replays, and refined and denser-sampling controls. The search uses CamSpec plus the two low-multipole PR3 likelihoods and the original distance data. Replaying a rounded physical h can move the nominal score away from its acoustic-chart value. The refined entries include both coordinates. The independent-start and transfer criteria govern D40.

**ACT primary spectra.** The [derived scores and evidence manifest](act-primary-transfer.json) covers the measured ACT DR6.02 v1.0 CMB-only bandpowers, foreground-marginalized covariance and windows for TT, TE and EE. The independent [release and license audit](../reviews/2026-12-08-primary-fit/act-primary-transfer.md) distinguishes the upstream simulation from the 286,990-byte measured archive. Only checksums and derived scores are distributed here.

**Fixed-shape primary fit.** The [κ=2 search archive](induced-primary-fits.json) distinguishes the fitted points from their physical-coordinate replays. The nominal and refined starts, fixed-coordinate transfer, vacuum controls and independent refit are retained separately. The observational products, normalization and calibration conventions are identical to the PR3 common-magnitude fit.

**D40 Pantheon+ event transfer.** The [pre-score mask](pantheon-membership.json) pins 31 upstream inputs by URL, size, SHA-256 and Git blob, with original target row indices and the source of each exclusion. To replay the [identity audit](../experiments/pantheon_membership.py), save its `source_files` JSON object as `sources.json` beside the named inputs. The helper regenerates the two TSV crosswalks and their manifest hashes. The original DES-SN5YR archive credits Sánchez et al. and the DES collaboration under CC BY 4.0. The reviewed Pantheon+, Hoyt and Dovekie releases had no identified data-specific license. Only the derived membership and source metadata are stored here. [Release audit](../reviews/2026-12-08-primary-fit/pantheon-events.md) · [Calibrator hosts and independent mask review](../reviews/2026-12-09-transfer/membership.md)

**D40 fixed-cosmology scores.** The [score archive](pantheon-transfer.json) stores the target and training fingerprints, magnitude intercept, profiled Q and scatter in each model on both magnitude tables, all pairwise gains and the projected lapse–vacuum separation. [Uncertainty, decision and replay command](../research/154-pantheon-transfer.md)

**Hydrogen binding.** The [frequency manifest](hydrogen-tension.json) records the hydrogen 1S–2S centroid, its uncertainty, the primary PDF fingerprint and redistribution scope. The [energy calculation](../experiments/hydrogen_tension.py) uses the earlier electromagnetic normalization and the registered cosmological ceiling.

**Single-telescope supernova sample.** The [Foundation overlap manifest](ps1-single-system-overlap.json) pins the 180-object parent fit table and the two DES-Dovekie inputs for the [registered metadata comparison](../predictions/ps1-single-system-overlap.md). Use event identifiers and peak dates only. The original fit tables remain with their authors. Run the [membership replay](../experiments/ps1_single_system_overlap.py) with the local Foundation FITRES path followed by the directory containing the two pinned DES files.

**Relaxed-cluster transfer.** The [source manifest](restricted-cluster-inputs.json) pins the native Mantz et al. catalog, X-ray profiles, shear and redshift samples, code and priors. Run the [geometry replay](../experiments/restricted_cluster_geometry.py) with the pinned upstream data/fgas.dat as its sole argument. The first calculation uses the 44 identifiers and redshifts; the shared lensing calibration is needed for a score. [Geometry result](../research/297-cluster-shell-geometry.md)

**Reyes lensing–velocity summary.** The [measurement and definitions](../research/402-lensing-velocity-comparison.md) identify the 2010 journal statistic, effective redshift, scales, preprint precision, calibration uncertainty and overlap limitations. The [replay](../experiments/restricted_eg.py) uses one dimensionless summary and the rounded distance-fit coordinates.

**KiDS covariance-weighted fiducial.** The [theory table](kids-finite-band-vectors.txt) contains all 75 ordered bin-pair/mode entries at three physical cutoffs. [Note 414](../research/414-kids-finite-band-vector.md) specifies the source release, covariance, code, cosmology, internal transfer maximum and quadratures. The table contains project-generated shear predictions.

**KiDS split-band design.** The [six cumulative spectra projections](kids-split-band-vectors.txt) contain project-generated E-mode predictions at 0.3, √0.3, 1, √5, 5 and 10/Mpc. [Note 424](../research/424-kids-split-band-design.md) identifies the input releases, versions, constraints, refinements and replay. The archive supplies the covariance under the original survey terms.

**Bulk-velocity covariance.** The [registered velocity design](../predictions/velocity-covariance-reach.md) uses the nominal entries of the project [primary fit file](induced-primary-fits.json), with the note 429 thermal prescription and CLASS build. Its [two-grid output and units](../research/436-velocity-covariance-reach.md) use theory transfers only.

**Full clock Hessian insertion.** [Note 437](../research/437-combined-clock-radiation.md) records the two-fluid synthetic inputs, six signed derivatives, original pole check and comparison with zero coupling. No survey files enter this calculation.

**Compensated lepton launch.** The [event table](../research/438-lepton-compensated-launch.md) uses the same fit record, CLASS archive, mass and photon events as note 435. A third patch adds ordinary-species compensations. Each reported transfer is per unit variation in ξ². No observed lepton asymmetry or survey data enter.

**Short-wave characteristic integral.** The [output record](../research/440-lepton-streaming-integral.md) gives eight source histories at the two pinned primary fits, their per-event conditional residuals, source components at highest resolution, patch fingerprint and replay. All entries are project-generated transfers at fixed photon density.

**DESI DR1 Fundamental Plane velocity design.** [Note 441](../research/441-desi-velocity-field-reach.md) pins the CC BY 4.0 collaboration ZIP, member path, CRC, SHA-256, layout discrepancy, interpretation checks, source code revision and input units. Only redshift and quoted log-distance error enter. Numerical arrays and posterior chains remain in the [collaboration release](https://zenodo.org/records/17602818).

**Nonlinear clock-density shape.** [Note 442](../research/442-density-shape-winding.md) uses a synthetic three-harmonic density and tensor Gaussian quadrature, with [self-contained replay](../experiments/clock_density_shape.py). No catalogue, external data file or fitted parameter enters.

**Regular adiabatic clock margin.** [Note 443](../research/443-adiabatic-clock-margin.md) uses synthetic horizon, abundance and potential normalizations. The [explicit radiation evolution](../experiments/adiabatic_clock_margin.py) checks the analytic bound and both gravitational constraints. No likelihood data enter.

**Planck ISW–lensing.** [Note 444](../research/444-planck-isw-conditional.md) records the native likelihood revision, Git tree, release and coordinate checksums, package terms, two dependency compatibility changes, units and primary-fit transfer settings. The measured arrays remain with the authors.

**Gravitating spectral stress.** [Note 445](../research/445-gravitating-lepton-stress.md) documents the pinned CLASS source, patch and binary hashes, two synthetic launch surfaces, three photon events at each fixed cosmology, signed readings and absolute changes on every registered refinement. The [replay](../experiments/lepton_free_stress.py) constructs both phase-space quadratures using background expansion alone.

**ACT–unWISE theory inputs.** The [signed linear power grid](unwise-linear-transfer.csv) is a synthetic product of the two fixed cosmologies. [Note 446](../research/446-unwise-signed-transfer.md) records the pinned release interface, units, checksum, independent vacuum-solver errors and remaining survey inputs. The measured vectors were unopened.

**Finite lepton preparation.** [Note 447](../research/447-lepton-energy-amplitude.md) uses a synthetic mean pair-energy allowance and chemical-potential cap. Its [phase optimization and kinetic checks](../experiments/lepton_energy_amplitude.py) use no measured radiation or abundance data.

**ACT–unWISE support.** The [checksums](unwise-support-inputs.json) and [derived weights](unwise-angular-support.csv) specify the ACT v1.0 auxiliary windows, redshift tables, transfers and HEALPix pixel window used in [note 448](../research/448-unwise-angular-support.md). Distances use the original nominal fit record. Credit Farren et al. (2024a,b). Measured spectra and covariance were unopened.

**Weak freeze-out.** [Note 449](../research/449-energy-compensated-weak-freezeout.md) reports a conditional computation with synthetic patch distributions, laboratory-scale inputs fixed in the registration and an ideal photon–electron plasma. The driver prints the rates' calibration controls, four events and a finite spatial-mean counterexample.

**Collisionless clock margin.** [Note 450](../research/450-collisionless-clock-margin.md) constructs a synthetic radiation mode. Its rational coefficient checks use no measured state or spectrum.

**Mass/flavor preparation.** [Note 451](../research/451-lepton-mass-flavor-readout.md) uses synthetic squared mixing weights and an exact, charge-symmetric phase-space distribution. It uses no measured oscillation, weak or abundance data.

**Refractive weak readout.** [Note 452](../research/452-refractive-weak-readout.md) uses published Hamiltonian parameters, three synthetic constant baths and the note 451 shape. It reports both time-windowed and dephased rate derivatives. No measured abundance entered.

**Projected cross-band error.** [The 28 derived component rows](unwise-projected-error.csv) use the same auxiliary manifest and the nominal ΛCDM fit. [Note 453](../research/453-unwise-projected-power-error.md) records units, kernel assumptions, hashes, source attribution and refinement.

[Finite-gravity collisionless clock](../research/454-finite-collisionless-clock.md) uses dimensionless synthetic radiation and rolling clock data only. The standard-library [replay](../experiments/finite_collisionless_clock.py) fixes the endpoint, angular orders, initial condition and step refinements.

[Signed late-time Weyl-source table](restricted-weyl-source.csv) gives the 60 model/redshift/wavenumber rows from the [pinned nominal cosmologies and CLASS replay](../research/455-restricted-weyl-source.md). Fractional columns use the signed native Weyl amplitude; the first transfer ratio is in inverse Mpc squared. No survey residuals enter.

[Gapped clock poles](../research/456-gapped-clock-pole.md) use dimensionless deterministic generated quadratic pencils at seed 456 and extremal matrices. [Python replay](../experiments/gapped_clock_pole.py).

[Dynamical volume amplitude](../research/457-dynamical-volume-amplitude.md) uses symbolic action variations and characteristic polynomials without external data. [SymPy replay](../experiments/dynamical_volume_amplitude.py).

[Regular additional amplitude](../research/458-regular-amplitude-radiation.md) uses the fixed synthetic radiation background and four gap choices in its [registered replay](../experiments/regular_amplitude_radiation.py). No observational likelihood data enter.

[Plane-force neutrino response](neutrino-plane-force.csv) is generated from the [specified late-time potential history](../research/459-neutrino-plane-force.md) and checksum-pinned nominal fits. It contains fractional Weyl-source errors at two harmonics plus numerical refinements at each input.

[Plane neutrino self-gravity bounds](neutrino-plane-self-gravity.csv) give 64- and 1024-interval upper comparisons on the same synthetic histories, SHA-256 0c1292bbe1a0eab2ddbd432ed2e62a9c02d27cc998e98b604bbe44198caf898c. [Derivation, domain and reproduction](../research/460-plane-neutrino-self-gravity.md).

[Native weak-collision launch](native-collision-launch.csv) contains derived central derivatives and equilibrium checks on three synthetic grids. SHA-256 fd9e400c6e7419dd45cbb79ec7f067a90629dcaee790045c775cfa04aeff1816. [FortEPiaNO v1.4.0](https://bitbucket.org/ahep_cosmo/fortepiano_public/src/6cac851dcc8224693937dbf8d1cbd3367c26af53/) is fetched separately. Its LICENSE.txt specifies GPLv3 or later plus arXiv timing for journal submissions and reporting confirmed bugs. Documentation uses the GNU Free Documentation License. The archive here contains project calculations and an independently written caller. [Inputs, units and reproduction](../research/461-native-collision-launch.md).

[Exact fourth-momentum launch](exact-collision-launch.csv) contains 36 synthetic full, sector and collisionless derivative rows on the note 461 inputs. SHA-256 1933e729a524d99f1db3914a821f72e8fba6e152c19606e7cd25bdee2990db97. The upstream release and license are those of the native launch above. [Preparation, units, patch and limits](../research/462-exact-collision-launch.md).

For note 463, run `python -m experiments.nonparallel_cold_kernel CLASS_BINARY OUTPUT_CSV` with the note 446 lapse-patched CLASS 3.3.4 and the note 455 Python package versions, one numerical thread. The [derived 12-row table](nonparallel-cold-kernel.csv) has SHA-256 aea5c226072031614253f586df353def80f508ef265049d248d8db6bc4161ddb. The applied density waves are synthetic.

For note 464 use the same environment and binary with `python -m experiments.baryon_cdm_relative_source CLASS_BINARY OUTPUT_CSV`. The [168 derived rows](baryon-cdm-relative-source.csv) have SHA-256 49558c24684ea3d4ebaaefab88bbd178ead051ad74c4a42c944947d17e9d4a00. Each row records all three polynomial coefficients, the extremizing angle and signed source fraction, and the all-angle temporal refinement difference. The direct discrepancy appears on the registered control pair.

Note 465 uses the same patched CLASS and pinned numerical environment as note 463. Run `python -m experiments.incoming_thermal_neutrino_source CLASS_BINARY OUTPUT_CSV` with one numerical thread. The [20-row derived source table](incoming-thermal-neutrino-source.csv) has SHA-256 c801b2ef2abd624d9caec71fe441483952222f1a27f5fa08f2eb787a1ed68529. All source fields are signed fractions of the native Weyl source. The z=3 rows are boundary controls.

Run `python -m experiments.correlated_neutrino_cold_pair CLASS_BINARY OUTPUT_CSV` with the note 465 dependencies and one numerical thread. The [18-row two-wave diagnostic](correlated-neutrino-cold-pair.csv) has SHA-256 fc7b454ae0d1c66e159a3758f11027ca022a47f8391752c73856f29ec28bb805. Its highest-resolution six rows use 24 retained incoming angular orders above the monopole. The applied pair is synthetic; the phase-space spectrum is fixed by the fitted adiabatic linear transfer.

For note 467 run `python -m experiments.unwise_joint_source_allowance NOTE453_AUX JOINT_AUX OUTPUT_CSV` in the note 453 numerical environment. The [additional manifest](unwise-joint-source-inputs.json) pins three covariance matrices from the official ACT archive's covariances directory and the Blue/Green prior YAML files in unWISExLens_lklh/param_prior_files at upstream 6302c30d9e70f8e4ff2d4a84a9977b4471705179. The archive is 1,506,924,510 compressed bytes; a streaming tar reader can copy the named covariances and discard all other members. The measured vectors are unnecessary. The [28 derived radial component records](unwise-joint-source-allowance.csv) have SHA-256 14c0109891284c01461c08d35017550551692d8eedaef60ed0a2bad7554d54bb. Use the official files under the ACT release terms and acknowledge Farren et al. (2024a,b) as requested by the collaboration. [Data and credit](https://lambda.gsfc.nasa.gov/product/act/actadv_dr6_lensing_xunwise_info.html)

**Local primordial pair, note 468.** Run `python -m experiments.local_primordial_pair CLASS_BINARY OUTPUT_CSV` with the one-thread [note 455 environment](../research/455-restricted-weyl-source.md) and [note 445 executable](../research/445-gravitating-lepton-stress.md). The [derived six-row output](local-primordial-pair.csv) has SHA-256 39c68fdbc373a74451eeb691672e034e7273c5515902068f3df3e0efbd7ceda2. Output k is in Mpc⁻¹. Transfers, fNL thresholds and source and power ratios are dimensionless. The two band integrals are each repeated on three angle rows. The only measurement summary used for the scenario is the Planck 2018 temperature and polarization local fNL estimate −0.9±5.1 (statistical, 68%, [Planck IX](https://arxiv.org/abs/1905.05697), submitted 14 May 2019). No extra systematic distribution or joint covariance with the nominal fits is assigned. The [registered construction](../predictions/local-primordial-pair.md) uses no bispectrum maps or survey validation vectors. No third-party catalog is redistributed.

**Blinded ACT nonlinear comparison, note 470.** Run `python -m experiments.unwise_nonlinear_nuisance_shape KERNELS JOINT_AUX OUTPUT_DIRECTORY` with the note 467 checked auxiliary products, one numerical thread and CAMB 2.0.5. Same measurement definitions, release terms and marginal covariance as note 467. The [dimensionless projected coefficients](unwise-nonlinear-bands.csv) have SHA-256 b0d72af6c2b46d86f4bbdb4586fefa09722e0c3bea375c7764aad92e899fc73e. The [covariance distances and dimensionless nuisance coordinates](unwise-nonlinear-scores.csv) have SHA-256 1b38f3a971b2d0240f4971a996531a9474df82fc9627896cbec57962b2a72174. Case 0 is central and 1–16 enumerate the vertices in increasing product order. These are derived theory comparisons without sky bandpowers or estimated model-error distributions.

**Mixed primordial power, note 469.** In the note 468 environment run `python -m experiments.primordial_mixed_power CLASS_BINARY OUTPUT_CSV` and `python -m experiments.check_primordial_split`. [Two derived rows](primordial-mixed-power.csv), SHA-256 5a9b16d4c18a220ba009e408d989e9c01c891685716ef74eef5ba4463f7af4de. All terms and numerical differences are dimensionless fractions of Gaussian cold power at z=0.25. The original flag preserves the failed unsplit calculation. The revised flag applies to the sign-split rule. Same Planck scenario, assumptions and covariance limitations as 468, without additional data.

**Two-species feedback, note 472.** Run `python -m experiments.thermal_pair_feedback CLASS_BINARY OUTPUT_CSV` under the note 466 environment and the same input provenance. [18 derived rows](thermal-pair-feedback.csv), SHA-256 a3a4806bda263b64ec446a720db7db0a72402998e0b597dbf5e6031d312989c2. All entries are dimensionless. Peak is absolute thermal contrast per squared incoming amplitude, feedback and combined are fractions of one cold wave. Numerical bounds on supplied interpolants carry no measurement likelihood.

**Double thermal deflection, note 473.** Run `python -m experiments.thermal_double_deflection CLASS_BINARY OUTPUT_CSV` with note 466 inputs and environment and the checked-in 472 table. [18 derived rows](thermal-double-deflection.csv), SHA-256 87c5f43aa92df2cabd31616d1266fd0daad71a8aa31b4fa157e5cd44946578d9. All entries are dimensionless. Density, dust and dust error use squared incident amplitude units. Direct and all bounds use one incoming cold wave. Combined is the original bound and resolved8 and resolved16 are subsequent absolute panel bounds. No new data or likelihood.

**Ordinary cold seed, note 474.** Run `python -m experiments.thermal_cold_seed CLASS_BINARY OUTPUT_CSV` with the note 466 environment and note 473 derived table. [18 rows](thermal-cold-seed.csv), SHA-256 7ae2172760dc37e4b045dc864e3e4053bd72dcbc33e52bde233bea72ca1980c1. Dimensionless EdS kernel, signed dust and thermal fractions relative to one incident wave, absolute dust check and combined omission estimate. Same calibration and limits as 473. No additional observations.

**Signed thermal calculation, notes 475–476.** In the note 466 environment run `python -m experiments.signed_thermal_response CLASS_BINARY OUTPUT_CSV` then `python -m experiments.thermal_octupole CLASS_BINARY OUTPUT_CSV` with outputs in data under the following names. [Signed rows](signed-thermal-response.csv), SHA-256 eaf6a5cae3a6b6bcbd35f505c3c0920454e229e4d49ac1d85d7c92d0169986b0. Seed is per squared incident amplitude and the three responses and controls are in single incident wave units. [Octupole rows](thermal-octupole.csv), SHA-256 d36682de236d4657340be101fd8cc66397a9cec3b0443d653c3a082d5e89bc50. k in Mpc⁻¹, free and response per unit fractional occupation amplitude, shift is the signed increment, eds and zero are combined fractions for the two 475 launches. Same calibration as 466 with no sky vectors or prior probabilities for the synthetic angular mode.

**Nested cuts, note 477.** Run `python -m experiments.unwise_linear_cuts JOINT_AUX OUTPUT_CSV` in the 470 environment. Reuse the 467 covariance, 467 linear off-grid envelope and 470 designs, with the [registered marginal selection](../predictions/unwise-linear-cuts.md). [14 rows](unwise-linear-cuts.csv), SHA-256 9bd6e7a3866fb1de1b647b6a016fa7f4d22bc318b782b415c6b479b0490517ce. Distances dimensionless, case indexes the worst input vertex in 470 order. No measured vector or independent dataset.

**Intermediate matching, note 478.** In the note 474 environment run `python -m experiments.thermal_matching_memory CLASS_BINARY OUTPUT_CSV`. [12 rows](thermal-matching-memory.csv), SHA-256 340106d608bfd5168ac3b096e3607df34349188d950e0afc2f6038e3ff924008. All response columns are signed dimensionless source fractions relative to one final cold wave. Match is the absolute density discrepancy at restart, reference is unsplit, numbered columns retain radial moments through that order. No new measurements.

**Single-restart angular guarantee, note 479.** Run `python -m experiments.thermal_uniform_memory CLASS_BINARY OUTPUT_CSV` with the 478 environment and then `python -m experiments.thermal_restart_margin`. [Six dimensionless rows](thermal-uniform-memory.csv), SHA-256 6e614743e9fa7ad190d4707c54df37be883550c83e7f829f4b1070b60e9ac480. L0–L32 are the original, looser guarantees relative to one incident wave. The rational checks use the archived 474 margins. No new external measurements.

**Neutral continuum launch, note 480.** Run `python -m experiments.neutral_pair_continuum CHECKOUT OUTPUT_CSV` and `python -m experiments.neutral_native_bridge CHECKOUT` using the same FortEPiaNO v1.4.0 revision and license as note 461, GNU Fortran 13, Make, NumPy 2.5.5 and SciPy 1.18.1, single-threaded. The angular functions are read at the pinned revision into temporary build storage. [Nine computed rows](neutral-pair-continuum.csv), SHA-256 dca8b4d9ced1b15f3f68c16e030b6a9a9cc21c144d500423390e509a4834428c. The energy cutoff is in comoving neutrino temperature units. Number omits the common v₃ factor. Elastic, pair and reduced entries are dimensionless after removing the positive native conversion factor. Only the separate native bridge prints rates per e-fold. Synthetic preparation with no observed abundance or likelihood.

**Electron bath and combined derivative, note 481.** Run `python -m experiments.electron_pair_continuum CHECKOUT OUTPUT_CSV` with the 480 toolchain, thermal preparation and pinned external repository. Reads the neutral table and rebuilds the native charged-only control in temporary storage. [Nine rows](electron-pair-continuum.csv), SHA-256 30bcc3b4d99fb1c7e2a106927aaf114a3c883c2bd5a3fe538e183816107173e6. The reduced pair, scattering and neutral columns share the 480 convention. Factor converts the sum to rate per e-fold. No measured distribution or observational uncertainty is assigned.

**Fermi tangent norm, note 482.** Run `python -m experiments.weak_launch_norm CHECKOUT OUTPUT_CSV` with the 480 toolchain. This uses the same upstream angular functions and the electron parameters and radiation factor recorded in 481. [Four rows](weak-launch-norm.csv), SHA-256 bb215073433f1cfc2ecb26c0f93fae278bda439d95620237d823841787695c1f. Rates per e-fold for the norm except squared_rate for its square, dimensionless trace projection, norm integral and relative check. No observational likelihood.

**Frozen Galerkin evolution, note 483.** Run `python -m experiments.frozen_weak_galerkin CHECKOUT OUTPUT_CSV` using the 482 toolchain and constants. [30 rows](frozen-weak-galerkin.csv), SHA-256 7766e40989ca8318f9156a3dc247133b243c3b8bde8ab357d46d284a6909e2d0. Step in frozen e-fold units. Number and norm are normalized to launch. Rates and largest eigenvalue per e-fold, defect dimensionless. All diagnostics except the two evolved readings repeat across step rows. No independent dataset.

**One collision with vacuum phases, note 484.** Run `python -m experiments.weak_vacuum_average CHECKOUT OUTPUT_CSV` with the 483 environment, gaps of 452 and one insertion in the same bath. [Four rows](weak-vacuum-average.csv), SHA-256 8d07484815d426ee8d67ca467adc869a0a560a46330ceda5559702dfc8fff6be. All response and error columns are per frozen e-fold relative to the initial mass-three perturbation, except difference which divides by the radial initial moment before mass weighting. No new data.

**Blinded lensing cuts, notes 485–486.** Use the 477 environment and the same five verified auxiliary files. Run `python -m experiments.unwise_linear_cuts JOINT_AUX OUTPUT_CSV --asymmetric` for [98 rows](unwise-asymmetric-cuts.csv), SHA-256 99cd5c282d695b121c715c53f87708a3711162bbaa645852a1b01974a4975559, and `python -m experiments.unwise_shape_only JOINT_AUX OUTPUT_CSV` for [ten rows](unwise-shape-only.csv), SHA-256 cbd8b74d4810d1b7c66b0b234c38bd7bff23ff0c245af302078cb7bb73b86087. Counts start at ℓ=52 in 50-wide bins, magnitudes in selected covariance units. Same archived synthetic targets and nuisance inputs, no validation observations.

**Green sensitivity, notes 487–488.** Run `python -m experiments.unwise_shape_leverage CLASS_BINARY KERNELS JOINT_AUX OUTPUT_CSV` with 446's patched solver and 467's two auxiliary directories. [Eight rows](unwise-shape-leverage.csv), SHA-256 ba8cd57252ee8bc70edd605325d909bc2f9097078fa728afb09c684467a990c7. Each pair of columns is dimensionless angular power per unit coefficient. Band four is blank for n=3. Refinement and fine vacuum CAMB fractional checks repeat within each resolution pair. Use `python -m experiments.unwise_perfect_calibration JOINT_AUX OUTPUT_CSV` for [four rows](unwise-perfect-calibration.csv), SHA-256 08b69ad1afae9aef98e6999128948bae727b37fbe4765c410b7d00fda06bc7ca. Vertices in increasing lexicographic (b,5s−2) order. Norms in selected covariance units. Run the offline tests to check thresholds including both CAMB comparisons. No observed vector.

**Signed phase replay, note 489.** Run `python -m experiments.weak_inverse_phase CHECKOUT OUTPUT_CSV` using 483's environment for [eight rows](weak-inverse-phase.csv), SHA-256 198e51637f252ffecf82aab75269f1dbd650a732c495778be6778db0eeb35fc7. Add `--refined` for [twelve rows](weak-phase-refinement.csv), SHA-256 8150d3d8625a150c7e5cb6861fa23c9de1341dc56c5930539536ca1b0c8b6054. Phase in radians at y=1. Rates in 484 units. Alternate shifts the Fourier tail split, sampled uses the basis grid directly and reconstruction is a relative weighted norm. No observational inputs.

**Compensated launch, note 496.** Run `python -m experiments.gravitating_reset_replay > data/gravitating-reset-replay.csv` with NumPy 2.5.5 and SciPy 1.18.1, one thread. [24 rows](gravitating-reset-replay.csv), SHA-256 2e0ca6eab5ecc3f7bdbbf923fce820c33593934ee8a42d41dff6b8f4c055085c. All quantities dimensionless. Entropy is E(u)/u², clock is ΔI(1)/u⁵, Weyl is ΔW(1)/(α₀(1)u⁵). Errors are the maximal sampled absolute constraints from 495, dividing the reset constraint by |L|. Synthetic tests only.

**Local Ricci comparison, note 501.** Run `python3 -B -m experiments.annular_ricci` for four synthetic dimensionless predictions. Uses the rounded shared and split fit points of 132 from 402, without treating them as new measurements. The printed columns after the model are density and pressure coefficients in units of critical density and their ratio. No likelihood.

**PR4 common calibration response, 723–724.** Run `python -m experiments.clock_planck_invariant` and `python -m experiments.clock_planck_information` with NumPy and SciPy on [719’s nine whitened residuals](clock-planck-calibration.csv), SHA-256 729897ae3c0006b531176847d1b1181899d486e408a88dd2fb81ce7a36d0f243. Uses both solver grids, three optical depths and two histories. No new observations.

**Offset channel, 727.** Run `python -m experiments.clock_planck_external` with NumPy and SciPy using the same 719 archive as 724. The independent channel is synthetic. No additional survey likelihood enters.

**PR4 predictive averaging, 730.** Run `python -m experiments.clock_planck_mixture` on 719’s hashed calibration CSV using NumPy and SciPy. Two sensitivity priors use three training blocks each and nine conditional whitened residuals. No new observations.
