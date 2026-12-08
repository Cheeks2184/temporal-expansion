# Clean regression audit for D40

**Question and ledger row.** Can the D40 primary-likelihood path replay on a clean snapshot before its fitted comparison is interpreted? This pass could inform [D3-A](../../ledgers/claims.md#L18), which remains open. Only independently converged vacuum, lapse and CPL joint minima against the registered `Δχ² = 6` rule can change its empirical standing. This pass checks the fixed `primary_joint` starts; it does not fit or classify a cosmology.

**Snapshot and inputs.** Tested a clean `git archive` of `796c909415dded72182c660a2b15c51239c15d23` (commit time 11:14:41 −0600; workspace was clean at intake). The external CLASS 3.3.4 binary SHA-256, `5d1c5ed64e620195068c38e94a03e6fc52f2bc2c16bd0e60a66566a95a5db727`, matches `data/class-growth.json`'s primary-matching pin. `experiments.primary_planck.archives` verified the three cached PR3 ZIP sizes and SHA-256 values against `data/primary-planck.json`; `verify_inputs` accepted the cached DES-Dovekie files. No candidate products were added or fetched. Python was 3.12.3 with CAMB 1.6.6, NumPy 2.5.5 and SciPy 1.18.1; every computational replay was limited to one BLAS/OpenMP thread. Runs used a temporary user systemd unit capped at 1,500 MB and 12 tasks.

## Offline regressions

- `python3 -m unittest discover -s tests -v`: **PASS, 71 tests** (`Ran 71 tests`, `OK`).
- Parsed the first shell block of the archived README and ran all **103 commands** in order from the clean archive: the unit-test command plus **102 offline experiment commands**. **PASS, 103/103**, with no failed or timed-out command. The pinned standard-library Python 3.12 run required no network.
- `uv run --offline --no-project --with sympy==1.14.0 python -m experiments.pressure_certificate`: **PASS**; exact coefficient result `(233, 171)`.
- Lean 4.32.1 was installed. The documented parallel `lake build` failed because Lean could not create threads (all four default targets reported `failed to create thread`); `lake -Kjobs=1 build` failed the same way. To complete the kernel check under the shared process limit, serially compiled `Lattice`, `Dust`, `Burst` and `Kinetic` with `lake env lean -j 1` into the archive's temporary `.lake` directory, then ran `lake env leanchecker` on each. **PASS, all four kernel replays.** The proof checks passed; the standard Lake build command remains host-thread-limited.

## `primary_joint` normal CLI

Ran once with the default settings from the clean snapshot, pinned CAMB environment, cached Planck and supernova inputs, and the pinned CLASS binary:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  /tmp/d42-camb-review/bin/python -m experiments.primary_joint \
  /tmp/temporal-class-334/class_public-3.3.4/class \
  /tmp/te-planck-primary /tmp/temporal-dovekie-c9a4
```

**PASS**, exit 0. Scores below are in source order: Plik_lite, Commander TT, SimAll EE, calibration penalty, BAO, SN. Each run evaluated the source's registered `START` point, not an optimized minimum.

| Model | Three CMB blocks | Calibration | BAO | SN | Derived `(r_drag, z*, Ω_m, q0, early fraction)` |
|---|---|---:|---:|---:|---|
| Vacuum | `[602.11778778, 23.70159220, 396.00961561]` | 0 | 12.57400451 | 1634.93962690 | `(147.499611, 1084.804967, .302167766, −.546593173, 2.18096278e−6)` |
| Lapse | `[609.07474594, 23.79694562, 395.98008180]` | 0 | 10.79412302 | 1628.15756476 | `(147.577538, 1084.721701, .314895884, −.134928035, 2.22606788e−6)` |
| CPL | `[587.57593396, 23.40621398, 395.99661391]` | 0 | 9.55059746 | 1629.48684413 | `(147.262396, 1085.016152, .312838703, −.344565641, 2.24543682e−8)` |

## Comparison, prior art and relevance

Vacuum and CPL outputs reproduce `/tmp/te-d40-joint.log` exactly at its displayed precision. The initial clean lapse replay used CLASS binary `5d1c5ed64e620195068c38e94a03e6fc52f2bc2c16bd0e60a66566a95a5db727`, before the note 123 HMcode patch, and differed from that log by `+0.01829105` in Plik. The addendum below resolves that discrepancy by replaying the fixed lapse point with both the legacy and corrected binaries at this revision. It does not establish a best-fit difference.

**Addendum — corrected HMcode binary check.** From a clean archive of revision `796c909415dded72182c660a2b15c51239c15d23`, I called `JointLikelihood.theory("lapse", start("lapse"))` and scored the same vector at gain 1.0 using each pinned external binary, with one BLAS/OpenMP thread. `class-baseline` (legacy HMcode, SHA-256 `ecfb2ba538ece3b9996e0d5bde81fdb6b05a5e606dcceb8e4053980765165955`) gives `[609.07474594493, 23.79694561814, 395.98008179957, 0, 10.79412302276, 1628.15756476004]`. `class` (corrected note 123 patch, SHA-256 `40ac1cb0def17c654fb30c7e77ae0b350c5d6fa3635727569ad00e0d7514b61b`) gives `[609.05645489063, 23.79694643340, 395.98008179957, 0, 10.79412302276, 1628.15756476004]`. Order is Plik_lite, Commander TT, SimAll EE, calibration, BAO and SN. The corrected CLASS score matches `/tmp/te-d40-joint.log` at displayed precision; the legacy score reproduces the initial clean run. Corrected-minus-legacy is `−0.01829105430` in Plik and `+0.00000081526` in Commander; the other blocks are unchanged. Both runs return the identical derived tuple `(147.577538, 1084.721701, .314895884116, −.134928034919, 2.22606788e−6)`. Thus the fixed-point discrepancy came from the nonlinear halo-history prescription, not a clean-source or repeatability mismatch. Refit sensitivity remains untested. The two hashes and model scope are independently documented in the [implementation review](implementation.md) and [note 123](../../research/123-halo-history.md).

Planck PR3's hybrid likelihood, its Cobaya/native-data implementation and the canonical likelihood calibration in [note 120](../../research/120-primary-calibration.md) are established prior art. This regression adds no physical result. **Relevance: supporting D40 implementation evidence** that the fixed-point joint pipeline, input checks, unit tests, offline experiment block, SymPy calculation and four formal kernels replay from the named revision. The threshold decision, optimized model comparisons, convergence, and candidate-specific likelihood robustness remain for the fitting pass. [Registered D40 protocol](../../predictions/primary-planck.md) · [Planck likelihood paper](https://doi.org/10.1051/0004-6361/201936386)
