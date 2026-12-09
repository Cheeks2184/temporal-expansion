# Clean verification of `ffbde9d`

**Scope.** Replayed a temporary `git archive` of `ffbde9d5f5b8258e293d82b96073496818a19c1b`, compared with `main` at `41a03e8dd830e2b617132e30b910211b7891e5df`. No repository source was changed. Numerical jobs ran serially with `NUMEXPR_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS`, `OMP_NUM_THREADS` and `BLIS_NUM_THREADS` set to 1.

**Offline suite.** In the clean archive, `python3 -m unittest discover -s tests -v` passed all 71 tests in 1.735 s.

**README experiments.** Parsed the “Reproduce the experiments” command block and ran its 103 no-argument `python3 -m experiments.*` entry points sequentially. All 103 exited successfully in 24.493 s. The runner checked `pids.events` and OOM counters after every entry point; none changed.

**Pinned transfer replays.** Used `/tmp/te-planck-independent/venv/bin/python`, CLASS `/tmp/te-d40-halo/class` (SHA-256 `40ac1cb0def17c654fb30c7e77ae0b350c5d6fa3635727569ad00e0d7514b61b`, matching `data/primary-fits.json`), and existing Pantheon inputs in `/tmp/te-pantheon-transfer`. No data were downloaded and no fit was rerun.

- `python -m experiments.chronometer_transfer /tmp/te-d40-halo/class`: output SHA-256 `acf96c2fab816270920ce52c3b0787a15c7cafb5a4af0e81eaf6803b8f7910b8`; byte-identical to `data/chronometer-transfer.json`.
- `python -m experiments.pantheon_transfer /tmp/te-d40-halo/class /tmp/te-pantheon-transfer`: output SHA-256 `473fdc9a1b7007d9e4dec52b9194f9569bf90d9407b0fb4e47858247a141e0ca`; byte-identical to `data/pantheon-transfer.json`.

Replay outputs remain at `/tmp/te-ffbde9d-chronometer-transfer.json` and `/tmp/te-ffbde9d-pantheon-transfer.json`.

**Documentation and patch checks.** `git diff --check main..ffbde9d` passed. The 10 changed Markdown files contain 532 checked local inline links, all resolving; no unresolved Markdown fragments or reference-style links were found.

**Resources.** The enclosing `app-t3code.slice` was read through the active cgroup-v2 path from `/proc/self/cgroup`. At intake it had 228/2,769 PIDs and 10.3 GiB host `MemAvailable`; at completion it had 797/2,769 PIDs and 5.9 GiB available. `pids.events max` remained `30487153`; `memory.events` OOM, OOM-kill and OOM-group-kill counters remained zero. No process launch denial, OOM or T3 execution block occurred.

**Exceptions.** The directly guessed `/sys/fs/cgroup/app-t3code.slice` path did not exist in this cgroup-v2 layout; the active path and enclosing slice were resolved from `/proc/self/cgroup`. An exploratory broad `/tmp` search reported permission-denied entries in unrelated systemd-private directories; the targeted executable and dataset paths were readable and their checks passed. The pre-existing deletion of `reviews/2026-12-08-primary-fit/explanation.md` was left untouched.

**Concurrent work preserved.** The final status also showed untracked `data/hydrogen-tension.json` and `experiments/hydrogen_tension.py`; these were not present at intake and were left untouched.
