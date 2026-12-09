# Clean replay: checkpoint 4545abf

Execution verification of research revision `4545abfed4b72294c8ebadaf43216fa753f09517` (commit: “Bound invariant vacuum repairs and integrate conditional cluster masses”). The worker assignment was a routine numerical replay, distinct from an independent scientific review. The execution interface did not expose the configured model or effort. The worktree was already at the target revision. A clean temporary archive was extracted to `/tmp/replay-4545abf.hyyVX0`; the public likelihood release was `/tmp/temporal-fgas-759723f`.

From the named worktree, the archive command was `archive=$(mktemp -d /tmp/replay-4545abf.XXXXXX); git archive 4545abfed4b72294c8ebadaf43216fa753f09517 | tar -x -C "$archive"`.

## Resource gate and workspace

`/sys/fs/cgroup/app-t3code.slice` was not a mounted path in this cgroup namespace. I read `/proc/self/cgroup` and inspected the enclosing slice at `/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/app-t3code.slice` before numerical work: `pids.current=1163`, `pids.max=2769`, `pids.events max=30487153`, `memory.events max=0, oom=0, oom_kill=0`, and `MemAvailable=8,581,780 kB`. These match the supplied PID-event baseline and zero-OOM condition. Disk inspection showed 11 GB available; the worktree was 12 MB and the local release 8.1 MB.

An unrelated Playwright job (PID 905605) was active when the first direct-quadrature command returned its first nine lens rows. I stopped launching checks, did not terminate that process, and waited until PID 905605 exited before computing the remaining three rows. The direct results below retain the nine completed rows and append those final three. No process-creation denial or OOM occurred. The worktree already contained a deletion of `reviews/2026-12-08-primary-fit/explanation.md` and untracked `research/306-population-selected-modulus.md`; both were preserved.

## Checks

- From `/tmp/replay-4545abf.hyyVX0`, ran `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 -m unittest discover -s tests`: **71 tests passed** in 3.394 seconds.
- Ran `python3 -m experiments.cluster_mass_integral /tmp/temporal-fgas-759723f` with all numerical-library thread counts set to one. At scatter 0.17, the production transformed sum was `−98.85483709405979`, and its direct 192-point mass sum was `−98.85483785670407` (difference `7.63×10⁻⁷`). At scatter 0.0001, transformed orders 12 and 24 summed to `−99.99466608057278` and `−99.99466608016718`, respectively (change `4.06×10⁻¹⁰`).
- Independently recomputed all twelve floor integrals directly in log mass, without calling `probability_integral` for this evaluation. For each of the 1,000 paired draws per lens, I bisected the zero of `t(m)−ln(calibration)` on `[30,39]`, then integrated the actual Gaussian times the reference shear likelihood on a clipped window, uniformly parameterized in mass. Composite Simpson quadrature used 1,600 and 3,200 intervals per window. The 12,000 draw roots were all bracketed; no window touched the prior boundary. The smallest endpoint residual was 24 scatter units, so the omitted Gaussian tails were negligible. The two direct resolutions changed any per-lens log result by at most `5.7×10⁻¹⁴`.

| Lens | Direct 3,200 | Transformed 24 | Direct − transformed |
| --- | ---: | ---: | ---: |
| a1835 | −3.093155536349 | −3.093155536350 | +4.6×10⁻¹³ |
| a2204 | −8.340791152483 | −8.340791152486 | +2.4×10⁻¹² |
| macs0429.6−0253 | −10.687492836966 | −10.687492836965 | −6.2×10⁻¹⁴ |
| macs1115.8+0129 | −11.243352262331 | −11.243352262331 | +7.1×10⁻¹⁴ |
| macs1423.8+2404 | −11.486271591240 | −11.486271591240 | −1.9×10⁻¹³ |
| macs1427.2+4407 | −7.570699557413 | −7.570699557413 | −2.6×10⁻¹³ |
| macs1532.8+3021 | −9.467691834992 | −9.467691834991 | −8.2×10⁻¹³ |
| macs1621.3+3810 | −4.405056184550 | −4.405056184550 | −2.1×10⁻¹³ |
| macs1720.2+3536 | −4.127558792386 | −4.127558792386 | −2.4×10⁻¹³ |
| ms2137.3−2353 | −6.759777822138 | −6.759777822138 | −6.4×10⁻¹³ |
| rxj1347.5−1145 | −10.677489223010 | −10.677489223025 | +1.5×10⁻¹¹ |
| rxj2129.6+0005 | −12.135329286293 | −12.135329286294 | +3.0×10⁻¹³ |

From the displayed per-lens values, the independent direct sum is approximately `−99.99466608015`; the production transformed sum is `−99.99466608017`. The largest per-lens discrepancy is `1.50×10⁻¹¹` (`rxj1347.5−1145`). The rounded table supports the reported digits; the summed direct value is approximate at the last shown digits.

The fixed-point baseline was reused from the prior [note 304 replay](trapping-cluster-replay.md), which checked the native C++ control against the independent Python implementation at default and released mass centers. Because this checkpoint refactors the Python mass helper, I reran that current evaluator at both center settings. Its four joint values (`−15.545900025519`, `−33.717571036629`, `−14.029762183343`, `−32.279274584128`) match the previous Python baseline at printed precision and remain within `5.0×10⁻⁹` of its checked native values. I did not rebuild the native executable.

- A relative-link audit of the ten Markdown files changed by the checkpoint checked 1,157 local links with zero missing or escaping targets. The report links were checked after this file was added.
- `git diff --exit-code 711e102 4545abfed4b72294c8ebadaf43216fa753f09517 -- predictions/desi-five-year.md` passed. Both revisions resolve that frozen file to Git blob `1c372278eb5a5de93fddbf45fbec2a03cbb4b1b6`; no DESI or five-year path appears in the revision diff.

One preliminary release-size probe passed a string where `catalog` requires a `Path` and returned `TypeError`; I corrected the argument immediately. No check or reported value relies on that failed probe.

## Note 305 cross-check

The chiral counts and the two sharp examples in [note 305](../../research/305-invariant-vacuum-and-anomaly.md) match the [independent scientific report](exchanged-vacuum-global-anomaly.md). With `d=n−m=7 mod 16`, the smallest positive excess is seven, so each nonempty invariant F-flat germ has at least seven complex dimensions. The nearest negative excess is nine, giving a source-image deficit of at least nine complex dimensions in the report’s local Hausdorff/dimension sense. Seven even singlets attain the flat-direction bound. Nine odd singlets with cubic superpotential attain the source-deficit bound at `b=0`; the origin is isolated despite its vanishing Hessian, and the nine independent source values must match for this invariant vacuum. I found no count or example error. The report’s qualifications about local source images and singular roots are consistent with the note.

## Relevance and limits

This is a supporting, conditional numerical check for the twelve-mass integration in LV3/D40 and a supporting mathematical-corollary consistency check for LV1/D49. The floor calculation uses the auxiliary geometry and fixed shared parameters; it does not perform the registered nuisance marginalization, compare the two cosmological endpoints, or establish an empirical cosmology result. The note 305 cross-check adds no new physics claim. No source code was changed and no commit was made.
