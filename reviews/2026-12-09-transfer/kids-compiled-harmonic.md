# Independent review of note 408: compiled KiDS harmonic response

**Examined revision:** `cd3ff69f9f7480750dc8268da0b4730a254532ae` (base requested by the job). The repository also had a pre-existing deletion of `reviews/2026-12-08-primary-fit/explanation.md`; it was left untouched.

## Decision

The registered **standalone compiled harmonic-operator check passes**. The check verifies the native KCAP COSEBIs C++ modules against the frozen synthetic reference and identifies the redshift-shift matrix distributed with the pinned MontePython K1K COSEBIs likelihood. It does not run the likelihood or establish measured-shear adequacy.

The protocol at `0e84ba6` is an ancestor of the examined revision and predates the note-408 evaluation. It fixes the Gaussian E spectrum, one-bin setup, 4,097/8,193 log-ell grids, no extrapolation, same continuum norm and per-mode `1e-5` tolerance (`predictions/restricted-kids-response.md`, compiled-check paragraph). The signed 8,193-point native outputs reproduce the values in `research/408-native-kids-harmonic.md`.

| Mode | `|native(8193) − note 405 continuum| / note 405 norm` | `|native(8193) − native(4097)| / note 405 norm` |
| ---: | ---: | ---: |
| 1 | 3.2246122e-6 | 1.9956e-14 |
| 2 | 1.5349354e-6 | 8.4077e-14 |
| 3 | 5.5385384e-7 | 1.7434e-13 |
| 4 | 1.8746509e-7 | 8.9435e-13 |
| 5 | 4.5908750e-7 | 7.0642e-13 |

I computed these ratios directly from the replay output and the full-precision `angular` and `absolute_norm` values retained from note 405 in the provided scratch `results.json`. The largest grid change is `8.9434653e-13`, below the reported `8.95e-13`; all continuum differences are below the registered tolerance. No sign, radian conversion or global scale discrepancy appeared in this one-bin Gaussian check.

## Inputs and replay

The documented source retrieval is sufficient for the tested driver. I compared all 24 module `.cc`/`.h` files and `besselzero04.h` byte-for-byte with the raw files at KCAP commit `36b40c55394caf26021408e71ff74538bfa3d51e`. The five 0.50–300 arcmin weight tables pass `experiments/kids-native-weights.sha256`; each contains one million data rows (plus a header), totaling 241,061,021 bytes. Their Git blob IDs also match the pinned MontePython tree at `7eae7dc49a50d8b3b27e7e4ced6f06fd25671aff`.

`g++ -MM` over the driver and all listed translation units resolves local transitive headers to the downloaded module headers plus `besselzero04.h`; GSL headers are the only additional library headers. The documented C++17 build succeeded after exposing the scratch GSL 2.7.1 development package through `CPATH` and `LIBRARY_PATH`. A first build attempt without those paths failed because this host does not install GSL headers in its default include path; this is an environment prerequisite, not a missing KCAP header. Replaying the independently compiled executable returned the same ten native values. Legacy compiler warnings remain in the upstream source; compilation and execution succeeded.

The 295-byte `SOM_cov_multiplied.asc` is the exact pinned MontePython blob `de046f930fdaf987313428c66de3308547f6f5d1` (SHA-256 `7a0a36040e065f43131f4a208fbda8f8290868eb9867bd2704a86b00f1cad5f1`) and is byte-identical to the KCAP 3x2pt candidate cited in note 405. At the frozen MontePython revision, `K1K_COSEBIs.data` locates that filename under `data/KiDS-1000`, configures five `D_z` nuisances, and gives their prior centers and widths. The likelihood loads this file when a `D_z` nuisance is present, takes its Cholesky factor, multiplies the five latent shifts by that factor, then applies the resulting shifts with `z_mod = z_p + D_z_corr`. Thus the provenance and use as a redshift-shift covariance are confirmed. Although the config/source use the variable name “correlation matrix,” the supplied matrix has non-unit diagonal and is operationally applied as a covariance, not a unit-diagonal correlation matrix. Its identity does not independently validate the calibration estimate or the prior centers/sign for a new analysis.

The upcoming tomographic stage must also respect the K1K config’s flat-cosmology validity restriction. This check itself uses no tomographic projection, nuisance shifts, intrinsic alignments, cosmological power spectrum, measured `VALUE`, MAP output or chain. It does not exercise K1K’s configured 50-node `ell=1..10^4` spectrum grid, the likelihood wrapper, source-redshift projection or a full likelihood score.

## Prior art and relevance

COSEBI filters and their angular/Hankel relation are established methodology: Schneider, Eifler & Krause (2010) introduced the finite-interval E/B integrals, and Asgari et al. (2021) used the same form in the KiDS-1000 analysis. This note contributes a reproducible cross-implementation synthetic check and file-provenance resolution, not a new filter or observational result. **Relevance: supporting** for LV3/O1 survey-response readiness; **novelty: corollary**. It changes neither empirical viability nor comparative predictive standing and leaves the physical scale cuts and O2 comparison open.

Sources: [note 405](../../research/405-kids-covariance-and-filters.md), [note 408](../../research/408-native-kids-harmonic.md), [frozen protocol](../../predictions/restricted-kids-response.md), [pinned K1K configuration](https://github.com/brinckmann/montepython_public/blob/7eae7dc49a50d8b3b27e7e4ced6f06fd25671aff/montepython/likelihoods/K1K_COSEBIs/K1K_COSEBIs.data#L124-L153), [K1K matrix](https://github.com/brinckmann/montepython_public/blob/7eae7dc49a50d8b3b27e7e4ced6f06fd25671aff/data/KiDS-1000/SOM_cov_multiplied.asc), [KCAP 3x2pt candidate](https://github.com/KiDS-WL/kcap/blob/36b40c55394caf26021408e71ff74538bfa3d51e/runs/3x2pt/data_iterated_cov/cosmology/multinest_blindC_EE_nE_w/data/KiDS/SOM_cov_multiplied.asc), [pinned K1K implementation](https://github.com/brinckmann/montepython_public/blob/7eae7dc49a50d8b3b27e7e4ced6f06fd25671aff/montepython/likelihoods/K1K_COSEBIs/__init__.py#L125-L134), [K1K shift application](https://github.com/brinckmann/montepython_public/blob/7eae7dc49a50d8b3b27e7e4ced6f06fd25671aff/montepython/likelihoods/K1K_COSEBIs/__init__.py#L408-L440), [Schneider et al. (2010)](https://doi.org/10.1051/0004-6361/201014235), and [Asgari et al. (2021)](https://doi.org/10.1051/0004-6361/202039070).

## Commands and host evidence

- `git show 0e84ba6:predictions/restricted-kids-response.md`: PASS; the registered spectrum, grids and tolerances match the replay.
- In `/tmp/te-kids-response-bebswd/native-build/`, with `kcap=https://raw.githubusercontent.com/KiDS-WL/kcap/36b40c55394caf26021408e71ff74538bfa3d51e/cosebis/modules`, the loop `for module in COSEBIs WnLog TpnLogRadian Integrate function_cosebis globaldef matrix nrutil ticker timestamp tolower tostring; do for ext in cc h; do curl -fLsS "$kcap/$module.$ext" | cmp -s - "$module.$ext"; done; done`, followed by the same pinned `curl | cmp` for `besselzero04.h`: PASS; all 25 downloaded files match the stated KCAP revision.
- In `/tmp/te-kids-response-bebswd/weights/`, `sha256sum -c /home/joshua/.t3/worktrees/temporal-expansion/t3-caa9e3fd-915f67f8e8dc2306/experiments/kids-native-weights.sha256`: PASS for all five weights; pinned-tree Git blob checks also pass for the weights and redshift matrix.
- In `native-build/`, `g++ -std=gnu++17 -I. -MM /home/joshua/.t3/worktrees/temporal-expansion/t3-caa9e3fd-915f67f8e8dc2306/experiments/kids_native_filter.cc COSEBIs.cc WnLog.cc TpnLogRadian.cc Integrate.cc function_cosebis.cc globaldef.cc matrix.cc nrutil.cc ticker.cc timestamp.cc tolower.cc tostring.cc`: PASS; all transitive project headers are among the documented retrievals.
- In `native-build/`, the documented C++17 build command completed with `CPATH=/tmp/te-kids-response-bebswd/native-build/deps/usr/include` and `LIBRARY_PATH=/tmp/te-kids-response-bebswd/native-build/deps/usr/lib/x86_64-linux-gnu`; the initial command without these GSL search paths failed on missing `gsl/gsl_math.h`. `LD_LIBRARY_PATH=/tmp/te-kids-response-bebswd/native-build/deps/usr/lib/x86_64-linux-gnu ./kids_native_filter.independent /tmp/te-kids-response-bebswd/weights /tmp/te-kids-response-bebswd` then exited 0 and returned the ten expected values.
- An inline Python calculation from `/tmp/te-kids-response-bebswd/independent-native-run.log` and note-405 `results.json`, run from the project root: PASS; all five registered limits pass.

At start, `app-t3code.slice` showed `pids.events max=30487153`, `pids.current=295`, `pids.max=2769`. The latest post-replay snapshot showed `pids.events max=30487153`, `pids.current=289`, `pids.max=2769`; no event increment occurred. Only this review file was added in the repository.
