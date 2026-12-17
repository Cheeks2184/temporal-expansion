# Verification boundary and replay

Use an external directory, by default $HOME/.cache/ym-research. [audit.py](audit.py) pins full Git revisions and document hashes. The public archive names are preserved. October and November Lean archives and the October group repository carry Apache 2.0 licenses with notices. Inspect third-party licenses as well. No permission to redistribute the manuscript or other PDFs is assumed. No externally licensed sources or build products are copied into this project.

From the project root, with Python 3.10+, Git and curl, fetch into a **new** directory. Skip the fetch for existing checkouts.

```bash
export YMC="$HOME/.cache/ym-research"
mkdir -p "$YMC"
curl --fail --location https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf -o "$YMC/jaffe-witten.pdf"
python3 - <<'PY'
import os, pathlib, runpy, subprocess
for name, rev in runpy.run_path("ym/sources/audit.py")["PINS"].items():
    dest = pathlib.Path(os.environ["YMC"]) / name
    dest.mkdir(exist_ok=False)
    subprocess.run(["git", "init", "-q", dest], check=True)
    for args in (["fetch", "--depth=1", "https://github.com/yang-mills-group/" + name, rev],
                 ["checkout", "--detach", rev]):
        subprocess.run(["git", "-C", dest, *args], check=True)
PY
python3 ym/sources/audit.py "$YMC"
```

**Local outcomes.** The public October and November manifests match all 9,507 and 37,673 entries respectively. October's challenge manifest matches 8/8. Its historical verified-sources record matches 19/20. PublicTheory.lean hashes to 94111ad2… in both public copies and in the group's pre-comparison snapshot. The older record and joint-check log use 3940e8dd…. Full hashes and the expected mismatch are explicit in the script. A separate Luna check found no matching earlier bytes in the two local shallow repositories. Cause unresolved. Do not equate the historical replay with proof of these exact bytes or infer that a current theorem failed. The currently archived group inputs also passed the group's integrity stage, including the four normalized OS declaration comparisons.

```bash
export LEAN_NUM_THREADS=1 RAYON_NUM_THREADS=1
OCT="$YMC/OpenAI-YM-20261028"
NOV="$YMC/OpenAI-YM-20261104/lean"
(cd "$YMC/YM/submissions/openai-20261028" && python3 scripts/verify.py integrity --source "$OCT")
(cd "$OCT" && lake exe cache get && lake build WilsonPublic &&
 lake env lean -j1 verification/CompactCheck.lean)
(cd "$NOV" && lake exe cache get && lake build +YangMills.Existence &&
 lake env leanchecker --verbose YangMills)
(cd ym/formal && lake exe cache get && lake build &&
 lake env leanchecker --verbose MassGap && lake env lean -j1 Audit.lean)
```

Lean 4.32.0, Mathlib 81a5d257c8e410db227a6665ed08f64fea08e997. Locally the three projects reused the same pinned dependency checkouts and Mathlib cache by a symlink under ignored .lake directories. The October public library and both auxiliary compact coefficient and remainder results compiled. Their audit returned propext, Classical.choice and Quot.sound. The November public **definitions** imported by YangMills.Existence compiled and leanchecker replayed the 18 locally built YangMills modules in their import environments. The project's own geometry proofs also built, replayed and printed only those three standard axioms. The local checker uses Lean's kernel, with imported declarations trusted in ordinary mode. It is not a second kernel.

**No full local existence or matching replay.** The supplied comparator challenge files contain admitted reference targets by design. They are not accepted as proofs. The separate solution targets, actual public structures, standard-axiom reports and recorded comparator controls must be distinguished. See [October verification](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/docs/checks.md) and [November tools and memory limits](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/NOTES.md). The October joint log reports 100,168 project declarations and 17 endpoints. The independent [November records](https://github.com/yang-mills-group/submissions/tree/923ac56b962c3981c9068f0b47ef47eb6ae3e9d7/reviews/openai-20261104) describe repeat checks including a Lean 4.34 checking kernel. These are external reports. The recorded October build tree alone occupied around 52 GiB before temporary comparator files. With about 50 GiB free and 15 GiB host RAM at this pass the local work targets specific interfaces and deductions. No host limits were changed.

**Independent scope check.** A separate read-only Luna replay confirmed the five pins, the two submission manifests and the October discrepancy. The November prepared-input and input-stability records pin the same 37,673-file source digest as the audit. The 49 review modules, 54 project files and tool pins are additional comparator inputs. The archived [combined comparator configuration](https://github.com/yang-mills-group/submissions/blob/923ac56b962c3981c9068f0b47ef47eb6ae3e9d7/reviews/openai-20261104/comparator/combined.json) uses the fake Landrun wrapper, an existing submission build and no optional secondary kernel for that particular comparison. Separate checking runs have distinct scope. The local audit checks tracked changes and named files. Untracked files, in particular build caches, are outside that integrity claim.

The local MassGap replay now also covers [the dyadic measure reduction](../formal/MassGap/Dyadic.lean). A separate Luna pass reran the source, kernel and axiom checks and confirmed the damping and normalization used in [the sphere argument](../proofs/sphere.md#3-the-nonlinear-step-and-its-formal-scope). All four dyadic lemmas use only propext, Classical.choice and Quot.sound. The formal object is a finite positive Borel measure on the real line and a nonnegative scalar sequence. The conditions of the recurrence and the stress interpretation are explicit external obligations.


## Thermal pair estimate

The same local commands build [Thermal.lean](../formal/MassGap/Thermal.lean) and replay its declarations. The kernel replay and [axiom check](../formal/Audit.lean) passed with only `propext`, `Classical.choice` and `Quot.sound` on the four exported results. This is the spectral step of [the log-period proof, §2](../proofs/log-period.md#2-a-finite-cube-bound-from-the-gram-matrix). The application uses the absolute Gram row bound in place of the operator norm.

* For $J>0$ labels put $v_k=B_k T^{W/2}/\sqrt{J Z_n}$ in the Hilbert–Schmidt space and $e_{ij}$ equal to the unit matrix at $(i,j)$. Take $t_j=\lambda_j$ and $D(i,j)=\sum_k |(B_k)_{ij}|^2/(J Z_n)$. These choices give the coordinate identity, raw budget $r=M^2/Z_n$ and row budget $g=\max_k\sum_l|G_{kl}|/J$. If a column is deleted set its entire operator to zero and keep $J$ unchanged.
* `gram_coordinate` proves the bound for one unit coordinate using the absolute Gram rows. `thermal_entry` interpolates without dividing by a possibly zero transfer eigenvalue. `thermal_pair_bound` proves summability and the bound on the product-index sum given the short summable trace. `packed_trace` combines these under the displayed hypotheses with $W\delta=2b$. With the above normalization its right side is exactly (3) with the absolute row sum. A single normalized unit vector with transfer eigenvalue one and $D=r=g=1$ saturates the abstract estimate.
* The proof does not construct the Wilson Hilbert space, derive spatial decay, bound the actual thermal trace or identify a physical theory. Those are separate analytic and open dynamical steps.

An independent Luna correspondence check compiled the thermal module separately and instantiated all inputs at one label and one spectral point. The final example in [Audit.lean](../formal/Audit.lean) retains this witness. The audit used vectors without the averaging factor, then divided the resulting sum by $J$. This gives the same bound. Both proofs explicitly require the coordinate identity shared with the transfer representation.

## Finite strip replay

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 ym/experiments/wilson_strip.py` from the repository root with NumPy (tested on 1.26.4). A separate Luna implementation compares path enumeration and a finite transfer calculation in the [strip proof](../reviews/wilson-strip-moments.md). The cube-root group tests agree within $1.2\times10^{-15}$ and the noncommuting permutation test within $9.1\times10^{-14}$. Reversing the transport changes the latter answer from 2.74916639 to 1.81871012. The second Schatten norm ratio is 0.97307430, while 0.92137835 is its cube, as recorded in the [audit](../reviews/wilson-strip-audit.md). These are small floating-point regression checks, with no certification of the compact-group or scaling limits.

## Two-slab fidelity

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 ym/experiments/thermal_fidelity.py` from the root (NumPy 1.26.4). An independent Luna regression tests [the slab bound](../proofs/thermal-fidelity.md) on a three-state cosine transfer with potential and three positive Gram examples. It checks 40 gap pairs, both period parities, overall scalar rescaling, and up to three nearly frozen tensor factors. For period six, enumeration of all paths and the endpoint formula agreed within $1.1\times10^{-17}$ per entry. The integrated positive pair formula tests an additional close pair and a widely separated pair without subtracting large nearly equal traces. This is floating-point evidence for conventions only.

## One retained grid

[Retained.lean](../formal/MassGap/Retained.lean) uses the same pinned Mathlib and the finite-measure lemma of [Dyadic.lean](../formal/MassGap/Dyadic.lean). From the formal directory run
```sh
export LEAN_NUM_THREADS=1 RAYON_NUM_THREADS=1
lake build && lake env leanchecker -v MassGap && lake env lean -j1 Audit.lean
```
The build, kernel replay and [axiom printout](../formal/Audit.lean) passed. The six new theorems use only Lean's standard `propext`, `Classical.choice`, `Quot.sound`. A separate Luna check at module SHA-256 `d08817a89f06e8d6e78385f9404883fd5698d621d961c5f1f186d3b7c245cacb` compiled the source afresh, replayed that module and checked the endpoint witness and correspondence. The example uses a unit atom at the edge and an approximant whose zero-lag value exceeds the limiting value by the tolerance.

* In [the single-grid argument](../proofs/retained-gap.md), positive transfer gives log convexity and nonnegativity. The root bound implies the late test by choosing a strictly intermediate ratio and absorbing its geometric difference from the larger ratio. The formal polynomial variant also permits an arbitrary fixed loss in powers of the lag on a cofinal set. For (8), at lags at least one use $(1+n)^2\le4n^2$, increasing the probe constant as needed.
* Apply the endpoint theorem to a fixed-probe ordered accumulation of all integer pairings. Obtain such an accumulation by diagonal extraction at fixed probe and before improving the tolerance. The endpoint target is the positive Laplace transform of the time-differenced word. Its finite measure includes the multiplier $(1-e^{-E})^2$. Use the common $q=e^{-\mu}$ with the coordinate rate of the proof. The resulting exclusion below $\mu$ is for this weighted measure. The even-offset lemma covers the interleaving in (10).
* The Lean statements verify the sequence logic and measure exclusion. They do not supply the local history, signed estimates, matched approximation, root bound, reconstruction, or passage to every physical sector.

Run `python3 -B ym/experiments/defect_replica.py` and `python3 -B ym/experiments/conditional_swap.py` from the repository root. Both use exact rational arithmetic. The latter checks the two relative entropy orientations by formal prime-log sums, an example of hiding a separating spin, and the two weighted ratio estimates on a signed finite gas. Neither checks four-dimensional dynamics.

## Retention of a band

[Band.lean](../formal/MassGap/Band.lean) was built and checked with the same commands as [the preceding test](#one-retained-grid). The full local build, leanchecker replay and Audit.lean passed. Both new results depend only on `propext`, `Classical.choice`, `Quot.sound`. The independent Luna check separately compiled the source and replayed MassGap.Band at SHA-256 `6359037bb0d490d9e9d947f9a221b37321220c6d7c6f5ae83e6ed80effa899b4`.

The statement is the [operator implication](../proofs/retained-band.md#6-checks-and-a-test-at-a-timelike-point) for a symmetric bounded complex-linear transfer $T$ and commuting contractive linear map $Q$. The distance of the orbit to some vector killed by $Q$ is hypothesized along unbounded times on each member of a dense set. Its geometric base $q$ must be common, while polynomial degree, coefficient, times and approximant are allowed to vary. Lean proves $\|TQv\|\le q\|Qv\|$ everywhere. On $\mathbb C^2$, $T=\operatorname{diag}(1,q)$, $Q=\operatorname{diag}(0,1)$ and approximant $(v_1,0)$ give a proper retained space and equality for $0<q<1$. Here the analytic inputs are the reflected Hilbert construction, the posterior bound, the orthogonal projection and the spectral theorem. No formal verification of those inputs, the physical embedding or the gap is claimed.

## Coupled resampling

Run `python3 -B ym/experiments/sweep_pair.py` from the project root. The exact four-bit Gibbs example checks both full-field marginals for all 16 exterior pairs and component interchange on equal exteriors. Both sides of [identity (9)](../proofs/sweep-propagation.md#5-starting-a-discrepancy-when-a-whole-color-is-resampled) equal $1/18$. A joint statistic changes from $5/108$ to zero, testing the distinction between preliminary and final samples. This is a finite regression written by Luna and replayed by the lead. The analytic reviews of the original proof at SHA-256 `e5afed285e272a66f0df0bfe279c09a4e4a4c2cd084cd0a01c6666818f866d05` led to an explicit record convention and inclusion of the gauge restriction. No period-uniform Wilson estimate or formal proof follows from the regression.
