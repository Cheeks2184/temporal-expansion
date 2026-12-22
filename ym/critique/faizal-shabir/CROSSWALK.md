# Theorem-to-formalization cross-reference

[Article](output/pdf/scale-direction-and-summability.pdf) · [TeX](paper.tex) · [Lean root](formal/FSComment.lean) · [Reproduction](README.md) · [Source record](SOURCES.md)

The labels and equation numbers refer to the Comment and its mathematical supplement. The result numbers in the PDF link to selected declarations and their titles link to the mathematical arguments. All names below have the prefix `FSComment.`. Source files link directly to the first theorem on each row. The rows cover every explicit local theorem exactly once, including the intermediate estimates and nonvacuity checks. Definitions are adjacent to their first uses. The proof of an intermediate identity can be inside the listed theorem instead of a separate declaration.

All sequences start at zero. A tail means `∀ᶠ n in atTop`. Real series in the text use their ordinary order. Where Lean uses `∑'` for an infinite norm sum we either prove summability or explicitly assume it at that step. The signed series in R2 instead uses convergence of the partial sums. The [independent proof-term walk](formal/IndependentAxiomWalk.lean) follows types and bodies through imported modules. The [audit](formal/Audit.lean) also checks compiler-generated declarations for axiom dependencies. It does not parse the external papers. The [verification script](verify.py) checks the result labels, the index, source names and compiled theorem inventory.

### Equation index

The source labels below follow the numbered displays in order. The first two lettered assumptions are (D) and (W). Decimal references such as (10.68) refer to the June source.

| Number | TeX label | Role |
| --- | --- | --- |
| (1) | `eq:both` | S2 both signs |
| (2) | `eq:finite` | S3 endpoint bound |
| (3) | `eq:harm` | H1 square sums |
| (4) | `eq:lip` | H2 response hypothesis |
| (5) | `eq:compare` | H2 comparison bounds |
| (6) | `eq:quarter` | H3 quarter normalization |
| (7) | `eq:diff` | R1 subtracted recursion |
| (8) | `eq:weighted` | R1 weighted implication |
| (9) | `eq:iff` | R2 signed equivalence |
| (10) | `eq:mixed` | R3 local coupled bounds |
| (11) | `eq:dichotomy` | R3 alternatives |
| (12) | `eq:tails` | R3 response conclusion |
| (13) | `eq:bare` | R4 initial bounds |
| (14) | `eq:match` | R5 scalar comparison |
| (15) | `eq:matchedkernel` | R5 response bound |
| (16) | `eq:uniform` | T1 moving block |
| (17) | `eq:power` | T2 power estimate |
| (18) | `eq:sample` | S2 samples |
| (19) | `eq:window` | S3 rescaled window |
| (20) | `eq:reserve` | R1 telescoping inequality |
| (21) | `eq:branches` | R3 two branches of one map |

## S1 · Fixed momentum and weak comparisons

The coefficient is positive for every natural N ≥ 2. Decrement includes eventual strict positivity and a fixed positive cubic constant. WeakLaw is a single positive function continuous on (0,M]. A derivative is required only at weak interior points. No behavior outside that region is prescribed. The variable sample lemma allows either endpoint of a descending cell. The fixed-pair test needs only intervening steps.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Details](formal/FSComment/Details.lean#L17) | Same-scale scheme changes still cannot track the fixed descending comparator. | `scheme_obstruction` |
| [Article](formal/FSComment/Article.lean#L17) | S1 from (D) and (W), including the signs on both grids, a positive floor, and the obstruction for arbitrary samples. | `scale_direction` |
| [Basic](formal/FSComment/Basic.lean#L28) | Coefficient, nonnegative comparison, summable cubes and vanishing coupling under (D). | `beta_pos`, `summable_le_tail`, `summable_cost`, `Decrement.cubes`, `Decrement.zero` |
| [Scales](formal/FSComment/Scales.lean#L14) | Both logarithmic denominators, secant signs, and escape of a cell from any fixed compact subinterval. | `grids`, `down_zero`, `cells_escape`, `Decrement.secants` |
| [Scales](formal/FSComment/Scales.lean#L77) | The weak threshold, derivative, strict order and positive lower bound. These give failure of the ratio limit for arbitrary samples and then descending cells. | `cut_pos`, `fifth_small`, `WeakLaw.negative`, `WeakLaw.direction`, `WeakLaw.floor`, `no_ratio`, `down_no_ratio` |
| [Scales](formal/FSComment/Scales.lean#L158) | Failure on open constant cells for either convention and the effect of a cubic change of scheme when the comparator tends to zero. | `step_failure`, `scheme_ratio` |
| [Cells](formal/FSComment/Cells.lean#L12) | Order of two values of a descending step function, with explicit indices and cell memberships. | `grid_anti`, `cell_order` |
| [Intervals](formal/FSComment/Intervals.lean#L120) | The order at two fixed weak comparison points obstructs simultaneous ratio convergence. Use the cell order just above. | `compact_pair` |

## S2 · Forward and reverse steps

WeakInterval fixes a compact positive interval on which the smallness estimate holds throughout the interior. It differs from WeakLaw in S1. The finite difference result for a sequence uses Fifth, including its positive tail, zero limit and fixed nonnegative remainder constant. There is no assumed classical derivative of the step function.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Details](formal/FSComment/Details.lean#L210) | Exact reverse inverse-square drift at one loop, exact sample identity, positive decrement and both error bounds. | `one_loop`, `sample_bounds` |
| [Step](formal/FSComment/Step.lean#L11) | Strict decrease, the mean value point in logarithmic time, the replacement of the cubic and both explicit errors in (1). | `WeakInterval.order`, `WeakInterval.middle`, `WeakInterval.cubic`, `WeakInterval.both_signs` |
| [Conventions](formal/FSComment/Conventions.lean#L15) | The two discrete secants with fifth-order error, and weak ultraviolet samples. | `Fifth.log_steps`, `weak_nodes` |
| [Profile](formal/FSComment/Profile.lean#L16) | The exact comparison curve, its domain and its sampled values on the ascending grid. These witness a nonempty weak regime. | `running_smooth`, `running_law`, `running_sample` |
| [Profile](formal/FSComment/Profile.lean#L64) | The family in (18), positivity, exact square, leading equivalent, eventual decrement and fifth-order residual. See also sample_bounds above. | `sample_pos`, `sample_sq`, `sample_leading`, `Fifth.decrement`, `sample_step`, `sample_fifth`, `regular_witness` |
| [Checks](formal/FSComment/Checks.lean#L26) | Finite positive-cubic runs and reversal of a scalar contraction in the other coordinate. | `positive_run`, `reverse_linear` |

## S3 · Finite intervals and moving windows

The endpoint hypotheses in (2) are imposed only at 0 and m. The finite bound is per interval. The last compact-set test is on the rescaled interval (0,1), with a physical momentum that changes with m.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Details](formal/FSComment/Details.lean#L49) | Node square formula and deficit 2j/p. Compact coverage with the explicit cell bound, exact final offset and eventual failure of matching for each fixed A. | `node_deficit`, `moving_windows` |
| [Intervals](formal/FSComment/Intervals.lean#L13) | Inverse-square increment of the sequence, endpoint cost, continuous opposite drift and their finite sum (2). | `inverse_gain`, `endpoint_cost`, `WeakInterval.inverse_drift`, `finite_length` |
| [Checks](formal/FSComment/Checks.lean#L66) | A one-step witness of the endpoint conditions for all admissible B and b. | `matched_step` |
| [Windows](formal/FSComment/Windows.lean#L11) | Exact profile drift, decrement, height and node formulas, the entire weak interval and the ratio bound at its nodes. | `profile_inverse`, `profile_decrease`, `height_bound`, `node_formula`, `window_interval`, `window_ratio`, `window_error_zero` |
| [Cells](formal/FSComment/Cells.lean#L30) | Coverage of half-open cells, uniform estimate (19) on each cell and the moving compact-set limit. | `cell_cover`, `window_cell`, `window_compacts` |

## S4 · When the ascending law admits a differentiable interpolation

`Fifth` includes both a positive tail tending to zero and a uniform fifth-order step bound. `SmoothTail` requires a single function with exact late node values, a limit of zero and, at every point sufficiently far out, positivity, a classical derivative, continuity of that derivative and a common residual bound. In Lean both the function and its derivative are total functions on the real line, with no conditions off the tail. The equivalence allows the two constants to differ. The interpolation is for one sequence. There is no common beta function assumed for different trajectories.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Details](formal/FSComment/Details.lean#L111) | Regularity on an open tail, including continuity of the actual derivative. | `smooth_open_tail` |
| [Hermite](formal/FSComment/Hermite.lean#L22) | Endpoint values and slopes, derivative and estimates for one cubic, including the constants in S4. | `arc_ends`, `arc_deriv`, `basis_bounds`, `arc_control` |
| [Glue](formal/FSComment/Glue.lean#L20) | Exact gluing at integer times, differentiability and continuity of the derivative through every late join, convergence to zero and uniform control on whole cells. | `spline_node`, `spline_cell`, `cell_deriv`, `spline_smooth`, `Fifth.spline_control` |
| [Interpolation](formal/FSComment/Interpolation.lean#L27) | Return to the momentum variable, construction with explicit constant, converse by S2 on every late cell and the equivalence for all real sequences. | `log_nodes`, `Fifth.interpolate`, `SmoothTail.step`, `smooth_iff` |
| [Alternation](formal/FSComment/Alternation.lean#L21) | The two exact profiles, decrement, bounded offset, leading limit, ratio and alternating increments. No finite speed limit, no such interpolant and no estimate (10.75) even on the ascending grid. | `alternating_value`, `alternating_inverse`, `alternating_leading`, `alternating_decrement`, `alternating_data`, `alternating_gains`, `alternating_no_speed`, `alternating_obstruction` |

## H1 · Divergence and the time unit

Leading uses a limit of products. The equivalence to a 1+o(1) numerator is proved on a tail. The divergence test uses real partial sums of m terms starting at each k and convergence to positive infinity. This avoids the convention that a nonsummable real sequence has Lean total sum zero.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Harmonic](formal/FSComment/Harmonic.lean#L11) | Passage between the printed equivalent, eventual positivity, decay and the scaled squares. Uniqueness for a common index, the raw-index condition and the rescaled-time reading. | `leading_iff`, `Leading.pos`, `Leading.zero`, `Leading.scaled`, `leading_of_scaled`, `Leading.unique`, `raw_index`, `time_unit` |
| [Harmonic](formal/FSComment/Harmonic.lean#L83) | Harmonic lower bound, nonsummability, divergence of every tail and of every strictly positive multiple of the two-square majorant (3). | `Leading.harmonic_lower`, `Leading.not_summable`, `Leading.all_tails`, `Leading.majorant` |
| [LogCost](formal/FSComment/LogCost.lean#L14) | Logarithmic step bounds, lower and upper slope comparison, invariance under each fixed shift, and the exact normalized square-sum limit for every starting index. | `log_increment`, `log_drift_lower`, `log_drift`, `shifted_rate`, `log_cost`, `Leading.log_cost` |
| [Details](formal/FSComment/Details.lean#L120) | General coefficient and log rate assembled for every fixed shift. Finite log inequalities and conflict with a geometric bound on the same sequence. | `leading_series`, `log_bounds`, `geometric_conflict` |
| [Article](formal/FSComment/Article.lean#L30) | Directly from the numerator form of (10.63) for N ≥ 2, with no assumed positivity of early terms. Both divergences and nonsummability are conclusions. | `printed_series` |
| [Checks](formal/FSComment/Checks.lean#L14) | Exclusion of a common raw index at every integer block factor at least two. | `integer_steps` |
| [Conventions](formal/FSComment/Conventions.lean#L61) | A faster decreasing trajectory with summable squares. Compare regular_witness in S2 for the other behavior. | `fast_squares` |

## H2 · What follows from the stated comparisons

ComparisonData includes the two leading equivalents, the decrement on both paths, the single and paired activity bounds, the scalar bound and the common Lipschitz readout. No activity decay rate or kernel summability is assumed. These are logical tests of estimates on real variables, without a claim of admissibility as gauge theories.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Details](formal/FSComment/Details.lean#L332) | The ratio in the first row of the H2 example tends to one. | `shifted_ratio` |
| [Details](formal/FSComment/Details.lean#L128) | Zero readout at each index. A one-sided marginal comparison permits zero even with positive inverse-index forcing. | `coincident_readout`, `upper_only` |
| [Comparison](formal/FSComment/Comparison.lean#L12) | Convergence to zero for a contraction with vanishing forcing, the readout bound, and the shifted trajectory used in the table. | `forced_zero`, `readout_lip`, `Leading.shifted`, `Decrement.relax`, `Decrement.shifted`, `left_control` |
| [Comparison](formal/FSComment/Comparison.lean#L98) | All rows of the table for (4)–(5). The first two examples diverge on every tail. The third has identical data. | `response_tails`, `scalar_counter`, `activity_counter`, `zero_difference` |
| [Envelope](formal/FSComment/Envelope.lean#L19) | Closed geometric sum, upper comparison from each fixed start, decay to zero, pointwise rate and logarithmic cost of the equality recurrence. The two-square input gives a strictly positive coefficient and divergence of this majorant. | `envelope_formula`, `envelope_bound`, `envelope_rate`, `combined_input`, `activity_cost` |

## H3 · Inverse-square errors and the Hypothesis 1 defense

Fifth and Quarter encode distinct tail bounds. The Euler example tests the inference to a bounded offset without assuming (10.68) or (10.73). The analytic tests use two real coordinates. The alternative sufficient input Offset is a bounded inverse-square error from a common positive slope. In the paper these tests follow H3.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Details](formal/FSComment/Details.lean#L281) | Summability of the full right side of (4) given relative control, a cube envelope and summable activity norms. | `relative_majorant` |
| [Details](formal/FSComment/Details.lean#L256) | Necessary cancellation given the expansion quoted from SGF. Relative inverse-square control with a summable cube envelope suffices. | `log_cancellation`, `relative_offset` |
| [Dynamics](formal/FSComment/Dynamics.lean#L14) | Averaged increments, the speed and gain formulas, their limiting values and the leading equivalent. | `average_increments`, `gain_leading`, `Fifth.speed_limit`, `gain_formula`, `speed_to_gain`, `Fifth.gain_limit`, `Fifth.leading` |
| [Dynamics](formal/FSComment/Dynamics.lean#L85) | The factor four in (6) and two conflicts, with vanishing activities, using either the gain limit or the leading equivalent. | `Quarter.gain_limit`, `quarter_conflict`, `quarter_vs_leading` |
| [Correction](formal/FSComment/Correction.lean#L16) | Euler starts and positivity, the zero residual, the two bounds on the correction and divergence of the accumulated error. A profile with zero correction provides the alternative. | `euler_start`, `euler_small`, `euler_fifth`, `cubic_correction`, `unbounded_correction`, `zero_correction` |
| [Conventions](formal/FSComment/Conventions.lean#L48) | Realization of the quarter-normalized law with coefficient 2a in the leading equivalent. | `quarter_witness` |
| [Additive](formal/FSComment/Additive.lean#L48) | The two analytic source maps with identical initial data. Whole-box decrement, exact orbits, the complete comparison bounds and tail divergence. The nonsummable activity cannot have a geometric majorant by exponential_sum below. | `source_analytic`, `source_bound`, `source_orbit`, `source_failure` |
| [Additive](formal/FSComment/Additive.lean#L21) | Analytic mixed feedback satisfying the additive bounds has a curve of fixed inputs parameterized by every positive z, violating (10.42). | `feedback_analytic`, `feedback_bounds`, `feedback_fixed` |
| [Premises](formal/FSComment/Premises.lean#L20) | A nonempty offset condition and the exact conversion to the cube majorant. Summable norms of both activities give summable response differences and zero tail limit. Exponential upper bounds suffice. | `offset_witness`, `Offset.bound`, `offset_point`, `offset_difference`, `offset_repair`, `exponential_sum` |

## R1 · The weighted difference and the power threshold

The weighted test uses the common leading equivalents. The separate power test starts from positive tails tending to zero. PowerLaw takes a real exponent. The endpoints at four are an obstruction to a universal implication from separate error sizes, without a claim that every quartic error fails.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Details](formal/FSComment/Details.lean#L178) | Weighted telescoping inequality with the explicit factor four. | `reserve` |
| [Repair](formal/FSComment/Repair.lean#L23) | Cross limit, damping limits in (7), the proof of (20) and the weighted implication (8). | `Leading.cross`, `discount_limits`, `discounted_step`, `weighted_differences` |
| [Repair](formal/FSComment/Repair.lean#L73) | Separate residuals, the power budget and its specialization at fifth order. | `individual_errors`, `power_budget`, `power_repair`, `fifth_repair` |
| [Threshold](formal/FSComment/Threshold.lean#L18) | The power bound above three gives a leading equivalent. Exponents above four suffice for a summable difference. The shifted pair realizes nonsummability at four. | `PowerLaw.speed_limit`, `PowerLaw.leading`, `above_four`, `Fifth.at_four`, `shift_step`, `Fifth.shift_four`, `at_four_counter` |
| [Checks](formal/FSComment/Checks.lean#L47) | Two distinct Euler trajectories witness the power hypotheses for every real exponent. | `power_witness` |

## R2 · Ordered signed tails

signedTail is defined through the absolutely summable cubic difference and the current scalar difference. signed_limit identifies it with the limit in the stated order for the actual signed residuals. Absolute summability of the residuals is not assumed.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Details](formal/FSComment/Details.lean#L189) | Cubic difference and transformed recursion. Absolute summability of the residual difference when its signed tails are summable. | `signed_transform`, `signed_absolute` |
| [Cancellation](formal/FSComment/Cancellation.lean#L17) | Summable absolute cubes under the leading equivalent, the tail identity, the weighted tail budget and summability of the cubic difference. | `Leading.cubes`, `tail_step`, `weighted_tails`, `cubic_diff_sum` |
| [Cancellation](formal/FSComment/Cancellation.lean#L71) | Successive signed tails, their ordered-limit interpretation, the weighted estimate for the forcing and both directions of (9). | `signed_step`, `signed_limit`, `weighted_discount`, `signed_iff` |

## R3 · Stronger activity estimates and the two branches

Mixed grants vanishing of the two coordinates on one orbit, positivity of the scalar on a tail and the numerical inequalities (10) on a tail. Geometric means contraction by one fixed factor below one eventually. The scalar difference needed for the response theorem is discharged by either of the two preceding comparison theorems. R4 gives another way to obtain the convergence hypotheses.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Details](formal/FSComment/Details.lean#L139) | Both coordinates on the box for the polynomial example and the exact change of variable to squared coupling. | `branch_coordinates`, `squared_update` |
| [Article](formal/FSComment/Article.lean#L48) | Both alternatives in R3 give the scalar sum, norm sum and vanishing tails directly. No sum is assumed finite. | `comparison_repair` |
| [Mixed](formal/FSComment/Mixed.lean#L30) | Vector-to-norm passage, geometric contraction, summability, the square-root iteration, the invariant region and the split (11). | `auxiliary_norm`, `Mixed.geometric`, `Geometric.summable`, `Geometric.sqrt`, `Mixed.small_error`, `Mixed.dichotomy` |
| [Mixed](formal/FSComment/Mixed.lean#L130) | Exclusion of a positive leading equivalent on the summable branch and the separate contradiction with the quarter law. | `Leading.not_l1`, `Mixed.not_quarter` |
| [Mixed](formal/FSComment/Mixed.lean#L149) | Comparison when one scalar is summable, repair under the two-square bound or separate leading equivalents, then (12) in common normed spaces. | `matched_l1`, `mixed_repair`, `regular_mixed_repair`, `kernel_repair` |
| [Branches](formal/FSComment/Branches.lean#L15) | Scalar whole-box error bound for (21), the fast orbit and the Euler orbit. | `branch_bound`, `fast_step`, `fast_summable`, `fast_decrement`, `fast_mixed`, `slow_fifth`, `slow_step`, `slow_mixed` |
| [Branches](formal/FSComment/Branches.lean#L80) | A pair failing comparison and a distinct pair meeting it for the same polynomial map. | `separate_branches`, `slow_shift` |
| [Premises](formal/FSComment/Premises.lean#L87) | The polynomial violates the full-product condition (10.42) at zero scalar input with small positive activity. | `branch_at_zero` |

## R4 · Small bare entry

LocalStep is conditional only on the current input being in the box. The bounds do not assume an orbit remains there. Safe describes the simultaneous inequalities on the auxiliary constants. The proof of safe_exists chooses the values in the paper. Safe.regular gives geometric decay of the activity divided by the fourth power of the scalar. The ratio with the first power and the quantitative sum of cubes used on pp. 7–8 are in uniform_costs.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Active](formal/FSComment/Active.lean#L18) | Positive cubic input correction, nonzero quadratic activity and local step for the polynomial maps. | `active_eq`, `active_bare` |
| [Entry](formal/FSComment/Entry.lean#L35) | Simultaneous parameter choice, the one-step Lyapunov estimate, propagation and selection of the fifth-order branch. | `safe_exists`, `Safe.step`, `Safe.orbit`, `Safe.regular` |
| [Entry](formal/FSComment/Entry.lean#L173) | A radius for initial data satisfying (13), the full small-bare conclusion and an exact Euler witness. | `small_bare_entry`, `from_bare`, `bare_witness` |
| [Article](formal/FSComment/Article.lean#L122) | Uniform bounds from step zero for all sufficiently small positive bare starts. The activity-to-scalar ratio is at most $(t/s)^n 2Dz$ and the sum of cubes is at most $(2+A)z/(a/2)$. | `uniform_costs` |

## R5 · Changing starts and first reciprocals

Bare consists of the local hypothesis of R4 and its initial inequalities. Tracked packages the derived positive, small, regular trajectory, activity sum and finite reciprocal-error budget. The bounds below are to be composed with uniform_entry. Tracked is not an additional assumption about a physical pair. Both orbits are infinite and may have different step rules.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Active](formal/FSComment/Active.lean#L34) | Distinct starts and maps, strict mixed effects at every step and the full two-sided scalar sum estimate. | `active_strict`, `active_pair` |
| [Article](formal/FSComment/Article.lean#L63) | Finite and infinite estimates (14) and (15) with constants quantified before the bare data and both normed groups, including the endpoint term. | `bare_comparison` |
| [Article](formal/FSComment/Article.lean#L90) | Both limiting statements directly from the local step and entry bounds for eventually positive shrinking rows. The response conclusion uses the Lipschitz inequality from the start of each sufficiently late row. | `bare_limits` |
| [Reciprocal](formal/FSComment/Reciprocal.lean#L19) | The exact residual identity in the proof of the one-step reciprocal bound. The potential capital controls its sum by a telescoping drop. | `invError_bound`, `Safe.weak`, `Safe.ratio`, `Safe.capital_pos`, `Safe.inv_step` |
| [Reciprocal](formal/FSComment/Reciprocal.lean#L116) | Initial reciprocal mismatch and potential, transfer to Tracked, then the same threshold and constants for every small bare value. The displayed expression for the constant is budget. | `Safe.initial`, `Safe.tracked`, `uniform_entry` |
| [Matched](formal/FSComment/Matched.lean#L16) | The absolute reciprocal identity, perturbation cost, finite prefix with its terminal term, exclusion of a positive reciprocal floor, and the full two-sided estimate (14). | `inv_product`, `inv_separation`, `inv_pair_error`, `Tracked.prefix`, `no_positive_floor`, `Tracked.comparison` |
| [Matched](formal/FSComment/Matched.lean#L111) | The full scalar sum tends to zero exactly under reciprocal matching. Bound (15) and its vanishing limit require the norm comparison from index zero in each sufficiently late row. | `total_criterion`, `Tracked.responses`, `response_limit` |

## T1 · Families with nonuniform tails

The starting values vary between rows and between the two entries of a row. The common law and constants do not impose matching to a common bare value. A fixed row is summable. The escaping block is a lower bound uniform in the row index.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Details](formal/FSComment/Details.lean#L341) | Exact translate, initial reciprocal distance and its uniform lower bound. | `family_shift` |
| [Details](formal/FSComment/Details.lean#L144) | Both concrete families satisfy the exact update and the two bounds at every index. | `family_bounds` |
| [Uniform](formal/FSComment/Uniform.lean#L20) | The common update, decrease and fifth-order estimates, fixed-pair sum, pointwise bound, block (16) and failure of uniform tails. | `common_exact`, `family_steps`, `family_sum`, `family_lower`, `family_block`, `no_uniform_tail` |

## T2 · Mesh estimates versus physical time

Two uses the Euclidean operator norm on real 2 by 2 matrices. pairValue is the vacuum matrix entry with the specified observable on both sides. These are numerical comparisons including the order printed in (10.78). No equation between polymer and operator norms is used. The last estimate concerns powers on a common space. The example fixes the identification to the identity and the positive subtraction to zero. The source’s admissibility hypotheses are outside this test.

| Source | What the proof establishes | Lean theorems |
| --- | --- | --- |
| [Details](formal/FSComment/Details.lean#L295) | The increments alone miss a nonzero terminal difference. Distinct initial activities and the direct application of R5 to the two rows. | `terminal_difference`, `row_comparison` |
| [Transfer](formal/FSComment/Transfer.lean#L27) | Positive definiteness, vacuum, semigroup, powers, contraction, exact distance and correlation, the nonzero insertion and the Lipschitz constant. | `transfer_pos`, `transfer_vacuum`, `transfer_zero`, `transfer_add`, `transfer_power`, `transfer_contraction`, `transfer_distance`, `transfer_pair`, `positive_insertion`, `transfer_lip` |
| [Transfer](formal/FSComment/Transfer.lean#L95) | Mesh facts, unit-time powers, refinement, the change of basis and the stochastic rows. | `mesh_half`, `mesh_pos`, `mesh_sum`, `unit_time`, `exact_refinement`, `rotated_form`, `stochastic_rows` |
| [Transfer](formal/FSComment/Transfer.lean#L147) | An auxiliary regular choice of the common scalar, the numerical comparison and summability with vanishing tails. These also underpin the shifted rows below. | `transfer_mixed`, `transfer_comparison`, `transfer_sum` |
| [Transfer](formal/FSComment/Transfer.lean#L180) | Interlacing in the printed order with summable defect, different time-one correlations and both finite telescope inequalities for every nonnegative error budget. | `interlace`, `two_rates`, `finite_telescope` |
| [Rows](formal/FSComment/Rows.lean#L61) | The entire norm sum in each shifted row is at most twice its first spacing. The general finite subtraction retains the terminal difference at i+m. | `row_budget`, `terminal_identity` |
| [Rows](formal/FSComment/Rows.lean#L19) | Equal shrinking bare scalars, different quadratic activities, common response, convergence of the entire error sum and persistent correlation difference in the same rows. | `row_small`, `row_entry`, `row_lip`, `row_discrepancy` |
| [Mesh](formal/FSComment/Mesh.lean#L19) | Both decrement bounds and the alternative test with zero activities and any prescribed contraction factor. It imposes a bound along the selected pair. | `mesh_ratio`, `mesh_cubic`, `zero_activity`, `zero_activity_test` |
| [Transfer](formal/FSComment/Transfer.lean#L225) | The noncommutative power bound (17) and the sufficient little-oh mesh condition with a bounded physical time. | `power_cost`, `fixed_time_repair` |
