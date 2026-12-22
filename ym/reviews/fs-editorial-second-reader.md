# Independent blind reading of the main article

I read only the supplied ten-page PDF, “Scale direction and summability in a proposed Yang–Mills construction,” dated 22 December 2026.

SHA-256 `0820d1c329006b5db278e09e31410ae2d4bd3469f83bb73976cd388e37ff46ad`

## Verdict

The main article stands on its own as a mathematical comment explaining why the displayed estimates leave an identification argument incomplete. I found no consequential mathematical error in the stated sequence results or the limit tests. A reader can check the central obstruction directly on pages 9–10. Several positive results have proof sketches in this extract, so it is less self-contained as a complete proof of every theorem. I cannot assess the transcription and scope of the source hypotheses, prior-art attributions, or the claimed Lean coverage from this reading.

## What the argument establishes

- **Pages 2–3.** A cubic decrement has the sign appropriate to increasing momentum. The descending-grid comparison fails for a single weak-tail beta law even if that law is uncontrolled at strong coupling. For moving windows, the opposing increments of the inverse squares give a uniform length bound only under the specified endpoint accuracy. On the ascending grid, S4 concerns existence of a smooth enough curve through the samples. It does not identify a unique flow or recover a physical blocking transformation.
- **Pages 4–6.** A nonsummable majorant leaves the actual sum undecided. The three rows of H2 demonstrate this directly. The pure cubic step already permits logarithmic drift in the inverse square. The separate factor-of-two issue follows from the displayed normalization with the same variable and step. R1 exploits damping in the difference equation. In R2 the order of summation matters, and the signed tail identity and the recursion for the sum of the difference and its signed tail check out.
- **Pages 7–8.** Multiplicative activity contraction is an extra premise. The bare bounds select the regular branch. R5 then controls the whole absolute scalar sum by the initial reciprocal distance to additive accuracy of order (z+w), even across different maps. The reciprocal identity handles changes in ordering, and the harmonic lower-bound argument removes the terminal term. The equivalence for vanishing applies to the scalar sum. For general Lipschitz responses the implication goes one way. T1 correctly exhibits a family outside the reciprocal matching condition.
- **Pages 9–10.** T2 is decisive for the proposed inference from one-step sums alone. In each row the entire sum is at most twice the starting mesh, yet raising each step to the time-one power leaves the same two different correlations. Exact refinement is available, and even the reversed numerical relation admits summable errors. Starting later cannot remove a constant discrepancy. The finite telescope on page 10 displays the missing boundary value. The explicit qualification about admissible schemes is essential. These examples do not establish that the two proposed Yang–Mills limits differ or settle the gap.

## Points to sharpen

1. **Pages 7–8, R4–R5.** The most useful addition for a standalone reading would be the intermediate bound
   `|1/x_(n+1) − 1/x_n − a x_n| ≤ const · (x_n³ + k_n/x_n)`
   and a sentence explaining uniform summability. In a small invariant region with `k ≤ x`, the lower bound on the step ratio can be chosen above the fourth root of the activity contraction factor. Thus `k/x` decays geometrically from order `z`, while the drop of `x + A k` controls the sum of cubes by order `z`. This supplies the main quantitative link compressed into “control the absolute errors” on page 8.
2. **Pages 1 and 6–7.** I read “decreasing coupling” as eventual on the regular branch. The mixed term can permit an initial increase when the activity starts at order `z²`. Adding “eventually” in the abstract would avoid suggesting monotonicity from the first step.
3. **Page 3, S4.** One line would make the Hermite construction easier to verify. Both endpoint slopes differ from the unit-cell secant by order `x_j⁵`. The bounded Hermite basis derivatives give that same error throughout the cell, where the values differ from `x_j` by order `x_j³`. This explains why positivity and the fifth-order residual survive interpolation.

These are clarifications. None changes the conclusion of the comment.
