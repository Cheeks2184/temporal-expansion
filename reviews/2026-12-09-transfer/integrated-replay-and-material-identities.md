# Independent computational replay

GPT-6 Luna, xhigh, priority. Returned report for main `11e5aa9` and candidate `81f6d30`.

**Read-only verification passed.** I made no project-file changes.

- On clean main `11e5aa9`, the documented command `python3 -m unittest discover -s tests -v` passed: **71 tests**.
- On candidate `81f6d30`, `python3 -m experiments.compact_winding_response` returned `0`, `37/12`, and `−111/400`.
- I reused the repository’s prior validation record for **109 experiments and seven Lean libraries**; the candidate adds no Python or Lean changes. [Review ledger record](../../ledgers/review.md)
- Both frozen DESI forecast files match `eb9e44f` byte-for-byte in both checkouts.
- Local links in changed Markdown resolved against each revision’s tracked files: **378 checked on main and 146 on the candidate; none broken**.
- Independent differentiation gives \(\rho''=-3Rd^2n/(n^2+d^2)^{5/2}\). At sample coordinates with \(\beta=d=1, R=10\), the fixed-charge identity held with zero residual; the compression gradient coefficient was negative while the material kinetic coefficient was positive, yielding a negative sound-root product. These are algebra and sample-coordinate checks, not a formal proof or a scientific promotion. SymPy was unavailable, so I derived and evaluated the expressions directly.
- Resource counters stayed at `pids.events max=30487153`; OOM counters remained zero. The main checkout is clean. The candidate still has the pre-existing deleted review file; I left it untouched.

No follow-up is required for this verification pass.
