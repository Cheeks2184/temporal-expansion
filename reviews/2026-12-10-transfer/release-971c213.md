# Independent release replay at 971c213

**Assignment.** GPT-6 Luna at xhigh in the configured priority worker role verified the pre-integration archive. The original worker return follows.

> R1 release r1 OK
>
> F The tested archive is commit `971c213fbf892f31f168934ddcfe04a588122a9c`, SHA-256 `02f3ce09372940645774f09d2417da4bf6698cef4e7b5d2ecd09d52de8cd36d6`. No source edits were made.
>
> V `python3 -m unittest discover -s tests -v` in `/tmp/te-release-971c213.EGzabH`: **PASS, 77 tests**. All 29 workflow experiments passed. `lapse_gradient_replay.py` and `python3 -m experiments.conserved_local_tide`: **PASS**; tide coefficient `0.0997137999`, vacuum residuals at or below `2.31e-16`.
>
> V Old and new KiDS design modules passed using the pinned inputs and specified Python environment. The fresh 75-row, 9-column split table is byte-identical to the archived table: SHA-256 `52e58614502f9cccdaa6ccda964a90393434efd9a7e1e526bd64693f880bce2b`. Design convergence passed; finite-bias certificate was `1.19414638–1.19467653`.
>
> V In `formalization/`, the default `lake build` passed, as did `lake env leanchecker Lattice`, `Dust`, `Burst`, and `Kinetic`. Target commit whitespace check passed; 970 changed-document relative links resolved.
>
> V Enclosing cgroup start → end: `pids.events max` 30,487,153 → 30,487,153; `pids.current` 528 → 531; `pids.max` 2,769; memory current 7,216,693,248 → 7,303,450,624 bytes; memory max unlimited. Memory high counter remained 65,693,685; max/OOM counters stayed zero. `/tmp` free space was 7.0G → 6.9G.
>
> E Initial command issues were corrected: pressure certificate needed the cached SymPy path; KiDS needed module invocation; `lake build -j 1` is unsupported, so targets were built serially before the successful default build. During verification, the shared source worktree advanced to `a4a02626f9d3c9560bb6381ed7314a25ee45e003` and now has additional changes. Results apply to the archived 971c213 revision only; the later modified `experiments/conserved_local_tide.py` was not verified.

**Lead reconciliation.** The worker's tidal log includes 3.60×10⁻¹⁶ at two vacuum readouts. The maximum absolute vacuum residual is below 4×10⁻¹⁶ as recorded in note 425. The interval 1.19414638–1.19467653 describes the *range across grids*; the width of the primal–dual certificate on each grid is below 10⁻⁴. Both corrections preserve the registered decisions. The later 6b4191b clean archive separately passed all 77 tests, 29 workflow experiments, the tidal and finite-path replays, both independent new material/source replays, the composite KiDS calculation, Lean build and four proof checkers.
