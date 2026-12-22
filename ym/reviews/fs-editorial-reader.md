# Blind editorial reading of the Comment

I read the ten pages of `/tmp/main-comment-reading.pdf` in order, using only that file. Its SHA-256 is `10ed9b5453dda6076018766545f1cc37e8ac0f463aa130a8b1e6f51498a240b4`. I assessed the exposition and the implications visible in the article. I did not check the transcription of the paper under discussion or independently verify any cited result.

## First impression and reading path

Page 1 gave me a good reason to read on. One step at each of many meshes and many steps at one mesh are different operations. I immediately understood why a purported identification of correlations might fail. I could not yet tell why the reciprocal of the bare coupling should enter the displayed estimate, or quite what a “response” was. The reference to one-slice kernels helped. I expected a test of an implication, with the stronger recursion granted provisionally.

On pages 2–3 the negative cubic and the two momentum grids made the direction issue clear. S3 was especially effective. The errors at just two endpoints have to pay for two drifts of opposite sign, so changing the window cannot rescue the stated accuracy. S4 struck me as a fair treatment of an asymptotic derivative claim. It gives a constructive interpretation without attributing a classical derivative to a step function.

On pages 4–5 I understood why a harmonic majorant settles so little. The three rows in H2 made that point better than an extended discussion would have. H3 then answered a plausible objection about inverse squares. I slowed down at the normalization comparison because there are now two numbers to remember, the increment of the inverse square and the parameter in the leading equivalent. The analytic fixed curve made the mixed-term issue concrete.

On pages 6–7 I could follow the weighted argument directly. I found R2 interesting but briefly wondered how it would be used. The first paragraph of 3.2 answered that. I had to reconstruct why the extra pair assumption in R3 rules out mixing the two regimes. At “the coefficient 2a forced by (6)” I turned back to page 5, where I remembered (6) forcing **4a**. The two statements agree once the coefficient is identified as the subscript in the leading equivalent.

Page 8 was the one place where I wanted another mathematical step in the main text. The reciprocal identity explains the surprise in the abstract very well. I saw how to bound the partial sums, but retaining a nonnegative terminal distance in (14) does not immediately give the lower bound for the infinite sum. T1 then illustrated the role of the initial distance particularly well.

Pages 9–10 delivered on the opening promise. The common response in the changing family, the shared observable and vacuum, and the exact time-one calculation were persuasive. I appreciated the distinction between exact refinement and satisfying the printed relation with a summable error. The last telescope isolates a missing endpoint in a way that needs no specialized machinery. The express limitation concerning admissible regulators matters and should stay.

## Verdict and suggested changes

**The article stands alone as a mathematical Comment for a reader familiar with elementary asymptotics and transfer operators.** I understood the scope of the negative conclusion and found no reason from this reading to reject it. The examples challenge particular inferences. They give no evidence that two actual continuum limits differ. I would make two edits before circulation.

1. **Complete the explanation of the lower bound in R5, page 8.** After the reciprocal identity, once the finite estimate is granted, two or three sentences suffice. For example, “The finite estimate bounds the increasing sums \(A_m\), so \(A_\infty<\infty\). By R4, \(x_m y_m\sim 1/(2am)\). If \(P_m\) were eventually bounded below by a positive constant, then \(|x_m-y_m|=P_m x_m y_m\) would have a divergent sum. Passing along a subsequence with \(P_m\to0\) gives the second estimate in (14).” This explains the two-sided result without asking the reader to infer convergence of reciprocal differences from leading equivalents alone.

2. **Disambiguate R3, page 7.** Replace “Neither branch permits the coefficient 2a forced by (6)” with “Equation (6) would give \(G_n\to4a\), hence \(L_{2a}(x)\). The first branch gives \(L_a(x)\), and the summable branch excludes every such leading equivalent.” A further short sentence would ease the pair argument. “In a mixed pair the summable branch is geometrically small, so the left side of (5) is of order \(n^{-1/2}\) and its scalar upper bound is of order \(n^{-1}\).”

Two optional refinements would improve the reading path. On page 1, call the responses “one-step operators” if referring specifically to T2, or give kernels as an example on first use. On page 6, signal before R2 that it is a refinement independent of the bare-data comparison. I would keep the present opening distinction, the H2 table, and the explicit row construction in T2 even if space is tight.
