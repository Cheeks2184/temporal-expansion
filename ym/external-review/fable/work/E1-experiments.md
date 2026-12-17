# Track E1: reproduction of the project's numerical experiments

Reviewed commit `c9669cc`. All thirteen scripts in `ym/experiments/` were read
and then run once, sequentially, from the repository root on 17 December 2026:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1 timeout 900 <python> -B ym/experiments/<script>.py
```

under `/usr/bin/time -v`. Interpreter: `/usr/bin/python3` (3.12.3, NumPy 1.26.4)
for eleven scripts; `~/.cache/ym-research/ym-venv/bin/python` (python-flint
0.9.0) for `purity_threshold.py` and `stress_pair.py`. No network access and no
package installation were needed. Peak memory was at most 102 MB. No script or
other repository file was changed. Raw logs: `experiment-logs/<script>.out.txt`.

This file was written by the lead reviewer from the worker's returned report;
the worker ran the scripts and produced the logs.

## Summary

| Script | Exit | Wall | Arithmetic | Documented values matched? | Circularity or vacuity notes |
|---|---|---|---|---|---|
| area_exchange | 0 | 0.13 s | exact Fraction, prime-log | no numbers documented; passes | optimum checked only at w = delta, plus 2 controls |
| conditional_swap | 0 | 0.01 s | exact Fraction, prime-log | qualitative (replay.md:79) | `ratio*reverse==1` is an identity |
| defect_replica | 0 | 0.01 s | exact Fraction | yes, structure (signed-locality.md:165) | both sides use the same log and multiply helpers |
| filling_geometry | 0 | 3.55 s | exact int and Fraction | qualitative (wilson-filling.md:99) | bound 64 against observed maximum 3.19 |
| odd_line | 0 | 0.14 s | binary64 float | yes, qualitative (coarse-line-audit.md:187) | C = 2.5 and 7.5 hard-coded, about 20-fold slack |
| purity_threshold | 0 | 0.11 s | Arb 160-bit, 4096 cells | yes, all 5 rates (purity.md:20; purity-integrated.md:12) | one-sided lower-bound test |
| replication | 0 | 2.86 s | exact int | yes: 60,480 and 21,840 (extensive.md:149) | count asserts pin the enumeration |
| star_tensor | 0 | 0.09 s | exact Fraction | qualitative (star-band.md:147) | 48/25 envelope not attained (8809/4608) |
| stress_pair | 0 | 0.34 s | Arb 300-bit | yes: all thresholds (finite-stress.md:52-62) | profile formulas hand-coded |
| sweep_pair | 0 | 0.02 s | exact Fraction | yes: 1/18, 5/108 → 0 (replay.md:89) | one 4-bit toy, one insertion |
| thermal_fidelity | 0 | 0.41 s | float64 | yes: 40 pairs on four models; observed 1.04e-17 against "within 1.1e-17" (replay.md:64) | near-static bounds loose |
| wilson_forest | 0 | 0.30 s | exact int and sets | yes: sides 2–8 (wilson-moments.md:141) | counts checked against closed forms |
| wilson_strip | 0 | 1.27 s | float64, complex128, longdouble sums | values match; 8.97e-14 observed against 9.1e-14 quoted (replay.md:60) | "reported" literals pin earlier outputs |

## Per-script notes

1. **area_exchange.py.** Exact identity E[D_A] = 2(KL + KL) on a 2×3
   Ising-type law (64 states). Also Rényi-2 contraction under two exterior
   tilts, empty and full cuts, and a weighted-sum example. Output:
   E[D_A] = ln(2^276/187); optimised quadratic 31/1200 ≤ H = 12832/54675. The
   optimisation check is tautological: weights are set to delta, so the maximum
   equals ‖delta‖²/2 by construction. Supports exact identities on this
   six-site example only.
2. **conditional_swap.py.** Exact identity for two binary contexts; a
   hidden-spin example with I(X:Y|Z) = 0 but I(X:Y) > 0; a signed four-variable
   nilpotent reassembly. `reconstructed == target` is the substantive assert.
3. **defect_replica.py.** Replica identities for a 4-vertex path monomer–dimer
   model with dimer activity −1/20 and 16 defect subsets. The "(fails)" tag in
   the output is a literal string.
4. **filling_geometry.py.** Padding and seam-multiplicity counts for
   R = 2..10: 300 cases, 130,992 normal pairs, 6,095 brute-force seam checks,
   maximum normalised multiplicity 3.1944. No connection fillings and no
   analytic estimates.
5. **odd_line.py.** Float checks on a 3×3 positive transfer with a skew
   insertion. For n = 8 the check is 0.0217 ≤ 0.476, so it would still pass for
   a constant about twenty times smaller. The 132-triple filter check mentioned
   in `coarse-line-audit.md:187` is not in this script and was not run.
6. **purity_threshold.py.** Arb enclosures for five rates. Observed lower
   bounds 0.03184974386, 0.1888201240, 0.3731126380, 0.8285321506, 1.234466018,
   matching `purity-integrated.md:12` to every quoted digit. The script tests
   "rate > claimed" only, so it cannot detect an overestimate. Undetermined Arb
   comparisons evaluate False, so the check fails safe.
7. **replication.py.** Integer inequality (3) of `extensive.md` on 120 seeded
   positive semidefinite nonnegative matrices (n = 2..5), N = 2..12; no
   failures. One non-PSD counterexample is included as a negative control.
8. **star_tensor.py.** Exact two-cell, four-centre toy with a two-bit channel.
   Maximum likelihood ratio 8809/4608 ≈ 1.9117 ≤ 48/25. All constants are the
   script's own.
9. **stress_pair.py.** Arb contraction certificate for a four-equation system
   at t = 1/8, 1/4, 1/2, 1, box radius 2^-132. Observed defect 1.06e-37, step
   3.2e-56, gapped(10) = 5.67e-5, gapless(10) = 24.0000000000. The Bessel
   profile and its derivatives are hand-coded; the worker checked h′ = −zK₀ and
   a′ = −zh against the code.
10. **sweep_pair.py.** Exact four-bit Gibbs toy: 16 exterior pairs pass;
    identity (9) has both sides equal to 1/18; the statistic moves from 5/108
    to 0.
11. **thermal_fidelity.py.** 40 comparisons of total variation against the
    bound on four transfer models (Z3-U1-potential, Gram-3, Gram-4, Gram-5),
    n = 8, 9, b = 2, 3. Brute-force endpoint
    cross-check at n = 6: maximum entry error 1.04e-17. Maximum total variation
    0.289 against bounds 0.41–0.76.
12. **wilson_forest.py.** Exact incidence counts on [0,m]⁴ for m = 2..8: free
    links 4m(m−1)³, forest (m−1)⁴, a bijection to selected faces, a triangular
    integration order, and a rejected wrong order. Combinatorial only.
13. **wilson_strip.py.** Cube-root enumeration against transfer (difference
    ≤ 1.11e-15); a noncommuting reduced group, direct 2.749166392088155
    against compressed 2.749166392088245 (difference 8.97e-14); reversed
    transport 1.818710115642815. The literal "reported" values are constants
    copied from earlier runs. The mass and potential formula is implemented
    twice, so a shared modelling error would not be caught. Reduced groups
    only.

## What these experiments can support

Each is a finite regression of an algebraic identity or a constant. None tests
a four-dimensional Wilson measure, a continuous-group estimate, a scaling law
or a limit. The project's documents describe them accurately as finite
regressions.
