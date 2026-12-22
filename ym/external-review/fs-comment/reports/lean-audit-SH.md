# Semantic-correspondence audit: results S1–S4, H1–H3 (Sections 2–3)

- Object audited: `ym/critique/faizal-shabir/` at git revision `8286be6` (`paper.tex`, `CROSSWALK.md`, `formal/FSComment/*.lean`).
- Method: static reading only. `lake`/`lean` were **not** run; compilation, `sorry`-freeness and the axiom check are assumed from the separate build job. Nothing under `ym/reviews/` or `ym/external-review/` was read. No repository file was modified.
- Every Lean statement cited below was read in full and every project-defined term in it was unfolded (`Decrement`, `Leading`, `WeakLaw`, `weakCut`, `WeakInterval`, `Fifth`, `SmoothTail`, `ComparisonData`, `Quarter`, `Offset`, `down`, `up`, `invSq`, `gain`, `speed`, `sample`, `running`, `height`, `node`, `envelope`, `logCost`, `euler`, `generated`, `sourceMap`, `feedback`, `alternating`, `altIndex`, `fastX`, `readout`, `shifted`, `spline`, `velocity`, `arc`, `slope`, `logStep`).
- Line numbers are per file, relative to `formal/FSComment/`.

## Overall verdict

The formalisation in this scope is faithful. I found **no** vacuous hypothesis bundle, no circular hypothesis, no weakened principal theorem, no wrong constant, and no "eventually" / "for all n" swap that favours the authors. All seven lettered results and all the listed running-text claims have Lean counterparts whose statements match the paper. What remains are eight low-severity items: five small paper sentences that exist only as proof-internal steps or as un-assembled two-lemma compositions, and three statements whose Lean form is marginally weaker in wording than the paper's.

Verdict counts over the 63 paper claims itemised below:

| Verdict | Count |
| --- | --- |
| EXACT | 51 |
| STRONGER THAN PAPER | 4 |
| WEAKER THAN PAPER (form only) | 3 |
| NOT FORMALISED as a standalone or assembled statement | 5 |
| DIFFERENT STATEMENT | 0 |

## Shared definitions against the paper

| Paper object | Lean definition | Match |
| --- | --- | --- |
| (D): `0<x_n`, `x_{n+1} ≤ x_n − c x_n³` on a tail, `c>0` | `Decrement c x := 0 < c ∧ ∀ᶠ n in atTop, 0 < x n ∧ x (n+1) ≤ x n - c * x n ^ 3` (Basic.lean:34) | exact |
| (W): one continuous `f:(0,M]→(0,∞)`, bound required at `0<μ<M`, `f(μ)≤δ`, `C≥0`, `δ>0`, `B>0` | `WeakLaw B C δ M f` (Scales.lean:65): `posB`, `nonnegC`, `posδ`, `pos` on `Ioc 0 M`, `ContinuousOn f (Ioc 0 M)`, `eqn : ∀ u ∈ Ioo 0 M, f u ≤ δ → ∃ d, HasDerivAt f d u ∧ |u*d + B*f u^3| ≤ C*f u^5` | exact; derivative only demanded where the bound is demanded |
| `η = min{δ, √(B/(2(C+1)))}` | `weakCut B C δ := min δ (Real.sqrt (B / (2 * (C+1))))` (Scales.lean:75) | exact |
| `μ_n^- = M b^{-n}`, `μ_n^+ = M b^n` | `down M b k := M / b ^ k`, `up M b k := M * b ^ k` (Scales.lean:9–10) | exact |
| weak interval of S2 | `WeakInterval B C u v f` (Intervals.lean:43): `0<u`, `u<v`, positive and continuous on `Icc u v`, `C f² ≤ B/2` and the differential bound on `Ioo u v` | exact |
| `h(z)=z^{-2}`, `G_n` | `invSq z := 1 / z ^ 2` (Intervals.lean:9), `gain x n := invSq (x (n+1)) - invSq (x n)` (Dynamics.lean:11) | exact |
| `r_n(x) = x_{n+1} − x_n + a x_n³` | inline `x (n+1) - (x n - a * x n ^ 3)` in `Fifth` (Profile.lean:85); `residual` (Repair.lean:17) is the same expression | exact |
| `ℒ_λ(x)`: `x_n √(2λn) → 1` | `Leading a x := Tendsto (fun n => x n * Real.sqrt (2 * a * n)) atTop (𝓝 1)` (Basic.lean:38) | exact; `λ>0` is supplied as a separate hypothesis wherever used (for `a ≤ 0` the predicate is simply false) |
| S4 condition 1 | `Fifth a C x := 0 < a ∧ 0 ≤ C ∧ Tendsto x atTop (𝓝 0) ∧ ∀ᶠ n, 0 < x n ∧ |x (n+1) - (x n - a*x n^3)| ≤ C*x n^5` | exact |
| S4 condition 2 | `SmoothTail B M b L x f d` (Interpolation.lean:18) | exact, see S4 below |
| `f_B`, `s_n(a,D)` | `running B u := (Real.sqrt (1 + 2*B*Real.log (max 1 u)))⁻¹`, `sample a D n := (Real.sqrt (D + 2*a*n))⁻¹` | exact |
| eq. (quarter) | `Quarter a C x K := ∀ᶠ n, |1/(4*x (n+1)^2) - 1/(4*x n^2) - a| ≤ C*(x n^2 + K n)` (Dynamics.lean:82) | exact |

Total-function conventions (`1/0 = 0`, `Real.sqrt` of negatives `= 0`, `Real.log` of nonpositives) never carry a statement: every theorem that divides, takes a root or a logarithm has positivity available from its hypotheses, and no statement uses `deriv` (all use `HasDerivAt`), so the "`deriv = 0` where not differentiable" convention cannot enter.

## Claim table

### S1 and the text attached to it

| # | Paper claim | Lean declaration (file:line) | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 1 | Under (D), `x_n → 0` | `Decrement.zero` (Basic.lean:79); assembled in `scale_direction` (Article.lean:17) | EXACT | |
| 2 | Secant positive on the minus grid, negative on the plus grid, eventually | `Decrement.secants` (Scales.lean:49) | EXACT | Same quotient `(x (k+1) - x k) / Real.log (down M b (k+1) / down M b k)` as the paper's display. |
| 3 | Under (W), `f` has a positive lower bound on `(0,M]` | `WeakLaw.floor` (Scales.lean:123) | EXACT | |
| 4 | `x_n/f(s_n)` cannot tend to one for any samples eventually in `(0,M]` | `no_ratio` (Scales.lean:137) | EXACT | The proof uses `Decrement` only through `x → 0`; the hypothesis is stronger than needed, which matches the paper's proof. |
| 5 | Including either endpoint of each descending cell | `down_no_ratio` (Scales.lean:147), samples in the closed cell `Icc (down M b (k+1)) (down M b k)` | EXACT | |
| 6 | `|x_n−y_n| ≤ A y_n³`, `y_n>0`, `y_n→0` gives `x_n/y_n → 1` | `scheme_ratio` (Scales.lean:170) | STRONGER | Positivity only eventual; no sign condition on the constant. |
| 7 | "It cannot recover the proposed fixed descending comparison on that weak branch." | none assembled | NOT FORMALISED | One-line composition of `scheme_ratio` and `no_ratio` (experiment E4). |
| 8 | Difficulty 1: on an open constant cell of value `0<z≤η` the derivative vanishes and `B z³ > C z⁵` | `step_failure` (Scales.lean:158) | EXACT | Grid-agnostic, so it covers the increasing cells too. |
| 9 | Difficulty 2: descending cells eventually miss every fixed compact subset of `(0,M]` | `cells_escape` (Scales.lean:38), `down_zero` (Scales.lean:31) | EXACT | |
| 10 | Values at two fixed points `u<v` obey `F_j(u) ≤ F_j(v)` once all intervening steps satisfy (D) | `cell_order` (Cells.lean:16) | EXACT | Stated for one step function with value `x i` on `[μ_{i+1}, μ_i)`; the decrement is required only for `j ≤ k < i`. |
| 11 | Ratio convergence at both points impossible when `f(u) ≤ η` | `compact_pair` (Intervals.lean:120) | EXACT | Takes the order `F n u ≤ F n v` as an eventual hypothesis; row 10 supplies it. |

### S2 and the text attached to it

| # | Paper claim | Lean declaration (file:line) | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 12 | S2: `y<x`; if `3αx² ≤ 1` then both estimates in eq. (both) with `E = CL + 9α²/2` and factor 32 | `WeakInterval.order` (Step.lean:11), `WeakInterval.both_signs` (Step.lean:97) | EXACT | Constants `E` and `32*E` identical. `y<x` without the smallness condition is `WeakInterval.order`. |
| 13 | Finite-difference reading: coefficient `−B` on the ascending grid, `+B` on the descending grid, error `(C_0/ℓ) x_n⁵` | `Fifth.log_steps` (Conventions.lean:15) | EXACT | |
| 14 | `f_B` solves the exact negative beta equation for `u>1` | `running_smooth` (Profile.lean:16) | EXACT | |
| 15 | `f_B` satisfies (W) with `C=0`, `δ=1/2` | `running_law` (Profile.lean:35) | EXACT | For every `M`. |
| 16 | `f_B(b^n) = s_n(a,1)` | `running_sample` (Profile.lean:58) | EXACT | |
| 17 | Consecutive samples obey `w²(1+2az²)=z²` | proved inline at Profile.lean:131–133 and Windows.lean:19–22; hypothesis `he` of `sample_step` | NOT FORMALISED standalone | Not a named statement. |
| 18 | `0 < z−w ≤ a z³` | `sample_step` (Profile.lean:100) exports `v < u` only; the upper bound is the internal step `h1` (Profile.lean:107) | WEAKER | Exported for `D = 8a` only, in `zero_activity_test` (Mesh.lean:50). See discrepancy 3. |
| 19 | `|w−z+az³| ≤ 2a²z⁵` | `sample_step`, `sample_fifth` (Profile.lean:125) | EXACT | For all `n`. |
| 20 | (D) holds eventually with `c=a/2` | `Fifth.decrement` (Profile.lean:89), `regular_witness` (Profile.lean:137) | EXACT | |
| 21 | Changing conventions: `k = k_+/q > θ k_+` for every `θ ≤ 1` | `reverse_linear` (Checks.lean:39) | EXACT | |
| 22 | Positive cubic: `x_m ≥ x_0 + m c x_0³` | `positive_run` (Checks.lean:26) | EXACT | |

### S3 and the text attached to it

| # | Paper claim | Lean declaration (file:line) | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 23 | S3: `(2c+Bℓ) m ≤ 12A` | `finite_length` (Intervals.lean:92) | STRONGER | No sign assumption on `c`; `m ≥ 1` is forced by `WeakInterval`'s `u < v`. Endpoint conditions only at `0` and `m`. |
| 24 | One matched step: `M=b⁶`, `x_j = s_j(a,1+12a)`, `c=a/2`, `A=2a` | `matched_step` (Checks.lean:66) | EXACT | Its nine conjuncts are exactly the hypotheses of `finite_length` at `m=1` (with `x 0 = f M`), plus the S2 smallness condition. `height a 2 = 1+12a`. |
| 25 | All `m` window decrements hold with `c=a/2` since `1+2ap ≥ 4a` | `profile_decrease` (Windows.lean:15), `height_bound` (Windows.lean:34) | EXACT | |
| 26 | `h(x_j) − h(f_B(u_j)) = 4aj` | `window_ratio`, second conjunct (Windows.lean:72) | EXACT | For `j ≤ m`. |
| 27 | `|x_j/f_B(t) − 1| ≤ 2/(m+1)` on `u_{j+1} ≤ t < u_j`, `j<m` | `window_cell` (Cells.lean:43) | EXACT | |
| 28 | The ratio bound also holds at the nodes, including `j=m` | `window_ratio`, first conjunct | EXACT | |
| 29 | `(x_j/f_B(u_j))² = (1+2a(p−j))/(1+2a(p+j))`; deficit at most `2j/p` | proof-internal (Windows.lean:92–110) | NOT FORMALISED standalone | Only the weaker `2/(m+1)` is exported. |
| 30 | With `t=b^p s` the cells eventually cover each compact subset of `0<s<1` "with the same error bound" | `window_compacts` (Cells.lean:75) | WEAKER (form) | Coverage is exact; the bound is stated as `< ε` eventually, not `≤ 2/(m+1)`. See discrepancy 5. |
| 31 | "It does not meet a common endpoint matching bound for unbounded m." | none assembled | NOT FORMALISED | Follows from `finite_length` + `window_interval` + `profile_decrease` (experiment E2). See discrepancy 1. |

### S4 and the text attached to it

| # | Paper claim | Lean declaration (file:line) | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 32 | S4 equivalence, with `K = Lℓ + 9a²/2` and `L = 32(2K+33a²)/ℓ` | `smooth_iff` (Interpolation.lean:94), `SmoothTail.step` (Interpolation.lean:65), `Fifth.interpolate` (Interpolation.lean:33) | EXACT | See the detailed check below. |
| 33 | Alternating example: value, `ℒ_a`, ratio to `s_n(a,D)` tends to one, (D) with `c=a/4`, bounded inverse-square offset | `alternating_value` (Alternation.lean:21), `alternating_data` (Alternation.lean:59) | EXACT | All four properties are conjuncts of one statement about `alternating a`. |
| 34 | Increments alternate between `3a` and `a` | `alternating_gains` (Alternation.lean:76) | EXACT | |
| 35 | No finite limit of `(x_n−x_{n+1})/x_n³` | `alternating_no_speed` (Alternation.lean:83) | EXACT | |
| 36 | The leading equivalent cannot supply either condition | `alternating_obstruction` (Alternation.lean:97) | EXACT | No `SmoothTail`, and for every `C ≥ 0` the ascending secant bound fails. |

### H1 and the text attached to it

| # | Paper claim | Lean declaration (file:line) | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 37 | `ℒ_λ(x)` ⇔ `x_n = (1+e_n)/√(2λn)` on a tail | `leading_iff` (Harmonic.lean:11) | EXACT | |
| 38 | `n x_n² → 1/(2λ)` | `Leading.scaled` (Harmonic.lean:44) | EXACT | |
| 39 | Both partial sums in eq. (harm) tend to `+∞` for every `k`, every real `y`, every `A>0` | `Leading.all_tails` (Harmonic.lean:100), `Leading.majorant` (Harmonic.lean:106), `printed_series` (Article.lean:30) | EXACT | Stated as divergence of partial sums to `atTop`, not via `∑'`. |
| 40 | First sum divided by `log m` tends to `1/(2λ)` | `Leading.log_cost` (LogCost.lean:99) | EXACT | `logCost r k m = (∑ j ∈ range m, r (j+k)) / Real.log m`. |
| 41 | If `n r_n → d` then `S_m/log m → d` for every fixed `k` | `log_cost` (LogCost.lean:94) | EXACT | |
| 42 | `1 − 1/(m+1) ≤ m(log(m+1) − log m) ≤ 1` | proof-internal in `log_increment` (LogCost.lean:14), which exports only the limit `→ 1` | NOT FORMALISED standalone | CROSSWALK calls this row "Logarithmic step bounds". |
| 43 | Samples have `ℒ_a` and divergent square sum; `4^{-(n+1)}` satisfies (D) with `c=1` and has summable squares | `regular_witness` (Profile.lean:137); `fast_decrement` (Branches.lean:42), `fast_squares` (Conventions.lean:61) | EXACT | `fastX n = ((1/2)^(n+1))^2`. |
| 44 | Uniqueness of `λ`; `log b = 1`; impossible for integer `b ≥ 2`; rescaled time gives `ℒ_{B log b}` | `Leading.unique` (Harmonic.lean:65), `raw_index` (Harmonic.lean:71), `integer_steps` (Checks.lean:14), `time_unit` (Harmonic.lean:77) | EXACT | |

### H2 and the text attached to it

| # | Paper claim | Lean declaration (file:line) | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 45 | Row "Coupling only" diverges on every tail | `scalar_counter` (Comparison.lean:107) | STRONGER | `ComparisonData` (Comparison.lean:46) contains everything the paper lists (both `Leading a`, both `Decrement (a/16)`, the scalar bound with `A=1`, the paired activity bound with `C=1`, the Lipschitz readout with `L=1`, all for every `n`), plus the single-activity bound and `p → 0`. Holds for every `q ∈ [0,1)`. |
| 46 | Row "Activity only" diverges on every tail | `activity_counter` (Comparison.lean:134) | STRONGER | Same bundle. |
| 47 | Row "Coincidence": `d_n = 0` identically | `zero_difference` (Comparison.lean:162) | WEAKER (form) | Conclusion is `Summable` of a syntactically zero sequence. See discrepancy 6. |
| 48 | `p_n ≥ 0`, `p_{n+1} ≤ q p_n + r_n`, `r_n → 0` gives `p_n → 0` | `forced_zero` (Comparison.lean:12) | EXACT | |
| 49 | Closed form of `P_m` | `envelope_formula` (Envelope.lean:19) | EXACT | The index `m-1-j+k` uses ℕ-subtraction but `j < m` inside the sum, so it is the true difference. |
| 50 | `P_m` bounds `p_{m+k}` | `envelope_bound` (Envelope.lean:32) | EXACT | |
| 51 | `P_m → 0`, `m P_m → d/(1−q)`, log-averaged sum `→ d/(1−q) > 0` | `activity_cost` (Envelope.lean:88), `envelope_rate` (Envelope.lean:44) | EXACT | Also proves divergence of `∑ P_j`. Hypotheses `0<λ`, `0<ν`, `C>0`, `0≤q<1`, `u≥0` as in the paper. |

### H3 and the text attached to it

| # | Paper claim | Lean declaration (file:line) | Verdict | Notes |
| --- | --- | --- | --- | --- |
| 52 | `|r_n| ≤ C x_n⁵` eventually gives `G_n → 2a` and `ℒ_a(x)` | `Fifth.gain_limit` (Dynamics.lean:73), `Fifth.leading` (Dynamics.lean:77) | EXACT | |
| 53 | Euler recurrence stays positive, decreasing, tends to zero | `euler_small` (Correction.lean:23), `euler_fifth` (Correction.lean:36) | EXACT | `Fifth a 0`, i.e. zero residual. |
| 54 | `a²x_n² ≤ G_n − 2a = a²x_n²(3−2ax_n²)/(1−ax_n²)² ≤ 12a²x_n²` | `cubic_correction` (Correction.lean:44), `unbounded_correction` (Correction.lean:73) | EXACT | Bounds for every `n`; the closed form is the one-step lemma. |
| 55 | `∑|G_n−2a|` diverges and `h(x_n) − h(x_0) − 2an → +∞` | `unbounded_correction` | EXACT | |
| 56 | `s_n(a,D)` has `G_n = 2a` exactly | `zero_correction` (Correction.lean:110) | EXACT | |
| 57 | Eq. (quarter) with `x_n,k_n → 0` forces `G_n → 4a`, inconsistent with `2a` | `Quarter.gain_limit` (Dynamics.lean:85), `quarter_conflict` (Dynamics.lean:100) | EXACT | |
| 58 | `ℒ_a(x)` alone with `k_n → 0` excludes eq. (quarter) | `quarter_vs_leading` (Dynamics.lean:108) | EXACT | |
| 59 | `s_n(2a,D)` with `k_n=0` realises eq. (quarter) exactly | `quarter_witness` (Conventions.lean:48) | EXACT | `Quarter a 0 …`, so equality. |
| 60 | Maps `Φ_d`: analytic, both bounds, identical start `(z,0)`, Euler scalar, activities `0` and `x_n²`, every tail diverges | `source_analytic` (Additive.lean:48), `source_bound` (Additive.lean:53), `source_orbit` (Additive.lean:75), `source_failure` (Additive.lean:83) | EXACT | `source_failure` gives the full `ComparisonData a q x x k` bundle. |
| 61 | Activity for `d=1` is not summable, hence has no exponential upper bound | `source_failure` (`¬ Summable k`), `exponential_sum` (Premises.lean:82) | EXACT | The contrapositive is not assembled, but both halves are stated. |
| 62 | Map `Ψ`: analytic, additive bound, scalar error `a|x||k|`, fixes `(z,z²)` and violates the decrement | `feedback_analytic` (Additive.lean:21), `feedback_bounds` (Additive.lean:27), `feedback_fixed` (Additive.lean:36) | EXACT | |
| 63 | Hypothesis 1 granted: `x_n,y_n ≤ s_n(a/2,1)`, `|x_n−y_n| ≤ (C+D) w_n³`, summable response differences | `Offset.bound` (Premises.lean:24), `offset_point` (Premises.lean:38), `offset_difference` (Premises.lean:59), `offset_repair` (Premises.lean:69) | EXACT | `Offset` carries eventual positivity, as the paper's "two positive tails". |

## Detailed check of the S4 equivalence

```lean
structure SmoothTail (B M b L : ℝ) (x : ℕ → ℝ) (f d : ℝ → ℝ) : Prop where
  nonneg : 0 ≤ L
  zero : Tendsto f atTop (𝓝 0)
  nodes : ∀ᶠ n in atTop, f (up M b n) = x n
  regular : ∀ᶠ u in atTop, 0 < f u ∧ HasDerivAt f (d u) u ∧
    ContinuousAt d u ∧ |u*d u+B*f u^3| ≤ L*f u^5

theorem smooth_iff (hB : 0 < B) (hM : 0 < M) (hb : 1 < b) :
    (∃ C, Fifth (B*Real.log b) C x) ↔ (∃ L f d, SmoothTail B M b L x f d)
```

- **Genuinely C¹ on a tail.** `regular` holds for all real `u ≥ u₀`. On the open set `(u₀, ∞)` the total function `d` equals the classical two-sided derivative of `f` at every point and is continuous at every point, so `f` is C¹ there. `HasDerivAt` is used, never `deriv`, so no junk value can satisfy the clause. Conversely any `f` that is C¹ on a closed tail extends to total `f, d` satisfying the structure. The two notions coincide.
- **All sufficiently large μ, not only nodes.** `regular` is quantified over the real filter `atTop`; positivity, the derivative and the residual bound are all inside it.
- **Late nodes, limit zero.** `nodes` is eventual in `n`; `zero` is the limit along real `μ → ∞`.
- **Same objects on both sides.** `x`, `B`, `M`, `b` are shared; the step coefficient is `B * Real.log b` on the left and the differential coefficient is `B` on the right. The two constants are separately existential, as in the paper.
- **The constructed interpolant is real.** `Fifth.interpolate` produces `spline a x ∘ logStep M b` with `arc` equal to the paper's Hermite cubic; `spline_smooth` (Glue.lean:51) gives `HasDerivAt` and `ContinuousAt` of the velocity for every `t ≥ 1`, including the integer joins; `Fifth.spline_control` (Glue.lean:71) gives positivity, the limit and the residual bound on whole cells.
- **Nonvacuity.** `sample_fifth` (Profile.lean:125) inhabits the left side, hence the right.

## Vacuity and circularity findings

No vacuous or circular bundle found.

| Bundle | Satisfiable? Witness |
| --- | --- |
| `Decrement` | `regular_witness`, `fast_decrement`, `alternating_data` |
| `WeakLaw` | `running_law`; the weak branch `f u ≤ weakCut` at an interior point is reached by `weak_nodes` (Conventions.lean:34), so `WeakLaw.direction` and `compact_pair` are not empty |
| `WeakInterval`, with the S2 smallness condition | `window_interval` (Windows.lean:47), `matched_step` (last conjunct) |
| `finite_length` hypotheses | `matched_step` at `m=1`, conjunct by conjunct |
| `Fifth` | `sample_fifth`, `euler_fifth` |
| `SmoothTail` | `Fifth.interpolate` applied to `sample_fifth` |
| `Leading` | `sample_leading` |
| `ComparisonData` | three witnesses; no theorem consumes it as a hypothesis |
| `Quarter` | `quarter_witness` |
| `Offset` | `offset_witness` (Premises.lean:20) |

Counterexample theorems carry every advertised constraint: common `Leading a` and `Decrement (a/16)` in H2; decrement, offset, leading and ratio in the alternating example; zero residual in the Euler example; identical starting point in the analytic test. None is a tail-only statement where the paper says all `n`.

## Discrepancies, ranked by seriousness

All are low severity. None affects a lettered result.

### 1. Window family: the closing negative claim has no assembled statement

Paper (after eq. (window)): "It does not meet a common endpoint matching bound for unbounded $m$."

Lean has the three ingredients but no theorem combining them:

```lean
theorem finite_length {m : ℕ} (hM : 0 < M) (hb : 1 < b) (hA : 0 ≤ A)
    (h : WeakInterval B C (down M b m) M f) ... : (2*c + B * Real.log b) * m ≤ 12*A
theorem window_interval (hB : 0 < B) (hb : 1 < b) {m : ℕ} (hm : 1 ≤ m) :
    WeakInterval B 0 (node b m m) (b^(m*(m+1))) (running B)
theorem profile_decrease (ha : 0 < a) (hD : 4*a ≤ D) (j : ℕ) :
    sample a D (j+1) ≤ sample a D j - a/2 * sample a D j ^ 3
```

The claim is true (it gives `2am ≤ 12A`). Experiment E2 assembles it.

### 2. Scheme change: the negative consequence has no assembled statement

Paper (after S1): "It cannot recover the proposed fixed descending comparison on that weak branch."

Lean proves only the positive half:

```lean
theorem scheme_ratio {y : ℕ → ℝ} (hy : Tendsto y atTop (𝓝 0))
    (hp : ∀ᶠ n in atTop, 0 < y n)
    (he : ∀ᶠ n in atTop, |x n - y n| ≤ C * y n ^ 3) :
    Tendsto (fun n => x n / y n) atTop (𝓝 1)
```

The consequence is the composition with `no_ratio`. Experiment E4.

### 3. Sample step: the upper bound `z − w ≤ a z³` is not exported

Paper (after eq. (sample)): "Factoring $z^2-w^2$ gives $0<z-w\le az^3$ and $|w-z+az^3|\le 2a^2z^5$."

```lean
theorem sample_step {u v : ℝ} (ha : 0 < a) (hu : 0 < u) (hv : 0 < v)
    (he : v ^ 2 * (1 + 2*a*u^2) = u ^ 2) :
    v < u ∧ |v - (u - a*u^3)| ≤ 2*a^2*u^5
```

The bound `u-v ≤ a*u^3` is the internal step `h1`. The absolute value in the exported conclusion loses it. It is exported only for `D = 8a` in `zero_activity_test` (Mesh.lean:50). The identity `w²(1+2az²)=z²` for `sample` is likewise checked only inline. CROSSWALK discloses this ("The smaller one-step inequalities are inside the proof of sample_step"). Experiment E5.

### 4. Window nodes: the exact square identity and the `2j/p` bound are proof-internal

Paper: "There $(x_j/f_B(u_j))^2=(1+2a(p-j))/(1+2a(p+j))$. The deficit of the ratio is at most the deficit of its square, bounded by $2j/p$."

```lean
theorem window_ratio (hB : 0 < B) (hb : 1 < b) {m j : ℕ} (hm : 1 ≤ m) (hj : j ≤ m) :
    let a := B * Real.log b
    let u := sample a (height a m) j
    let v := running B (node b m j)
    |u / v - 1| ≤ 2 / ((m:ℝ)+1) ∧ invSq u - invSq v = 4*a*j
```

Only the coarser `2/(m+1)` and the inverse-square gap are exported. Both paper sentences follow from the second conjunct and `profile_inverse`.

### 5. Moving compact sets: `< ε` eventually, not the explicit common bound

Paper: "After writing $t=b^p s$, the cells eventually cover each compact subset of $0<s<1$ with the same error bound."

```lean
theorem window_compacts (hB : 0 < B) (hb : 1 < b) {S : Set ℝ}
    (hS : IsCompact S) (hsub : S ⊆ Ioo 0 1) {ε : ℝ} (hε : 0 < ε) :
    let a := B * Real.log b
    ∀ᶠ m in atTop, ∀ s ∈ S,
      (∃ j < m, s ∈ Ico (down 1 b (j+1)) (down 1 b j)) ∧
      ∀ j < m, s ∈ Ico (down 1 b (j+1)) (down 1 b j) →
        |sample a (height a m) j / running B (b^(m*(m+1)) * s) - 1| < ε
```

The coverage half is exact. The error half is weaker in form than "the same error bound" `2/(m+1)`, although `window_cell` gives that bound on every cell, so nothing is lost mathematically.

### 6. H2 third row: `Summable`, not "zero identically"

Paper: "They also permit $d_n=0$ identically."

```lean
theorem zero_difference (ha : 0 < a) (hq : 0 ≤ q) (hq' : q < 1) {D : ℝ} (hD : 0 < D) :
    let x := sample a D
    ComparisonData a q x x (fun _ => 0) ∧
    Summable (fun n => |readout (x n) 0 - readout (x n) 0|)
```

The second conjunct is closed by `simp` because the summand is syntactically `r - r`. The content is the first conjunct. Stating `∀ n, … = 0` would match the paper's wording (experiment E6).

### 7. H1: the two-sided logarithm inequality is proof-internal

Paper: "$1-\frac1{m+1}\le m(\log(m+1)-\log m)\le1\quad(m\ge1)$".

```lean
theorem log_increment :
    Tendsto (fun n : ℕ => (n:ℝ)*(Real.log ↑(n+1) - Real.log n)) atTop (𝓝 1)
```

Only the limit is exported. CROSSWALK's phrase "Logarithmic step bounds" for this row slightly overstates the statement.

### 8. Observation, not a defect: S1 ratio obstruction needs only `x → 0`

`no_ratio` and `scale_direction` take `Decrement c x` but use it only through `Decrement.zero`. The Lean theorem is correct and matches the paper's proof. A reader should know that the ratio obstruction is carried entirely by the floor of `f` under (W) on all of `(0,M]`, which is the paper's own modelling assumption.

## Paper claims in scope with no Lean counterpart

No claim is entirely absent. The following exist only as proof-internal steps or as un-assembled compositions (rows 7, 17, 29, 31, 42 above):

1. "It cannot recover the proposed fixed descending comparison on that weak branch."
2. `w²(1+2az²)=z²` for consecutive samples, as a named statement.
3. The node identity `(x_j/f_B(u_j))² = (1+2a(p−j))/(1+2a(p+j))` and the bound `2j/p`.
4. "It does not meet a common endpoint matching bound for unbounded m."
5. `1 − 1/(m+1) ≤ m(log(m+1) − log m) ≤ 1`.

Further intermediate estimates in the proofs of S4 and H2 (`|p³−x³| ≤ 21ax⁵`, `y_n ≤ 2x_n`, `y_n/x_n → 1`) are also internal; the paper presents them as proof steps, not claims.

## Statements about the source article that Lean cannot check

The paper's verification section says so explicitly ("Identifying which hypotheses a source asserts, interpreting its notation, and assessing the literature are editorial judgments"), and CROSSWALK says the audit "does not parse the external papers". With that disclaimer the following are editorial, although declaration names and docstrings could suggest otherwise:

- `printed_series` and `beta` ("The four-dimensional coefficient printed in (10.57) and Theorem 10.7"): Lean proves a consequence of `x n = (1+e n)/√(2 β n)`; that the source prints this, and asserts square-sum convergence between (10.55) and (10.56), is not checked.
- `step_failure` ("violates (10.64)"): that (10.64) is a step interpolation is an editorial reading.
- `Quarter` ("The printed matching coefficient"): the factor `1/4` in (10.68) is transcribed, not verified.
- `feedback_fixed` and `source_bound`: the inequality `|w| ≤ |x|(1 − a x²/2)` is the authors' reading of (10.42).
- `integer_steps`, `raw_index`: that (10.34)/(10.40) and (10.62)/(10.65) carry coefficients `B` and `B log b` is editorial.
- `ComparisonData` and `envelope`: that the estimates after (10.59) and in (10.56) "have the form" (lip)–(compare) is editorial.
- `Offset`: that Hypothesis 1 asserts a bounded inverse-square correction is editorial.

## Hygiene pass (modules read: Basic, Scales, Step, Intervals, Cells, Profile, Windows, Conventions, Checks, Hermite, Glue, Interpolation, Alternation, Harmonic, LogCost, Article, Comparison, Envelope, Dynamics, Correction, Additive, Premises, Branches, Mesh; grep over all 34)

- No `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `opaque`, `partial`, `@[extern]`, `set_option`, `macro`, `notation`, `syntax`, `attribute`, `local instance` or new `instance` in any of the 34 modules.
- `open scoped Matrix.Norms.L2Operator` appears in Transfer, Mesh and Rows (outside this scope); it selects Mathlib's operator norm on matrices and does not touch real-valued statements.
- `by decide` is used only for closed numeral facts on ℕ (`1 ≤ 2`, `2 ≤ 6`, `4 ≠ 0`).
- `autoImplicit = false` in `lakefile.toml`. Section `variable`s are type-level only; no hypothesis is hidden in a `variable`.
- No theorem has statement `True` or a trivially closed statement, except the second conjunct of `zero_difference` (discrepancy 6).
- Casts: `((m*(m+1) : ℕ) : ℝ)` in `height`, `((n%2 : ℕ) : ℝ)` in the alternating example and `b^(2*(2+1):ℕ)` in `matched_step` mean what the paper means. The ℕ-subtraction in `node_formula` (`m*(m+1)-j`) is guarded by `j ≤ m`; the one in `envelope_formula` is guarded by `j < m`.
- The root `FSComment.lean` imports nine modules whose transitive closure is all 34, so `Audit.lean` sees every declaration.

## Requested experiments

All are confirmatory; none is needed to rescue a doubt about a lettered result. The code is in `<scratch>/work-leanA/experiments.lean`. It was written by static analysis and **has not been compiled**; Mathlib lemma names may need small adjustments.

- **E1.** `#print axioms` on the 25 principal S/H declarations (expected: `propext`, `Classical.choice`, `Quot.sound` only).
- **E2.** Assemble discrepancy 1:

```lean
example {B b A : ℝ} (hB : 0 < B) (hb : 1 < b) (hA : 0 ≤ A) {m : ℕ} (hm : 1 ≤ m)
    (h₀ : |sample (B*Real.log b) (height (B*Real.log b) m) 0 - running B (b^(m*(m+1)))|
        ≤ A * running B (b^(m*(m+1)))^3)
    (hs₀ : A * running B (b^(m*(m+1)))^2 ≤ 1/2)
    (h₁ : |sample (B*Real.log b) (height (B*Real.log b) m) m - running B (node b m m)|
        ≤ A * running B (node b m m)^3)
    (hs₁ : A * running B (node b m m)^2 ≤ 1/2) :
    2*(B*Real.log b)*m ≤ 12*A := by
  have ha : 0 < B*Real.log b := mul_pos hB (Real.log_pos hb)
  have hD := height_bound ha hm
  have hb0 : (0:ℝ) < b := by linarith
  have hM : (0:ℝ) < b^(m*(m+1)) := by positivity
  have key := finite_length (x := sample (B*Real.log b) (height (B*Real.log b) m))
    (c := B*Real.log b/2) hM hb hA (window_interval hB hb hm)
    (fun j _ => sample_pos ha (by linarith) j)
    (fun j _ => profile_decrease ha hD j) h₀ hs₀ h₁ hs₁
  linarith [key]
```

- **E3.** Confirm that `SmoothTail` yields a derivative that is continuous on an open tail:

```lean
example {B M b L : ℝ} {x : ℕ → ℝ} {f d : ℝ → ℝ} (h : SmoothTail B M b L x f d) :
    ∃ u₀ : ℝ, (∀ u ∈ Ioi u₀, HasDerivAt f (d u) u) ∧ ContinuousOn d (Ioi u₀) ∧
      ContinuousOn (deriv f) (Ioi u₀) := by
  obtain ⟨u₀, h₀⟩ := eventually_atTop.1 h.regular
  have hd : ∀ u ∈ Ioi u₀, HasDerivAt f (d u) u := fun u hu => (h₀ u (le_of_lt hu)).2.1
  have hc : ContinuousOn d (Ioi u₀) :=
    fun u hu => (h₀ u (le_of_lt hu)).2.2.1.continuousWithinAt
  exact ⟨u₀, hd, hc, hc.congr fun u hu => (hd u hu).deriv⟩
```

- **E4.** Assemble discrepancy 2:

```lean
example {M B c C δ A : ℝ} {x y s : ℕ → ℝ} {f : ℝ → ℝ}
    (hM : 0 < M) (hd : Decrement c x) (hw : WeakLaw B C δ M f)
    (hy : Tendsto y atTop (𝓝 0)) (hp : ∀ᶠ n in atTop, 0 < y n)
    (he : ∀ᶠ n in atTop, |x n - y n| ≤ A * y n ^ 3)
    (hs : ∀ᶠ n in atTop, s n ∈ Ioc 0 M) :
    ¬ Tendsto (fun n => y n / f (s n)) atTop (𝓝 1) := by
  intro hr
  apply no_ratio hd hM hw hs
  have h := (scheme_ratio hy hp he).mul hr
  rw [one_mul] at h
  refine h.congr' ?_
  filter_upwards [hp] with n hn
  rw [div_mul_div_comm, mul_comm (y n), mul_div_mul_right _ _ hn.ne']
```

- **E5.** Export discrepancy 3 for every `D > 0`:

```lean
example {a D : ℝ} (ha : 0 < a) (hD : 0 < D) (n : ℕ) :
    0 < sample a D n - sample a D (n+1) ∧
      sample a D n - sample a D (n+1) ≤ a * sample a D n ^ 3 := by
  have hn := sample_pos ha hD n
  have hn1 := sample_pos ha hD (n+1)
  have he : invSq (sample a D (n+1)) - invSq (sample a D n) = 2*a :=
    (zero_correction ha hD n).1
  have hc := inverse_gain (c := (sample a D n - sample a D (n+1)) / sample a D n ^ 3)
    hn hn1 (by field_simp; linarith)
  rw [he, ← mul_div_assoc, div_le_iff₀ (by positivity)] at hc
  have hlt : sample a D (n+1) < sample a D n := by
    by_contra! hl
    have := inverse_gain (c := 0) hn1 hn (by simpa using hl)
    linarith
  exact ⟨by linarith, by linarith⟩
```

- **E6.** Discrepancy 6 in the paper's wording:

```lean
example {a D : ℝ} (n : ℕ) :
    |readout (sample a D n) 0 - readout (sample a D n) 0| = 0 := by simp
```
