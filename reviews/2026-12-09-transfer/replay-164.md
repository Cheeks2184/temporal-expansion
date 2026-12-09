# Replay verification for note 164

**Reviewed revision:** `56e904cdb20da3fd88575e4a9ac741f7314dca07` (`Resolve the compactification review and synthesize the restricted-model frontier`)

## Method

Created a clean 5.5 MB source archive with `git archive 56e904cdb20da3fd88575e4a9ac741f7314dca07 | tar -x -C "$archive_dir"`; verification ran from that archive, not the dirty source worktree. Python was 3.12.3. Replay was sequential, with `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, `MKL_NUM_THREADS=1`, `NUMEXPR_NUM_THREADS=1`, `VECLIB_MAXIMUM_THREADS=1`, and `BLIS_NUM_THREADS=1`.

## Results

- `python3 -m unittest discover -s tests -v` — **passed**, 71 tests.
- Executed every no-argument command in the README's first offline `sh` block in order — **passed**, 105 experiment invocations (including the repeated `coordinated_returns` entry). No command in this block failed.
- Checked local links in all 11 Markdown files changed from `e2f837d` through the reviewed revision. The audit covered inline and reference-style relative links: **707 checked, 0 broken**.
- Compared the five-year forecast against `e2f837d`. Both files are byte-identical:
  - `predictions/desi-five-year.md`: SHA-256 `7047e522e65232718e44e218ebc1805d010c06058a6e7f1fe1e30b9b432697cd`
  - `predictions/desi-five-year-curves.json`: SHA-256 `aa5aea8e9002c602dacc1b1bc6871f87a28768d42a4c9974289a407ee6a996fa`
- The active charter keeps the restricted κ=2 lapse–volume question primary and directs microscopic or clock work only when it removes a named assumption or changes a discriminating test. `ROADMAP.md` puts derivation/parsimony, restricted-model validity, empirical coverage, and prospective discriminants in its active queue. `STATUS.md` records the compactification/scale investigation as closed without a cosmic density or material ratio, shelves the finite-clock line absent a discriminant, and names restricted-scalar validity, redshift-drift reach, and scale selection as next decisions. The redirected scope is explicit and coherent.

## Scope limits

This was a replay and documentation verification, not an independent derivation of the supergravity calculations in note 164. README commands requiring arguments, optional scientific packages, external data, solver builds, or caches were not run; those do not appear in the standard no-argument offline block. Passing these checks does not establish the scientific claims beyond their recorded computational scope.

**Disposition:** routine replay checks pass for the specified revision. The pre-existing deletion of `reviews/2026-12-08-primary-fit/explanation.md` in the source worktree was left untouched; verification used the clean archive.
