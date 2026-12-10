# Independent release replay at 9c30af1

**Tested artifact.** Fresh `git archive` of `9c30af14be67d8a33819cd23735751308448c6fa` (tree `c7f87558d628d147c167d23e5e8e55d5d4f3624b`), extracted at `/tmp/te-release-9c30af1.allBvx`; archive-stream SHA-256 `b0534750cd6c187a49577ea19490cf07b0dc3fa4faba254c2208dbffcb0a2aeb`. All runs used that archive, not the concurrently changing source worktree.

## Replay and regression results

- `python3 -m unittest discover -s tests -v`: **PASS, 77 tests**.
- `python3 -m experiments.clock_acceleration_radiation` with numerical-library thread counts set to one: **PASS**. Across k=4, 8, 16, signed density/velocity changes at β were respectively `(4.08017902e-7, -7.62616716e-8)`, `(5.90189595e-6, -1.93608972e-6)`, `(6.14620783e-5, -4.38094107e-5)`; β/2 outputs also printed. Maximum 256→512 refinement was `2.10e-14`; maximum Poisson/continuity residual was `1.45e-14` (limits `1e-9`, `1e-8`).
- The required shear replay, with the supplied Python 3.12.3 environment and one numerical-library thread, passed:
  `PYTHONPATH=/tmp/te-tomography-cEMM9XAL/python /tmp/d42-camb-review/bin/python -m experiments.restricted_low_band_weyl /tmp/temporal-class-334/class_public-3.3.4/class /tmp/te-tomography-cEMM9XAL/release.tgz /tmp/te-tomography-cEMM9XAL/calibration /tmp/te-vector-cPVAap/Root_0.50-300.00.table /tmp/te-vector-cPVAap/Normalization_0.50-300.00.table`.
  Coarse/fine covariance distances were `0.148341458`/`0.148317846`; powers `0.06726012`/`0.06725705`. Vacuum and rolling vector refinements were `0.00035358`/`0.00036050`, below `0.03`; the exact identical-input replay passed. CLASS SHA-256 matched note 429 (`5d1c5ed6…a5db727`).
- All **29 CI Python experiments** passed serially, in workflow order: `ptb_clock clock_transfer boulder_ratios external_clock_ratios tidal_response propagation supernova_aging molecular_clock proton_clocks absorber disformal disformal_dust fluid_cones material_past shear_chart pressure_certificate lattice_beat packet_clock rotating_cavities calcium_projection winding_clocks winding_stability return_interval calibrated_circumference yukawa beam_clock uves_blue shift_information optical_microwave`. Each used `python3 -m experiments.<name>` except `pressure_certificate`, run with cached SymPy 1.14.0 via `uv run --offline --no-project --with sympy==1.14.0 python -m experiments.pressure_certificate`. The CI `pip install` step was omitted to avoid mutating the environment.
- With `LEAN_NUM_THREADS=1`, built each default target serially (`lake build Lattice`, `Dust`, `Burst`, `Kinetic`, `Spectator`, `VolumeModes`, `OrbitalSpacing`), then ran the workflow-equivalent `lake build`: **PASS**. `lake env leanchecker Lattice`, `Dust`, `Burst`, `Kinetic`: **PASS**.
- Frozen DESI files are unchanged from `0050722`: `git diff --exit-code 0050722 9c30af1 -- predictions/desi-five-year-curves.json predictions/desi-five-year.md` passed. Their respective SHA-256 hashes match across both revisions (`aa5aea8e…a996fa`, `7047e522…2697cd`).

## Code review and scope

The acceleration replay asserts both registered accuracy limits and reports signed columns plus the halved coefficient. The shear replay checks the angular endpoints, transfer k/redshift coverage, finite 75-vectors, strict `<0.03` vector and distance refinements, and exact identical inputs (`experiments/restricted_low_band_weyl.py:77-160`). Its covariance-distance `<1` and Gaussian-power `<0.5` criteria are reported as scientific outcome thresholds rather than exception gates; this run is below both. `kids_response.selected_covariance` reads the released covariance and coordinate/mode columns, not measured shear values (`experiments/kids_response.py:33-68`). The source-shift interpolation, zero weight outside released support, and renormalization follow the convention documented in `research/412-kids-tomographic-projection.md`.

This result covers only the stated fixed-fit, linear Weyl contribution under flat-sky Limber projection, `20≤ℓ≤400`, and `k≤0.1/Mpc`. It assumes omitted contributions are identical and known; it does not establish absolute survey adequacy or handle nonlinear/high-k power, intrinsic alignments, parameter uncertainty, or low-ℓ effects. The release note states these limits.

## Resource counters

At start → end, the same `app-t3code.slice` cgroup inode was `16968`; `pids.events max` stayed `30,487,153`, with `pids.current` `563 → 556` and `pids.max=2,769`. `memory.events` stayed `high=65,693,685`, `max=0`, `oom=0`, `oom_kill=0`; `memory.current` was `7,567,474,688 → 7,587,340,288` bytes and `memory.max` was unlimited. Host available memory was `9.8 → 9.9 GiB`; `/tmp` free space stayed `6.9 GiB`. No process-denial or OOM event occurred.
