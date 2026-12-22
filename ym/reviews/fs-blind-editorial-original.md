# Independent editorial review

## Scale direction and summability in a proposed Yang–Mills construction

**Manuscript reviewed** · A mathematical comment on §10 of Faizal and Shabir, dated 22 December 2026. Printed and PDF page numbers agree. The article occupies pp. 1–7, the mathematical supplement pp. 8–15 and the references pp. 16–17.

**Basis of review** · I read the supplied PDF in order and preserved §1 below before close analysis. I then reread the arguments, inspected all 17 rendered pages and checked the PDF’s internal navigation and selected text extraction. I used no outside sources, followed no external links and consulted no development materials. Statements concerning [1]–[28] report what the manuscript attributes to them. I have not checked those attributions, established priority, replayed Lean or certified the proofs. The proposed prose uses the manuscript’s reference numbers and result labels. Section numbers in the reading guide refer to this report.

## Executive assessment

**I recommend substantial editorial revision before submission.** I would invite a revised mathematical comment and reserve judgment on publication until a referee has compared the disputed implications with the cited version of [1] and the authorship question has been settled.

At the end of the article a careful reader could still raise a question about the conclusion. The example on p. 7 has a finite sum of one-step differences, while (14) on p. 6 gives conditions under which that entire sum tends to zero as the starting data vary. Could the latter rescue the identification? The example on p. 14 answers this directly. Move it into the main article.

The positive comparison gives the paper much of its interest. The response difference can be identically zero despite a divergent majorant. Under stronger hypotheses even the **entire** scalar difference sum can be estimated uniformly in two small starts. Even when the sum of one-step response differences tends to zero, the fixed-time correlations can stay apart. That progression gives a researcher a reason to read the conditional results after encountering the direction objection. State it on p. 1.

The draft gives roughly equal visual and rhetorical weight to a harmonic-series check, an exact criterion for signed errors, the uniform estimate (13), and several checks of individual formulas in [1]. For this readership I would give the most space to **S3–S4, R5 and the connection between R5 and T2**, with R1–R2 readily findable as independent scalar results. This ranking concerns the exposition alone.

The article can already be read without the supplement for the sign test, the statements of the scalar bounds and the basic two-rate example. It cannot yet be read with comparable confidence about the dependencies of the comparison theorems or the full force of the last example. A small redistribution of material would do more than a general expansion of the proofs.

**Using this report** · §1 preserves the initial reading. §2 sets priorities and proposes an order. §§3–4 give replacement prose and local edits. §§5–6 cover presentation and audiences. §7 isolates technical queries. §8 identifies passages to retain and checks for the revised draft.

## 1. Blind first reading

*Recorded after reading pp. 1–17 in order, before the editorial pass or visual inspection. These are first impressions. The references below are to the submitted PDF.*

**What I took the problem to be.** The disputed step is an identification. Do the estimates quoted from §10 of the June article justify equating the Schwinger functions obtained along a weak, asymptotically free trajectory with those transported from strong coupling? I read the comment as testing three inferences one might make on the way to that equality. First one has to know which way one step moves in momentum. Then one has to compare two runs over many steps. Finally one has to recover correlations at a prescribed physical time.

**Why pursue it?** The sign issue alone could look like a convention. Changing the sign of the scalar step leaves the direction of the activity estimate to be explained. The summation issue could look decisive in the other direction. Each squared coupling has a harmonic tail, yet the difference of two couplings can be much smaller. I wanted to know how much of the proposed comparison would survive if I granted the more favorable recursion.

**What I understood the paper to contribute.**

- S1–S4 turn the direction question into several tests. A fixed descending comparator fails. Even a moving weak interval has bounded length if the endpoints match to uniform cubic accuracy. Mere ratio accuracy behaves differently. On the ascending grid a fifth-order step defect on a positive null tail is equivalent to the existence of an appropriate differentiable interpolant through that tail. This says something about one sequence.
- H1–H3 separate the divergent bound from the quantity it bounds, and leading decay from control of accumulated inverse-square error. I read the fixed points of the mixed map as another, logically separate, objection to obtaining the decrement in the first place.
- R1–R2 explain why the difference can be summable. Subtraction produces damping, and the relevant forcing is a difference of remainders. Separate power bounds above four suffice, order four can fail, and there is an exact test using ordered tails. R3–R4 tell me when a scalar comparison becomes available in the stronger coupled system. R5 is the result I would want to quote. For two sufficiently small bare starts, even with different maps, the total absolute scalar difference times the cubic coefficient is within a uniform error of order $z+w$ of $|1/z-1/w|$. A common response estimate gives an upper bound for the kernel sum.
- T1 changes the initial data while moving the tail. T2 takes more powers as the mesh shrinks. These are different failures of passage to a limit. The first paragraph of Appendix D gave me the clearest link between the strongest positive estimate and the final negative result. Even a family whose whole response sum tends to zero can retain a discrepancy at time one.

**What is settled?** I take the inequalities, equivalences and examples as mathematical claims about the specified sequences, maps and operators. The examples test sufficiency of assumptions. The applicability of the stronger system in the physical direction, matching of physical scales, and the needed comparison at fixed time remain unproved here. I did not read this as disproving equality of the actual limits, the existence of either limit, or a mass gap. Nor did I read it as a judgment on the later construction.

**Why I would keep reading.** For a researcher trying to use a marginal recursion, the paper identifies what one can hope to sum and the accuracy one should ask of the initial data. For a reader interested only in the identification, the two rates in T2 make the missing time scale visible with essentially no field-theoretic overhead. I found the combination more informative than another inventory of objections.

**Where I lost the thread on this pass**

- **p. 1.** I could repeat the three questions before I could say what was to be compared at a single step. I had to carry a list of dated objections and a second paper through the opening. “Opposite grid” had no immediate reference point in the abstract.
- **pp. 2–3.** I briefly read the single $f$ in (W) as governing all four statements. I had to separate the fixed interval ending at $M$, changing finite intervals and the tail at infinity. I also had to supply the question “could one save the claim just by choosing better endpoints?” to see why S3 follows S1. The two-drift explanation then worked immediately.
- **pp. 3–4.** I had to sort out a quoted convergence assertion, the divergence of a proposed upper bound and possible divergence of actual differences. The table on p. 10 resolved this much faster than the prose. By the end of H3 I was unsure how the quarter factor and the mixed fixed point were connected to the next argument.
- **pp. 4–5.** I read “grant the stronger recursion” and went looking for it. The next two results concern scalars. I reconstructed the subtracted recurrence to see why a weight $n+1$ occurs, and checked what $d_n$ now meant. At R2 I had to distinguish an ordered sum of signed errors from an absolute weighted sum. At R3 I looked back to see which half of (5) was being assumed.
- **pp. 5–6.** I initially grouped R5 with the qualitative summability results. The finite estimate and the sentence about changes of ordering made me reread it as a uniform quantitative comparison. The shift in T1 made me check why this did not contradict R5. The last line of the proof answers that question.
- **pp. 7 and 14.** The time-one computation was immediate. I paused over which step was being squared, and over which norm was used when transferring the discussion back to kernels. I finished p. 7 still wondering whether the vanishing conclusion after (14) avoided T2. The supplement answered exactly that question.
- **pp. 8–17.** I could follow most of the proof details locally. I slowed down at the switch to rescaled cells on p. 9, the two branches on p. 12, and the move from the finite estimate to the lower bound on p. 13. The last of these was worth the pause. The description of the contribution on p. 15 was clearer to me than the initial account of who had raised which objection.

## 2. Revision priorities and proposed structure

### Necessary before submission

| Order | Location | Revision and reason |
| --- | --- | --- |
| 1 | pp. 1, 6–7, 14 | State the identification at issue, distinguish equal step numbers from equal physical time, and bring the first example of Appendix D into §4. Otherwise a reader can reasonably think that T2 answers only the weaker, fixed-pair assertion (11). |
| 2 | pp. 3–6 | Separate the hypotheses of R1–R2, R3 and R4–R5. Put the subtracted recurrence next to (7). The present opening of §3 suggests that all five statements require (9) and obscures what is gained at each stage. |
| 3 | pp. 1, 3–5, 7 | Give enough of each disputed inference in [1] to identify its premises and intended conclusion. Mark which displays are transcriptions, numerical consequences, or extra assumptions. This is essential for judging the relevance of a counterexample to a published argument. |
| 4 | pp. 3–7, 10–12 | Give the response norm and cubic damping coefficient distinct names. Identify which part of (5) R3 uses. State that (13) gives a two-sided scalar estimate while (14) gives a sufficient condition for responses. Readers currently have to recover these distinctions while symbols change roles. |
| 5 | pp. 7, 14–15 | Resolve the scope of the equation range on p. 14, check the replay instruction against the actual package, and resolve the pending byline and responsibility statement. A reader needs to know what the example instantiates, what can be checked, and who stands behind the interpretation of [1]. |

### Recommended

- **Rebalance the opening and closing.** Keep early credit to prior critics, move the issue chronology to the source notes, and put the later paper beside the precise comparisons for which it matters. This frees the introduction to state the new quantitative information and lets the conclusion return to the original question.
- **Protect the short explanations that make proofs intelligible.** Use the endpoint drift in S3, the three choices in H2, the threshold in R3, and the reciprocal identity in R5. Each saves a trip to the supplement. Leave the constant estimates there.
- **Separate the side objections in H3 and the source-specific checks after T2.** A normalization issue, a mixed-term example and a missing terminal term each deserve a clear target. Their adjacency currently suggests a chain of deductions.
- **Fix the statement breaks on pp. 2–6 and provide direct proof links.** This keeps qualifiers on the same page as the formulas they govern and makes verification convenient for human readers.

### Optional

- Put a small “Uniform comparison for two bare starts” subheading above R5 and add a PDF bookmark there. A researcher coming back for (13) can then bypass the preliminary results.
- If space is tight, move the stochastic conjugation in T2 to Appendix D after the principal example. It is worth retaining as an interpretation, but it interrupts the computation of the time-one discrepancy.
- If the journal permits, give a separate entry to each work now combined in [26]. That makes the constructive comparisons easier to locate. No change to the title or general page design is needed.

### Order of the revised article

Keep the S, H, R and T identifiers stable for the concordance. The following plan reallocates existing material and allows modest growth in the main article. I would accept an extra page if needed to keep the statements intact.

| Part | Reader’s question | Content and placement |
| --- | --- | --- |
| Opening | What equality is claimed, and why examine a stronger recursion? | Use §3 below. Define the target, identify the earlier objections and state the quantitative result. |
| §1 | Which direction is compatible with the scalar step? | Keep S1–S4 in order. Signal the transitions from a fixed comparator to varying intervals and from finite differences to interpolation. |
| §2 | What fails in the original estimates? | Keep H1 and H2 together, with the small table. Give H3 its own inverse-square discussion. Put the mixed-term map under “Does the decrement follow?” |
| §3.1 | When are scalar differences summable? | R1 and R2 with the difference equation. Introduce the abstract coefficient $a$ independently of the physical normalization. |
| §3.2 | When does the coupled system supply the needed control? | Contrast the additive activity bound with (9). State R3 and R4. Preserve the distinction between a tail already known to tend to zero and an initial condition that ensures this. |
| §3.3 | How does the sum depend on the starts? | R5, its proof idea, and the qualification about equal indices. |
| §4 | What can be passed to a limit? | T1, T2, the shifted family from D, the operator estimate (21), then the precise application to the reasoning in [1]. End with the mathematical scope. |
| Supplement | How can I verify a claim? | Keep detailed proofs, subsidiary examples, source qualifications and the Lean concordance. Move the attribution chronology here or to the existing source notes. |

**Logical dependencies to preserve.** R2 reuses the weighted argument behind R1. It supplies an exact alternative test. R3–R5 do not depend on it. R3 uses the fifth-order route through H3 and R1 on the regular branch. R4 gives an independent entry argument under local bounds. R5 uses the estimates in the proof of R4 and a reciprocal calculation. It does not follow by making the constants in R1 uniform. T1 and T2 test different limit operations, neither one being a premise of the other.

## 3. Proposed replacement for the opening

### Abstract

The present abstract accurately conveys caution about the physical application. It leaves the target unnamed until the body, uses “opposite grid” before specifying either direction and gives no indication of the accuracy of the principal estimate. “A moving family and two contraction semigroups separate this estimate” also conflates two tests. T1 explicitly fails the reciprocal matching condition. The shifted example in Appendix D meets it. The following version gives the quantified result and the stronger of the two limitations.

> We examine whether the estimates in §10 of Faizal and Shabir (arXiv:2606.19362v1) justify identifying the Schwinger functions of two proposed continuum limits. The stated cubic decrement has the weak-coupling sign for increasing momentum. On a descending momentum grid we bound the length of a weak interval under a uniform cubic matching condition at its two endpoints. On an ascending momentum tail, for positive samples tending to zero, the fifth-order step bound is equivalent to the existence of a positive $C^1$ interpolant that vanishes at infinity and satisfies the corresponding fifth-order beta-function bound.
>
> A harmonic majorant alone leaves the summability of one-step differences undecided. We therefore study the stronger recursion separately, assuming multiplicative contraction of the irrelevant activities in the small-data regime. For two trajectories with common cubic coefficient $a>0$ and sufficiently small bare starts $z,w$ satisfying the initial bounds, we obtain
>
> $$
> a\sum_{n\ge0}|x_n-y_n|=|1/z-1/w|+O(z+w)
> $$
>
> at equal step numbers. The error is uniform for fixed recursion and initial bounds, even when the update maps differ. Two contraction semigroups show that the entire sum of one-step response differences can tend to zero while correlations at time one remain distinct. The cited estimates do not justify applying the stronger recursion in the physical blocking direction or establish the proposed identification.

If the journal discourages displayed mathematics in abstracts, set the estimate inline. Keep the explicit error and the qualifier “at equal step numbers.” The reference to formalization can be restored as a short final sentence if desired, with the scope given on p. 15. Prior criticism should still be credited on the first page.

### Introduction

The following passage replaces the opening, “Prior criticism” and the first part of “Direction.” Retain the precise source locators from the latter as indicated at the end. Bracketed numerals use the current bibliography.

> Theorem 10.8 of Faizal and Shabir [1] identifies the Schwinger functions along an asymptotically free trajectory with those transported from strong coupling. We examine the estimates used for this identification in §10 of arXiv:2606.19362v1. Equation numbers of the form (10.xx) and (9.xx) refer to the main text of that version. We identify references to its companion Parts separately.
>
> Three comparisons enter the argument. The running coupling must be compared at specified momenta. At a given step, the proposed estimate bounds the difference of the one-slice kernels in a polymer norm by differences of the couplings and the irrelevant activities. To compare correlations at a fixed physical time one must also account for the number of slices in that time interval. This number grows as the mesh is refined.
>
> Earlier discussions identified the conflicting scale directions, the harmonic majorant and difficulties with the final telescoping argument [2, 9–12]. Liu [2, §§3, 5–6] also distinguishes the additive and multiplicative bounds on the activities. Figurelli [3, §V] discusses physical time in gap transport. We take these objections as our starting point. The later conditional construction [4] uses different hypotheses.
>
> A divergent majorant leaves open how closely two trajectories can track each other. For scalar trajectories with a common leading equivalent, we give an exact summability criterion. It uses the signed tails of the difference between the two scalar remainders. We then ask what the stronger recursion in [1, (10.65)–(10.66)] would imply if granted as a system of numerical bounds. For small bare starts satisfying (12) and the local bounds (9), we estimate the total absolute difference of the couplings at equal step numbers. Multiplying this sum by the cubic coefficient gives the distance between the reciprocal bare values up to an error of order $z+w$, where $z,w$ are the bare couplings. The error bound is uniform over trajectories with the same fixed parameters, including trajectories generated by different maps. Under a common Lipschitz estimate we also bound the sum of the norms of the one-step response differences.
>
> Two questions remain even with this comparison. Can one use a tail estimate for a fixed pair when the initial data vary? Does a small sum of one-step differences control correlations at a fixed physical time? We give separate examples for these questions. In the second, the reciprocal bare values agree and the sum of one-step differences tends to zero, yet the two time-one correlations stay apart.
>
> We begin with the direction of one step. Write $x_n=g_n$, $B=11N/(48\pi^2)$ for $\mathrm{SU}(N)$, $N\ge2$, $\ell=\log b$ with $b>1$, and $a=B\ell$. At one loop, lowering momentum by a factor $b$ decreases $h(x)=x^{-2}$ by $2B\ell$ [14, §14.1], so the coupling increases. The decrement in (10.55) gives the opposite change on the descending grid before (10.57). Passing to the ascending grid gives the scalar step the expected sign. The contraction estimate for the irrelevant activities would still need justification in that direction.

Follow this with the evidence from the spacing after (10.38), the infrared scale in Lemma 10.5 and the proof of Theorem 10.7, including the printed page number. Keep the length-variable comparison [15] and the comparison with [4, Hypotheses I.25–I.26] beside those details. This preserves the basis for the directional reading. Bring the grids and (D), (W) immediately after it. Move “Lettered links lead to a proof concordance” to a short navigation note once the link destinations are settled.

The opening deliberately gives the two-step route from scalar to response control. The distinction is needed before introducing a counterexample in operator norm. It also credits the earlier objections without requiring readers to understand repository names, theorem-prover history or the conventions of [4] before meeting the problem.

## 4. Passage-by-passage findings and proposed edits

Quoted replacement paragraphs can be used independently, subject to renumbering. Where a heading or short phrase is quoted in the discussion, it identifies the submitted passage. The incoming text should be cut where it duplicates a replacement.

### Pages 1–3 · Direction, matching and interpolation

**p. 1, “No single direction reconciles all three features.”** This is the right physical question. The antecedents of “all three” are distributed among statements about momentum, lattice spacing, the scalar step and activities. Use the final paragraph of the proposed introduction and a single concrete reason why scalar reversal is insufficient. The example already appears on p. 8.

> Even for the update $k_+=qk$, $0<q<1$, the inverse step sends $k_+$ to $k_+/q$. Reversing the scalar flow therefore gives no contraction estimate for the reversed activity step.

**p. 2, “Use the following two hypotheses separately.”** S1 draws a joint conclusion after two separate observations. S2 uses a local differential inequality, and S4 concerns a new domain. Express the scope directly.

> We first state independent assumptions on a sequence and on a comparison function. In S1 we use both to test matching to a single function on $(0,M]$. In S2 and S3 we impose the differential bound only on the indicated weak interval.

Define “weak interval” once with precisely S2’s positivity, continuity, interior differentiability, differential inequality and $Cf^2\le B/2$ conditions. Keep $3\alpha x^2\le1$ attached to (1). A reader should not import this additional smallness condition into S3. In S1 call the quotient a “secant slope with respect to $\log\mu$.” The sign then has an immediate physical meaning.

**p. 2, S2 to S3.** The sign of the reverse cubic is clear. Why a finite comparison is a live possibility after S1 needs one sentence. Use the following before S3 and retain the short explanation following (2).

> S1 fixes the comparison function and the upper momentum. Could one match arbitrarily long descending intervals by changing both from one interval to the next? We require cubic accuracy only at the two endpoints.

After (2), replace “In particular the comparator and upper endpoint may change” with “The bound is uniform in $M$ and in the choice of $f$ for fixed $c,B,b,A$.” This makes the quantifier visible. Give the ratio example a precise pointer to (17).

**pp. 2–3, before S4 and “Sample using S2.”** Distinguish three meanings of a derivative claim. The passage currently expects readers to know what (10.64) interpolates before telling them what S4 changes.

> On the ascending grid the quotient over a log step $\ell$ has the required leading coefficient. Inside a constant cell the classical derivative is zero, so a positive value $z$ leaves the residual $Bz^3$. We ask instead whether a different interpolant through the same samples can satisfy the fifth-order bound.

After S4 use “Sampling the curve on successive cells gives condition 1 by S2. For the converse, interpolate the data in $t=\log(\mu/M)/\ell$ with endpoint slopes $-ax_j^3$.” Keep the distinction from embedding a common map. The phrase “one curve through a sequence” gives the right level of generality.

### Pages 3–4 · The failed majorant and the inverse square

**p. 3, §2 opening and H1.** The transition should explain why the topic changes even if the direction remains disputed. Start with “We now ask what the comparison estimates yield for sequences indexed by step number, leaving their physical orientation aside. In these recurrences $a>0$ is arbitrary.” Keep the definition of $\mathcal L_\lambda$ and the model samples. The expansion with $e_n\to0$ and “No assertion at index zero is needed” can go. They restate the limit and assign $e_n$ an unrelated meaning just before R1.

Separate the explicit square-series assertion from the assessment of (10.59). I would use the following two sentences.

> Under (10.63) the square sum diverges on every tail, contrary to the convergence statement following (10.55). The proposed majorant is therefore insufficient to decide whether the actual response differences are summable.

The qualification about the decrement alone is worth keeping. The symbol $\beta'_0$ in the next sentence, the “same raw index,” and the two source line numbers in Part 4 are hard to use in isolation. Give the two index conventions in words, for example “one unit per step” and “log momentum increment $\log b$ per step.” Keep the conditional “for the same sequence” and move the detailed Part 4 comparison to B, with an identifiable source file or section. This prevents a possible mismatch of variables from looking like an established contradiction.

**pp. 3–4, H2 and p. 10.** State that $U_n,V_n$ are the activities and $S_n,T_n$ the corresponding one-step responses. A kernel is the motivating response. The test below is a real-valued response. Move the three-row table from B into H2 with the setup $x_n=s_n(a,D)$, $V_n=0$, response $(x,U)\mapsto x+U$, $L=A=C=1$, and any $0\le q<1$. Keep the proof of the common eventual decrement in B. This makes the phrase “through either term separately” verifiable at sight. End with the existing qualification from p. 10 about the two proposed gauge theories.

“Likewise the one-sided marginal inequality in Liu §5” switches to a different comparison without stating it. Either reproduce the relevant premise and explain the zero-discrepancy choice in B, or remove the aside. Keep the attribution to Liu on the harmonic bound. The central issue here can be decided from (4)–(5).

**p. 4, H3.** Give the reader a positive reason to care about a bounded offset. Bring forward one sentence from p. 11.

> A bounded difference $h(x_n)-h(y_n)$ controls $|x_n-y_n|$ by a constant times $w_n^3$ when $0<x_n,y_n\le w_n$. Thus an envelope with summable cubes suffices for this comparison. Bounding each offset from $2an$ separately would be stronger.

Now H3’s Euler example has an identifiable target. The line “It requires no evaluation of a functional determinant” can go unless an explicit alternative reading is being answered. Give (6) its own lead-in, **Normalization in (10.68)**. Retain the factor $1/4$, “the same $a$,” and the exclusions concerning Hypothesis 1. A useful one-line comparison is “With $k_n,x_n\to0$, (6) forces $G_n\to4a$, whereas the fifth-order scalar estimate gives $G_n\to2a$.”

Put the map $\Psi$ under **Does the decrement follow?** and identify the tested conclusion in words before citing (10.42). “At $k=x^2$ the mixed term $axk$ cancels the entire cubic decrement.” Keep the fixed-point computation. This targets uniform domination on a product neighborhood without suggesting that all trajectories reach this curve.

### Pages 4–6 · The conditional results

**pp. 4–5, start of §3.** Replace “We now grant the stronger recursion as printed.” with a precise change of assumptions. “Regular tail” only acquires a meaning after the dichotomy.

> We first compare two scalar sequences with a common leading equivalent. No activity equation enters R1 or R2. We then ask when the stronger activity equation in (10.65)–(10.66) supplies the requisite scalar estimates. Its use in R3–R5 is conditional on the stated numerical bounds in a common direction.

Use $\gamma_n=a(x_n^2+x_ny_n+y_n^2)$ for the coefficient throughout R1–R2 and C. Reserve $d_n$ for the response difference of H2. Leave the printed source notation alone. In T2 label the unrelated $D_n=0$ as notation from (10.78). These two collisions matter because the reader is supposed to transfer conclusions between the passages. Reusing local constants in unrelated proofs is harmless.

**pp. 4–5, R1.** Move the content of (18) ahead of (7). Keep (19) in C. A researcher can then see the source of the weight and the threshold before encountering the references to comparison lemmas.

> Subtracting the two recursions gives $D_{n+1}=(1-\gamma_n)D_n+e_n$. The common leading equivalent gives $(n+1)\gamma_n\to3/2$. Since this limit exceeds one, the decrease in the weighted quantity $n|D_n|$ controls a positive multiple of $|D_n|$ up to the error $(n+1)|e_n|$ on a sufficiently late tail.

For the separate power bounds keep the positive null tails, the derivation of the leading equivalents and the qualifier “eventually.” Add “Once the equivalents hold, the weighted terms are $O(n^{1-p/2})$. At $p=4$ the pair $y_n=x_n+x_n^2$ from H2 gives a counterexample.” This is a threshold for a guarantee from separate bounds. Do not suggest that all fourth-order errors force divergence.

**p. 5, R2.** Explain why the ordered sum exists before discussing cancellation. Move the comparison with Trench to C if space is needed.

> Since $\gamma_nD_n=a(x_n^3-y_n^3)$ is absolutely summable and $D_n\to0$, summation in index order gives $E_n=\sum_{j\ge n}\gamma_jD_j-D_n$. The test in (8) takes the absolute value after forming each signed tail. It can therefore use cancellations lost in (7).

Retain the observation that $E\in\ell^1$ implies $e\in\ell^1$. A reader might otherwise think that absolute summability of the errors themselves is being dispensed with in the successful case.

**p. 5, (9) and R3.** Make the comparison at the level of a single activity, since (5) bounds a difference. “The earlier activity bounds allow an additive source of order $x_n^2$ even at $k_n=0$. In (9) the entire upper bound for $k_{n+1}$ contains a factor $k_n$. We impose this stronger estimate separately.” This explains why the H2 activity example is no longer decisive.

Replace the title “Two possibilities and a conditional repair of (10.59)” with **Two scalar regimes and summability of one-step differences**. After (10) give the reason for the alternatives.

> Once $k_n\le x_n^4$ sufficiently far along the tail, geometric decay of $k_n$ and the lower bound on $x_{n+1}/x_n$ preserve this inequality. Otherwise $x_n<k_n^{1/4}$ eventually, which gives a summable majorant.

For the paired assertion write “Assume in addition either the coupling bound $|x_n-y_n|\le A(x_n^2+y_n^2)$ in (5), or that each trajectory has a leading equivalent with a positive coefficient.” Keep the common $a$, the permission for different $q,C$, and the separate common-space and response hypotheses before (11). The example (20) is a reason to keep that extra assumption visible. Even a shared update map can have one trajectory of each kind.

**pp. 5–6, R4.** Use **Small bare initial data select the fifth-order branch**. Define $z$ as a positive bare coupling before (12). “Small bare entry” and “every input stays in the box” make it harder to tell which condition is imposed locally. Use “Assume (9) whenever $0<x_n\le\rho$ and $0\le k_n\le\rho$. For sufficiently small $z$, the trajectory remains in this region at every step.” Keep the remaining conclusions and the dependence of the threshold exactly as stated. Move the same-coordinate, same-step qualification from p. 13 next to (12). It explains the limitation on using the initial estimates from [1].

**p. 6, R5 and (13)–(14).** Keep both inequalities in (13). The finite estimate explains the total sum and is especially useful to a reader checking the proof. Put the reason for changing variables ahead of the proof sketch.

> On the fifth-order branch the increments of $1/x_n^2$ tend to $2a$. For the sum of differences we instead use reciprocals. The principal increment of $1/x_n$ is $ax_n$, so the unperturbed reciprocal distance drops by $a|x_n-y_n|$ when $ax_ny_n\le1$. The accumulated absolute errors, including the two initial mismatches, cost at most $B_*(z+w)$.

After (14) use “For $z,w\to0$, reciprocal matching is necessary and sufficient for $A_\infty\to0$. Under (4) with a common $L$ from step zero it is sufficient for $\sum_{n\ge0}\|S_n-T_n\|\to0$.” Follow immediately with “Both sums compare equal step numbers. No alignment of physical scales has been established.” The present paragraph about related work delays that qualification. Move the more specialized “shifted, weighted inter-horizon defect” comparison to a note that identifies which horizons and which data [4] compares, or cite the precise hypothesis without that phrase.

### Pages 6–7 and 14 · The two limit tests and the conclusion

**p. 6, T1.** Introduce the change of quantifier before the formulas. “For a fixed pair, summability makes every sufficiently late tail small. If the pair changes with the starting index, how large can the tail beginning at that index be?” The block lower bound (15) answers exactly this. Retain the shift $y_n^{(m)}=x_{n+m}^{(m)}$ and move the observation about the initial reciprocal distance directly after (15). It prevents a false conflict with R5.

“Use (16) and R1” is the only explicit instruction in this proof to look ahead for a numbered formula. Make the argument local. The sequences are already displayed, so say that $w=z/\sqrt{1+z^2}$ and, for the starts here, $0<z\le1/2$. To justify the from-step-zero decrement in one line use

$$
\frac{z-w}{z^3}=\frac{1}{\sqrt{1+z^2}(1+\sqrt{1+z^2})}\ge\frac14.
$$

Cite the sample estimate in Appendix A for the fifth-order remainder, or give its bound $|w-z+z^3/2|\le z^5/2$ locally. Then apply R1. This keeps the elementary example independent of the reader’s recollection of the $f_B$ construction.

**p. 7, T2.** First define the two semigroups as $t\mapsto P(t)$ and $t\mapsto P(2t)$. State that $m=1,2$ labels the rate and $2^n$ counts the steps to time one. This prevents an initial reading of $P(m)$ as a comparison at two different physical times for the same evolution. Keep the common $\Omega,X$ and the exact computation of $e^{-m}$. Introduce the stochastic representation after this calculation if it stays in the article.

**p. 7, “Exact refinement” and the estimates of [1].** Put the exact and tested relations side by side. The word “reverse” alone makes a reader translate several index conventions at once.

> Two fine steps give one coarse step, $P_{m,n+1}^2=P_{m,n}$. To test the order in [1, (10.78)] we instead compare a fine step with the square of a coarse step. With $V_n=I$ and $D_n=0$ in the notation of [1], the error is $E_{m,n}=P_{m,n+1}-P_{m,n}^2$. It annihilates $\Omega$ and satisfies $\|E_{m,n}\|\le 2m\tau_n\le4\tau_n$.

Give the study-specific meaning of “interlacing” here, preferably by stating the specialized comparison actually used. Keep the qualifier “displayed numerical” in T2. The chosen maps test a numerical estimate. They do not establish admissibility of these semigroups in [1].

**pp. 7 and 14, essential insertion after T2.** The following is the highest-value change in the paper. It can replace the opening paragraph of D in its present location. It uses the same family and spells out its vanishing bound.

> **What if the sum of all one-step differences tends to zero?** For sufficiently large $i$, take equal bare values $z=w=\sqrt{\tau_i}$, the same coupling sequence $x_{n+1}=x_n-ax_n^3$ starting from $x_0=z$ with fixed $a>0$, and activities $k^{(m)}_n=m\tau_{n+i}$ for $m=1,2$. The initial activities are $z^2$ and $2z^2$. The bounds (9), (12) hold with $q=1/2$, $D=2$, $F=C=0$. The common response $k\mapsto P(k)$ is Lipschitz with constant one. Hence
>
> $$
> \sum_{n\ge0}\|P(\tau_{n+i})-P(2\tau_{n+i})\|
> \le \sum_{n\ge0}\tau_{n+i}=2\tau_i\longrightarrow0.
> $$
>
> At mesh $\tau_{n+i}$ the time-one power is $2^{n+i}$. The correlations are still $e^{-1}$ and $e^{-2}$.

The estimate is the geometric sum of the bounds already printed in T2. Keep the row index $i$ separate from the step index $n$. The response difference at one mesh is repeated many times at that mesh. This explains why summing over different meshes does not do the work of estimating powers.

**p. 7, “An operator error” and p. 14, (21).** Follow the insertion with this short sufficient condition.

> For two contractions on a common space, $\|A^J-B^J\|\le J\|A-B\|$. Thus if $J_n\tau_n$ stays bounded, a one-step operator error $o(\tau_n)$ suffices for the difference of powers to tend to zero. The polymer-norm bound in (10.58) has not been identified with such an operator bound. States and observables must also be compared on identified spaces.

Leave the induction in D. Do not characterize the little-oh condition as necessary. The example and the sufficient estimate address the power operation only.

**p. 7, discussion of (10.81) and (9.28)–(9.35).** Keep “The example has the same positive discrepancy at every starting scale.” This is an effective answer to “adjusting the starting scale.” Delete “Finite Lipschitz distance supplies no such smallness” unless the distance and the implication are specified. Split off the §9 discussion under **Could the earlier estimates supply the missing comparison?** Identify the admissibility assumption and the roles of the factor $a_\ell$ and the terminal term in words. For the subtraction, the local explanation can be as short as “Bounds on changes with scale leave the difference at the terminal scale to be controlled. In T2 both changes vanish while that difference stays positive.” Preserve the reference to [10] and the caveat that this tests only that subtraction. A claim about all admissible families would require more.

**p. 7, “Scope.”** The last two sentences set the boundary well. The paragraph opens by sending the reader to another construction and a code identifier, and never restates the positive result. Move the comparison with [4] and the archive identifier to the cited discussion or Appendix E. Replace “prices a blocking error” with “estimates a blocking error in physical units.” I would close the mathematical discussion as follows.

> Under the stronger recursion and the small-data hypotheses, the reciprocal bare values determine the total absolute coupling difference at equal step numbers up to the error in (13). Establishing that the activity estimate applies in the required physical direction remains a separate problem. Even when the sum of all one-step response differences tends to zero, the example above retains a fixed discrepancy at time one. The June estimates examined here therefore leave the identification of the two families of Schwinger functions unproved. The existence of either continuum limit and the Yang–Mills gap remain outside these tests.

### Pages 8–15 · Supplement and formalization

| Page and anchor | Editorial judgment and specific change |
| --- | --- |
| 8, proof of S1 and the next two paragraphs | Keep the minimum argument. Begin the last part with “A different question arises if a family of interpolants is intended.” This separates a single shrinking cell, a fixed momentum, and the ordering argument for a family. |
| 8–9, (16)–(17) | Retain both the one-step match and the moving windows. After $t=b^ps$, add “In the $s$ coordinate the cells cover $(b^{-m},1)$ apart from endpoint conventions.” This shows why compact subsets eventually fit while the original momentum windows move. |
| 9–10, alternating offset | State “The inverse-square increments alternate between $3a$ and $a$” beside the definition, then give the sample-index argument. The reason for introducing the example would survive the page break. A direct link to the gain identity on p. 11 would help. |
| 10–11, iterated majorant | The coefficient $d/(1-q)$ is worth retaining in B. Call $P_m$ the iterated upper bound each time the actual discrepancy reappears. If renaming, use $M_m$ locally, since $P_m$ is the reciprocal distance in R5. Preserve the sentence about coincident data. |
| 11, “What if Hypothesis 1 is granted?” | Use “Individual and relative inverse-square bounds.” The Euler example concerns a consequence one might try to derive. The final display assumes a relative bound. The present heading can make the example sound like a counterexample satisfying the very offset bound it violates. |
| 11–12, proofs of R1 and R2 | If (18) moves forward, cite it here. Keep the counting argument “index $j$ is counted $j+1$ times.” It explains exactly where necessity gets its weight. There is no need to expand the Stolz–Cesàro or geometric-series steps elsewhere to this extent. |
| 12, R3 and (20) | Preface (20) with “The extra assumption in the two-trajectory statement cannot simply be dropped.” Retain the restriction to orbit estimates and the warning at $x=0$. This shows why a shared map does not suffice. |
| 13, R4 and R5 | Before $W_n$ say that its two terms control $x_n^3$ and $k_n/x_n$, using the decrease of $V_n$ and the geometric decay of the ratio. In the last paragraph write “A positive lower bound on $P_m$ would force $\lvert x_m-y_m\rvert\ge\varepsilon x_my_m$, whose sum diverges since $mx_my_m\to1/(2a)$.” This makes the lower bound clear without presuming convergence of $P_m$ just from the finite inequality. |
| 14, “Two active maps” | Use “Two distinct maps with nonzero activity.” Refer specifically to (9) and (12), subject to §7 below. Keep the observation that both errors are strictly positive. It shows the estimate is used beyond the zero-activity Euler example. |
| 14, Appendix D | After moving the main example and the content of (21), keep the alternative zero-activity bound and the insertion $Q$ under separate short headings. The former tests a bound along one pair. The latter tests whether annihilating the vacuum eliminates an insertion between observables. The word “Separately” is doing all the work of distinguishing them now. |
| 15, Appendix E | Distinguish the mathematical supplement in the PDF from the separately distributed project containing the scripts and inventory. Give its stable location or exact accompanying filename when available. The PDF reviewed has no embedded archive. The current “extracted supplement” gives a PDF-only reader no clear starting point. |

### Voice, attribution and editorial responsibility

The prose is generally grammatical, restrained and technically literate. There is little ornamental language. The conspicuous drafting pattern is the repeated sequence of a short claim, an imperative “Compare” or “See,” and an isolated limitation. On pp. 3–6 several such sequences interrupt an argument before the reader knows why the cited comparison matters. “The June implications,” “small bare entry,” “readout,” “prices,” and “two active maps” also sound like shorthand carried over from working notes. Use the specific equation, initial condition, response, estimate or map. Avoid a global style rewrite. The compact proofs benefit from their economy.

AI involvement is expressly disclosed. No inference about provenance from style is needed. The editorial issue is that some paragraphs read like records of checks performed rather than explanations of what a reader should infer. Preserve the disclosure of the division of labor, the limits of the project owner’s verification and the internal nature of the reviews. Separate it visually from the mathematical conclusion. “Authorship awaits approval” and the absent byline identify an unresolved submission decision. The responsible party must settle authorship and the appropriate declaration under the intended venue’s rules. Do not invent a byline, claim independent mathematical review or imply that formal verification covers the interpretation of [1].

## 5. Rendered PDF and navigation

**Overall.** The A4, single-column layout is professional. The approximately 11-point Latin Modern body, clear equation numbers, modest color, restrained running heads and consistent margins work well. The displayed matrices on p. 7, the two inequalities in (13), and the long constants on p. 13 fit. I saw no clipped formulas, missing visible glyphs, collisions or broken table rules. The greater difficulty is keeping related material together. Resolve the text edits first, then repaginate without shrinking the mathematics.

| Page | Observation and action |
| --- | --- |
| 1 | The two-line title and subtitle are readable. Explicitly label the linked identifier as the article under discussion so the dateline cannot be mistaken for that article’s date or a preprint number assigned to this comment. Allow for the byline once decided. |
| 2–3 | S4’s heading and the lead-in to its equivalence are at the foot of p. 2. Both conditions are on p. 3. Keep the heading with at least condition 1, preferably the full equivalence. |
| 3–4 | The H2 sketch breaks after “iterating the,” leaving “majorant” on the next page. Moving the table and shortening the aside should permit a clean break before H3. |
| 4–5 | The power bounds end p. 4 without the decisive $p>4$ qualifier. Put the exponent condition in the sentence introducing the display. This matters even if the final pagination changes. |
| 5–6 | The display (12) precedes the definition of $z$ and all conclusions across the break. Introduce $z$ earlier and keep at least the invariance conclusion with the assumptions. |
| 6–7 | The T1 proof ends cleanly and T2 starts a fresh page. Preserve that division if possible. Keep the identity for the time-one powers close to the mesh estimate. |
| 9–13 | The proof endings and displays generally read well. The breaks after the alternating sequence on p. 9 and (19) on p. 11 are less consequential than the theorem breaks. Add the interpretive sentence at the former. The latter can stand. |
| 10, 15 | Both tables are legible. Keep the H2 table compact. Give the first column on p. 15 the heading “Result.” The long monospaced names fit. Label the table as selected declarations and retain the italic qualification underneath. |
| 16–17 | The hanging references, dates and precise locators are useful. Where [15] and [26] omit titles, supply them from the verified bibliography if available. Check the locator “Appendix I” in [4] against the express use of Appendix H on p. 7. This is an internal navigation issue. |

**Links.** All 14 colored result labels at their statements lead to the corresponding rows of the Lean table on p. 15. The table links back. This works as described, but the first destination many readers will want is the mathematical proof. Keep the concordance links and make the result heading or the existing “Appendix C” text link to the exact proof. At present the latter goes to the start of C on p. 11 even for R5 on p. 13. Add a direct reference from T2 to D if any part of the shifted example stays there. The current p. 7 has none. The existing PDF outline covers the sections and appendices. It would benefit from entries for R5 and the references.

**Copyability.** On p. 15 both the visible text and two independent PDF text extractions give a single en dash (U+2013) before “cache.” Verify the intended option against the actual script. If it is the conventional double hyphen, typeset `python3 verify.py --cache` verbatim with dash ligatures disabled. Copy the built PDF text back into a plain-text buffer and check for two ASCII hyphens. This is a reproducibility issue independent of whether the script works. Some mathematical symbols also extract poorly despite correct rendering. In particular, a text extraction of the momentum comparison on p. 1 loses $\ll$. Check math text mappings if accessible or searchable PDF output is a goal.

## 6. Likely reception by four readers

| Reader | Where the reader may hesitate | Editorial response |
| --- | --- | --- |
| Specialist in the proposed construction | Will the counterexamples still apply if one uses a different index, the stronger estimates of §9 or an admissibility requirement? What did earlier critics already establish? | Keep version-specific locators, the qualifications about comparing the same variables, and early attribution. State the precise numerical implication each example tests. An ordinary proof of harmonic divergence can stay short. |
| Mathematical physicist familiar with renormalization | Can the scalar evolution be reversed while retaining the activity estimate? How does a polymer-norm comparison enter an operator statement? | Necessary for the central interpretation. Give the one-line inverse activity example, spell out which mesh is finer and bring the common-space qualification into §4. A general introduction to blocking would add little. |
| Mathematician unfamiliar with this investigation | May follow the recurrence proofs and still wonder why the offset, bare coordinates and two kinds of tails matter. The change of $d_n$ is particularly costly. | Define the objects by their roles, show the subtracted recurrence, separate the fixed and varying data, and explain the change from $x^{-2}$ to $x^{-1}$. Leave the standard analysis at its current level. |
| Referee | Must decide whether the author has found an unproved implication in [1], established a conditional bound of independent interest, or merely instantiated a weaker problem. Will also need an accountable submission and access to the claimed formal material. | Put the premises and the alleged inference together. Preserve credit and the formalization boundary. Supply the project reference and resolve authorship. Independent source and mathematical verification remain separate referee tasks. |

**Inherent difficulty.** Keeping track of uniformity in two starts, the signed tails in R2, the invariant region in R4 and the finite-to-infinite argument in R5 takes real work. Those are appropriate demands on this audience. Having to reconstruct the signed recursion, discover which norm changed, or find the relevant counterexample by reading past the article’s conclusion is avoidable.

## 7. Separate technical queries

I found **no definite internal contradiction in the principal results** during this editorial reading. The following points merit technical confirmation. They do not warrant changing a theorem on editorial authority.

1. **p. 14, “Both satisfy (9)–(12).”** Taken literally this range includes (11), a conclusion about a pair of responses. The example specifies two maps, starts and activities, but no response maps or estimate (4). The apparent intention is to instantiate (9) and (12) and invoke (13). If so, write “Both trajectories satisfy the local bounds (9) and the initial conditions (12) with $a=C=D=F=\rho=1$ and $q=1/2$.” If (11) is intended as well, specify its response data and justify the application. This looks like a reference-range slip.
2. **pp. 4–5, (6) against H3 and R3.** The internal arithmetic gives $4a$ versus $2a$ under the common normalization. Before publishing this as a criticism, confirm that the $a$, coupling coordinate and index unit in the cited equations are indeed the same, including any conversion of the factor $1/4$. Preserve the existing conditional wording. The manuscript itself raises this objection to [1]. The two results in the comment use different hypotheses.
3. **p. 7, source-specific interlacing and terminal term.** Check the index order and identification maps in (10.78) and the admissibility and terminal conditions behind (9.34)–(9.35) against the cited version. The example proves a point about the displayed estimates. Whether an additional hypothesis supplies the terminal comparison is a source question. Nothing in this reading establishes that such a hypothesis is present or absent elsewhere.

## 8. Preserve in revision

- **p. 2, after (2).** “Indeed the discrete $h$ gains at least $2c$ per step, the sampled $h$ loses at least $B\ell$, and each endpoint costs at most $6A$.” The sentence reconstructs the entire estimate and explains the factor 12.
- **p. 3, after S4.** The distinction between interpolating one sequence and embedding a single map prevents a substantial overreading in two sentences.
- **pp. 6 and 13, reciprocal comparison.** Keep the finite-distance identity, the remark about changes of ordering and the argument excluding a persistent positive reciprocal distance. Together they explain why the estimate is two-sided.
- **pp. 7 and 10, counterexamples.** Keep the explicit $e^{-1}-e^{-2}$ and the three possible responses in the H2 table. In both places readers can decide the relevant implication for themselves.
- **p. 15, beneath the concordance.** “Lean checks mathematical implications. It does not check the reading of the source articles.” Keep this visible in any distribution of the paper.

### Final editorial checks

Read pp. 1 through the revised conclusion with the supplement closed. A researcher should be able to state what the sign test concerns, why H1 leaves H2 open, which assumptions enter each R result, what reciprocal matching guarantees, and why time-one agreement still fails in the example. Then check that every relocated display, reference, result link and concordance entry still points to its intended target. Check any equation inventory in the separate project after renumbering. Preserve the distinction between a failed inference and a false physical conclusion throughout.
