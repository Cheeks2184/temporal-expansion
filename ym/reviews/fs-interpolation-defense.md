# Can a continuously differentiable curve recover the ascending step law?

**Independent adversarial review, 22 December 2026.** I examined the [comment](../critique/faizal-shabir/paper.tex) and its formal statements at `31cd9fecc6243396287e075329a91035f12d13ea` against the main article of [Faizal–Shabir v1](https://arxiv.org/pdf/2606.19362v1#page=125). The four local source fingerprints match the [source record](../critique/faizal-shabir/SOURCES.md). This is a paper proof. I did not run Lean.

**Verdict.** The ascending fifth-order step law is equivalent to existence of an exact positive $C^1$ interpolant satisfying the fifth-order differential bound on a tail. Arbitrary oscillations in the bounded remainder are harmless. The normalized leading equivalent is strictly weaker, even with (10.55) and an absolutely summable error in the inverse-square increments. The repair changes the interpolant in Theorem 10.7 and requires more than (10.63).

## Precise claim and proof

Fix $B,M>0$, $b>1$, $\ell=\log b$, $a=B\ell$. Let $x_n$ be eventually positive with $x_n\to0$. Write $t=\log(\mu/M)$, $t_n=n\ell$ and
\[
 h_n=x_n^{-2},\qquad d_n=h_{n+1}-h_n-2a,\qquad
 R_n=\frac{x_{n+1}-x_n+a x_n^3}{x_n^5}.
\]
All statements may discard finitely many initial cells. The following are equivalent.

1. $|R_n|\le K$ for every $n\ge N$ with one finite $K\ge0$.
2. There is one positive $C^1$ function $f$ on a whole momentum tail, tending to zero, with $f(Mb^n)=x_n$ at all sufficiently late nodes and $|\mu f'(\mu)+B f(\mu)^3|\le C f(\mu)^5$ throughout the tail, for one finite $C\ge0$.
3. $h_n|d_n|$ is bounded eventually.

The constants and starting indices may change between statements. In particular the claim does not prescribe a common function for several trajectories.

**From steps to inverse squares.** Put $v_n=a-R_n/h_n$ and $u_n=v_n/h_n$. Then $x_{n+1}=x_n(1-u_n)$. Exact subtraction gives
\[
 h_n d_n=-2R_n+v_n^2\frac{3-2u_n}{(1-u_n)^2}. \tag{1}
\]
Under 1, $v_n\to a$ and $u_n\to0$. Hence 3 holds and $h_n d_n=3a^2-2R_n+o(1)$ without a limit assumption on $R_n$.

**From inverse squares to a curve.** On $t=t_n+\ell s$, $0\le s\le1$, set
\[
 P(s)=3s^2-2s^3,\qquad H(t)=h_n+2as+d_nP(s),\qquad
 f(\mu)=H(\log(\mu/M))^{-1/2}.
\]
The adjacent values agree exactly and both one-sided derivatives of $H$ at each join are $2B$, since $P'(0)=P'(1)=0$. Under 3, $d_n\to0$. Thus $H'=2B+d_n P'(s)/\ell\ge B$ eventually, $H\ge h_n>0$, $H\to\infty$, and $H/h_n\to1$ uniformly within cells. The normalized residual is exactly
\[
 \frac{|\mu f'+B f^3|}{f^5}=\tfrac12 H|H'-2B|
 =\frac{H |d_n|}{2\ell}|P'(s)|. \tag{2}
\]
Since $\max |P'|=3/2$, this proves 2 including the knots. For instance, from 1 the cubic construction works eventually with $C=2(K+3a^2/2)/\ell$ by (1)–(2). No neighboring remainder comparison enters. Restricting to a later open tail avoids any one-sided endpoint convention.

**From the differential bound to steps.** Given 2, write $H(t)=f(Me^t)^{-2}$. Then $|H'-2B|\le2C/H$. On a sufficiently late tail $H'\ge B$, so integration on a cell gives
\[
 |d_n|\le 2C\int_{t_n}^{t_{n+1}}\!H(t)^{-1}\,dt\le 2C\ell/h_n . \tag{3}
\]
With $z_n=(h_n+2a)^{-1/2}$, the derivative bound for $r^{-1/2}$ on $r\ge h_n$ gives $|x_{n+1}-z_n|\le x_n^3 |d_n|/2$. Expanding $(1+w)^{-1/2}$ about zero at $w=2a x_n^2\ge0$ gives $0\le z_n-x_n+a x_n^3\le(3a^2/2)x_n^5$, since the second derivative lies in $[0,3/4]$. Thus 1 holds with
\[
 -C\ell\le R_n\le 3a^2/2+C\ell .
\]
The upper constant is sharp. Take $H'=2B-2C/H$ starting at $H(0)>2C/B$. Its slope stays in $[B,2B]$, giving a global increasing solution, $H/h_n\to1$ uniformly per cell and $h_n d_n\to-2C\ell$. Apply (1). For $C=0$ this includes the exact samples $(H(0)+2an)^{-1/2}$.

### Best possible tail constant

Taking the infimum over admissible curves and tail starts gives
\[
 C_{\inf}=\limsup_n\frac{h_n|d_n|}{2\ell}
 =\frac1\ell\limsup_n |R_n-3a^2/2|
\]
under 1. The lower bound is (3). For the upper bound replace $P$ by the integral from $0$ to $s$ of
\[
 p_\epsilon(r)=\frac{\min\{r/\epsilon,1,(1-r)/\epsilon\}}{1-\epsilon},
 \qquad 0<\epsilon<1/2 .
\]
This continuous function vanishes at both ends, has integral one and maximum $1/(1-\epsilon)$. For each $C>C_{\inf}$ first take $\epsilon$ small and then move the starting index out in (2). The infimum need not be attained. For Euler steps $x_{n+1}=x_n-a x_n^3$ with $0<a x_0^2<1$, the positive decreasing sequence tends to zero. Equation (1) gives $h_nd_n=a^2(3-2u_n)/(1-u_n)^2>3a^2$ at every step, with limit $3a^2$. Equality at $C_{\inf}$ would violate (3).

## Counterexample with convergent offset

Under 3 we have $h_{n+1}-h_n\to2a$, so averaging proves $x_n\sqrt{2an}\to1$. To test the reverse implication, start at $h_0>0$, set $x_n=h_n^{-1/2}$ and iterate $h_{n+1}=h_n+2a+d_n$ with
\[
 d_{4^j}=a\,2^{-j}\quad(j\ge1),\qquad d_n=0\quad\text{otherwise}.
\]
Now $\sum |d_n|=a$, $h_n-2an\to h_0+a$ and the normalized equivalent holds. Writing $\Delta_n=2a+d_n$ and $w_n=\sqrt{1+\Delta_n/h_n}$ gives
\[
 \frac{x_n-x_{n+1}}{x_n^3}=\frac{\Delta_n}{w_n(1+w_n)}\to a .
\]
This gives (10.55) eventually for every fixed $0<c<a$, even the right cubic with $o(x_n^3)$ error. Yet $h_{4^j}d_{4^j}\ge2a^2\,2^j$, violating 3. The example grants the accumulated conclusion in (10.73), without granting a pointwise $O(x_n^2)$ increment error. It strengthens the [earlier alternating-offset test](fs-scale-defense.md) by removing even oscillation of the limiting cubic coefficient.

There is no omitted case with $c\ge a$ and bounded offset. Then $h_{n+1}\ge h_n(1-a/h_n)^{-2}\ge h_n+2a+3a^2/h_n$ eventually. Bounded offset makes $\sum 1/h_n$ divergent, a contradiction.

## Adversarial changes to the quantifiers

- **Weak domain.** A fixed bound restricted to $0<f\le\delta$ suffices because the full tail tends to zero. Even just small exact nodes suffice with continuity and a classical law at all weak points. Below a fixed smaller threshold where $C f^2\le B/2$, the derivative is negative, so a first upward return to that threshold is impossible. Restricting the law to the nodes alone fails. The cubic construction on the sparse example has zero residual at every knot, yet no uniform cell bound. Allowing a separate finite constant on each cell also fails there.
- **Almost everywhere.** Local absolute continuity and an almost-everywhere law suffice in (3). Mere continuity does not. Use the sparse example and replace $P$ by the Cantor staircase. The result is continuous, strictly increasing in $H$, has the exact nodes and $H'=2B$ almost everywhere, yet violates 3. The singular increments evade integration.
- **Approximate nodes.** The exact curve with inverse square $h_0+2Bt$ matches the sparse nodes up to $O(x_n^3)$ by the bounded offset and the mean value theorem. Even this accuracy and ratio convergence fail to give 1. Conversely, the curve constructed under 1 stays within $O(x_n^3)$ of the step value throughout each cell, by monotonicity and the step size. Such closeness gives no derivative estimate for the step function.
- **A prescribed beta function.** A decreasing curve defines a continuous beta function along its own range by inversion. A common analytic beta function is a stronger demand. If $(\mu f'+B f^3)/f^5\to q$, integrating $H'-2B$ yields $h_nd_n\to-2\ell q$, hence $R_n\to3a^2/2+\ell q$. Condition 1 allows $R_n=(-1)^n$ by direct iteration from sufficiently small $x_0$ so that $a/2\le v_n\le3a/2$ and $u_n<1/2$ persist. Positive decrease and the lower speed bound give the zero limit.

## Disposition of the source claim and prior work

[Theorem 10.7, printed p. 123](https://arxiv.org/pdf/2606.19362v1#page=125) places “Equivalently” between (10.63) and (10.64) and explicitly specifies the ascending step function. Its [proof on p. 125](https://arxiv.org/pdf/2606.19362v1#page=127) discusses time units after (10.74) and identifies (10.75) with a derivative up to higher order. The corresponding source lines are 4274–4283 and 4335–4348. Grant the time change in (10.63), using $t_n=n\ell$ there to recover (10.74). With the same raw step count the two equivalents would require $\ell=1$. On open cells the printed derivative vanishes, leaving normalized residual $B/x_n^2\to\infty$. In log momentum the distributional derivative has atoms at jumps and cannot satisfy a bounded fifth-order density estimate either.

The defensible replacement is **(10.75) if and only if some exact $C^1$ interpolation satisfies the law on the ascending tail**. Reading (10.64) as a cell difference also requires (10.75). Reading it only as a leading equivalent loses the fifth-order content. The sparse example addresses the numerical implication alone. If the stronger (10.65)–(10.66), decay of both coordinates and the leading equivalent are granted together, then the geometric activity bound gives $\|K_n\|=O(x_n^4)$ and hence 1. The comment's R3–R4 provide other conditional entry arguments. Nothing here disproves a trajectory satisfying extra constraints or fixes the [different descending comparison at (10.57)](https://arxiv.org/pdf/2606.19362v1#page=122). There is no conclusion about identification or a physical gap.

- [Liu §5, p. 4](https://doi.org/10.5281/zenodo.23850671) already identifies harmonic divergence, the changed activity estimate and the unsupported summation around (10.72)–(10.73). I found no exact-node interpolation argument there. I could not verify the contents of his cited companion [16].
- [Shabir–Gunara–Faizal v1, Appendix I](https://arxiv.org/pdf/2612.30552v1#page=233), Definition I.14, Lemma I.16 and Theorem I.17, give the stronger discrete input (I.55), the reciprocal coefficient $3\beta_0^2-2\beta_1$ in (I.59) and the logarithmic corrections in (I.65)–(I.68). In this notation $\beta_0=a$ and $R_n=\beta_1+O(x_n^2)$. [Hypotheses I.25–I.26](https://arxiv.org/pdf/2612.30552v1#page=240) distinguish coarsening from the inverse scalar ultraviolet step and include $\log L$. The $C^3$ chart there concerns the step map. I found no theorem in Appendix I giving this continuous interpolation of arbitrary sequences with a bounded fifth-order remainder.
- The [earlier project review](fs-sums-defense.md) already gives the log-linear almost-everywhere repair. Matching endpoint slopes is standard Hermite interpolation, as in [Higham §2, (2.1)](https://webhomes.maths.ed.ac.uk/~dhigham/Publications/P5.pdf#page=2). [Corless, Kaya and Moir §2](https://publish.uwo.ca/~rcorless/Dahlquist/Optimal_Residuals_and_the_Dahlquist_Test_Problem.pdf#page=4) discuss minimizing residuals over interpolants. Those are methodological precedents. Here the log step stays fixed and the tolerance scales as the fifth power of a vanishing coupling. I make no priority claim.

At the reviewed revision, [Fifth](../critique/faizal-shabir/formal/FSComment/Profile.lean) is statement 1 with explicit positivity and limit, [Fifth.log_steps](../critique/faizal-shabir/formal/FSComment/Conventions.lean) treats finite differences, and [WeakInterval.both_signs](../critique/faizal-shabir/formal/FSComment/Step.lean) supplies the sampling direction with a sufficient constant. The converse construction, optimal constant and sparse counterexample in this report are independent analytic checks. They are outside the existing formal certification.
