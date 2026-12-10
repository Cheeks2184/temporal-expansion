# Release replay: e79f34fd72ba28e90adf564ded6be463c3ad1ee2

**Scope.** Independent computational release check of immutable revision `e79f34fd72ba28e90adf564ded6be463c3ad1ee2`. Source was extracted with `git archive` to `/tmp/release-e79f34f-luna`; all execution used that archive, not the shared working tree. The shared checkout was at the target revision. Its pre-existing change at start and finish was the deletion `reviews/2026-12-08-primary-fit/explanation.md`; it was preserved.

Archive extraction command:

```sh
git archive --format=tar e79f34fd72ba28e90adf564ded6be463c3ad1ee2 | tar -xf - -C /tmp/release-e79f34f-luna
```

## Environment and replay

Used the cached Python 3.12.3 executable `/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python` and patched CLASS binary `/tmp/release-40bb5ab-classsrc.vSmHW3/class` from the prior release record. The binary SHA-256 is `2ea7a814048a6ac890215e2807277ffa13c82beef7f3610941d79739e6e290ae`. All numerical commands set `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 RAYON_NUM_THREADS=1` and ran serially.

The archived unit suite passed all 77 tests:

```sh
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m unittest discover -s tests -v
```

All 29 Python modules from `.github/workflows/research.yml` passed serially in CI order. Each non-pressure module used the cached Python executable with `-m experiments.<module>` and the one-thread environment listed above:

```sh
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.ptb_clock
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.clock_transfer
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.boulder_ratios
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.external_clock_ratios
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.tidal_response
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.propagation
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.supernova_aging
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.molecular_clock
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.proton_clocks
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.absorber
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.disformal
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.disformal_dust
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.fluid_cones
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.material_past
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.shear_chart
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.lattice_beat
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.packet_clock
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.rotating_cavities
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.calcium_projection
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.winding_clocks
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.winding_stability
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.return_interval
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.calibrated_circumference
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.yukawa
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.beam_clock
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.uves_blue
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.shift_information
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.optical_microwave
```

The pinned pressure-certificate command passed offline:

```sh
uv run --offline --no-project --with sympy==1.14.0 \
  /home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python \
  -m experiments.pressure_certificate
```

Lean 4.32.1 passed `lake build` and each CI checker from `formalization`: `lake env leanchecker Lattice`, `Dust`, `Burst`, and `Kinetic`.

The five drivers introduced after `100c261` passed:

```sh
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.gapped_clock_pole
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.dynamical_volume_amplitude
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.regular_amplitude_radiation
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.neutrino_plane_force /tmp/release-40bb5ab-classsrc.vSmHW3/class /tmp/release-e79f34f-luna-neutrino_plane_force.csv
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.neutrino_plane_self_gravity /tmp/release-40bb5ab-classsrc.vSmHW3/class /tmp/release-e79f34f-luna-neutrino_plane_self_gravity.csv
```

The gapped-pole replay reported 540 two-field propagation checks, 18 extremal pole checks and 180 time-even multimode pencils passed. The symbolic dynamical-amplitude action checks passed. The regular-amplitude radiation replay passed its refinement and constraint assertions; its maximum reported constraint residual was `1.11e-12` and maximum refinement was `4.09e-13`.

The finite-force comparison reproduced all eight registered cases for vacuum and lapse backgrounds, two wavenumbers and three amplitudes. The maximum second-harmonic source error was `0.003432%`; maximum numerical refinement was `2.55e-8`. At amplitude `0.001`, the largest fundamental departure from the independent linear integral was `0.00366%`. The generated `data/neutrino-plane-force.csv` matched byte-for-byte (SHA-256 `76ce61111f8bff2fa9f021826020ad42f6dd0ac16d58da58fabfbd55f0f403f3`).

The self-gravity replay reproduced its archived CSV byte-for-byte (SHA-256 `0c1292bbe1a0eab2ddbd432ed2e62a9c02d27cc998e98b604bbe44198caf898c`). Across all eight cases and 64, 256 and 1024 interval partitions, the largest upper bound was `0.05741%` of the applied fundamental, below the registered `0.25%` allowance. These CSV comparisons exercise the shared force helper in the archived revision.

## Frozen artifacts and links

The five-year DESI forecast files match their recorded hashes:

- `predictions/desi-five-year-curves.json`: `aa5aea8e9002c602dacc1b1bc6871f87a28768d42a4c9974289a407ee6a996fa`
- `experiments/five_year_distances.py`: `a9f7745dfc687618d5e2fb85752efe1437055ebbb81c96a743cf8c6b27754fc5`

All local relative Markdown targets in notes 456–460 resolve in the clean archive. External checks returned HTTP 200 for the six arXiv references in those notes. The AMS reference linked by note 456 returned HTTP 403 to `curl -L`; this indicates access was denied to this check, not that the reference is invalid.

## Resources, errors and limits

At start and finish I checked `/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/app-t3code.slice`, inode `16968`. `pids.events max` stayed at the supplied `30487153` baseline; no fresh PID denial occurred. `pids.current` was 725 at start and 764 at final check, with `pids.max=2769`. `memory.events` was unchanged (`low=0 high=65693685 max=0 oom=0 oom_kill=0 oom_group_kill=0 sock_throttled=219852`). Available RAM was about 9.5 GiB at both checks. Free disk changed from 5.7 GB to 5.6 GB.

Two auxiliary check commands needed correction; neither was a release test failure. After archive extraction, `git -C /tmp/release-e79f34f-luna rev-parse --show-toplevel` returned `fatal: not a git repository` because a `git archive` has no `.git` directory. The archive contents were then checked directly. A local-link validation attempt using `python` returned `/bin/bash: line 1: python: command not found`; the same validation passed when rerun with the cached Python executable.

**Judgment.** No defects found in the unit suite, 29 CI drivers, Lean build/checkers, five new drivers, finite-force comparison, extremal bounds, byte-level CSV reproduction, or DESI hashes. One external reference could not be accessed because the AMS endpoint returned 403. This is a computational release/regression check, not a formal proof or fresh scientific review. I added only this report; there were no production edits, commits, pushes, or changes to the pre-existing deletion. A new untracked `experiments/native_collision_launch.f90` appeared after the initial status check and was left untouched. Temporary archive and logs remain under `/tmp`.
