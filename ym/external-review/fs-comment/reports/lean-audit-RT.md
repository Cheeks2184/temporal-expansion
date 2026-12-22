# Semantic-correspondence audit: R1–R5, T1–T2, Article/Premises/Conventions, axiom guard

Auditor B (independent, un-anchored). Revision examined: `8286be6`, directory
`ym/critique/faizal-shabir/`. Static analysis only: `lake` and `lean` were not run and no
repository file was modified. The only script executed was `python3 -I verify.py --index-only`
(file reads only), which printed `Index passed for 14 results, 34 modules and 253 theorems.`
Nothing under `ym/reviews/`, `ym/external-review/` or other branches was read. To judge the
guard I read the Lean 4.32.0 sources shipped with the pinned toolchain
(`~/.elan/toolchains/leanprover--lean4---v4.32.0/src/lean/Lean/Util/CollectAxioms.lean`,
`Lean/Environment.lean`, `Lean/Meta/Native.lean`).

All line numbers are per file (`formal/FSComment/<File>.lean:<line>`).

## 1. Bottom line

- **No in-scope theorem states less than the paper claims in a way that matters.** Every lettered
  result in scope (R1–R5, T1, T2) has a Lean statement that is EXACT or STRONGER. I found no
  vacuous hypothesis bundle, no hypothesis containing its conclusion in an assembled
  ("Article-level") theorem, no `tsum` artefact, and no weakened quantifier order.
- The residue is seven minor items, ranked in §4: one displayed inequality half missing from an
  assembled statement, two generic lemmas left uninstantiated, identities that exist only inside
  proofs, one quantifier-placement nit, one special-case table entry and some statement forms.
- Hygiene is clean in all 34 modules (grep over the whole tree): no `sorry`, `admit`, `axiom`,
  `native_decide`, `unsafe`, `implemented_by`, `opaque`, `partial`, `extern`, `set_option`,
  `instance`, `attribute`, `notation`, `macro`, `private`, `lemma`, `example`; no theorem whose
  statement is `True`. `autoImplicit = false`. 15 uses of `by decide` are kernel `decide` on small
  `ℕ` facts.
- The axiom guard does what README says for an honest build. §5 lists five caveats; the two that
  matter are trust in serialized axiom tables (V1) and unasserted README counts (V3).
- README counts: 34 modules and 253 column-zero `theorem`s confirmed statically. 359 and 619
  cannot be checked without running `Audit.lean`, and `verify.py` does not assert them.

## 2. Shared definitions checked against the paper

| Paper object | Lean definition | Match |
| --- | --- | --- |
| `L_λ(x)`: `x_n √(2λn) → 1` | `Leading a x := Tendsto (fun n => x n * Real.sqrt (2*a*n)) atTop (𝓝 1)` — Basic.lean:38 | Exact. Index 0 gives `√0 = 0`; only the limit is used. For `a ≤ 0` the predicate is unsatisfiable, harmless. |
| (D) | `Decrement c x := 0 < c ∧ ∀ᶠ n, 0 < x n ∧ x (n+1) ≤ x n - c*x n^3` — Basic.lean:34 | Exact. |
| `r_n(x) = x_{n+1} − x_n + a x_n³` | `residual a x n := x (n+1) - (x n - a*x n^3)` — Repair.lean:17 | Exact. |
| `d_n = a(x_n² + x_n y_n + y_n²)` | `discount a x y n` — Repair.lean:20 | Exact. |
| `e_n = r_n(x) − r_n(y)` | written out as `residual a x n - residual a y n` in each statement | Exact. |
| `E_n` (ordered tail) | `signedTail a x y n := (∑' i, discount a x y (i+n) * (x (i+n)-y (i+n))) - (x n - y n)` — Cancellation.lean:61 | Defined by the closed form `Σ_{j≥n} d_jD_j − D_n` of the paper's proof. `signed_limit` (:78) proves it *is* the ordered limit of `Σ_{j=n}^{n+m−1} e_j`. The inner `tsum` is of a series proved summable under the hypotheses (`cubic_diff_sum` :64), so no `tsum = 0` artefact. |
| fifth-order tail | `Fifth a C x := 0 < a ∧ 0 ≤ C ∧ Tendsto x atTop (𝓝 0) ∧ ∀ᶠ n, 0 < x n ∧ \|x (n+1) - (x n - a*x n^3)\| ≤ C*x n^5` — Profile.lean:85 | Exact. |
| power bound | `PowerLaw a p C x` (fields `0 < a`, `0 ≤ C`, `x → 0`, `∀ᶠ 0 < x n`, `∀ᶠ \|residual\| ≤ C * x n ^ p`, `p : ℝ`, real `rpow`) — Threshold.lean:11 | Exact. |
| eq. (mixed) on a tail | `Mixed a q C x K` — Mixed.lean:18: `0 < a`, `0 ≤ q ∧ q < 1`, `0 ≤ C`, `x → 0`, `K → 0`, `∀ᶠ n, 0 < x n ∧ 0 ≤ K n ∧ K (n+1) ≤ q*K n + C*(x n^2+K n)*K n ∧ \|residual a x n\| ≤ C*(x n^5 + x n*K n + K n^2)` | Exact (`(q + C(x²+k))k` expanded; `0 ≤ k_{n+1}` follows from eventual `0 ≤ K n`). |
| "contracts geometrically on a tail" | `Geometric K := ∃ t, 0 ≤ t ∧ t < 1 ∧ ∀ᶠ n, 0 ≤ K n ∧ K (n+1) ≤ t*K n` — Mixed.lean:39 | Exact. |
| eq. (mixed) only at inputs in the box | `LocalStep a q C R x K := ∀ n, 0 < x n → x n ≤ R → 0 ≤ K n → K n ≤ R → 0 ≤ K (n+1) ∧ K (n+1) ≤ q*K n+C*(x n^2+K n)*K n ∧ \|residual a x n\| ≤ C*(x n^5+x n*K n+K n^2)` — Entry.lean:70 | Exact. The step is required only when the *input* is in the box; nothing is asserted about indices whose input has left it. |
| eq. (bare) + local step | `Bare a q C ρ D F z x K` (`0 ≤ K 0`, `K 0 ≤ D*z^2`, `\|x 0 - z\| ≤ F*z^3`, `LocalStep a q C ρ x K`) — Reciprocal.lean:96 | Exact. |
| eq. (quarter) | `Quarter a C x K := ∀ᶠ n, \|1/(4*x (n+1)^2) - 1/(4*x n^2) - a\| ≤ C*(x n^2 + K n)` — Dynamics.lean:82 | Exact. |
| `s_n(a,D)` | `sample a D n := (Real.sqrt (D + 2*a*n))⁻¹` — Profile.lean:56 | Exact for `D + 2an > 0`. |
| Euler recurrence | `euler a z` — Correction.lean:10 | Exact. |
| `y_n = x_n + x_n²` | `shifted x n := x n + x n^2` — Comparison.lean:59 | Exact. |
| `u_n = 1/x_{n+1} − 1/x_n − a x_n` | `invError a u v := 1/v - 1/u - a*u` — Reciprocal.lean:16 | Exact. |
| `P(t)`, `X`, correlation, `τ_n` | `transfer t := diagonal ![1, exp (-t)]`, `observable := !![0,1;1,0]`, `pairValue T := (observable * T * observable) 0 0`, `mesh n := (1/2)^n` — Transfer.lean:22–25 | Exact. `Ω` is basis vector 0 and is not a named object. |
| matrix norm | `Two := Matrix (Fin 2) (Fin 2) ℝ` with `open scoped Matrix.Norms.L2Operator` in Transfer, Mesh, Rows | The Euclidean operator norm, as the paper says. `Matrix` has no global norm instance, only the L2 scope is opened, and `transfer_contraction`/`transfer_distance` rewrite `‖diagonal _‖` with `l2_opNorm_diagonal`, which only fires for that instance. |

`Tracked` (Reciprocal.lean:103) and `Safe` (Entry.lean:18) are derived/auxiliary bundles. Neither
appears as a hypothesis of an Article-level theorem: `Tracked` is produced from `Bare` by
`uniform_entry` (:183) and `Safe` by `safe_exists` (Entry.lean:35).

## 3. Claim-by-claim table

Verdicts: EXACT, STRONGER, WEAKER (as assembled), INLINE (true and used, but only inside a proof),
EDITORIAL (not a mathematical claim Lean could check).

### R1 (paper.tex:327–363)

| # | Paper claim | Lean | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 1 | `L_a(x)`, `L_a(y)`, same `a>0`, `Σ(n+1)\|e_n\| < ∞ ⟹ Σ\|D_n\| < ∞` (eq. weighted) | `weighted_differences` Repair.lean:60 | EXACT | Hypotheses `0 < a`, two `Leading a`, `Summable (fun n => ((n:ℝ)+1) * \|residual a x n - residual a y n\|)`. Not in the paper's table (which lists `above_four`, `at_four_counter`); it is in CROSSWALK. |
| 2 | `d_n → 0`, `(n+1)d_n → 3/2` (eq. diff) | `discount_limits` Repair.lean:33 | EXACT | |
| 3 | `D_{n+1} = (1−d_n)D_n + e_n` (eq. diff) | inside `discounted_step` Repair.lean:49 | INLINE | The stated theorem is the consequence `\|D_{n+1}\| ≤ (1−d_n)\|D_n\| + \|e_n\|` under `d_n ≤ 1`. |
| 4 | eq. (reserve) | inside `weighted_differences` | INLINE | CROSSWALK's R1 row says the listed theorems establish "reserve inequality (11)"; none states it. |
| 5 | Positive tails → 0 with `\|r_n(x)\| ≤ C_x x_n^p`, `\|r_n(y)\| ≤ C_y y_n^p` eventually, any real `p>4` ⟹ `Σ\|D_n\|<∞` | `above_four` Threshold.lean:36 | EXACT | `(hx : PowerLaw a p C x) (hy : PowerLaw a p D y) (hp : 4 < p)`; constants differ, `p : ℝ`. |
| 6 | "`p>3` already gives speed tending to `a`" and the equivalents | `PowerLaw.speed_limit` :18, `PowerLaw.leading` :33 | EXACT | |
| 7 | weighted errors `O(n^{1−p/2})` | `power_budget` Repair.lean:85 | EXACT | |
| 8 | "The corresponding assertion for `p=4` is false" | `at_four_counter` Threshold.lean:91 | EXACT (stronger: every `a>0`, `D>0`) | `PowerLaw a 4 (2*a^2) x ∧ PowerLaw a 4 (9*a+3*(2*a^2)) (shifted x) ∧ ¬ Summable (fun n => \|x n-shifted x n\|)` with `x := sample a D`. Constants `C = 2a²` and `9a+3C` as printed. |
| 9 | non-vacuity of the `p`-hypotheses | `power_witness` Checks.lean:47 | witness | Two distinct Euler orbits, `PowerLaw a p 0`, every real `p` (constant 0). |

### R2 (paper.tex:365–389)

| # | Paper claim | Lean | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 10 | ordered tails `E_n` exist for every `n` | `signed_limit` Cancellation.lean:78 | EXACT | `Tendsto (fun m => ∑ i ∈ Finset.range m, (residual a x (i+k)-residual a y (i+k))) atTop (𝓝 (signedTail a x y k))` for every `k`. Partial sums in order, no `tsum` of a possibly non-summable series. |
| 11 | `Σ\|D_n\|<∞ ⟺ Σ\|E_n\|<∞` (eq. iff) | `signed_iff` :109 | EXACT | Genuine `↔`, hypotheses only `0 < a` and the two `Leading a`. |
| 12 | cubes absolutely summable; `d_nD_n` summable | `Leading.cubes` :17, `cubic_diff_sum` :64 | EXACT | |
| 13 | `Z_{n+1} = (1−d_n)Z_n + d_nE_n` | inside `signed_iff` | INLINE | |

### System (mixed) and R3 (paper.tex:391–428)

| # | Paper claim | Lean | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 14 | "Taking norms gives the numerical system" | `auxiliary_norm` Mixed.lean:30 | EXACT (abstract) | Triangle inequality for `Q = q • P + R`. That (10.65)–(10.66) have this shape is editorial. |
| 15 | `k_n` contracts geometrically on a tail | `Mixed.geometric` :42 | EXACT | |
| 16 | Either `\|r_n(x)\| ≤ 3C x_n⁵` eventually or `Σ\|x_n\|<∞` (eq. dichotomy) | `Mixed.dichotomy` :86: `Fifth a (3*C) x ∨ Summable x` | EXACT | A real disjunction; first branch carries `∀ᶠ`. `Summable x` equals `Σ\|x_n\|<∞` (real series; `x` eventually positive). |
| 17 | system + limits incompatible with (quarter), without (10.74) | `Mixed.not_quarter` :139: `Mixed a q C x K → ¬ Quarter a A x K` | EXACT | `A` is universally quantified (any constant in (quarter)); same `K`. |
| 18 | no positive leading equivalent on the summable branch | `Leading.not_l1` :130 | EXACT | |
| 19 | two trajectories, same `a`, different `q,C`; coupling bound ⟹ `Σ\|x_n−y_n\|<∞` | `mixed_repair` :168 | STRONGER | Bound needed only eventually; `A` unrestricted. |
| 20 | …or each has some `L_λ`, `λ>0` | `regular_mixed_repair` :181 | STRONGER | The two coefficients may differ. |
| 21 | both alternatives + (lip) ⟹ eq. (tails) | `comparison_repair` Article.lean:48 (uses `kernel_repair` Mixed.lean:190) | EXACT | `test : (∃ A ≥ 0, ∀ᶠ n, \|x n-y n\| ≤ A*(x n^2+y n^2)) ∨ ((∃ α > 0, Leading α x) ∧ (∃ β > 0, Leading β y))`. Conclusion `Summable \|x−y\| ∧ Summable ‖S−T‖ ∧ Tendsto (fun k => ∑' j, ‖S (j+k)-T (j+k)‖) atTop (𝓝 0)`. Scalar summability is a conclusion. (lip) is assumed only eventually. `E`, `G` are arbitrary `NormedAddCommGroup`s. The tail limit is trivial once summability holds, as in the paper. |
| 22 | `y ≤ 3x` step | `matched_l1` Mixed.lean:149 | EXACT | |
| 23 | (branches): error bounds on `x ≥ 0`, `0 ≤ k ≤ 1` with `a=1, q=1/2, C=2` | `branch_bound` Branches.lean:15 | EXACT for the scalar half; activity half not stated | See §4 item 3. |
| 24 | Euler orbit from `(1/2, 0)` | `slowX` :13, `slow_step` :69, `slow_fifth` :67, `slow_mixed` :72 | EXACT | |
| 25 | `k_n = 2^{-(n+1)}`, `x_n = k_n²` is an orbit | `fast_step` :22, `fast_mixed` :52 | EXACT | |
| 26 | it obeys (D) and is summable | `fast_decrement` :42 (`c = 1`, all `n`), `fast_summable` :37 | EXACT | |
| 27 | nonsummable difference, no scalar comparison | `separate_branches` :80 | EXACT | For every `A`. Adds `∀ a > 0, ¬ Leading a fastX`. |
| 28 | Euler orbit and its translate: distinct matched pair, summable difference | `slow_shift` :96 | EXACT | `0 < \|slowX n − slowX (n+1)\|` eventually, comparison with constant 1. |
| 29 | at `x=0`, `0<k≤1/2` the first output is negative | `branch_at_zero` Premises.lean:87 | EXACT | The remark about (10.42) is editorial. |

### R4 (paper.tex:430–451)

| # | Paper claim | Lean | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 30 | For small `z` (threshold depending only on `a,q,C,D,F,ρ`): all inputs stay in the box with `k_n ≤ x_n`; both → 0; `k_n/x_n⁴` geometric; fifth-order bound eventually; `L_a(x)` | `from_bare` Entry.lean:201 | EXACT | `∃ δ > 0, ∀ (g : ℝ) (u k : ℕ → ℝ), 0 < g → g ≤ δ → 0 ≤ k 0 → k 0 ≤ D*g^2 → \|u 0-g\| ≤ B*g^3 → LocalStep a q C radius u k → (∀ n, 0 < u n ∧ u n ≤ radius ∧ 0 ≤ k n ∧ k n ≤ u n) ∧ Mixed a q C u k ∧ Geometric (fun n => k n / u n ^ 4) ∧ Fifth a (3*C) u ∧ Leading a u`. `δ` precedes the sequences. Invariance is a conclusion; the only step hypothesis is `LocalStep`. |
| 31 | proof constants `t=(1+q)/2`, `s=(7+t)/8`, `A=2C/(1−t)`, the three smallness conditions, `V_{n+1} ≤ V_n − (a/2)x_n³` | `safe_exists` :35, `Safe` :18, `Safe.step` :76, `Safe.orbit` :112, `Safe.regular` :123 | EXACT | The explicit `t, s, A` sit behind `∃` in `safe_exists`. |
| 32 | "hypotheses are consistent, e.g. `x_0=z`, Euler, `k=0`" | `bare_witness` :223 | EXACT | See §6 for what this witness does and does not exercise. |

### R5 (paper.tex:453–498)

| # | Paper claim | Lean | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 33 | `∃ δ>0, B_*, J ≥ 0` depending only on the fixed parameters; for all pairs with `0<z,w≤δ`: `A_∞` finite; eq. (match) for every `m` and for the infinite sum; eq. (matchedkernel) | `bare_comparison` Article.lean:63 | EXACT | Statement quoted in §4 item 5. `δ B J` are bound before `z w x y K H`. Each trajectory has its own `Bare` (a predicate on sequences, no map), so different update rules are allowed. Both estimates are two-sided (`abs (…) ≤ B*(z+w)`). `∑'` appears only next to a proved `Summable`. (lip) is required for all `n`, `L ≥ 0`. |
| 34 | explicit `B_*` and `J = D/(1−t)` | `budget` Reciprocal.lean:113, `Safe.tracked` :147 | EXACT | `Safe.tracked` concludes `Tracked a (budget a C t s A D F) (D/(1-t)) z x K`; `budget` equals the displayed `B_*`. |
| 35 | sequence of pairs with `z,w→0`: `A_∞ → 0 ⟺ D_* → 0` | `bare_limits` Article.lean:90, 2nd conjunct (via `total_criterion` Matched.lean:107) | EXACT | `z w : ℕ → ℝ`, `x y K H : ℕ → ℕ → ℝ`; `Tendsto z`, `Tendsto w` to 0; `∀ᶠ i, 0 < z i ∧ Bare … (z i) (x i) (K i)` and likewise for `w`. Conclusion `(∀ᶠ i, Summable …) ∧ (Tendsto (fun i => ∑' n, \|x i n-y i n\|) atTop (𝓝 0) ↔ Tendsto (fun i => \|1/z i-1/w i\|) atTop (𝓝 0)) ∧ …`. Rows where `Bare` fails are finitely many and cannot affect the limits; eventual summability is proved. |
| 36 | matching reciprocals suffice for the whole response series → 0, including `z=w→0` | `bare_limits` 3rd conjunct (via `response_limit` Matched.lean:158) | EXACT | |
| 37 | proof steps: one-step reciprocal error, potential `W_n`, initial budget, identity `\|(1/x−1/y)+a(x−y)\| = P − a\|x−y\|`, exclusion of a positive floor | `invError_bound` Reciprocal.lean:19, `capital` :49, `Safe.inv_step` :66, `Safe.initial` :116, `inv_separation` Matched.lean:16, `inv_pair_error` :30, `Tracked.prefix` :38, `no_positive_floor` :65, `Tracked.comparison` :86 | EXACT | |

### T1 (paper.tex:502–517)

| # | Paper claim | Lean | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 38 | the family | `familyX m := sample (1/2) ((m:ℝ)^2)`, `familyY m := sample (1/2) ((m:ℝ)^2 + m)` Uniform.lean:15–16 | EXACT | |
| 39 | same update `w²(1+z²)=z²`; from step zero (D) with `c=1/4` and fifth-order with `a=C=1/2` | `common_exact` :20 | EXACT (generic) | Stated for `sample (1/2) D`, any `D ≥ 2`, all `n`. Not instantiated at `familyX`/`familyY`. §4 item 2. |
| 40 | `Σ_n\|x_n−y_n\|<∞` for each `m` | `family_sum` :80 | EXACT | |
| 41 | eq. (uniform) | `family_block` :101: `1/16 ≤ ∑ j ∈ Finset.range (m^2), \|familyX m (j+m) - familyY m (j+m)\|` | EXACT | |
| 42 | `0<y≤x`, `mx≤1`, `my³/2 ≤ x−y ≤ x²`, termwise `≥ 1/(16m²)` for `n ≤ 2m²`; common constant in (compare) | `family_steps` :38, `family_lower` :86 | EXACT | `(x−y)(x+y)=mx²y²` is inline. |
| 43 | heading: tails do not vanish uniformly | `no_uniform_tail` :112 | EXACT | Negates `∀ ε>0, ∃ k, ∀ m ≥ 2, ∀ r ≥ k, ∑' j, … < ε`. Every series in range is summable by `family_sum`. |

### T2 (paper.tex:519–561)

| # | Paper claim | Lean | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 44 | `P(t)` positive definite; contraction for `t ≥ 0` | `transfer_pos` Transfer.lean:27 (all real `t`), `transfer_contraction` :51 | EXACT | |
| 45 | `P(0)=I`, `P(t+u)=P(t)P(u)`, `P(t)Ω=Ω` | `transfer_zero` :36, `transfer_add` :40, `transfer_vacuum` :32 | EXACT | Vacuum invariance stated as "column 0 of `P(t)` equals column 0 of `1`". |
| 46 | `H` orthogonal involution; `HXH = diag(1,−1)`; `HP(t)H` symmetric stochastic with the stated entries | `rotation` :116, `rotated_form` :120, `stochastic_rows` :135 | EXACT | `rotationᵀ = rotation ∧ rotation * rotation = 1`. Symmetry of the image is read off the displayed matrix. |
| 47 | `‖P(u)−P(v)‖ = \|e^{-u}−e^{-v}\| ≤ \|u−v\|` for `u,v ≥ 0`; `‖P_{1,n}−P_{2,n}‖ ≤ τ_n` | `transfer_distance` :56, `transfer_lip` :80, `two_rates` :193 (3rd conjunct) | EXACT | |
| 48 | eq. (tails) at the mesh steps | `transfer_sum` :166 | EXACT | Any rates `m, p ≥ 0`. The proof routes through `kernel_repair` with an auxiliary scalar; the statement does not mention it. |
| 49 | `P_{m,n}^{2^n} = P(m)`, correlation `e^{-m}`, `e^{-2} < e^{-1}` | `unit_time` :102, `transfer_pair` :67, `two_rates` (4th–6th) | EXACT | |
| 50 | constant `Δ_n = e^{-1}−e^{-2} > 0`; `Δ_{n+1} ≤ Δ_n + u_n`; `Δ_n ≤ Δ_0 + Σ_{j<n}u_j` for every nonnegative `u` | `finite_telescope` :210 | EXACT | See §7: these are two inequalities between real numbers, nothing more. |
| 51 | exact refinement `P_{m,n+1}² = P_{m,n}` | `exact_refinement` :107 | EXACT | |
| 52 | (10.78) order with `V_n=I`, `D_n=0`, `E_{m,n}=P_{m,n+1}−P_{m,n}²`; kills `Ω`; `‖E‖ ≤ 2mτ_n ≤ 4τ_n`, summable | `meshError` :177, `interlace` :180, `two_rates` (1st, 2nd) | EXACT | First conjunct of `interlace` is true by definition of `meshError`, as intended. |
| 53 | row `i`: `z=w=√τ_i`, same Euler scalar, activities `mτ_{n+i}`; (bare) and local (mixed) with `D=2`, `F=C=0`, `q=1/2`; (lip) with `L=1`; response sum → 0; powers `2^{n+i}` keep the discrepancy | `rowStart`, `rowK` Rows.lean:16–17, `row_small` :19, `row_entry` :26, `row_lip` :40, `row_discrepancy` :47 | EXACT | `row_entry : Bare a (1/2) 0 ρ 2 0 (rowStart i) (euler a (rowStart i)) (fun n => ‖rowK i u n‖)` for `0 ≤ u ≤ 2`, any `a`, `ρ`. The limit in `row_discrepancy` is proved directly from `transfer_sum`, not by applying `bare_limits`. |
| 54 | zero-activity variant, any `q∈[0,1)`, `x_n = s_n(a,8a)` and `x_{n+1}`; two displayed inequalities | `commonX` Mesh.lean:15, `zero_activity` :38, `zero_activity_test` :48, `mesh_cubic` :21 | WEAKER as assembled | Lower half of the first display is missing from the statement. §4 item 1. |
| 55 | `Q = diag(0,1)`: `Q ≥ 0`, `QΩ = 0`, `⟨Ω,XQXΩ⟩ = 1` | `positive_insertion` :71 | EXACT (existential) | `∃ Q : Two, Q.PosSemidef ∧ (∀ i, Q i 0 = 0) ∧ pairValue Q = 1`; the witness in the proof is `diagonal ![0,1]`. |
| 56 | `‖A^J−B^J‖ ≤ J‖A−B‖` for two contractions (eq. power) | `power_cost` :225 | EXACT | Any `NormedRing` with `NormOneClass`. |
| 57 | `‖A_n−B_n‖ = o(τ_n)`, `J_nτ_n` bounded, `τ_n>0` ⟹ powers converge | `fixed_time_repair` :240 | EXACT | Hypotheses eventual; `Tendsto (fun n => ‖A n - B n‖ / h n) atTop (𝓝 0)`. |
| 58 | closing paragraph on Theorem 9.3/9.4 of the source | — | EDITORIAL | |

### Article.lean, Premises.lean, Conventions.lean

| # | Declaration | Paper sentence | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 59 | `scale_direction` Article.lean:17 | S1 | EXACT | Four conjuncts: `x → 0`; eventual secant signs on both grids; `∃ d > 0, ∀ t ∈ Ioc 0 M, d ≤ f t`; no ratio limit for any samples eventually in `Ioc 0 M`. |
| 60 | `printed_series` Article.lean:30 | H1 | EXACT, but a special case | Only `λ = beta N` (`N ≥ 2`), raw index; no `log m` rate. The general-`λ` statements are `Leading.scaled/all_tails/majorant/log_cost`. §4 item 6. |
| 61 | `comparison_repair`, `bare_comparison`, `bare_limits` | R3, R5 | EXACT | Rows 21, 33, 35, 36. |
| 62 | `Offset` Premises.lean:17, `offset_witness` :20, `Offset.bound` :24, `offset_point` :38, `offset_difference` :59, `offset_repair` :69, `exponential_sum` :82 | "What if Hypothesis 1 is granted?" (paper.tex:310–321) | EXACT | `Offset` includes eventual positivity, as the paper grants ("two positive tails"). Activity summability is an explicit hypothesis of `offset_repair`. |
| 63 | `Fifth.log_steps` Conventions.lean:15 | paper.tex:110 | EXACT | Both secants with error `(C/log b) x_k^5`. |
| 64 | `weak_nodes` :34 | paper.tex:115 | EXACT (supporting) | `running_law` holds for every `M`. |
| 65 | `quarter_witness` :48 | "`s_n(2a,D)` with `k_n=0` realizes (quarter) exactly" | EXACT | |
| 66 | `fast_squares` :61 | "`x_n = 4^{-(n+1)}` … has summable squares" | EXACT | |

**Verdict counts over the 66 rows:** EXACT 55 (three of them in an equivalent or existential
form: rows 45, 46, 55); STRONGER 2 (19, 20); EXACT but a special case 1 (60); EXACT with an
unstated trivial half 1 (23); EXACT-generic needing instantiation 1 (39); WEAKER as assembled 1
(54); INLINE 3 (3, 4, 13); witness row 1 (9); EDITORIAL 1 (58). DIFFERENT STATEMENT: 0.
NOT FORMALISED (mathematical claim): 0.

## 4. Ranked discrepancies

None of these changes a result. They are places where a strict reader comparing sentence to
statement would find the Lean statement narrower, or would have to assemble it.

**1. T2, zero-activity variant: lower bound of the first display is not in the theorem (Mesh.lean:48).**
Paper (paper.tex:548–552): "Then `(a/2)x_n³ ≤ x_n − x_{n+1} ≤ a x_n³`, `‖P_{1,n}−P_{2,n}‖ ≤ (2/(a x_0³))|x_n − x_{n+1}|`."
Lean:
```lean
theorem zero_activity_test (ha : 0 < a) :
    let x := commonX a
    let L := 2/(a*x 0^3)
    0 < L ∧ ∀ n : ℕ,
      |x n-x (n+1)| ≤ a*x n^3 ∧
      ‖transfer (1*mesh n)-transfer (2*mesh n)‖ ≤ L*|x n-x (n+1)|
```
Only `|x_n − x_{n+1}| ≤ a x_n³` is stated. The lower bound is used inside the proof via
`profile_decrease` (Windows.lean:15, needs `4a ≤ D`, true for `D = 8a`) and so is available, but no
T2 declaration states it. Likewise "`x_{n+1} ≥ (4/5)x_n`" is inline in `mesh_cubic` (:21).

**2. T1: "From step zero they satisfy (D) with `c=1/4` and the fifth-order bound with `a=C=1/2`" is proved for a generic profile, not for the family (Uniform.lean:20).**
```lean
theorem common_exact {D : ℝ} (hD : 2 ≤ D) (n : ℕ) :
    let x := sample (1/2) D
    0 < x n ∧ x (n+1)^2 * (1+x n^2) = x n^2 ∧
      x (n+1) ≤ x n - 1/4*x n^3 ∧ |residual (1/2) x n| ≤ 1/2*x n^5
```
`familyX m` and `familyY m` are `sample (1/2) D` with `D = m²` and `m²+m`, both `≥ 2` when
`m ≥ 2`, so the claim follows in one line; no declaration says `Decrement (1/4) (familyX m)` or
`Fifth (1/2) (1/2) (familyX m)`.

**3. R3 example: the two-coordinate map is not a Lean object, and only the scalar half of "has the error bounds" is stated on the box (Branches.lean:10, :15).**
Paper (paper.tex:426–428): "`(x,k) ↦ (x − x³ − ¾k² + k⁶, k/2)`. For `x ≥ 0`, `0 ≤ k ≤ 1` this has the error bounds with `a=1`, `q=1/2`, `C=2`."
Lean has `branchMap u k := u - u^3 - 3/4*k^2 + k^6` (first coordinate only) and
```lean
theorem branch_bound {u k : ℝ} (hu : 0 ≤ u) (hk : 0 ≤ k) (h1 : k ≤ 1) :
    |branchMap u k - (u-u^3)| ≤ 2*(u^5 + u*k + k^2)
```
The second coordinate `k/2` appears only through `fastK (n+1) = 1/2 * fastK n` and the constant
zero activity. The activity inequality `k/2 ≤ (1/2 + 2(x²+k))k` is trivial and is checked along
the two orbits in `fast_mixed` (:52) and `slow_mixed` (:72), not on the box.

**4. R1/R2: the identities (diff), (reserve) and `Z_{n+1} = (1−d_n)Z_n + d_nE_n` exist only inside proofs.**
`discounted_step` (Repair.lean:49) states `|x (n+1) - y (n+1)| ≤ (1 - discount a x y n) * |x n - y n| + |residual a x n - residual a y n|`
under `discount a x y n ≤ 1`. CROSSWALK's R1 row credits the listed theorems with "reserve
inequality (11)"; its header does disclose that intermediate identities may be inline.

**5. R5: the normed groups are quantified outside the constants (Article.lean:63).**
```lean
theorem bare_comparison (ha : 0 < a) (hq : 0 ≤ q) (hq' : q < 1) (hC : 0 ≤ C)
    (hρ : 0 < ρ) (hD : 0 ≤ D) (hF : 0 ≤ F) :
    ∃ δ B J : ℝ, 0 < δ ∧ 0 ≤ B ∧ 0 ≤ J ∧
    ∀ z w : ℝ, 0 < z → z ≤ δ → 0 < w → w ≤ δ →
    ∀ x y K H : ℕ → ℝ, Bare a q C ρ D F z x K → Bare a q C ρ D F w y H →
      (∀ m, abs (|1/x m-1/y m| + a*(∑ n ∈ Finset.range m, |x n-y n|) -
          |1/z-1/w|) ≤ B*(z+w)) ∧
      Summable (fun n => |x n-y n|) ∧
      abs (a*(∑' n, |x n-y n|) - |1/z-1/w|) ≤ B*(z+w) ∧
      ∀ (U V : ℕ → E) (S T : ℕ → G) (L : ℝ), K = (fun n => ‖U n‖) →
        H = (fun n => ‖V n‖) → 0 ≤ L →
        (∀ n, ‖S n-T n‖ ≤ L*(|x n-y n| + ‖U n-V n‖)) →
        Summable (fun n => ‖S n-T n‖) ∧
        (∑' n, ‖S n-T n‖) ≤ L*((|1/z-1/w|+B*(z+w))/a+J*(z^2+w^2))
```
`E` and `G` are section variables, so read literally the theorem is `∀ E G, ∃ δ B J, …`. Paper:
"There are `δ>0` and `B_*,J≥0` depending only on these parameters". The proof takes the constants
from `uniform_entry` (Reciprocal.lean:183), which mentions no space, and `Tracked.responses`
(Matched.lean:135) is uniform in the spaces, so the stronger reading is derivable. Presentation
only.

**6. Paper table, H1 row: `printed_series` proves the `λ = β₀(N)` raw-index case only (Article.lean:30).**
Hypothesis `hx : ∀ᶠ n in atTop, x n = (1+e n) / Real.sqrt (2*beta N*n)`. The paper's H1 is for
any `λ>0` and includes the `log m` rate; those are `Leading.scaled`, `Leading.all_tails`,
`Leading.majorant`, `Leading.log_cost`. (H1 itself is the other auditor's.)

**7. Minor forms.** `positive_insertion` is existential and does not name `diag(0,1)`;
`transfer_vacuum` states `P(t)Ω = Ω` column-wise; `safe_exists` hides the paper's explicit
`t, s, A` behind `∃`; `transfer_comparison` (Transfer.lean:160) and `row_lip` (Rows.lean:40) carry
a dummy scalar slot (`|x n - x n|`, free `x y`) to fit the shape of (lip).

## 5. `Audit.lean` and `verify.py`

### What the guard does (Audit.lean:11–31)

It iterates `env.header.moduleNames` zipped with `env.header.moduleData`, keeps modules whose name
has first component `FSComment`, and for **every** `ConstantInfo` in `data.constants`:
1. throws if the constant is an `axiomInfo`;
2. calls `collectAxioms ci.name` and throws on any axiom other than `propext`,
   `Classical.choice`, `Quot.sound`;
3. prints `THEOREM <name> <axioms>` for theorems whose name starts with `FSComment` and is not
   internal.

| README / paper statement | Finding |
| --- | --- |
| "rejects local axiom declarations" | True. The scan reads the serialized constants of each local module directly. |
| whitelist exactly `propext`, `Classical.choice`, `Quot.sound` | True (Audit.lean:13). |
| "covers definitions and generated declarations too" | True. Selection is by *module*, not by name, so it includes definitions, structures, constructors, recursors, projections, equation lemmas, `_proof_n`/match auxiliaries, private names and declarations placed in other namespaces. The name filter affects only what is printed. |
| `sorryAx` | Rejected (an axiom outside the whitelist). `verify.py` also greps the build log. |
| `native_decide`, `bv_decide` | Rejected. In Lean 4.32 `nativeEqTrue` adds a per-use auxiliary **axiom** to the current module (`Lean/Meta/Native.lean:75`), caught by step 1. Any direct use of `Lean.ofReduceBool` / `Lean.trustCompiler` would be caught by step 2. |
| `opaque`, `partial`, `unsafe`, `@[implemented_by]`, `@[extern]` | Not rejected, and not a soundness issue: the kernel never runs compiled code without the native axioms above, and `unsafe` constants cannot occur in theorems. They could only matter semantically (a theorem about an unspecified `opaque` constant). None occurs in the tree. |
| all 34 modules covered | True at this revision: I traced the import graph from `FSComment.lean` and it reaches every file in `FSComment/`. `verify.py` enforces this indirectly: every column-zero `theorem` in every file must appear in the audit output (`names <= found`, verify.py:102). |

### Caveats

**V1. The transitive check trusts axiom tables stored in the `.olean` files.** In Lean 4.32
`collectAxioms` no longer walks proof terms for imported declarations. It looks up a per-module
table written when the `.olean` was serialized (`exportedAxiomsExt`,
`Lean/Util/CollectAxioms.lean`: "Downstream modules look up pre-computed entries for imported
declarations, so axiom collection never crosses module boundaries"). In `Audit.lean` every
FSComment declaration is imported, and so is all of Mathlib, possibly from `lake exe cache get`.
`leanchecker --fresh` replays constants but neither restricts axioms nor validates those tables.
For an honest toolchain and cache the result is the same as a term walk. The README sentence
"any transitive axiom outside …" is therefore true modulo trust in the serialized tables; step 1
(local axioms) does not depend on them. Experiment E6 below removes the dependence.

**V2. Package pin check is HEAD-only** (verify.py:96–99). A dirty working tree in
`.lake/packages/*` passes. A modified Mathlib could not introduce unsoundness past the kernel
replay, but could change the meaning of a definition. Add `git status --porcelain` (E7).

**V3. README's 359 and 619 are not asserted anywhere.** `verify.py` prints the audit's last line
but compares it to nothing, and no audit output is stored in the directory. Static confirmation is
impossible: both numbers depend on generated declarations. Plausibility only: 253 explicit
theorems; 9 `Prop`-valued structures with 63 fields; 57 definitions.

**V4. Success criteria that are weak but not spuriously satisfiable in practice.** In the default
(fresh) mode the replay check is the exit status plus the substring
`replaying FSComment with --fresh`; the module-set equality is checked only with `--local`.
`--index-only` checks names, anchors and tags, and says nothing about proofs (README says so). The
index never compares a CROSSWALK description with a Lean statement.

**V5. Nothing checks statements.** As expected: the guard is about axioms, the replay about
type-correctness. Correspondence rests on reading, which is what this report does for the scope.

Static confirmations: column-zero `theorem` count 253 (matches README and `--index-only`); 34
modules; no indented, `private`, `protected`, `lemma`, `instance` or `example` declarations, so the
column-zero regex in `verify.py` misses no user-written theorem.

## 6. Vacuity and triviality

| Bundle | Satisfiable? | Witness and what it exercises |
| --- | --- | --- |
| `Leading a x ∧ Leading a y` (R1, R2) | Yes | `sample_leading` Profile.lean:72, `regular_witness` :137. |
| `PowerLaw a p C x` (R1) | Yes | `power_witness` Checks.lean:47: every real `p`, but constant `C = 0` (exact Euler orbits). With a nonzero residual: `at_four_counter` (`p = 4`) and `sample_fifth` (a `Fifth`, i.e. `p = 5`, `C = 2a²`). |
| `Mixed a q C x K` (R3) | Yes | `slow_mixed` (K ≡ 0), `fast_mixed` Branches.lean:52 (K ≠ 0, nonzero residual, summable branch), `transfer_mixed` Transfer.lean:147 (K ≠ 0, regular branch), `zero_activity` Mesh.lean:38. Both branches of the dichotomy are realized. |
| `comparison_repair` hypotheses | Yes | `slow_shift` Branches.lean:96 gives two `Mixed` orbits with the coupling bound; `transfer_sum` instantiates `kernel_repair`. |
| R4 hypotheses of `from_bare` | Yes, by a degenerate witness | `bare_witness` Entry.lean:223: any `C, D, B ≥ 0`, any `a, q, radius`, any `g > 0`, but `K ≡ 0`, `x_0 = g` exactly and zero residual. It is the paper's own example. It supplies the same hypotheses as `from_bare` except the trivial `0 ≤ k 0`, and it is not packaged as `Bare`. |
| `Bare` (R5) | Yes | `row_entry` Rows.lean:26 is a literal `Bare` with nonzero activity, but only for `C = 0`, `F = 0`, `D = 2`, `q = 1/2`. Since `Bare` is monotone in `C, D, F`, both witnesses also serve larger constants. **No Lean witness has the mixed terms active inside `Bare`** (nonzero `K` feeding a nonzero scalar residual). No witness pair with `z ≠ w` is stated; two Euler orbits from `bare_witness` give one immediately (E2). |
| `bare_limits` iff | Not degenerate | `z_i = w_i` gives both sides true; `z_i = 1/i`, `w_i = 1/(i+1)` gives `D_* ≡ 1`, both sides false. |
| `Tracked`, `Safe` | Derived | From `Bare` by `uniform_entry`; `safe_exists`. Never an input to an Article-level theorem. |
| `Offset` | Yes | `offset_witness` Premises.lean:20. |

No hypothesis bundle is contradictory. Intermediate lemmas do take conclusions of other lemmas as
hypotheses (`kernel_repair` takes `Summable |x−y|`; `Tracked.*`, `total_criterion`,
`response_limit` take `Tracked`), but each Article-level theorem discharges them.

Statements that are trivial by design: `finite_telescope` (constant sequence), the first conjunct
of `interlace` (definition of `meshError`), the tail-limit conjuncts
(`tendsto_sum_nat_add`, meaningful because summability is proved alongside).

Answers to the specific questions:
- **R5.** `δ, B_*, J` are quantified before trajectories and bare values and depend only on
  `(a, q, C, ρ, D, F)` (modulo item 5). The two trajectories may follow different rules. Both
  estimates are two-sided. The iff is for sequences of pairs indexed by `i` with `z_i, w_i → 0`.
- **R4.** The step hypothesis is required only at indices whose input is in the box; invariance
  (`0 < u n ∧ u n ≤ radius ∧ 0 ≤ k n ∧ k n ≤ u n` for all `n`) is a conclusion.
- **R3.** The dichotomy is a disjunction with "eventually" in the first branch; both alternative
  hypotheses for the two-trajectory statement are present in `comparison_repair`.
- **T2.** See §7.

## 7. Where a reader could over-read what is machine-checked

1. **T2 and (10.78), (10.80), (10.81).** Lean checks: properties of the matrices
   `diag(1, e^{-t})`; the identity `P_{m,n+1} = 1 · P_{m,n}² · 1 − 0 + E_{m,n}` with `E` *defined*
   as the difference; and, in `finite_telescope`, that the constant real sequence
   `d_n = e^{-1} − e^{-2}` satisfies `d (n+1) ≤ d n + e n` and `d n ≤ d 0 + Σ_{k<n} e k` for any
   nonnegative `e`. Nothing about Schwinger functions, polymer norms or the source's equations is
   an object in Lean. That these inequalities have the shape of (10.78)–(10.81) is editorial. The
   paper's wording ("displayed numerical interlacing and finite telescoping estimates", "We make
   no identification of a polymer norm with the operator norm") is accurate; the table label
   "Physical time" is the only place a skimmer might over-read.
2. **Docstrings that name source equations.** `printed_series`: "Literal (10.63), including the
   coefficient in (10.57)"; `kernel_repair`: "Return to the actual norm inequality (10.58)";
   `Mixed`: "the one denoted by b⁻ᵚ in (10.65)"; `interlace`: "in the order printed in (10.78)".
   Each theorem is an abstract implication about real sequences and normed groups. The paper's
   Formal-verification paragraph says this ("Identifying which hypotheses a source asserts … are
   editorial judgments").
3. **"Taking norms gives the numerical system (mixed)."** `auxiliary_norm` is the triangle
   inequality for an abstract update `Q = q • P + R`.
4. **Row variant.** "The example even allows the full response sum in R5 to vanish": Lean proves
   that the rows satisfy `Bare` (`row_entry`) and, separately and directly, that the sum tends to
   zero (`row_discrepancy`). No declaration applies `bare_limits` to the rows. Consistent, just
   not composed (E4).
5. **R4/R5 "selects the first branch", "bare entry".** Statements about real sequences satisfying
   inequalities. The paper says so ("It does not construct the renormalization map").
6. README's review record says the final referee "checked all 13 results at `fc2c261`"; the paper
   now has 14. Historical, outside the mathematics.

## 8. (a) Lean experiments I would want run

Run in a scratch file under `formal/` with `lake env lean -j1 <file>`. Sketches E2–E5 were not
compiled and may need small tactic repairs; their purpose is the statement.

**E1. Norm instance is the Euclidean operator norm, and (power) applies to `Two`.**
```lean
import FSComment
open FSComment
open scoped Matrix.Norms.L2Operator
#synth Norm Two
example : (inferInstance : NormedAddCommGroup Two) = Matrix.instL2OpNormedAddCommGroup := rfl
#check @Matrix.l2_opNorm_def
#synth NormedRing Two
#synth NormOneClass Two
example (A B : Two) (hA : ‖A‖ ≤ 1) (hB : ‖B‖ ≤ 1) (n : ℕ) :
    ‖A^n - B^n‖ ≤ (n:ℝ) * ‖A-B‖ := power_cost hA hB n
#print Matrix.PosDef
```

**E2. `Bare` witness for general parameters and a pair with `z ≠ w` through `bare_comparison`.**
```lean
import FSComment
open FSComment
theorem bare_wit {a q C ρ D F z : ℝ} (hC : 0 ≤ C) (hD : 0 ≤ D) (hF : 0 ≤ F) (hz : 0 < z) :
    Bare a q C ρ D F z (euler a z) (fun _ => 0) := by
  obtain ⟨h1, h2, h3⟩ := bare_witness (C := C) (D := D) (B := F) (radius := ρ) hC hD hF a q hz
  exact ⟨le_rfl, h1, h2, h3⟩

example {a q C ρ D F : ℝ} (ha : 0 < a) (hq : 0 ≤ q) (hq' : q < 1) (hC : 0 ≤ C) (hρ : 0 < ρ)
    (hD : 0 ≤ D) (hF : 0 ≤ F) :
    ∃ δ B : ℝ, 0 < δ ∧ ∀ z w : ℝ, 0 < z → z ≤ δ → 0 < w → w ≤ δ →
      abs (a * (∑' n, |euler a z n - euler a w n|) - |1/z - 1/w|) ≤ B * (z + w) := by
  obtain ⟨δ, B, J, hδ, -, -, h⟩ := bare_comparison (E := ℝ) (G := ℝ) ha hq hq' hC hρ hD hF
  exact ⟨δ, B, hδ, fun z w hz hz' hw hw' =>
    (h z w hz hz' hw hw' _ _ _ _ (bare_wit hC hD hF hz) (bare_wit hC hD hF hw)).2.2.1⟩
```

**E3. T1 instantiation and the missing T2 lower bound.**
```lean
import FSComment
open FSComment Filter
example {m : ℕ} (hm : 2 ≤ m) (n : ℕ) :
    0 < familyX m n ∧ familyX m (n+1)^2 * (1+familyX m n^2) = familyX m n^2 ∧
    familyX m (n+1) ≤ familyX m n - 1/4*familyX m n^3 ∧
    |residual (1/2) (familyX m) n| ≤ 1/2*familyX m n^5 := by
  have h : (2:ℝ) ≤ m := by exact_mod_cast hm
  exact common_exact (by nlinarith) n

example {m : ℕ} (hm : 2 ≤ m) (n : ℕ) :
    familyY m (n+1) ≤ familyY m n - 1/4*familyY m n^3 ∧
    |residual (1/2) (familyY m) n| ≤ 1/2*familyY m n^5 := by
  have h : (2:ℝ) ≤ m := by exact_mod_cast hm
  exact (common_exact (D := (m:ℝ)^2 + m) (by nlinarith) n).2.2

example {a : ℝ} (ha : 0 < a) (n : ℕ) :
    a/2 * commonX a n ^ 3 ≤ commonX a n - commonX a (n+1) := by
  have h := profile_decrease (D := 8*a) ha (by linarith) n
  unfold commonX; linarith
```

**E4. Rows through `bare_limits` (composes R5 with T2's row variant).**
```lean
import FSComment
open FSComment Filter Topology
open scoped Matrix.Norms.L2Operator
example (a ρ : ℝ) (ha : 0 < a) (hρ : 0 < ρ) :
    Tendsto (fun i => ∑' n, ‖transfer (rowK i 1 n) - transfer (rowK i 2 n)‖) atTop (𝓝 0) := by
  have h := bare_limits (E := ℝ) (G := Two) (a := a) (q := 1/2) (C := 0) (ρ := ρ) (D := 2) (F := 0)
    (z := rowStart) (w := rowStart)
    (x := fun i => euler a (rowStart i)) (y := fun i => euler a (rowStart i))
    (K := fun i n => ‖rowK i 1 n‖) (H := fun i n => ‖rowK i 2 n‖)
    ha (by norm_num) (by norm_num) le_rfl hρ (by norm_num) le_rfl row_small.2 row_small.2
    (.of_forall fun i => ⟨(row_small.1 i).1, row_entry a ρ i zero_le_one (by norm_num)⟩)
    (.of_forall fun i => ⟨(row_small.1 i).1, row_entry a ρ i (by norm_num) le_rfl⟩)
  exact (h.2.2 (fun i n => rowK i 1 n) (fun i n => rowK i 2 n)
    (fun i n => transfer (rowK i 1 n)) (fun i n => transfer (rowK i 2 n)) 1 rfl rfl zero_le_one
    (.of_forall fun i n => row_lip i _ _ zero_le_one (by norm_num) n) (by simp)).2
```

**E5. Statements and axioms of the principal declarations, and the README counts.**
```lean
import FSComment
open FSComment
#check @weighted_differences
#check @above_four
#check @at_four_counter
#check @signed_limit
#check @signed_iff
#check @Mixed.dichotomy
#check @comparison_repair
#check @from_bare
#check @bare_comparison
#check @bare_limits
#check @family_block
#check @no_uniform_tail
#check @two_rates
#check @finite_telescope
#check @fixed_time_repair
#print axioms bare_comparison
#print axioms bare_limits
#print axioms comparison_repair
#print axioms signed_iff
#print axioms row_discrepancy

open Lean in
run_cmd do
  let env ← getEnv
  let mut thm := 0; let mut defn := 0; let mut ax := 0; let mut opq := 0
  let mut other := 0; let mut uns := 0
  for mod in env.header.moduleNames, data in env.header.moduleData do
    if (`FSComment).isPrefixOf mod then
      for ci in data.constants do
        if ci.isUnsafe then uns := uns + 1
        match ci with
        | .thmInfo _ => thm := thm + 1
        | .defnInfo _ => defn := defn + 1
        | .axiomInfo _ => ax := ax + 1
        | .opaqueInfo _ => opq := opq + 1
        | _ => other := other + 1
  logInfo m!"thm {thm} def {defn} axiom {ax} opaque {opq} other {other} unsafe {uns}"
```
and from the shell:
```sh
lake env lean -j1 Audit.lean | tail -1          # expect: Checked 619 declarations, including 359 named theorems.
lake env lean -j1 Audit.lean | grep -c '^THEOREM '   # expect 359
```
Expected from E5's counter: `axiom 0 opaque 0 unsafe 0`.

**E6. Axiom walk that does not use the serialized tables (addresses V1).**
```lean
import FSComment
open Lean

partial def walkAx (env : Environment) (c : Name) : StateM (NameSet × NameSet) Unit := do
  if (← get).1.contains c then return
  modify fun (s, a) => (s.insert c, a)
  let go (e : Expr) : StateM (NameSet × NameSet) Unit := e.getUsedConstants.forM (walkAx env)
  match env.find? c with
  | some (.axiomInfo v) => modify (fun (s, a) => (s, a.insert c)); go v.type
  | some (.defnInfo v) => go v.type; go v.value
  | some (.thmInfo v) => go v.type; go v.value
  | some (.opaqueInfo v) => go v.type; go v.value
  | some (.ctorInfo v) => go v.type
  | some (.recInfo v) => go v.type
  | some (.inductInfo v) => go v.type; v.ctors.forM (walkAx env)
  | _ => pure ()

run_cmd do
  let env ← getEnv
  let mut st : NameSet × NameSet := ({}, {})
  for mod in env.header.moduleNames, data in env.header.moduleData do
    if (`FSComment).isPrefixOf mod then
      for ci in data.constants do
        st := ((walkAx env ci.name).run st).2
  logInfo m!"constants visited: {st.1.size}; axioms reached: {st.2.toList}"
```
Expected: exactly `propext`, `Classical.choice`, `Quot.sound`. (Walks the Mathlib cone; allow
memory and several minutes.)

**E7. Negative tests of the guard and pin hygiene (in a throw-away copy of `formal/`).**
Add `FSComment/Zz.lean`, import it from `FSComment.lean`, rebuild, run `Audit.lean`, expect
failure each time:
```lean
import FSComment.Basic
namespace Other
axiom bad : False                                   -- expect: unexpected local axiom Other.bad
end Other
```
```lean
import FSComment.Basic
theorem FSComment.zz1 : (2:ℕ) + 2 = 4 := by native_decide   -- expect: unexpected local axiom …_native.native_decide.ax…
```
```lean
import FSComment.Basic
private theorem zz2 : (1:ℕ) = 2 := sorry            -- expect: … depends on sorryAx
```
```sh
for p in .lake/packages/*; do git -C "$p" status --porcelain | head -1; done   # expect no output
```

## 9. (b) In-scope paper claims with no standalone Lean counterpart

Mathematical, present only inside proofs or needing a one-line instantiation:
1. `(a/2)x_n³ ≤ x_n − x_{n+1}` for `x_n = s_n(a,8a)` (T2 zero-activity display) — from `profile_decrease`.
2. `x_{n+1} ≥ (4/5)x_n` (T2) — inside `mesh_cubic`.
3. `D_{n+1} = (1−d_n)D_n + e_n` and eq. (reserve) (R1); `Z_{n+1} = (1−d_n)Z_n + d_nE_n` (R2).
4. (D) with `c=1/4` and the fifth-order bound for `x^{(m)}`, `y^{(m)}` by name (T1) — `common_exact` with `D = m²`, `m²+m`.
5. The activity half of "has the error bounds" for the map (branches) on the whole box (R3) — trivial.
6. "The initial activities are different, `z²` and `2z²`" (row variant) — definitional from `rowK` and `row_small`.
7. `(x−y)(x+y) = m x²y²` (T1), `t ≤ s⁴` and `x_{n+1} ≥ s x_n` (R3) — inline.
8. Application of `bare_limits` to the rows (T2 "allows the full response sum in R5 to vanish") — the conclusion is proved directly instead.

Editorial or interpretive, not formalisable as stated: every sentence that attributes an estimate
to the source ((10.34)–(10.81), Hypothesis 1, Lemma 10.5, Theorems 9.3/9.4, Liu, SGF); "(10.42) on
a whole polydisc requires zero there"; "two-state transition interpretation"; "does not construct
the renormalization map"; "physical-time identification".

## 10. Assignment record

Auditor: Claude Fable 5.2 (single agent, no sub-delegation). Method: full read of `paper.tex`,
`CROSSWALK.md`, `README.md`, `verify.py`, `Audit.lean`, `FSComment.lean`, `lakefile.toml`, and of
the modules Article, Premises, Conventions, Repair, Threshold, Cancellation, Mixed, Branches,
Entry, Reciprocal, Matched, Uniform, Transfer, Rows, Mesh, Checks, Basic, Harmonic, Dynamics;
definitions and cited lemmas in Profile, Scales, Comparison, Correction, Windows, Intervals;
tree-wide hygiene greps over all 34 modules. Relevance: decisive for the claim "Lean proofs of the
mathematical results" on R1–T2. Unresolved qualifications: README counts 359/619 and the
experiments in §8 need a build.
