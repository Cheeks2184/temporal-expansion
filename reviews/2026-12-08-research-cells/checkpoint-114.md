# Clean replay of checkpoint 114

Independent execution cell, GPT-6 Luna xhigh. The report below was returned on 2026-12-08 for revision `5a91988a59999fefd8a3dadbcb521548e678a7cf`. The link failure applies to that revision.

R1 clean r1 FAIL

F Archived and verified commit `5a91988a59999fefd8a3dadbcb521548e678a7cf`. The upstream CLASS archive hash matched `35f2599f…420545c`; both patches applied sequentially with matching registered hashes: lapse `3f890492…bd1fce`, matching `165df4fa…ec85de`.

V `python3 -m unittest discover -s tests -v` (archived repo root): **PASS**, 71 tests. The 102 unique module commands in README’s first `sh` block: **PASS**, all 102, Python 3.12.3. `uv run --offline --no-project --with sympy==1.14.0 python -m experiments.pressure_certificate`: **PASS**, coefficients `(233, 171)`. `lake build`: **PASS**, 9 jobs; `lake env leanchecker Lattice`, `Dust`, `Burst`, and `Kinetic`: **PASS**, each exit 0. CLASS `make -j3 class`: **PASS** (one upstream `distortions.c` format-truncation warning).

V Registered replays with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`: `primordial_growth`, `early_transfer_weight`, and `finite_matching`: **PASS**. Growth derivatives were 0.46680586 (vacuum) and 0.45597423 (lapse), synchronous nominal; early-transfer shares were 13.8327%, 0.8291%, 41.7415%, and 2.0324% (nominal); largest finite-matching bound was `8.96074e-11`. Pinned offline `lrg1_resolution` replay: **PASS**; maximum envelope was 0.39639σ for option C and 0.39950σ for option A. No observed growth means or lensing bandpowers were used.

V Markdown relative-path audit: **FAIL**; Markdown-it checked 972 paths across 166 files and found one parsed broken link at `reviews/2026-12-08-research-cells/primordial-growth.md:21` (`(v_b−v_c)` is parsed as the destination). The parent reports correcting this in the working tree; that later version was outside this immutable check.

A Fresh binary, for final integration verification: `/tmp/temporal-class-334/clean-replay-5a91988/class-src/class_public-3.3.4/class` (SHA-256 `d87e1fe645501de4fd7641b62c99bef57a8a465e697c172c5b5aea961aeb4a88`). Logs and source are under `/tmp/temporal-class-334/clean-replay-5a91988/`. No repository files were changed.
