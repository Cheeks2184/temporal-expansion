# Release replay: e401dc8b0113e6e59cd192ce4efdfd8a0b032ec3

**Scope.** Independent release and regression verification of the immutable commit `e401dc8b0113e6e59cd192ce4efdfd8a0b032ec3`. The commit itself updates `STATUS.md`; the five experiments under review were introduced in its preceding commits. I used `git archive e401dc8b0113e6e59cd192ce4efdfd8a0b032ec3 | tar -x -C /tmp/release-e401dc8-lkXUEf`, so execution did not read or alter the concurrent working-tree edits.

## Replay

Numerical thread variables were set to one (`OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS`, `NUMEXPR_NUM_THREADS`, `RAYON_NUM_THREADS`). The test command was:

```sh
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m unittest discover -s tests -v
```

Result: **77 tests passed**.

All 29 Python experiment modules in `.github/workflows/research.yml` passed serially: `ptb_clock`, `clock_transfer`, `boulder_ratios`, `external_clock_ratios`, `tidal_response`, `propagation`, `supernova_aging`, `molecular_clock`, `proton_clocks`, `absorber`, `disformal`, `disformal_dust`, `fluid_cones`, `material_past`, `shear_chart`, `pressure_certificate`, `lattice_beat`, `packet_clock`, `rotating_cavities`, `calcium_projection`, `winding_clocks`, `winding_stability`, `return_interval`, `calibrated_circumference`, `yukawa`, `beam_clock`, `uves_blue`, `shift_information`, and `optical_microwave`. The workflow's `pressure_certificate` dependency was supplied in an offline ephemeral environment with `uv run --offline --no-project --with sympy==1.14.0`.

The five experiments added since `74c1f96` all exited successfully:

```sh
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.lepton_weak_freezeout
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.collisionless_clock_margin
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.lepton_mass_flavor_readout
/home/joshua/.cache/uv/archive-v0/KxwWuk0-fgfbX28L/bin/python -m experiments.lepton_refractive_readout
uv run --offline --no-project --with numpy==2.5.5 --with scipy==1.18.1 --with astropy==8.0.3 \
  python -m experiments.unwise_angular_support \
  /tmp/release-40bb5ab-classsrc.vSmHW3/class \
  /tmp/te-angular-448 /tmp/release-e401dc8-lkXUEf/unwise-angular-support.csv
```

The unWISE invocation verified every allowlisted input checksum from `data/unwise-support-inputs.json`. Its CLASS executable SHA-256 is `2ea7a814048a6ac890215e2807277ffa13c82beef7f3610941d79739e6e290ae`, as recorded in note 448. The generated CSV is byte-identical to `data/unwise-angular-support.csv`; both have SHA-256 `cc183d529875145b0f5efaf400e04691a62480e4c868f46b494c58f59a0c5948`.

## Agreement with registered results

- [Note 449](../../research/449-energy-compensated-weak-freezeout.md): the final even neutron-fraction coefficient at 0.2 MeV refines to `0.0505618` for ε=0.01; the 0.04/0.02/0.01 sequence and the 161-node/96-order refinement agree with the note. The 24-phase mean residual is `1.26e-13`, with second harmonic `0.0004`.
- [Note 450](../../research/450-collisionless-clock-margin.md): the exact `f=0` coefficient is `-3/50`; order-32 endpoint sums at `f=0, 0.41, 1` are `-0.0579654552`, `-0.0640940987`, and `-0.0729139275`, respectively.
- [Note 451](../../research/451-lepton-mass-flavor-readout.md): the compensated state has energy residuals at floating-point zero, and its number-moment ratio converges to `0.10592694` as ξ is halved.
- [Note 452](../../research/452-refractive-weak-readout.md): at `p=3T`, the finite-window projections are `0.1353420`, `0.000709953`, and `0.0000819510` at 3, 1, and 0.7 MeV. The rate derivatives, sign changes, and dephased controls match the note; the finite-window sensitivity screen passes.
- [Note 448](../../research/448-unwise-angular-support.md): replayed distances and source efficiencies match the reported values to rounding. Exact CSV comparison also covers all emitted angular-window rows; the support calculation passes its registered threshold. No measured bandpower or covariance input was supplied to this run.

All 38 relative Markdown link targets in `STATUS.md` and notes 448–452 resolve to files in the release archive. The release preserves both frozen five-year DESI artifacts; their SHA-256 values are unchanged between the archive and current checkout:

- `predictions/desi-five-year-curves.json`: `aa5aea8e9002c602dacc1b1bc6871f87a28768d42a4c9974289a407ee6a996fa`
- `experiments/five_year_distances.py`: `a9f7745dfc687618d5e2fb85752efe1437055ebbb81c96a743cf8c6b27754fc5`

## Review judgment

**Defects:** none found in the replayed tests, five new experiment outputs, input checksum checks, CSV reproduction, local link targets, or frozen forecast artifacts. **Relevance:** supporting, corollary release verification for the P1/P2 consistency and LV3/O1 support work; it changes no empirical, predictive, or explanatory classification. It is a computational regression check, not a formal proof or independent scientific review of the derivations. The scientific reviewer’s work on notes 445 and 447 was not repeated.

**Prior-art scope:** this check did not conduct a separate literature search; it confirmed the source trail cited in the notes. Note 448 cites the [ACT science analysis](https://arxiv.org/abs/2309.05659v2), the [ACT release](https://lambda.gsfc.nasa.gov/product/act/actadv_dr6_lensing_xunwise_info.html), and pinned [likelihood implementation](https://github.com/ACTCollaboration/unWISExLens_lklh/tree/6302c30d9e70f8e4ff2d4a84a9977b4471705179). Note 449 cites [Pitrou et al. on BBN weak rates](https://arxiv.org/abs/1801.08023) and [incomplete neutrino decoupling](https://arxiv.org/abs/1912.09378). Note 450 cites [Weinberg’s cosmological perturbation treatment](https://arxiv.org/abs/astro-ph/9506072) and [Bashinsky and Seljak on free-streaming radiation](https://arxiv.org/abs/astro-ph/0310198v3). Notes 451–452 cite [Akita and Yamaguchi on neutrino flavor and mass bases](https://arxiv.org/abs/2005.07047) and a [mass-basis flavor readout study](https://doi.org/10.1140/epjc/s10052-017-5147-4).

## Resource check and limits

The enclosing `/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/app-t3code.slice` inode was `16968` before and after. `pids.events max` stayed at `30487153` (the supplied baseline); `pids.current` was 716 before and 725 after, with `pids.max=2769`. `memory.events` was unchanged: `low=0 high=65693685 max=0 oom=0 oom_kill=0 oom_group_kill=0 sock_throttled=219852`. The stop condition was not triggered.

Scratch replay files were kept under `/tmp/release-e401dc8-lkXUEf` and removed after review. No production files, collaborator edits, commits, or remote refs were changed.
