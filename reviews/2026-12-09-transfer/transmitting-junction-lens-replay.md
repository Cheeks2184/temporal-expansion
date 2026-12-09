# Registered native lens integral replay

**Replay revision** `e12588de62c59f2a4482e68ce2520d12243ca4cc` (2026-12-09). I ran the committed sources from a clean `git archive` at `/tmp/temporal-lens-e12588.CdcQBu`. The pinned author release was clean at `759723f51e236f1932648fbe32bd86b207694196`. This is a numerical control report, not an independent cosmological assessment.

## Native integral at probability order 48

Compiled the unmodified author library in C++98 mode and ran `experiments.cluster_native_lens_integral` at its default reference order 48. Each comparison uses the twelve released lenses, their paired X-ray and concentration draws, and the registered central (`point=0`) or ten-coordinate displaced (`point=1`) shared control. The native mass rules use 16 equal panels with 12 and 24 Gauss–Legendre nodes; the independent probability integral uses order 48. All entries are absolute log errors.

| Geometry | Point | Native log sum | Refinement max / sum | Probability-order 48 comparison max / sum | Disposition at 10⁻⁶ |
| --- | ---: | ---: | ---: | ---: | --- |
| Vacuum | 0 | −98.863153569424 | 2.02149×10⁻¹² / 1.99929×10⁻¹² | 4.30856×10⁻⁸ / 7.87047×10⁻⁸ | Pass |
| Vacuum | 1 | −101.023883949125 | 1.42197×10⁻¹¹ / 1.41527×10⁻¹¹ | 4.02789×10⁻⁸ / 8.37929×10⁻⁸ | Pass |
| Restricted | 0 | −98.893025250140 | 2.02505×10⁻¹³ / 1.82077×10⁻¹³ | 4.13119×10⁻⁸ / 7.63236×10⁻⁸ | Pass |
| Restricted | 1 | −100.974837653739 | 1.08447×10⁻¹² / 1.07336×10⁻¹² | 3.86114×10⁻⁸ / 8.10461×10⁻⁸ | Pass |

The maximum individual-lens error and absolute error in the twelve-lens sum both pass at every row. The order-24 registered comparison remains a failure: its displaced sums missed by 1.10525×10⁻⁶ (vacuum) and 1.06885×10⁻⁶ (restricted), as recorded in the registration. This order-48 replay resolves those four control rows without changing the 10⁻⁶ threshold; the earlier failure is retained.

## Native gas regression controls

The auxiliary native control reproduced the note 297 reference values: gas terms 51.546217394162 and 33.238594796353; lens terms −67.092117424662 and −66.956165837958; joint terms −15.545900030500 and −33.717571041606. Repeating the joint evaluations at reference efficiency 0.8 left both printed values unchanged.

The 24 conditional native gas integrations passed their registered 10⁻⁶ gates. Columns below are the maximum direct native quadratic error, 160-to-320 order change, and difference from the first evaluator, respectively.

| Geometry | Point | Native | Refinement | Reference | Disposition |
| --- | ---: | ---: | ---: | ---: | --- |
| Vacuum | 0 | 1.81899×10⁻¹² | 2.52953×10⁻¹² | 5.84066×10⁻¹² | Pass |
| Vacuum | 1 | 4.54747×10⁻¹³ | 2.62901×10⁻¹³ | 6.36646×10⁻¹² | Pass |
| Restricted | 0 | 1.36424×10⁻¹² | 3.35376×10⁻¹² | 3.94778×10⁻¹¹ | Pass |
| Restricted | 1 | 2.55795×10⁻¹³ | 2.70006×10⁻¹³ | 4.45155×10⁻¹¹ | Pass |

The separate all-ten-coordinate native control also passed: maximum gas/lens/joint discrepancy was 1.38×10⁻¹¹ for vacuum and 8.35×10⁻¹¹ for restricted. These are fixed-control regressions, not full nuisance-prior integrations.

## Commands and environment

The clean archive was made at the repository root with `git archive --format=tar e12588de62c59f2a4482e68ce2520d12243ca4cc | tar -x -C /tmp/temporal-lens-e12588.CdcQBu`. The commands below ran from `/tmp/temporal-lens-e12588.CdcQBu`, with the native executable built from the pinned release using note 297's C++98 settings. During the Python checks `release_reader` verified every accessed release file against the input manifest; the catalog check found the expected 44 objects and 12 lens files. The decisive commands and suite were:

```sh
g++ -O2 -std=gnu++98 -I"/tmp/temporal-fgas-759723f/src" experiments/cluster_native_control.cpp /tmp/temporal-fgas-759723f/src/clusters.cpp /tmp/temporal-fgas-759723f/src/fgas.cpp /tmp/temporal-fgas-759723f/src/lensing.cpp /tmp/temporal-fgas-759723f/src/wrapper.cpp /tmp/temporal-fgas-759723f/src/xray.cpp /tmp/temporal-fgas-759723f/src/ConfigFile.cpp -o /tmp/temporal-lens-e12588.CdcQBu/te-cluster-control
/tmp/temporal-lens-e12588.CdcQBu/te-cluster-control /tmp/temporal-fgas-759723f/data/fgas.dat
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 /tmp/d42-camb-review/bin/python -m experiments.cluster_native_lens_integral /tmp/temporal-fgas-759723f /tmp/temporal-lens-e12588.CdcQBu/te-cluster-control
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 /tmp/d42-camb-review/bin/python -m experiments.cluster_native_gas_integral /tmp/temporal-fgas-759723f /tmp/temporal-lens-e12588.CdcQBu/te-cluster-control
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 /tmp/d42-camb-review/bin/python -m experiments.cluster_gas_normalization /tmp/temporal-fgas-759723f --native-control /tmp/temporal-lens-e12588.CdcQBu/te-cluster-control
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 /tmp/d42-camb-review/bin/python -m unittest discover -s tests -v
```

The project's README selects `unittest`; all 71 tests passed in 1.737 s. An exploratory `python -m pytest -q` invocation could not run because `pytest` is not installed; it was not the documented runner. The frozen DESI files in the archive retain SHA-256 hashes `7047e522e65232718e44e218ebc1805d010c06058a6e7f1fe1e30b9b432697cd` (`predictions/desi-five-year.md`), `aa5aea8e9002c602dacc1b1bc6871f87a28768d42a4c9974289a407ee6a996fa` (`predictions/desi-five-year-curves.json`) and `a9f7745dfc687618d5e2fb85752efe1437055ebbb81c96a743cf8c6b27754fc5` (`experiments/five_year_distances.py`). Their Git blobs in the source worktree match revision `e12588d`.

## Scope and disposition

The pinned Mantz release and its native likelihood are the computational prior art already recorded in [note 297](../../research/297-cluster-shell-geometry.md) and the [registration](../../predictions/restricted-cluster-gas.md). The adjacent [unequal-curvature junction note](../../research/326-unequal-curvature-radiation-budget.md) and its [transmission review](transmitted-null-junction.md) are present at this revision; the junction evidence does not alter this lens calculation.

I checked all seven local Markdown links across this report and the two junction documents against the clean archive and again against the current worktree; each target exists.

**Empirical viability:** no endpoint preference or absolute adequacy result follows from these fixed points. **Predictive superiority:** not tested here. **Explanatory superiority:** not tested here. **Relevance:** supporting computational evidence for LV3/D40, not decisive. The independent native gas and lens responses agree at registered controls, but the full shared-prior integration, narrow-scatter lens region, independent full evidence calculation and absolute diagnostic remain open. No evidence ratio is reported.

**Preflight:** `app-t3code.slice` started at 1,120 current tasks of 2,769, with cumulative `pids.events max=30487153`. `memory.events` was `low=0 high=65654866 max=0 oom=0 oom_kill=0 oom_group_kill=0`. The last observed task count was 1,126; the PID denial and OOM counters were unchanged. System RAM showed 9.3 GiB available and the filesystem had 9.9 GiB free. The job list showed existing Codex, Unity and browser workers. All numerical jobs ran serially with library threads set to one.
