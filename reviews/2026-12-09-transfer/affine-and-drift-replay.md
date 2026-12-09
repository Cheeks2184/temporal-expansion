## Clean archive verification: `c220ff4`

Revision tested: `c220ff4efe760fb14e0847db4b7dd558cf8a1a3c`, extracted from `/home/joshua/temporal-expansion` into a clean temporary archive. No external data was fetched, and I made no tracked edits.

With `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1`, I ran:

```sh
python3 -m unittest discover -s tests -v
python3 -m experiments.restricted_radio_drift
python3 -m experiments.restricted_redshift_drift
python3 -m experiments.plane_winding_compression
python3 -m experiments.crossing_clock_constraints
```

All commands exited 0. Unittest discovery passed **71 tests**. The replays reproduced the recorded values, including radio-drift profiled separation `0.013960`, high-redshift-drift profiled separation `0.013960`, plane-winding second-derivative differences `−0.0648390` and `−0.1729041`, and crossing-constraint errors below `5.2e−7` on both grids.

All **412 distinct local links** in the eight changed research and ledger Markdown files resolved to tracked files at `c220ff4`. `predictions/desi-five-year.md` is unchanged from `f3b2bf3`; both revisions have SHA-256 `7047e522e65232718e44e218ebc1805d010c06058a6e7f1fe1e30b9b432697cd`.

The enclosing slice had `pids.max=2769`; its PID max-event counter remained `30487153` throughout, and OOM counters remained zero. Final available memory was about `9.7 GiB`, with `11 GiB` free on disk. No PID denial, OOM, or T3 execution block occurred.

**Workspace qualification:** The requested T3 checkout was already dirty at the start. Its observed HEAD changed from `c220ff4` to `f2122a2b6f4a42bfe248a52504a45b0027760e68` during this verification; the final status showed a deleted review file. I did not edit that checkout. The results above come from the clean archive of the requested immutable `c220ff4` revision.


