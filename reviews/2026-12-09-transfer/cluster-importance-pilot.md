# Registered cluster-importance pilot replay

**Result: blocked before proposal evaluation.** The clean source archive was made from `05cf7cde0966ed1f11908d8536788bd10ede9293`. The registered input directory identifies author release `759723f51e236f1932648fbe32bd86b207694196`.

From `/tmp/cluster-pilot-archive-05cf7cd`, the requested single-thread command

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 -m experiments.cluster_importance_pilot /tmp/temporal-fgas-759723f
```

stopped at `import scipy` with `ModuleNotFoundError: No module named 'scipy'` (`/usr/bin/python3`, Python 3.12.3). It produced no proposal. Accordingly, no fitted values or partial proposal are recorded in `data/cluster-importance-pilot.json`; the requested weight, finite-count and eigenvalue checks remain unrun. No dependency was installed.

The required clean-archive test command,

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 -m unittest discover -s tests
```

passed: 71 tests in 1.708 seconds. Before attempting the numerical run, all 49 pinned release files (5,595,222 bytes total) matched both their registered SHA-256 and Git blob hashes.

The independent documentation controls passed: the two DESI DR2 files retain the same Git blobs at `05cf7cd` and `main` (covariance `fd8e5697ab61379b07b52efb781ea6713417a4d9`; mean `8aff444fdb42c0946342aa0011ab287eda097c4c`); 1,042 local links in 12 Markdown files changed from `main` resolved.

The project `app-t3code.slice` preflight had `pids.current=1167`, `pids.max=2769`, `pids.events max=30487153`, and `memory.events max=0, oom=0, oom_kill=0, oom_group_kill=0`. After the failed pilot and test run, `pids.current=1098`; the PID event counter remained `30487153`, and all memory max/OOM counters remained zero. No new PID denial or OOM was observed.

**Scope of objection.** The absent SciPy import blocks fitting and therefore prevents validating the registered seed/size, twelve normalized sensitivity columns, finite likelihood counts, proposal scale eigenvalues, and effective sample-count range. The passing unit suite, pinned inputs, DESI blobs and local links do not substitute for that computation. This artifact records integration status only and carries no observational score or cosmological conclusion.
