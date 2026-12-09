# Clean offline replay of `6aafea1031893ad9fa84cd44230f3c99a9d48282`

**Fingerprint and scope.** Replayed a temporary `git archive` of integrated main commit `6aafea1031893ad9fa84cd44230f3c99a9d48282`, tree `acd00b9b103dd4d55fe75c2ff160e358e3956272`, extracted at `/tmp/te-replay-169.nUwMow` (5.6 MB). Main was clean at that revision. The shared verification worktree already contained deletion `reviews/2026-12-08-primary-fit/explanation.md`; it was left untouched. This report is the only repository file written by this pass.

**Offline unit suite.** In the archive, ran `python3 -m unittest discover -s tests -v` with Python 3.12.3. All 71 tests passed.

**Documented offline experiments.** Parsed the `Reproduce the experiments` code block in `README.md` and ran its 107 `python3 -m experiments.*` commands serially from the archive. All 107 exited successfully. Numerical-library thread caps were set to one (`OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS`, `MKL_NUM_THREADS`, `NUMEXPR_NUM_THREADS`, `VECLIB_MAXIMUM_THREADS`, `BLIS_NUM_THREADS`, `NUMBA_NUM_THREADS`). No network retrieval was used.

**Optional CAMB deuterium transfer.** Not run: the local Python environment has no CAMB package (`importlib.util.find_spec("camb")` returned `None`). No package was installed and no data were fetched. The experiment source uses only the installed CAMB BBN tables and the shipped fit file.

**Changed Markdown and whitespace.** Compared the ten Markdown files changed between `eb9e44f` and the target. Checked 773 inline links: 536 local targets existed and 237 were external; no local targets were missing. Fragment anchors were not checked. `git diff --check eb9e44f 6aafea1031893ad9fa84cd44230f3c99a9d48282` passed.

**Frozen DESI bytes.** Exact byte comparisons against `eb9e44f` passed for both frozen files. SHA-256 is `7047e522e65232718e44e218ebc1805d010c06058a6e7f1fe1e30b9b432697cd` for `predictions/desi-five-year.md` and `aa5aea8e9002c602dacc1b1bc6871f87a28768d42a4c9974289a407ee6a996fa` for `predictions/desi-five-year-curves.json` at both revisions.

**Resource guard.** `/sys/fs/cgroup/app-t3code.slice` is absent; `/proc/self/cgroup` resolved the enclosing slice to `/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/app-t3code.slice`. Immediately before the replay it showed 374 of 2,769 PIDs, `pids.events max 30487153`, 9,042,516 kB `MemAvailable`, and zero OOM counters. At completion it showed 467 of 2,769 PIDs, the same `pids.events` counter, 8,748,840 kB available, and still zero `oom`, `oom_kill`, or `oom_group_kill`. No process-creation denial or T3 execution block occurred.

**Qualification.** The `restricted_deuterium` transfer remains unverified in this environment because CAMB is unavailable. No other acceptance check failed.

**Lead supplement.** The specialist interpreter used by the scientific referee was available separately. From the same clean archive, with all numerical-library thread caps set to one, the lead ran `/tmp/d42-camb-review/bin/python -m experiments.restricted_deuterium`. Both original table hashes passed. The separations at ΔN=0.002 were 0.217264 and 0.217402 observational standard deviations, and at ΔN=0 they were 0.217210 and 0.217349. The PID-limit counter remained 30487153 and OOM counters stayed zero.
