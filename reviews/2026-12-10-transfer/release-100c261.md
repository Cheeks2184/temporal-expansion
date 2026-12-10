# Release replay: 100c26186c06bca4dc2a1be50aed87cd5089650e

**Scope.** Independent release check of immutable commit `100c26186c06bca4dc2a1be50aed87cd5089650e`. Executed from a clean `git archive` extracted at `/tmp/release-100c261-FuVlA8`; no command used the shared working-tree source. The assigned checkout was on `t3/temporal-expansion-research` at the target revision. Before work, its only reported working-tree change was the pre-existing deletion `reviews/2026-12-08-primary-fit/explanation.md`, which I preserved.

## Replay

I reused the cached Python path from [the prior release replay](release-e401dc8.md): `/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python` (Python 3.12.3; NumPy 2.5.5, SciPy 1.18.1 and CAMB 2.0.5). I reused its patched CLASS binary at `/tmp/release-40bb5ab-classsrc.vSmHW3/class`, SHA-256 `2ea7a814048a6ac890215e2807277ffa13c82beef7f3610941d79739e6e290ae`. All numerical runs set `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 RAYON_NUM_THREADS=1`.

The 77 unit tests passed with:

```sh
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m unittest discover -s tests -v
```

All 29 Python modules listed in `.github/workflows/research.yml` passed, serially and in workflow order: `ptb_clock`, `clock_transfer`, `boulder_ratios`, `external_clock_ratios`, `tidal_response`, `propagation`, `supernova_aging`, `molecular_clock`, `proton_clocks`, `absorber`, `disformal`, `disformal_dust`, `fluid_cones`, `material_past`, `shear_chart`, `pressure_certificate`, `lattice_beat`, `packet_clock`, `rotating_cavities`, `calcium_projection`, `winding_clocks`, `winding_stability`, `return_interval`, `calibrated_circumference`, `yukawa`, `beam_clock`, `uves_blue`, `shift_information`, and `optical_microwave`. The pressure-certificate command was run offline with its workflow dependency:

```sh
uv run --offline --no-project --with sympy==1.14.0 \
  /home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python \
  -m experiments.pressure_certificate
```

The pinned Lean toolchain is Lean 4.32.1. `lake build` passed from `formalization`, followed by all four checkers in the CI workflow:

```sh
(cd formalization && lake build)
(cd formalization && lake env leanchecker Lattice)
(cd formalization && lake env leanchecker Dust)
(cd formalization && lake env leanchecker Burst)
(cd formalization && lake env leanchecker Kinetic)
```

Both new experiments passed:

```sh
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python \
  -m experiments.finite_collisionless_clock
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python \
  -m experiments.restricted_weyl_source \
  /tmp/release-40bb5ab-classsrc.vSmHW3/class \
  /tmp/release-100c261-restricted-weyl-source.csv
```

The finite-clock values were `−0.0579656497`, `−0.0640943192`, and `−0.0729141851` for collisionless fractions 0, 0.41, and 1. Maximum reported Hamiltonian residual was `1.95e-9`; maximum endpoint refinement was `2.90e-9`. The source-driver archived-ratio errors were `6.66e-16` (vacuum) and `4.44e-16` (lapse); maximum budget refinements were `4.28e-7` and `4.45e-7`. `cmp` found the regenerated source CSV byte-identical to `data/restricted-weyl-source.csv`; both SHA-256 values are `d0bb040c9ab7c9166be4bc2b0c9600a65949a09e0dd409a2e64316496572e174`.

## Frozen artifacts and note links

The five-year DESI forecast artifacts match the hashes recorded in the prior release replay, both in the archive and assigned checkout:

- `predictions/desi-five-year-curves.json`: `aa5aea8e9002c602dacc1b1bc6871f87a28768d42a4c9974289a407ee6a996fa`
- `experiments/five_year_distances.py`: `a9f7745dfc687618d5e2fb85752efe1437055ebbb81c96a743cf8c6b27754fc5`

All four relative targets in each of notes [454](../../research/454-finite-collisionless-clock.md) and [455](../../research/455-restricted-weyl-source.md) resolve within the clean archive. Their external references also opened: Ma & Bertschinger (`astro-ph/9506072`), Ballesteros & Lesgourgues (`1004.5509`), and CLASS v3.3.4 `source/perturbations.c` (the Ma & Bertschinger link appears in both notes).

## Resource check and limits

At start and finish I inspected `/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/app-t3code.slice`, inode `16968`. `pids.events max` remained `30487153` (the supplied baseline); `pids.current` was 737 at start, 719 after the runs, and 715 at final cleanup; `pids.max` was 2769. `memory.events` was unchanged (`low=0 high=65693685 max=0 oom=0 oom_kill=0 oom_group_kill=0 sock_throttled=219852`). RAM availability changed from 9.4 GiB to 9.5 GiB. Free disk space remained 5.7 GB. The process-limit stop condition was not triggered.

**Judgment.** No release-check defects found in the unit tests, 29 workflow experiments, Lean build/checkers, both new experiments, CSV reproduction, DESI artifact hashes, or note links. This is a computational release/regression check, not a formal proof or a fresh scientific review. No deviations or failed checks. Temporary archive and execution logs were confined to `/tmp`; no production files, collaborator edits, commits, or remote refs were changed. At final status, two additional untracked files (`experiments/gapped_clock_pole.py` and `research/456-gapped-clock-pole.md`) had appeared since the initial status check; I left both untouched.
