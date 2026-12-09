# Material-clock replay at `3c7a887`

## Scope and environment

Replayed revision `3c7a887e67ff399586d24a999072d9bfc8391a63`; its parent is `e0d8736e46a068f1cf73537709f786ce317eb264`. All code checks ran serially from a clean `git archive` extracted to `/tmp/clock-replay.TGE2z9`, then removed. The shared checkout's pre-existing deletion of `reviews/2026-12-08-primary-fit/explanation.md` and untracked `reviews/2026-12-09-transfer/four-form-and-charged-wave-review.md` were left untouched.

Environment: Python 3.12.3, NumPy 1.26.4. At the start, `app-t3code.slice` had 470/2769 processes; available memory was 9 GiB. Its `pids.events` max counter was 30487153, and `memory.events` reported high=65647349, max=0, oom=0, oom_kill=0, oom_group_kill=0. The end readings had 466/2769 processes, 9.9 GiB available, and unchanged event counters. No execution denial or OOM occurred. BLAS/OpenMP thread counts were set to one for every Python command.

## Replays

- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -m unittest discover -s tests` — PASS, 71 tests in 1.695 s.
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -m experiments.current_clock` — PASS. The script uses only `math` and its standard-library helper. At density/transition 0.1, 1 and 5 it reproduced cycle-averaged `w` = −0.00999800, −0.49999375 and −0.96119720. Finite-gap squared lapse values were 1.02250001, 2.12500055 and 26.62500156, agreeing with soft-limit values 1.02250000, 2.12500000 and 26.62500000 within the script's stated tolerance.
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -m experiments.charged_clock_waves` — PASS, all 12 samples and internal secular-root/full-matrix assertions. For the nontrivial occupied point A=1, k=0.05, the note 210 criterion is `F(0,k)<0`; replay gives `F(0,k)=−0.22463216`, and both the secular solve and direct linear-matrix eigensolve give growth rate 0.00443582. At A=0.5, k=0.05, `F(0,k)=+0.31884196` and both rates are zero, matching the same criterion. These are numerical checks of the sampled model, not a formal proof or a cosmological-time instability claim.

Commands ran in `/tmp/clock-replay.TGE2z9` at the revision above. Only this review report was added to the shared checkout after the checks.
