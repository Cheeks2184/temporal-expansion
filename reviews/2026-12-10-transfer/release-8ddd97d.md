# Independent replay of revision 8ddd97d

## Verdict

The registered numerical outcome in `research/435-lepton-event-transfer.md` reproduces on a fresh archive of the pinned revision: both fitted cosmologies pass the separate-universe long-wave D check, but both fail the joint 2% refinement criterion. The near-massless control remains below the reported absolute Weyl bound, and the retrospective diagnostic shifts reproduce to the reported precision. This verifies the calculation and its registered classification; it does not establish cosmological convergence, an observed signal, or scientific convergence of the project.

## Artifact, commands, and fingerprints

- Revision: `8ddd97d862a9b19e10a9351c0aa57f2696276231`; tree `88d36074f0d37085dc0a9bff19773e5ec4d0aa98`.
- Used a fresh `git archive` extracted under `/tmp/te-review-8ddd97d`; archive-stream SHA-256: `94c66a40f37f72b3e1da9f6c26d86fd1a2afd3730f58329fabfae0dc5dadcb5a`. No Git worktree was created.
- CLASS source archive `/tmp/temporal-class-334/release.tgz`: SHA-256 `35f2599f0eaa680d2f8198ddb7f70099df7c00a6c04f239c142cd8f3c420545c`.
- Applied `class-v3.3.4-lapse.patch` (SHA-256 `3f8904922b8a79d0693f120c98900399efaadccb7b66f2c501d3416b90bd1fce`), then `class-v3.3.4-lepton-shape.patch` (SHA-256 `1df25de85077d464d67f982c00cf715e0eec2375b7e753d6fef7f69908c24f38`). Built with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 make -j1 class`; build passed.
- Rebuilt CLASS binary SHA-256: `fc560f9c5cb4a682ed822cdae82e4b187fc29d1e07c7234088756e0d99b9c3ea`, rather than the research note's `de97402f9c32ca150628884b64ed6ea4273004f8d2bd21a71187bdfcc4e6afc2`. The rebuilt binary embeds its temporary source path (`/tmp/te-review-8ddd97d/class-build`) through CLASS's `__CLASSDIR__`; this is a path-dependent fingerprint difference. The numerical replay below matched the registered values. I did not treat the fingerprint mismatch itself as proof of a source or numerical mismatch.
- Reproduction commands from the extracted archive:
  - `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 -m experiments.lepton_event_transfer /tmp/te-review-8ddd97d/class-build/class`
  - same command with `--diagnose` appended.
- Captured outputs and transient build products remain under `/tmp/te-review-8ddd97d`.

## Registered transfer results

The ordinary driver returned 0 after printing the expected scientific failure for both models.

| Fit | Long-wave D relative errors at a=(0.001, 0.01, 0.1) | Joint refinement: D / ζγ / Weyl | Near-massless maxima: D / ζγ / Weyl | Weyl entries resolved |
| --- | --- | --- | --- | --- |
| Fixed κ=2 lapse | 5.14398e-6, 9.95980e-6, 1.19008e-5 | 8.05319%, 0.141459%, 243.836% | 2.22537e-11, 3.35545e-16, 5.97170e-14 | 7/9 |
| Flat ΛCDM vacuum | 1.09105e-5, 9.94123e-6, 1.18621e-5 | 7.99160%, 0.140938%, 243.863% | 2.22266e-11, 3.40957e-16, 3.66582e-14 | 7/9 |

For the rolling fit, fine-grid D at k=1e-5/Mpc was `(0.000778341821, 0.0300671503, 0.0580593634)`, matching the note's rounded values `(0.000778342, 0.0300672, 0.0580594)`. Both long-wave D tests are far inside 2%; the joint test still fails because D and Weyl refinement exceed 2%. The maximum near-massless Weyl magnitudes on the refined nine-event grids are below `6.0e-14` for both cosmologies. The near-massless numerical tolerance is the registered relaxed `1e-4`; massive runs use `2e-8`.

The rolling-fit diagnostic reproduced these signed changes (units are per unit spectral amplitude):

| Setting | Largest D shift and location | Largest ζγ shift and location | Largest Weyl shift and location |
| --- | --- | --- | --- |
| 24 momentum bins | `-0.0026704573` at `(k=0.02, a=0.1)` | `-1.36740e-8` at `(0.02, 0.1)` | `+3.73263e-8` at `(1e-5, 0.001)` |
| 12 angular multipoles | `-0.0005513635` at `(0.02, 0.1)` | `-3.99866e-8` at `(0.02, 0.1)` | `+1.99895e-8` at `(0.02, 0.1)` |
| Later launch, ratio `0.00005` | `+6.04683e-5` at `(0.001, 0.1)` | `+9.99157e-8` at `(0.001, 0.1)` | `+1.31363e-4` at `(1e-5, 0.001)` |
| Earlier launch, ratio `0.0000125` | `-3.49077e-5` at `(0.02, 0.1)` | `-5.13968e-8` at `(0.001, 0.1)` | `-2.58532e-5` at `(1e-5, 0.001)` |

The D and long-wave Weyl values match the registered diagnostic values within rounding. The changes confirm that short-wave momentum/angular resolution and small-mode launch sensitivity are separate numerical issues.

## Regression and preserved-input checks

- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 -m unittest discover -s tests -v`: **PASS, 77 tests**.
- All 29 Python experiments in `.github/workflows/research.yml`: **PASS serially** (`ptb_clock`, `clock_transfer`, `boulder_ratios`, `external_clock_ratios`, `tidal_response`, `propagation`, `supernova_aging`, `molecular_clock`, `proton_clocks`, `absorber`, `disformal`, `disformal_dust`, `fluid_cones`, `material_past`, `shear_chart`, `pressure_certificate`, `lattice_beat`, `packet_clock`, `rotating_cavities`, `calcium_projection`, `winding_clocks`, `winding_stability`, `return_interval`, `calibrated_circumference`, `yukawa`, `beam_clock`, `uves_blue`, `shift_information`, `optical_microwave`). `pressure_certificate` used the documented cached offline SymPy 1.14.0 invocation; no package installation was run.
- Lean: serial `lake build` for `Lattice`, `Dust`, `Burst`, `Kinetic`, `Spectator`, `VolumeModes`, `OrbitalSpacing`, then package `lake build`: **PASS**. `lake env leanchecker` for `Lattice`, `Dust`, `Burst`, `Kinetic`: **PASS**. Set `LEAN_NUM_THREADS=1`.
- Frozen DESI forecast files compare byte-for-byte with revision `0050722`. Hashes match at both revisions: `predictions/desi-five-year-curves.json` `aa5aea8e9002c602dacc1b1bc6871f87a28768d42a4c9974289a407ee6a996fa`; `predictions/desi-five-year.md` `7047e522e65232718e44e218ebc1805d010c06058a6e7f1fe1e30b9b432697cd`.

## Scope, objections, and qualifications

1. The test supports the narrow registered statement: the implemented, finite-mass, deterministic transfer has a long-wave density check at the sampled epochs and a failed finite-grid joint refinement screen. It does not validate a converged finite-mode transfer or identify which contribution accounts for the full Weyl refinement residual.
2. The long-wave comparison is against the same driver's homogeneous spectral integral and the code's event interpolation. This replay independently reran the archived implementation and recovered the values, but it is not a second independently written solver or quadrature. The exact massless null is an analytic control in the research note; this run's numerical control is the `1e-7 eV` near-massless case with relaxed ODE tolerance.
3. Seven of nine Weyl entries pass the registered pointwise signal screen in each fit, while the global refinement criterion fails. That is a conditional computed transfer result, not a calibrated shear prediction or evidence for an observed lepton fluctuation. The physical production history, primordial spectrum/correlation, flavor assignment, nonlinear growth, and observable projection remain unspecified.
4. The launch uses zero synchronous growing curvature, but finite-mass residual density gives nonzero constrained Bardeen curvature. The note correctly distinguishes this finite-launch issue from the short-wave momentum-resolution issue; neither is settled by the passing long-wave check.
5. The two backgrounds yield nearly identical checks. Nothing here ranks the cosmologies or supports predictive/explanatory superiority; equal-input GR reproduces this calculation. A verified failed numerical refinement is not a scientific exclusion of either base cosmology.

## Host and workspace audit

The actual enclosing `app-t3code.slice` cgroup inode remained `16968`. At replay start, `pids.current=620`, `pids.max=2769`, `pids.events max=30487153`; at end, `pids.current=654`, `pids.max=2769`, `pids.events max=30487153`. `memory.events` stayed at `high=65693685`, `max=0`, `oom=0`, `oom_kill=0`, `oom_group_kill=0` (also unchanged `low=0`, `sock_throttled=219852`). `memory.current` changed from `7843454976` to `6952345600` bytes; `memory.max=max`. `/tmp` free space remained about 6.7 GB. No new process-denial or OOM event occurred.

The source worktree was not used for the replay and no tracked code was edited. Before this review, its status showed a pre-existing deletion of `reviews/2026-12-08-primary-fit/explanation.md`. At the end it also showed untracked `experiments/velocity_covariance_reach.py` and `research/436-velocity-covariance-reach.md`; these concurrent changes were left untouched. This report is the only file written by this assignment in the project.
