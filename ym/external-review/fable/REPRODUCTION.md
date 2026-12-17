# Computational and formal verification

Reviewed checkpoint: `research/yang-mills` at `c9669cc763c3d613305dfeec9759d7e3b05e153e`.
Host: Linux, 12 cores, about 15 GB RAM; Python 3.12.3 with NumPy 1.26.4; a virtual
environment with python-flint 0.9.0 (Arb) and mpmath 1.4.1; Lean 4.32.0 with
Mathlib at `81a5d257c8e410db227a6665ed08f64fea08e997`. Everything below was run
on 17 December 2026 in the review worktree. Nothing in `ym/experiments/`,
`ym/formal/` or any other research file was modified.

## 1. Verdict in brief

- **The project's Lean library builds, replays under the kernel and uses only
  the three standard axioms.** I ran this myself. It verifies elementary
  inequalities and no analytic estimate.
- **All thirteen project experiments run, and the eight with documented
  numbers reproduce them.** They are regression checks of identities on toy systems. None
  tests a claim about a four-dimensional Wilson measure.
- **The first numerical tests of the project's actual lattice theorems were
  written by this review**, and they agree with the theorems. They are evidence
  about typical behaviour on small lattices, not verification.
- **The proofs of the external Lean construction were not replayed**, by the
  project or by this review. The project compiled the October public library
  and the statement files of the November submission.

## 2. Lean replay (run by the lead reviewer)

Command, from `ym/formal/` with the pinned Mathlib packages linked from the
existing local cache:

```sh
export LEAN_NUM_THREADS=1 RAYON_NUM_THREADS=1
lake build
lake env leanchecker --verbose MassGap
lake env lean -j1 Audit.lean
grep -n -E "sorry|admit|axiom |native_decide|unsafe|implemented_by|@\[extern" -r MassGap MassGap.lean Audit.lean
```

Full output: [`work/lean-replay.txt`](work/lean-replay.txt).

| Check | Result |
| --- | --- |
| `lake build` | "Build completed successfully (2549 jobs)", exit 0 |
| `leanchecker` | Replayed `MassGap.Retained`, `Dyadic`, `Band`, `CausalStrip`, `Thermal`, `MassGap` |
| Axioms of all 20 exported theorems | `propext`, `Classical.choice`, `Quot.sound` only |
| Forbidden tokens | None found |

**What the Lean theorems say, against what they are cited for.**

| Module | Theorems | Formal content | Cited for | Share of that result covered |
| --- | --- | --- | --- | --- |
| `CausalStrip` | `lower_sheet`, `center_le`, `upper_center`, `misses_complex_strip` | In a real normed space with a unit vector: a hyperboloid whose sheets enclose the stated region misses the complex strip \|Re z⁰\| + ‖Im z‖ < m − 2P⁰ | D (`stress.md`; ledger row F) | The last inequality only. Not the analytic completion theorem, the Fourier supports or the Ward identity |
| `Dyadic` | `double_iterate`, `double_bound`, `dyadic_hole`, `nonlinear_hole` | A scalar doubling recursion and exclusion of mass of a finite measure below a rate | B (`sphere.md` §3) | The arithmetic of the iteration. None of the physics |
| `Thermal` | `gram_coordinate`, `thermal_entry`, `thermal_pair_bound`, `packed_trace` | A trace summation bound from Gram-row budgets | LP (`log-period.md` §2; ledger row TT) | One summation step |
| `Retained` | `polynomial_late`, `late_ratio`, `late_chord`, `even_to_all`, `endpoint_chord`, `endpoint_hole` | Log-convex nonnegative sequences with a common late rate; a hole passes to a limit | SG (`retained-gap.md`; ledger row SE) | Sequence logic only |
| `Band` | `orbit_convex`, `retained_complement` | For a bounded symmetric T and commuting contraction Q, a distance hypothesis gives ‖TQv‖ ≤ q‖Qv‖ | RB (`retained-band.md` §6) | A thirty-line operator lemma |

Tracks M1a, M1b, M2 and M8 read the statements against the prose and found the
correspondence faithful. In every case the formalised step is the easy one.
No Lean statement mentions a gauge group, a lattice measure or a field. The
ledger labels rows F, SE and TT "proved-formal"; that is accurate for the
lemma and must not be read as covering the result it supports. There is no
machine-checked link to the external Lean library.

## 3. The project's thirteen experiments (track E1)

Each script was read, then run once from the repository root with

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 900 <python> -B ym/experiments/<script>.py
```

Logs with exit code, wall time and peak memory:
[`work/experiment-logs/`](work/experiment-logs/). Per-script notes:
[`work/E1-experiments.md`](work/E1-experiments.md), written up by the lead
from the worker's returned results.

| Script | Exit | Time | Arithmetic | Documented values reproduced? | What it actually tests |
| --- | --- | --- | --- | --- | --- |
| `area_exchange.py` | 0 | 0.13 s | Exact rationals | No numbers documented; passes | An identity on a 2×3 Ising-type law with 64 states |
| `conditional_swap.py` | 0 | 0.01 s | Exact rationals | Qualitative | Two binary contexts and a hidden-spin example |
| `defect_replica.py` | 0 | 0.01 s | Exact rationals | Yes (structure) | A 4-vertex monomer–dimer model |
| `filling_geometry.py` | 0 | 3.55 s | Exact integers | Qualitative | Padding and multiplicity counts for R ≤ 10. No group-valued field |
| `odd_line.py` | 0 | 0.14 s | Floating point | Qualitative | A 3×3 transfer matrix. The asserted constant has about twenty-fold slack |
| `purity_threshold.py` | 0 | 0.11 s | Arb, 160 bits | Yes, all five rates | Interval lower bounds for five constants. One-sided: it cannot detect an overestimate |
| `replication.py` | 0 | 2.86 s | Exact integers | Yes (60,480 and 21,840 cases) | An integer inequality on matrices of size ≤ 5 |
| `star_tensor.py` | 0 | 0.09 s | Exact rationals | Qualitative | A two-cell, four-centre probability toy. No gauge theory |
| `stress_pair.py` | 0 | 0.34 s | Arb, 300 bits | Yes, all thresholds | A contraction certificate for a four-equation system (one tensor component at four times) |
| `sweep_pair.py` | 0 | 0.02 s | Exact rationals | Yes (1/18; 5/108 → 0) | A four-bit Gibbs toy |
| `thermal_fidelity.py` | 0 | 0.41 s | Floating point | Yes (40 pairs; 1.04e-17 against "within 1.1e-17") | Four small transfer models |
| `wilson_forest.py` | 0 | 0.30 s | Exact integers | Yes (sides 2–8) | Link and plaquette counts on a box. No integrals |
| `wilson_strip.py` | 0 | 1.27 s | Floating point | Yes; 8.97e-14 observed against "within 9.1e-14" quoted | Two reduced finite-group models |

Observations.

- No discrepancy was found. The one number that differs in a digit is a
  documented bound, and the observed value is inside it.
- Several checks are weak as tests: `conditional_swap.py` asserts an identity
  that holds by construction; `area_exchange.py` checks an optimum only at the
  point where it is attained by construction; `wilson_strip.py` asserts
  literals copied from earlier runs, which confirms repeatability, not
  correctness, and implements its model twice, so a shared modelling error
  would pass.
- The scripts are honestly described in the project as finite regressions. The
  concern is how they are cited: a ledger row that lists an experiment next to
  a theorem can suggest numerical support that does not exist.

## 4. Independent numerical tests written by this review

All scripts are under [`scripts/`](scripts/) with outputs beside them or in
`work/experiment-logs/`. Commands and outputs are recorded in each track
report. These are the tests that bear on the main results.

| Result | Test | Outcome | Track |
| --- | --- | --- | --- |
| D | Hypothesis (8) and the two-particle amplitude of T₀₀ for the free massive scalar; random admissible hyperboloids | Commutator identity converges to within 3·10^-11 as the smearing plateau widens; amplitude vanishes only at zero total momentum, so the threshold is 2M; no admissible hyperboloid enters the strip | M1a, lead |
| B | Normalised third moment L(t) for the free scalar | L falls from 0.0378 to 3·10^-4; the bound climbs to 0.91 M at t₀ = 64/M; the massless field correctly fails | M1b |
| P | The bootstrap inequality on the 4D free scalar and the exact 2D Ising model | Held on about 3,800 steps; gapless controls fail (0.376, ≤ 0.141, 0.4561) | M2 |
| WF | Explicit SU(2) filling of a uniform abelian field; cooling | Action between 20 and 25 times f^{3/2}R³ on eight (h,N) pairs; boundary links reproduced to 10^-15 | M3 |
| WF-q | Static monopole boundary data, U(1) against SU(2) | U(1) keeps a plaquette of angle π/3 in every slice; SU(2) unwinds it | M3 |
| WM | SU(2) heat bath with Haar-random boundaries (n = 2–4) and with flux and centre-vortex boundaries (to n = 6) | Ratio to n^{-2} + √(p/β) in [0.34, 1.19] for n = 2–4; equipartition β⟨E⟩ = 3h/2 confirms the count of free directions; the vortex family saturates n^{-2} | M4, R1 |
| UV | SU(2) and U(1) Monte Carlo on 4⁴ and 6⁴ tori | Chord covariance matches lattice Maxwell theory to 0.1–0.3% at β = 256, for three trees | M5a |
| EX, LR | Gaussian slice marginals; optimised finite-range Gaussians | Precision ∼ 2\|k\|; best finite-range affinity matches the claimed exponent order | M5b |
| ST | U(1) and SU(2) heat bath up to 8⁴ and 16×4³ | Ratio to min(1,(r/β)²) in [0.19, 6.2] for β from 1.5 to 32 | M5c |
| HT | Lattice Gaussian mode sum; exact one-plaquette SU(2) transfer matrix | Stefan–Boltzmann constant and its 8/21 lattice correction recovered; the colour-singlet projection is visible at small volume | M5c, lead |
| CG, CT | U(1) and SU(2) (fundamental and adjoint) on 12⁴ and 16⁴; separately, an exact conditional chain for the small-ball estimate | Screening length over √β constant across a factor 32 in β (1.31–1.48 for U(1)); β·λ₁ → 0.46, 1.42, 3.72; in the exact chain the conditional small-ball probability is constant for β from 4 to 4096 | M6, R2 |
| BS | Local minimum and saddle on a 3⁴ lattice; string method for SU(5) | Star is a minimum for SU(5) and SU(10), unstable for SU(3) and SU(4); saddle at 6m_n/n within 0.05% | M7, lead |
| SG, RB | Two-leg Ising ladder; Gaussian field with block-noise retention | Retained gap 1.0106 against full gap 0.0106; hypothesis holds when massive and fails when massless | M8 |
| CS, PA, CL | 1D Ising and Gaussian chains with retention; random search for the sharp constant | Shielded-information rate stays positive at criticality; sharp constant 2^{1−2/p} reproduced | M9 |
| LD, ED, SW | Gaussian retention; Ising heat-bath sweeps; exact enumeration | Unit conversion confirmed; criteria fail in the massless case; sweeps explode below T_c in 2D | M10 |
| Counterexamples | Exact rational reconstruction of `purity-cube`; enumeration for the others | All checked properties hold | M11 |
| Faizal–Shabir sign | One coarsening step of the paper's own flow equation | (g′−g)/g³ = +0.0483, opposite to the paper's (10.55) | C2, lead |

**The lead reviewer's own script.**
[`scripts/lead/lead_checks.py`](scripts/lead/lead_checks.py), output in
`scripts/lead/lead_checks.out.txt`. Selected lines, two of them abridged:

```
[D] admissible samples: 16618; min(M-|a|) = 0.536060; claimed lower bound m-2P0 = 0.400000
[WF] sup of dyadic sum / min(H, H^(3/4)) over tested range = 2.1424
[WF] sup_R z_0 for C=5 over R = 2^1..2^199: 80.000 (bounded: 16C + small)
[BS] n= 5 cos(2pi/n)=+0.3090 local min=yes A=4.1459 b=2.3219 xi=9.6265
[BS] n=10 cos(2pi/n)=+0.8090 local min=yes A=1.1459 b=9.2878 xi=10.6428
[BS] SU(5): min second derivative at centre element over 2000 directions = +0.06180; predicted cos(2pi/n)/n = +0.06180
[BS] SU(4): min second derivative ... = +0.00000;  SU(3): ... = -0.16667
[FS] g=0.1: coarse step (g'-g)/g^3 = +0.04832; fine step = -0.04825; beta0 log b = 0.04828
[HT] photon-gas log Z / (V T^3) = 0.21932454; pi^2/45 = 0.21932454
ALL LEAD CHECKS PASSED
```

## 5. What numerical agreement does and does not show

- The theorems are asymptotic, with thresholds such as β ≥ 10^301. No
  simulation reaches that regime. Agreement at β between 4 and 65,536 shows
  that the claimed scaling describes typical behaviour there and that the true
  constants are of order one. It does not test the proofs.
- Rare-event statements (the Lifshitz tail, the extensive overlap bound) are
  out of reach of simulation.
- No inequality in the lattice theorems has an explicit constant, so no
  simulation could have falsified one. A violation of the scaling would have
  been informative; none was seen.
- Cooling and annealing give upper bounds on minimal actions only. One
  annealing run ended in a non-global stationary state, and paired chains in
  another track often ended in different local minima. No simulation certifies
  a minimiser.

## 6. What was not reproduced

- The external Lean submissions (October and November 2026). The project
  reports partial local builds of public statement files; this review built
  nothing there.
- The project's integrity script `ym/sources/audit.py` was not rerun by the
  lead. Track X1a ran its own check of the pinned sources and reproduced the
  one documented hash mismatch.
- Arb certificates were rerun, not independently re-implemented, except that
  track M2 recomputed the purity constants by another route (0.03275 against
  the certified lower bound 0.03185 for the .943 threshold).
- No constant of any lattice estimate was computed.
- Review-track scripts were run by the tracks that wrote them. The lead reran
  only `scripts/lead/lead_checks.py` and the Lean replay.
