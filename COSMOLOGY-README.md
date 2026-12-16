# Temporal expansion and emergent causality

The current question is whether the fixed κ=2 lapse–volume theory has a controlled physical domain and can match flat ΛCDM across measured cosmology. The [roadmap](ROADMAP.md) sets the viability gates and the 65/25/10 allocation. The action, comparisons and failure conditions are tracked separately from possible explanations of the model’s physical scales.

The [theory paper draft](manuscript/restricted-volume-cosmology.md) brings the action, curvature theorem, assumptions and observed comparisons together. Start with [the current findings](STATUS.md), [the research queue](ROADMAP.md) and [the claim ledger](ledgers/claims.md). The [independent review of 8 December 2026](reviews/2026-12-08-independent-review.md) assesses the first 84 notes and records the earlier redirection. The [research charter](AGENTS.md) specifies how to open and review a pass. The repository borrows scoped claims, independent review, replayable evidence and preservation of negative results from the [Lonely Runner project](https://github.com/Cheeks2184/lonely-runner-formalization).

## Reproduce the experiments

From the repository root, use Python 3.12. These commands run offline with the standard library. The small original PTB release is included under its own license.

```sh
python3 -m unittest discover -s tests -v
python3 -m experiments.projected_material
python3 -m experiments.gauged_clock_response
python3 -m experiments.compact_vacuum_scale
python3 -m experiments.lensed_candle_geometry
python3 -m experiments.restricted_subgiant_age
python3 -m experiments.compact_winding_response
python3 -m experiments.plane_winding_compression
python3 -m experiments.remote_plane_curvature
python3 -m experiments.bounded_curvature_source
python3 -m experiments.shear_cross_ratio
python3 -m experiments.localized_lapse_action
python3 -m experiments.microscopic_volume_clocks
python3 -m experiments.normalized_clock_boundary
python3 -m experiments.current_clock
python3 -m experiments.ztf_lowz_shape
python3 -m experiments.restricted_redshift_drift
python3 -m experiments.restricted_radio_drift
python3 -m experiments.restricted_future_window
python3 -m experiments.restricted_early_interactions
python3 -m experiments.determinant_tension
python3 -m experiments.hydrogen_tension
python3 -m experiments.chronometer_window
python3 -m experiments.ptb_clock
python3 -m experiments.annual_clocks
python3 -m experiments.orbital_clock
python3 -m experiments.orbital_clock_rank
python3 -m experiments.magic_frequency
python3 -m experiments.calcium_thermal
python3 -m experiments.sr_thermal
python3 -m experiments.controlled_clocks
python3 -m experiments.common_orbits
python3 -m experiments.seasonal_slope
python3 -m experiments.seasonal_contrasts
python3 -m experiments.clock_exposures
python3 -m experiments.exposure_orbit
python3 -m experiments.clock_transfer
python3 -m experiments.boulder_ratios
python3 -m experiments.external_clock_ratios
python3 -m experiments.tidal_response
python3 -m experiments.european_tide
python3 -m experiments.european_harmonic
python3 -m experiments.repeated_phase
python3 -m experiments.burst_network
python3 -m experiments.burst_window
python3 -m experiments.propagation
python3 -m experiments.chain_precursor
python3 -m experiments.hidden_channel
python3 -m experiments.rhombic_cage
python3 -m experiments.driven_front
python3 -m experiments.positive_click
python3 -m experiments.certain_click
python3 -m experiments.local_current
python3 -m experiments.local_tail
python3 -m experiments.marginal_continuation
python3 -m experiments.continuation
python3 -m experiments.exponential_receiver
python3 -m experiments.spectral_cutoff
python3 -m experiments.heralded_gate
python3 -m experiments.front_leakage
python3 -m experiments.waveguide_counts
python3 -m experiments.lattice_energy
python3 -m experiments.resonant_detector
python3 -m experiments.optical_microwave
python3 -m experiments.molecular_clock
python3 -m experiments.proton_clocks
python3 -m experiments.supernova_aging
python3 -m experiments.des_widths
python3 -m experiments.des_epoch_width
python3 -m experiments.des_stack_dispersion
python3 -m experiments.des_held_out
python3 -m experiments.absorber
python3 -m experiments.yukawa
python3 -m experiments.beam_clock
python3 -m experiments.uves_blue
python3 -m experiments.shift_information
python3 -m experiments.disformal
python3 -m experiments.disformal_dust
python3 -m experiments.joint_paths
python3 -m experiments.lensed_delays
python3 -m experiments.lensed_flux
python3 -m experiments.lens_delay_set
python3 -m experiments.bc214_products
python3 -m experiments.unequal_epochs
python3 -m experiments.two_cone_paths
python3 -m experiments.kinetic_cones
python3 -m experiments.fluid_cones
python3 -m experiments.material_past
python3 -m experiments.shear_chart
python3 -m experiments.charged_shear
python3 -m experiments.exceptional_ray
python3 -m experiments.critical_density
python3 -m experiments.lattice_beat
python3 -m experiments.packet_clock
python3 -m experiments.rotating_cavities
python3 -m experiments.calcium_projection
python3 -m experiments.winding_clocks
python3 -m experiments.stationary_ring
python3 -m experiments.extremal_clock
python3 -m experiments.competing_clocks
python3 -m experiments.ring_precision
python3 -m experiments.winding_stability
python3 -m experiments.winding_precision
python3 -m experiments.winding_slab
python3 -m experiments.winding_cadence
python3 -m experiments.coordinated_frequency
python3 -m experiments.unanchored_returns
python3 -m experiments.unanchored_schedule
python3 -m experiments.critical_launch
python3 -m experiments.potential_cones
python3 -m experiments.log_slope_gap
python3 -m experiments.finite_slope
python3 -m experiments.varying_coupling
python3 -m experiments.crossing_flight
python3 -m experiments.coordinated_returns
python3 -m experiments.return_interval
python3 -m experiments.calibrated_circumference
python3 -m experiments.lapse_volume
python3 -m experiments.desi_radial
python3 -m experiments.conformal_history
python3 -m experiments.lapse_envelope
python3 -m experiments.local_disformal
python3 -m experiments.mixed_modes
python3 -m experiments.finite_growth
python3 -m experiments.native_shift
```

The last command replays the review's seed calculations: a lapse tied to the scale factor acts as a dark fluid, the published stability band for such a fluid, and the expansion history of the disformal branch.

The first clock experiment fits all 11 frequency-ratio campaigns, checks sensitivity to a correlated calibration error and measures the influence of each campaign. The second compares the inferred constant alpha drift with an earlier experiment at a different laboratory. The propagation command reproduces the nearby-source gravitational-wave timing calculation and checks the leading lattice response. To re-download PTB's release into memory and compare its SHA-256 digest, run `python3 -m experiments.ptb_clock --verify-upstream`.

The optical–microwave experiment projects out the leading alpha response and quantifies the leakage that mismatched observing windows can produce. [Analysis and assumptions](research/05-optical-microwave.md)

The [molecular extension](research/07-molecular-rank.md) adds the reported SF6/Cs ratio and tests whether the inferred second response is specific to proton mass.

The [supernova experiment](research/08-cosmological-clocks.md) replays published spectroscopic aging rates and measures how much discrimination survives a change of template calibration. Its [figure](research/spectral-aging.png) can be regenerated with `uv run --no-project --with matplotlib==3.10.7 python -m experiments.aging_figure`.

## Where evidence lives

- [Geometry derivation](research/01-lapse.md) and [oscillator counterexample](research/02-causal-propagation.md)
- [Clock analysis](research/03-relative-clocks.md) and [two-cone calculation](research/04-relative-cones.md)
- [Literature map](literature/README.md) and [observational catalog](data/README.md)
- [Review decisions](ledgers/review.md) and [candidate and claim ledger](ledgers/claims.md)

The claim ledger identifies the kernel-checked theorems, written derivations and numerical replays separately.

The [clock covariance figure](research/clock-drift.png) uses the same measurements in all three rows. To regenerate the standalone PNG, use `uv run --no-project --with matplotlib==3.10.7 python -m experiments.clock_figure`. Matplotlib is optional for the research tests.

## Replay the formal proof

With Elan installed, run the following from the repository root. The package pins Lean 4.32.1, uses its standard library and has no external Lake dependencies. The first run needs the pinned toolchain if it is not installed.

```sh
(cd formalization && lake build && lake env leanchecker Lattice && lake env leanchecker Dust && lake env leanchecker Burst && lake env leanchecker Kinetic && lake env leanchecker Spectator && lake env leanchecker VolumeModes)
```

[The Lean theorems](formalization/Lattice.lean) verify the signed Pascal coefficients, support and edge coefficients of all iterates on the infinite lattice. The analytic step to early-time response and the [two-sector speed calculation](research/06-common-acoustic-cone.md) are written mathematical arguments.

The [dust proof](formalization/Dust.lean) verifies strict sign persistence on the full physical interval for the positive-charge acceleration polynomial. The [multimessenger distance figure](research/host-distance.png) can be regenerated with `uv run --no-project --with matplotlib==3.10.7 python -m experiments.host_distance_figure`.

The same Dust module verifies the polynomial inequality behind the sharp lower bound on the spread of the three propagating speeds during material acceleration. [Characteristics and physical scope](research/15-scalar-cone.md)

Regenerate the lithium calibration comparison with `uv run --no-project --with matplotlib==3.10.7 python -m experiments.beam_clock_figure`. Its calibration choices use the same stored-ion beam frequencies.

Regenerate the winding-clock stability figure with `uv run --no-project --with matplotlib==3.10.7 python -m experiments.winding_figure`.

The [circumference band](research/24-calibrated-circumference.md) can be plotted with `uv run --no-project --with matplotlib==3.10.7 python -m experiments.circumference_figure`.

The pressureful acceleration history has an additional exact coefficient replay. Run `uv run --no-project --with sympy==1.14.0 python -m experiments.pressure_certificate`. Once cached, adding `--offline` runs it without network access. [Derivation and chart](research/27-pressure-history.md)

For the optional optical tide figure check, take `figs/figS2_fit_grid_page1.pdf` and `figs/figS2_fit_grid_page2.pdf` from the [Hou v2 source archive](https://arxiv.org/src/2610.34250v2). Run `python3 -m experiments.tidal_figure PAGE1.pdf PAGE2.pdf` with Poppler 24.02.0. The script checks both hashes before reading the plotted windows.

The [European sampling test](research/33-european-tide.md) runs offline. Supply `--verify-zip PATH` to rederive the mask from the Pizzocaro ZIP.

[The burst-window proof](formalization/Burst.lean) checks the finite-interval intersection test and its ordered-pair rearrangement. The photon and neutrino propagation models, event calibration and numerical inputs are separate.

Regenerate the [three-source window figure](research/joint-paths.png) with the same pinned Matplotlib environment as the other figures, running the experiments.joint_paths_figure module.

Regenerate the [radio delay-set figure](research/lens-delay-set.png) with `uv run --no-project --with matplotlib==3.10.7 python -m experiments.lens_delay_figure`.

Regenerate the [radio product comparison](research/bc214-products.png) using the bc214_figure module with Matplotlib 3.10.7.

To re-extract the selected DE440 records from the kernel pinned in the [solar manifest](data/e3-sr-solar-ranges.json), run the experiments.solar_blocks_build module with jplephem 2.23 and the downloaded kernel path as its argument. The standard replay uses the included squared-range coefficients.

For the two [DES width reconstructions](research/87-des-width-plateaus.md), the standard command replays the measured score and scans every open cell in the stated search range. Add --verify-dir DIR with the three files named in the manifest to rebuild the compressed subsets. To reproduce the local optimization as well, run uv run --no-project --with scipy==1.16.3 python -m experiments.des_epoch_width --optimizer.

The registered full-covariance BAO shape fit uses the two small original DESI tables included in the repository. Replay it with `OPENBLAS_NUM_THREADS=1 uv run --no-project --with numpy==2.5.5 --with scipy==1.18.1 python -m experiments.mixed_bao`. [Registered models and decision](predictions/mixed-fluid-distances.md)

For the joint fit run `OPENBLAS_NUM_THREADS=1 uv run --no-project --with numpy==2.5.5 --with scipy==1.18.1 python -m experiments.mixed_supernova /tmp/temporal-dovekie-c9a4 --fetch`. It retrieves and hashes about 6.4 MB of original supernova data on the first run. Omit `--fetch` for an offline replay from that directory. [Joint comparison](research/104-mixed-distances.md)

Replay the three-block geometry fit with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 uv run --no-project --with camb==2.0.5 --with numpy==2.5.5 --with scipy==1.18.1 python -m experiments.mixed_cmb /tmp/temporal-dovekie-c9a4` after obtaining the supernova inputs above. In the same environment `python -m experiments.five_year_distances 0.51 2.33` evaluates the frozen forecast. [Acoustic calibration](research/105-calibrated-distances.md) · [Forecast and scoring](predictions/desi-five-year.md)

The native-chain comparison uses the same CAMB environment. Run `python -m experiments.native_planck /tmp/temporal-dovekie-c9a4` for the fit. To reconstruct the covariance from the four original chains add `--verify-archive /path/to/COM_CosmoParams_base-plikHM-TTTEEE-lowl-lowE_R3.00.zip`. The [manifest](data/planck-native.json) gives the direct NASA/IPAC IRSA download and hash.

Run `python -m experiments.timescape_bao` in the BAO fit environment for the independently checked wall-observer tracker comparison. [Source-observable audit](research/107-timescape-tracker.md)

The [primordial growth calculation](research/111-primordial-growth.md) requires the [pinned CLASS source and build instructions](data/class-growth.json). The unmodified vacuum control and both lapse gauges share the same linear power-spectrum integration.

In the pinned CAMB environment, run `python -m experiments.lrg1_resolution` for the one-bin [DESI growth sensitivity](research/112-lrg1-resolution.md).

With CAMB 1.6.6 installed, run `python3 -m experiments.restricted_deuterium` for the [two-network fixed-point deuterium transfer](research/168-restricted-deuterium.md). The experiment checks the shipped grid hashes.

Run `python3 -m experiments.early_transfer_weight /absolute/path/to/class` with the patched CLASS binary for the [early scalar validity test](research/113-early-scalar-window.md). The [optional second patch and replay](data/class-growth.json) add the [finite matching surfaces](research/114-finite-epoch-matching.md).

Run `python3 -m experiments.lensing_transfer /absolute/path/to/class` with the same binary for the [registered convergence-power comparison](research/115-cmb-lensing.md).

For the [ACT expected-separation test](research/116-act-lensing-reach.md), extract the two members listed in the [ACT manifest](data/act-lensing-resolution.json). In the pinned NumPy environment, run `python -m experiments.act_resolution /absolute/path/to/class /path/to/v1.2`, pointing the last argument at the directory containing both files.

For the [Everpresent Λ ensemble](research/117-everpresent-ensemble.md), run `OPENBLAS_NUM_THREADS=1 uv run --no-project --with numpy==2.5.5 --with scipy==1.18.1 python -m experiments.everpresent_log --score`. Compile `c++ -O3 -std=c++17 experiments/everpresent_uniform.cpp -o /tmp/ep-uniform` and run `/tmp/ep-uniform 4096 1` for the separate uniform-a survival gate. Columns are label, mesh (1 coarse, 2 refined), survival and survivor H₀. Repeat with final argument 2 to double the deterministic quadrature.

With the same NumPy/SciPy environment, run `python -m experiments.everpresent_transverse` and `python -m experiments.everpresent_pair` for the two measurement-transfer checks.

For the three-component [primary Planck reference](research/120-primary-calibration.md), run `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 uv run --no-project --with camb==1.6.6 --with numpy==2.5.5 --with scipy==1.18.1 python -m experiments.primary_planck /tmp/te-planck-primary --fetch`. The first retrieval is 7.9 MB. Omit `--fetch` for offline replay.

For the [CMB scalar matching response](research/121-primary-entropy.md), use the doubly patched CLASS 3.3.4 binary from [the growth manifest](data/class-growth.json) and run `OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1 python3 -m experiments.primary_entropy /absolute/path/to/class` with NumPy installed. The module runs twelve finite-band angular calculations.

For notes [122](research/122-primary-transfer.md) and [123](research/123-halo-history.md), use the CAMB environment and native Planck cache above. Build the note 111 lapse-patched CLASS 3.3.4, save its binary as `class-baseline`, apply `experiments/class-v3.3.4-halo-history.patch` with `patch -p1` and rebuild. Run `python -m experiments.primary_transfer /absolute/path/to/class /tmp/te-planck-primary` and `python -m experiments.primary_halo_history /absolute/path/to/class-baseline /absolute/path/to/class /tmp/te-planck-primary`. Budget one or two solver threads per job.

For the [D39 relative-calibration test](research/124-lowz-calibration.md), run `OPENBLAS_NUM_THREADS=1 python -m experiments.lowz_calibration /path/to/Dovekie-cache` using the same two hash-checked files as note 104.

Use `python -m experiments.lowz_width /path/to/Dovekie-cache` for the [finite magnitude allowance](research/125-finite-calibration.md).

For the [released calibration budget](research/126-calibration-budget.md), use `OPENBLAS_NUM_THREADS=1 python -m experiments.lowz_budget /path/to/Dovekie-cache --fetch`. The three additional hash-checked products occupy about 12.5 MB. Omit `--fetch` to replay offline.

To redraw the calibration-width figure, add `--figure research/lowz-calibration.png` to the `experiments.lowz_width` command with Matplotlib 3.11.2 installed.

Replay the [primary joint fit](research/127-primary-fit.md) with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -m experiments.replay_primary_fit /path/to/corrected/class /path/to/Planck-cache /path/to/Dovekie-cache` in the note 120 CAMB environment. Use the note 123 halo patch and check its binary configuration. The saved coordinates are in `data/primary-fits.json`; `--set refined` and `--set linear` replay the two alternate theory prescriptions. To repeat a search, `python -m experiments.primary_search CLASS PLANCK DOVEKIE MODEL --iterations 4 --joint-gain` runs the original simultaneous proposals; the saved independent initial coordinates can be passed with `--initial`. The step-profiled gain, centered derivatives and direct minimizer are additional numerical checks.

[The stress-map algebra](formalization/Spectator.lean) checks the determinant cancellation and sound-speed identity in the [fixed-action comparison](research/129-spectator-family.md). The physical premises and local inverse argument are given in the note.

Replay the fixed-shape [induced-volume distance test](research/132-induced-distances.md) with `OPENBLAS_NUM_THREADS=1 python -m experiments.induced_distances /path/to/Dovekie-cache` in the note 104 NumPy/SciPy environment.

Replay the [induced-matter DESI screen](research/133-material-volume.md) with `OPENBLAS_NUM_THREADS=1 python -m experiments.induced_matter_bao` in the note 103 NumPy/SciPy environment. The two hash-checked inputs are included.

[VolumeModes](formalization/VolumeModes.lean) checks the two-species characteristic polynomial of [the full four-label symmetry test](research/138-label-symmetry.md).

For the [PR4 foreground calibration](research/145-pr4-foregrounds.md), set OPENBLAS_NUM_THREADS, OMP_NUM_THREADS and MKL_NUM_THREADS to 1. Prepare the versioned inverse and reference spectra using the [native replay](reviews/2026-12-08-primary-fit/npipe-control.md). In the note 120 environment, run `python -m experiments.npipe.check_joint NPIPE_CACHE PLANCK_CACHE`. Run the joint search with `python -m experiments.npipe.joint CLASS PLANCK_CACHE DOVEKIE_CACHE NPIPE_CACHE MODEL --seed pr3 --iterations 5`, then use `--seed distance` for an independent start. MODEL is vacuum, lapse or cpl. Each JSON line gives physical h and the remaining cosmological coordinates, three TT amplitudes, three TT slopes, relative TE and EE gains, and the shared absolute gain. The six score blocks are CamSpec, Commander, SimAll, DESI, supernovae and the sum of the three gain penalties. Iteration counts alone do not establish convergence. The [native comparison](reviews/2026-12-08-primary-fit/npipe-foreground-profile.md) also records the direct archive check.

[OrbitalSpacing](formalization/OrbitalSpacing.lean) checks the endpoint moment identity and the two-resonance readout in the [charged-string comparison](research/146-string-orbit.md). From formalization run `lake build OrbitalSpacing` with the pinned Lean toolchain.

For numerical checks of the PR4 search, `--polish-gain` scans the shared calibration across the native SimAll steps. Use `--score-only --initial ...` for a pure physical-coordinate score, or give the saved `--initial-theta` as well to replay the acoustic-coordinate calculation. An exact acoustic input is printed by the fitter. `--physical` searches in h. `--refined` uses the note 122 precision settings, and `--precision-group ell`, `remapping` or `integration` isolates one group. Run `python -m experiments.npipe.precision_replay CLASS PLANCK_CACHE DOVEKIE_CACHE NPIPE_CACHE` to reproduce the saved physical-coordinate control blocks.

For the [PR4 temperature frequency difference](research/147-pr4-temperature-null.md) run `python -m experiments.npipe.temperature_contrast NPIPE_CACHE`. To replay the uniform lower bound on that residual use `python -m experiments.npipe.foreground_bound NPIPE_CACHE` with one BLAS thread in the same NumPy/SciPy environment. The computations read the measured spectrum and pinned covariance from the external release.

Replay the PR4 endpoint blocks in the [joint archive](data/pr4-joint-fits.json) with `python -m experiments.npipe.fit_replay CLASS PLANCK_CACHE DOVEKIE_CACHE NPIPE_CACHE`. Both physical and exact acoustic coordinates are included for refined searches. To generate the independent-instrument transfer predictions, run `python -m experiments.act_primary_spectra CLASS OUTPUT` in the same one-thread CLASS/CAMB environment. This uses the nominal PR3 training coordinates with both CLASS precision settings through multipole 9001. [Frozen ACT comparison](predictions/primary-act-transfer.md)

For the [ACT primary transfer](research/152-act-primary-transfer.md), generate nominal spectra through 9001 and refined spectra through 6500 using the corresponding `--precision` and `--lmax` arguments to `experiments.act_primary_spectra`. Obtain the measured v1.0 FITS from the [DR6.02 catalog](https://lambda.gsfc.nasa.gov/product/act/act_dr6.02/act_dr6.02_pspipe_sacc_get.html). In the SACC 2.4 / SciPy environment run `python -m experiments.act_primary_transfer MEASURED_FITS OUTPUT`, where OUTPUT is the spectrum directory. The release windows have zero weight above 6325. On the 16 GB Linux/glibc host the refined 6500 run used `cc -shared -fPIC -O2 experiments/act_lensing_scratch.c -o /tmp/act-lensing-scratch.so` and `LD_PRELOAD=/tmp/act-lensing-scratch.so` for that one-thread process, with a 2.8 GB memory limit. Its single large work array uses a temporary disk mapping that is released after each cosmology. The solver executable is unchanged. Use the ordinary allocator on a host with sufficient memory.

Run the [geometrically fixed κ=2 primary test](predictions/induced-primary.md) with `python -m experiments.primary_search CLASS PLANCK_CACHE DOVEKIE_CACHE induced --initial-theta 1.042 --iterations 5 --radius 2`. The shape coordinate is y₀ alone. The exact y₀=1 face uses the vacuum transfer equations. Pass the last physical parameter row with `--initial`, plus `--refined --acoustic --centered --radius .8 --iterations 3` for the refined lead search.

Replay any completed physical-coordinate comparison in the [fixed-shape archive](data/induced-primary-fits.json) with `python -m experiments.replay_primary_fit CLASS PLANCK_CACHE DOVEKIE_CACHE --archive data/induced-primary-fits.json --set nominal`. Use `--set nominal_at_refined` to evaluate the nominal restricted coordinates at the finer spectrum settings against the archived refined vacuum.

For the [canonical exponential distance comparison](research/174-exponential-distances.md) and [radiation-compatible scalar witnesses](research/177-radiation-regular-witness.md), run `python -m experiments.exponential_distances /path/to/Dovekie-cache` and `python -m experiments.radiation_distance_witness /path/to/Dovekie-cache` in the single-threaded NumPy 2.5.5 and SciPy 1.18.1 environment used for note 104. The [early continuation](research/176-exponential-radiation.md) uses `python -m experiments.exponential_radiation .26511561 .92608825 .25775390 .30711158 .80811710 .30604602` for shared magnitudes and arguments `.28875292 .62354449 .16239018248876907 .30079961 .92847621 .29809408` for two magnitudes.

Use the same pinned environment and cache with `python -m experiments.asymptotic_radiation /path/to/Dovekie-cache` for the [asymptotic radiation witnesses](research/181-asymptotic-radiation-witness.md).

For the [BC03 chronometer resolution bound](research/183-chronometer-resolution.md), obtain the 791-byte BC03 table from the [versioned upstream release](https://gitlab.com/mmoresco/CCcovariance/-/raw/881413330a7f1e1e5203607d6964db49b4c6c461/data/HzTable_MM_BC03.dat). Run `python3 -m experiments.restricted_chronometer_reach /path/to/HzTable_MM_BC03.dat`. The program verifies the table checksum and uses only redshifts and error columns.

For the [three-bin growth comparison](research/186-radiation-witness-growth.md), fetch the 5,044-byte collaboration archive in the [BOSS manifest](data/boss-dr12-growth-design.json) and run `python -m experiments.radiation_witness_growth /path/to/ALAM_ET_AL_2016_consensus_and_individual_Gaussian_constraints.tar.gz` with the same one-thread NumPy/SciPy environment.

For the preregistered [DEBASS anchor audit](predictions/debass-anchor-membership.md), run `python -m experiments.debass_anchor_membership SHERMAN_HTML DEBASS_TAR_GZ DOVEKIE_DIRECTORY` with Astropy installed. The [input manifest](data/debass-anchor-membership.json) identifies the two downloads and five training metadata products. The paper table supplies sky positions and selection membership.

The registered [mobile-carrier stability test](predictions/current-clock-wave.md) uses NumPy. Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m experiments.current_clock_wave` for the occupied modes, controls, phase shifts and integration checks.

Replay the initial Einstein constraints for [crossing clock compressions](research/202-crossing-clock-compressions.md) with NumPy using `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m experiments.crossing_clock_constraints`. The two grids check the homogeneous energy excess and the mixed response for parallel, orthogonal and oblique harmonics.

The [charged material wave calculation](research/210-charged-clock-waves.md) has a NumPy replay. Run `OPENBLAS_NUM_THREADS=1 python3 -m experiments.charged_clock_waves` from the repository root.

Replay the [TDCOSMO-2026 main-plane geometry](research/226-lens-geometry-transfer.md) with `python3 -m experiments.restricted_lens_geometry`. It prints the two trained distance vectors and numerical refinement error using only the Python standard library.

For the [three-particle periodic-cell comparison](research/245-three-particle-cell.md), run `python3 -m experiments.three_particle_cell`. The standard-library replay evaluates the finite-box secular equation and the separate analytic shape coefficient.

Run `python3 -m experiments.coulomb_material` to reproduce the [regular-orbit action and averaged pressure](research/280-coulomb-action-stress.md) and [circular growth rate](research/281-circular-coulomb-stability.md). The standard-library calculation uses dimensionless units T=v=1.

For the [eccentric stability test](research/282-eccentric-coulomb-stability.md), run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m experiments.coulomb_orbit_monodromy` with NumPy. It propagates the four Cartesian variations around one regular ellipse at two integration resolutions.

To replay the [single-telescope supernova overlap](research/287-ps1-single-system-overlap.md), retrieve the three original tables pinned in the [manifest](data/ps1-single-system-overlap.json) and run `python3 -m experiments.ps1_single_system_overlap /path/to/Foundation_DR1.FITRES.TEXT /path/to/dovekie-directory`.

Run `python3 -m experiments.expanding_coulomb_orbit` for the finite Einstein–material transfer in [note 292](research/292-expanding-orbit-transfer.md). The standard-library replay advances the background orbit, the radial and angular perturbations, and the Newtonian potential at three resolutions.

For the [finite linear sound-speed crossing](research/296-linear-speed-crossing.md), run `python3 -m experiments.rolling_sound_crossing`. For the [cluster-shell geometry](research/297-cluster-shell-geometry.md), run `python3 -m experiments.restricted_cluster_geometry /path/to/fgas-cosmo/data/fgas.dat` with the source revision pinned in the [manifest](data/restricted-cluster-inputs.json).

Replay [collisionless radiation at the crossing](research/303-collisionless-crossing.md) with NumPy installed using `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m experiments.collisionless_crossing`. The program varies time resolution and angular cutoff separately and reports the complex curvature response and metric slip.

For the [cluster likelihood reference points](research/297-cluster-shell-geometry.md), run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m experiments.cluster_reference_likelihood /path/to/fgas-cosmo` with NumPy installed. Add `--release-centers` to this or the native control to use the published initialization for lens masses six and nine. The default reproduces the archived reference point.

To integrate the twelve cluster lens masses at fixed calibration in the auxiliary geometry, run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m experiments.cluster_mass_integral /path/to/fgas-cosmo`. The output compares quadratures at reference scatter and checks refinement at the released lower limit. [Calculation and normalization](research/297-cluster-shell-geometry.md)

To check the two trained cluster geometries, build the native control as in [note 297](research/297-cluster-shell-geometry.md) and use an environment with CAMB 1.6.6 and NumPy. For each endpoint (`vacuum` and `induced`), run the commands below with numerical-library threads set to one. The native control reads the same six background and composition inputs and computes distances independently. Both commands use the twelve released lens-mass centers.

```sh
python -m experiments.cluster_reference_likelihood "$release" --endpoint "$endpoint" --release-centers
python -m experiments.cluster_reference_likelihood "$release" --endpoint "$endpoint" --print-native-background > "$scratch/background.txt"
"$native_control" "$release/data/fgas.dat" --release-centers --trained-background < "$scratch/background.txt"
```

The [finite quantum dimer check](research/349-quantum-dimer-reference.md) runs offline with `python3 -m experiments.dimer_strain_replay`. For the independent cluster [off-center lens controls](research/356-native-lens-holdouts.md), use the same native build and scientific Python environment as above, with numerical libraries set to one thread. Run `python -m experiments.cluster_native_mass_tables "$release" "$native_control" --refined` for the registered refinement. Without the switch the experiment reproduces the initial failed resolution and returns a failing status.

Replay the planar wall's electric and magnetic source tests with `python3 -m experiments.bulk_wall_response`. The standard-library calculation differentiates the required wall mass in areal radius, then independently varies electric displacement or magnetic flux density. It also compares the open and closed clock intervals under radial boosts. [Two-metric clock](research/361-open-metric-wall-clock.md) · [Electric susceptibility](research/362-electric-source-susceptibility.md) · [Magnetic interval](research/363-magnetic-wall-interval.md)

To replay the catalog-derived projection singularity controls, rebuild the native driver from this checkout as in the [native-lens replay](reviews/2026-12-09-transfer/native-lens-floor-replay.md). Run `python -m experiments.cluster_projection_endpoints /path/to/fgas-cosmo /path/to/native-control` in the same NumPy/CAMB environment with one numerical thread. The output gives the exact binary64 input, rational enclosure widths and discrepancies with the linked release for both unnormalized profiles. [Registered controls](research/368-native-projection-endpoints.md)

The [paired likelihood control](research/371-projection-likelihood-impact.md) builds the original release and a temporary copy with a regular series near unit scaled radius. Run `python -m experiments.cluster_projection_likelihood /path/to/fgas-cosmo` with the same scientific Python environment, g++ and one numerical thread. It checks both integration resolutions at all eight registered calibration points.

For the [full-support lens mass enclosure](research/382-full-mass-enclosure.md), add python-flint 0.8.0 to the existing NumPy/CAMB environment. Rebuild the C++ driver from this checkout against the pinned release as in the [endpoint replay](reviews/2026-12-09-transfer/projection-endpoint-replay.md). Set numerical libraries to one thread and run `python -m experiments.cluster_mass_enclosure /path/to/fgas-cosmo /path/to/native-control`. The command prints all eight joint intervals and exits with status 1 when a width misses 0.01.

For the registered higher-order cluster feasibility panel, use the same native driver, release, python-flint 0.8.0 environment and single-thread settings as the full-support mass enclosure. Run `python -m experiments.cluster_hermite_panel` for the four synthetic controls. Append the release path and native driver path to run the 24 file-order-selected draws at four calibrations. Exit status 1 after the eight summaries records a missed numerical gate.

Run the registered all-draw control with `python -m experiments.cluster_hermite_full RELEASE NATIVE CHECKPOINT_DIRECTORY` in the same environment. Each completed lens is written atomically with a checksum and its input and method fingerprint. Repeating the command resumes completed lenses. The joint lower and upper logs are reported as outward-rounded integer billionths; a missing lower endpoint fails the gate.

The [integrated theoretical synthesis](manuscript/theoretical-synthesis.md) compares the historical mechanisms and gives three candidate constructions. Run `python3 -m experiments.integrated_gap_response` to check the normalized-clock residual and the coupled gap and clock dispersion at representative finite volumes.

The [registered lensing–velocity check](research/402-lensing-velocity-comparison.md) runs offline with `python3 -m experiments.restricted_eg`.

Run `python3 -m experiments.hard_exchange` for the exact conserved-source contraction in the [four-wave and radiation calculation](research/403-hard-einstein-radiation-response.md).

Run `python3 -m experiments.retarded_dark_pair` for the finite-duration complex exchange coefficient and the analytic endpoint bound in [note 404](research/404-retarded-rolling-pair.md).

[KiDS-1000 response replay](research/405-kids-covariance-and-filters.md) includes pinned data retrieval and the optional Astropy/NumPy/SciPy command for the registered synthetic sky.

With SciPy installed, run `python3 -m experiments.radiation_matching` for the radiation-era horizon crossing and homogeneous analytic controls in [note 407](research/407-compensated-radiation-metric.md).

Run `python3 -m experiments.finite_abundance_matching` to replay the two compensated horizon-entry columns of [note 409](research/409-finite-abundance-matching.md) with Python's standard library.

Run `python3 -m experiments.compensated_neutrino_transfer` for the preregistered two-column collisionless trajectory, Hamiltonian check and resolution changes in [note 411](research/411-compensated-neutrino-transfer.md). The [KiDS tomography replay](research/412-kids-tomographic-projection.md) uses the five released source distributions, two pinned likelihood files and CAMB on the registered linear power band.

Use `python3 -m experiments.photon_density_events` for the [photon curvature and clock transfer](research/413-photon-density-events.md), `python3 -m experiments.plane_packet_evolution` with NumPy for the [nonlinear plane packet](research/415-plane-packet-evolution.md), and `python3 -m experiments.multiplier_matching` for the [fixed-charge matching budget](research/416-multiplier-matching.md). The [75-entry shear-vector replay](research/414-kids-finite-band-vector.md) uses the pinned KiDS and CAMB inputs and one numerical-library thread.
