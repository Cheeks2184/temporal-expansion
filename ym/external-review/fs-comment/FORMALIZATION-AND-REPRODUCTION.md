# Formalization and reproduction

Revision examined: `research/yang-mills` at `8286be6`. All commands were run on a scratch copy of the distributed ZIP, not on the repository tree. Detailed claim tables: [reports/lean-audit-SH.md](reports/lean-audit-SH.md) (S1–S4, H1–H3) and [reports/lean-audit-RT.md](reports/lean-audit-RT.md) (R1–R5, T1–T2). Raw logs are in [evidence/](evidence/).

**Finding.** The supplement builds, passes its axiom guard and replays in the kernel from the distributed ZIP. An independent walk over proof terms confirms the axiom set. The Lean statements correspond to the paper's results; no hypothesis is vacuous, no statement is circular, and no conclusion is weakened in a way that affects a lettered result. A handful of displayed side claims have no assembled Lean statement.

---

## 1. Reproduction from the ZIP

| Item | Value |
| --- | --- |
| Archive | `scale-direction-and-summability.zip`, SHA-256 `cd2b9fe0e1f38848842070a95addde1e9f470a415cf853cb3b47d3924746afba` |
| Internal checksums | `sha256sum -c SHA256SUMS`: no failures, before the run and again after the negative tests |
| ZIP against repository | Lean sources byte-identical. Only `README.md` and `SOURCES.md` differ (link rewriting), plus `SHA256SUMS` |
| Toolchain | Lean 4.32.0; Mathlib `81a5d257c8e410db227a6665ed08f64fea08e997` |
| Command | `python3 verify.py --cache` |
| Exit status | 0, wall time 6 min 59 s, peak resident memory about 3.1 GB |
| Index check | "Index passed for 14 results, 34 modules and 253 theorems" |
| Build | "Build completed successfully (2551 jobs)" |
| Axiom guard | "Checked 619 declarations, including 359 named theorems" |
| Kernel replay | `leanchecker --fresh -v FSComment`: "Kernel replay passed" |
| Dependencies | All packages freshly cloned at the pinned revisions, working trees clean |

Log: [evidence/verify-from-zip.log](evidence/verify-from-zip.log).

**Caveat.** With `--cache`, Mathlib's compiled files came from the local Mathlib cache directory, which was already populated ("No files to download"). I did not rebuild Mathlib from source. `leanchecker --fresh` re-checks the project's own modules in the kernel against the imported environment; it does not re-check Mathlib. This is the standard level of assurance for a Mathlib-dependent project and is what the manuscript claims.

## 2. Hygiene

A search of all 34 modules (4,402 lines) for `sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `opaque`, `partial`, `extern`, `set_option`, `notation`, `macro` and `instance` returned nothing. There are no custom notations or instances that could change the meaning of a statement.

## 3. Axioms

**Direct query.** `#print axioms` on 32 principal declarations returns `[propext, Classical.choice, Quot.sound]` for each. Script and output: [evidence/AxiomQueries.lean](evidence/AxiomQueries.lean), [evidence/axiom-queries-output.txt](evidence/axiom-queries-output.txt).

**Guard negative tests.** I added a scratch module to the ZIP copy in four variants and re-ran the guard. It rejected all four:

| Injected defect | Guard output |
| --- | --- |
| Private theorem proved by `sorry`, in another namespace | `…Elsewhere.hidden depends on sorryAx` |
| Local axiom in another namespace | `unexpected local axiom Elsewhere.bad` |
| Theorem closed by `native_decide` | `unexpected local axiom …native_decide.ax_1_1` |
| Named theorem using an added axiom | `FSComment.looks_fine depends on Outside.bad` |

Record: [evidence/guard-negative-tests.txt](evidence/guard-negative-tests.txt). The scratch copy was restored and re-verified afterwards.

**A weakness in the guard, and its closure.** In Lean 4.32, `Lean.collectAxioms` answers for *imported* declarations from axiom tables precomputed when each module was compiled. The guard runs in a file that imports the project, so for the project's own declarations it reads those tables. It does not walk the proof terms itself. A stale or tampered `.olean` could in principle carry a wrong table. I confirmed this behaviour by reading the toolchain source.

To close it I wrote an independent walk that ignores the tables: for every constant in every `FSComment*` module it follows the type and value (and constructors of inductives) through the environment and collects every axiom reached.

```
local constants: 619; kinds: [(inductive, 9), (ctor, 9), (def, 96), (theorem, 496), (rec, 9)]
constants reached transitively: 37229
axioms reached by term walk: [Quot.sound, Classical.choice, propext]
```

Script and output: [evidence/IndependentAxiomWalk.lean](evidence/IndependentAxiomWalk.lean), [evidence/independent-axiom-walk-output.txt](evidence/independent-axiom-walk-output.txt). There are no local axioms and no opaque constants. Together with the fresh kernel replay this settles the axiom question.

Smaller remarks on `verify.py`: it checks each dependency's `HEAD` against the pin but not for local modifications (I checked: none); and the "253 theorems" of the index are column-0 `theorem` keywords, while the guard's "359 named theorems" include namespaced and structure-projection theorems. Both numbers are right for what they count; the README should say what each counts.

## 4. Semantic correspondence

Each row of the paper's concordance was read against the Lean statement, with attention to quantifier order, the direction of inequalities, and whether hypotheses are satisfiable.

| Group | Claims checked | Exact | Stronger in Lean | Weaker in form only | Not assembled |
| --- | --- | --- | --- | --- | --- |
| S1–S4, H1–H3 | 63 | 51 | 4 | 3 | 5 |
| R1–R5, T1–T2 | 66 | 55 | 2 | 9 minor differences, of which one is weaker as assembled | — |

Points I verified myself:

- **`smooth_iff`** (S4) is a true equivalence: `(∃ C, Fifth (B * Real.log b) C x) ↔ (∃ L f d, SmoothTail B M b L x f d)`. `SmoothTail` uses `HasDerivAt f (d u) u ∧ ContinuousAt d u`, so the derivative is a genuine one and not Lean's total `deriv`, which returns 0 where a function is not differentiable. This is the right choice and avoids a common trap.
- **`bare_comparison`** (R5) has the constants `∃ δ B J` before `∀ z w x y K H`. The constant is uniform in the bare data, the bound is two-sided, and the two trajectories may come from different maps, as the paper says.
- **`bare_limits`** is an iff over indexed pairs, matching "tends to zero exactly when".
- **`Mixed.dichotomy`** gives `Fifth a (3*C) x ∨ Summable x`, matching R3 with the constant 3C.
- **`LocalStep`** requires the step law only when the input lies in the box. It does not assume invariance, which R4 proves.
- **`WeakLaw`** places the differential inequality only where f ≤ δ, as in (W).

**Vacuity.** Every hypothesis bundle has a witness in the project (`Checks`, `Premises`, `bare_witness`, `row_entry` and others). None of the main theorems is true for lack of models.

**Circularity.** None found. No theorem takes its conclusion, or an equivalent, as a hypothesis.

### 4.1 Statements in the paper without an assembled Lean counterpart

None of these affects a lettered result. Each is proved in the paper and was checked by hand.

| Paper claim | State in Lean |
| --- | --- |
| Moving windows: "ratio convergence along selected windows alone cannot identify one fixed sampled law" | Ingredients proved; closing statement not assembled |
| Changing conventions: the negative consequence for a reparametrised index | Ingredients proved; not assembled |
| Sample step upper bound z − w ≤ az³ | Used inside proofs, not exported |
| Window bound 2/(m+1) | `window_compacts` gives "eventually < ε" |
| T2 zero-activity variant, lower bound (a/2)x_n³ ≤ x_n − x_{n+1} | `zero_activity_test` (`Mesh.lean:48`) has the upper half only |
| T1: the two families satisfy the decrement and fifth-order bounds | Not instantiated at the specific families |
| R3 polynomial example, activity coordinate | First coordinate only |
| H1 with general λ and logarithmic rate | `printed_series`, listed first in the concordance, is the raw-index case λ = β₀ without the rate; the general statements are the `Leading.*` lemmas |

The paper says "each lettered result and its associated estimates have proofs in the accompanying Lean 4 project". For the items above that is not literally true.

### 4.2 Witnesses are degenerate

The satisfiability witnesses for R4 and R5 have zero activity (`bare_witness`) or C = F = 0 (`row_entry`), and no witness has z ≠ w. They show the hypotheses are consistent, not that the interesting case is inhabited. My numerical run ([evidence/numerics.py](evidence/numerics.py)) uses two different maps with every mixed term active and unequal bare values, and the R5 bound holds with a defect ratio between 2 and 11. A Lean witness of that kind would be a worthwhile addition.

### 4.3 What Lean does not check

The paper states this, and I repeat it because it is where a reader could over-read "machine-checked":

- That the hypotheses (D), (W), (2)–(3), (10) are a fair abstraction of the printed text. That is a reading of the source. I checked it separately ([reports/fs-fidelity.md](reports/fs-fidelity.md)) and agree with it.
- Names and docstrings such as `printed_series` or "printed in (10.57)" record the authors' reading; they prove nothing about the source.
- Anything about Yang–Mills theory. The project is real analysis of sequences and one 2×2 matrix example.

## 5. Numerical cross-checks

Independent of Lean, in double precision. Script: [evidence/numerics.py](evidence/numerics.py); output: [evidence/numerics-output.txt](evidence/numerics-output.txt).

| Result | Check | Outcome |
| --- | --- | --- |
| R5 | Two different non-degenerate maps, z ≠ w; defect/(z+w) at m = 4·10⁵ | 10.9, 10.5, 9.7, 2.1, 8.5: bounded |
| H3 | (h(x_n) − h(x₀) − 2an)/log n for the Euler recurrence | 0.745, 0.820, 0.866, 0.897 at n = 10³…10⁶, rising toward 3a/2 = 1.05 at the expected logarithmic pace |
| H2 | m·P_m against d/(1−q) | 5.86800 at m = 10⁶ against 5.86806 |
| S3 | Window deficit against 2/(m+1) | Holds for m = 1, 2, 5, 20, 100 |
| T1 | Block sums against 1/16; D_* | 0.17 to 0.29; D_* → 1/2 |
| S4 | Residual ratio of the Hermite interpolant on a late cell | 0.56 against the paper's constant 264 |
| S4 example | Alternating increments | 3a, a, 3a, a with x_n√(2an) → 1 |

These are sanity checks, not proofs. They would have exposed a wrong sign or exponent; they found none.

## 6. The follow-up's Lean archive

For context only. Shabir, Gunara and Faizal distribute a Lean 4.36.0 archive ([release v1.0.0](https://github.com/aslone186/yang-mills-mass-gap-lean/releases/tag/v1.0.0), zip SHA-256 `9823b58b2e788c9ce8f56d095c032837ce427bb02f69a735c6ca8348b0b6850e`). The sub-review read its statements for the results in Appendix I and found that `YM.Marginal.quantitative_decay` contains the Euler half of H3 and a stronger form of H1's rate, and that nothing in it coincides with the other twelve results. I did not compile that archive and make no claim about whether it builds.
