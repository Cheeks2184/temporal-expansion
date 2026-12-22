# Signed residual tails and earlier difference-equation theory

Independent literature check, 22 December 2026. The target was R2 of the manuscript at
`8286be6`, compared with the concern in the external review at `28032ae`.
This is a source assessment, separate from the verified statements in
`FSComment/Cancellation.lean`. Paper numbers below belong to the linked versions.

**Assessment.** Treat R2 as a routine application of classical summability ideas
to the two trajectories. The signed remainder calculus and the first absolute
moment estimate already occur in greater generality. The reverse implication
uses the same scalar estimate as R1 after a change of unknown. I found no basis
for a claim of priority for the combination, or for presenting it as a new
general theorem on asymptotic integration. The checked Trench theorem answers
a different question. The inaccessible texts below leave textual priority open.

## What would count as the same result?

Write $D=x-y$, $d=a(x^2+xy+y^2)$, $e=r(x)-r(y)$ and
$E_n=\sum_{j\ge n}e_j$ in natural order. The common positive equivalents
$x_n,y_n\sim (2an)^{-1/2}$, $a>0$, give $(n+1)d_n\to 3/2$. R2 concerns the
**given** pair, without a choice of mode at infinity or a pointwise envelope on
the error. It establishes existence of the ordered tails and tests
$D\in\ell^1$ exactly by $E\in\ell^1$.

The test for equivalence in another notation is
$\Delta D=e-dD$, $E=r(e)$, where $r$ now denotes the ordinary remainder
operator. The two identities to look for are $E=r(dD)-D$ and the forced
iteration of $Z=D+E$ with multiplier $1-d$ and forcing $dE$. These are the
identities in R2. The ordered limit in the first follows from $D\to0$ and
absolute summability of $a(x^3-y^3)$. The forward implication uses the bounded
factor $(n+1)d_n$. For the converse the same factor controls the weighted
forcing in R1 and its limit exceeds one, providing the positive margin in the
telescoping estimate. Cancellation concerns **where the absolute value is
taken relative to the weighted test in R1**. In particular, $e_n=E_n-E_{n+1}$
already rules out an interpretation allowing a genuinely conditionally
convergent error series on the successful side of the test.

## Closest general machinery

* J. Migda, [*Iterated remainder operator, tests for multiple convergence of
  series, and solutions of difference equations*](https://doi.org/10.1186/1687-1847-2014-189),
  §§3–4, and [*Qualitative approximation of solutions to difference
  equations*](https://arxiv.org/pdf/1501.06187v1), (2), (4), Lemmas 2.2
  (07)–(08) and 5.9. The latter full text makes the comparison particularly
  direct. For $A(t)=\{w:\sum_{n\ge1}n^{t-1}|w_n|<\infty\}$, the lemma gives
  $r^m A(t)\subset A(t-m)$ for $t\ge m+1$. Set $m=1,t=2$ and shift the
  origin by one. This is exactly the weighted tail estimate on $dD$.
  The inverse identities for $\Delta^m,r^m$ on null sequences and sequences
  with convergent iterated sums supply the signed telescoping. Migda's
  Theorem 7.2 on polynomial approximation takes both coefficients in the
  first space of an evanescent asymptotic pair. In the direct order-one
  application with $(A(2),A(1))$ the coefficient $d_n\sim3/(2n)$ fails the
  first-space condition. That theorem does not supply the stability part here.
* Another formulation uses matrices acting on absolutely summable sequences.
  [Knopp and Lorentz (1949)](https://doi.org/10.1007/BF02036747), accessible
  here through the explicit statement in [J. DeFranza (1982), p. 447](https://doi.org/10.4153/CMB-1982-064-4),
  characterize those matrices by uniformly bounded absolute column sums.
  The column indexed by $j$ of the tail map $D\mapsto r(dD)$ has mass
  $(j+1)|d_j|$. In the other direction the telescoping inequality in R1 bounds the response of the
  eventually positive forward iteration for $Z$ to each unit input in
  $E$, including the factor $d_j$. This is the elementary endpoint behind
  the Hardy/Copson analogy. No $1<p<\infty$ Hardy inequality by itself
  establishes this endpoint. [J. A. Fridy (1974), Theorem 2](https://purl.pt/2740/1/j-5293-b-vol33-fasc3-art3_PDF/j-5293-b-vol33-fasc3-art3_PDF_01-B-R0300/j-5293-b-vol33-fasc3-art3_0000_capa1-145_t01-B-R0300.pdf)
  tests equivalence to absolute summability for a lower triangle with
  nonpositive off-diagonal entries and strictly positive lower limit of the
  signed column sums. The natural map $D\mapsto -E$ is upper triangular
  and its column sums approach $1-3/2$. Direct use of that theorem fails.

## Trench and the citation chains

1. **Author's full text inspected.** W. F. Trench,
   [*Asymptotic behavior of solutions of Poincaré difference equations*](https://doi.org/10.1090/S0002-9939-1993-1184088-5),
   Proc. AMS 119 (1993), 431–438,
   [author PDF](https://www.researchgate.net/profile/William-Trench/publication/242145074_Asymptotic_Behavior_of_Solutions_of_Poincare_Difference_Equations/links/54526c510cf2cf51647a42b3/Asymptotic-Behavior-of-Solutions-of-Poincare-Difference-Equations.pdf).
   Theorem 3, (1), (8)–(11), treats a homogeneous order-$N$ recurrence with
   distinct nonzero limiting characteristic roots and a selected root of
   isolated modulus, ordered by increasing modulus. For each coefficient
   perturbation $p_i$ it assumes convergence with tails $O(\phi(m))$
   and $\sum_{j\ge m}|p_i(j)|\phi(N+j-i)=O(\psi(m))$, for decreasing-to-zero
   majorants with $\psi=o(\phi)$. For $r>1$ it also requires eventual
   nondecrease after multiplying both majorants by $\rho^m$ for some
   $1<\rho<|\lambda_r/\lambda_{r-1}|$. It gives a solution
   $\lambda_r^m(1+O(\phi(m)))$. Lemma 1 controls geometrically weighted
   sums by summation by parts. The paper compares Evgrafov, Gelfond–Kubenskaya
   and Coffman under absolute convergence. In the order-one homogeneous
   part of R2 the coefficient perturbation itself has divergent sum.
   Adjoining a constant coordinate for the forcing also repeats the limiting
   unit eigenvalue. Neither reading supplies the required equivalence.
2. **Partial access.** Trench,
   [*Asymptotic behavior of solutions of a linear second-order difference equation*](https://doi.org/10.1016/0377-0427(92)90240-X),
   J. Comput. Appl. Math. 41 (1992), 95–103.
   The [indexed abstract and citing excerpt](https://www.researchgate.net/publication/255670087_Asymptotic_behavior_of_solutions_of_a_linear_second-order_difference_equation)
   describe the scalar second-difference equation with multiplicative
   potential (up to sign convention). Convergence of $\sum j p_j$, possibly
   conditional, with an additional rate/smallness condition yields a pair
   $y_{1,n}\to1$, $y_{2,n}/n\to1$ and estimates of first differences.
   Those advertised conclusions differ from an absolute sum test for an
   additive forcing. I could not verify the exact additional condition or
   rule out a relevant intermediate lemma. A later result should not be
   silently substituted for this one.
3. **Follow-up checks.** Trench's [1994 system extension](https://doi.org/10.1016/0898-1221%2894%2900119-7)
   is described in the [author's publication listing](https://www.researchgate.net/profile/William-Trench)
   as sufficient conditions for an eigenmode of $y_{m+1}=(A+P_m)y_m$.
   The [2001 second-order paper](https://doi.org/10.1006/jmaa.2000.7305)
   is recast, with explicit warning about the change of formulation, in
   N. A. Chernyavskaya and L. A. Shuster,
   [arXiv:0705.3014v1](https://arxiv.org/pdf/0705.3014v1), Assertion 1.1,
   Theorem 1.1 and §8. For recessive/dominant $u,v$ of the nonoscillatory
   unperturbed equation and potential increment $\sigma$, the recast
   hypotheses are convergence of $J=\sum\sigma_nu_nv_n$, plus the absolute
   sum and normalized tail smallness of (1.10)–(1.11) involving the envelope
   of tails of $J$ and $C_n=(v_n/u_n)\sum_{k\ge n}\sigma_ku_k^2$.
   The target consists of a perturbed fundamental pair satisfying the ratios
   and first-difference asymptotics (1.4)–(1.6).
   Trench's [Part II](https://doi.org/10.1016/S0022-247X%2802%2900265-2)
   [abstract](https://www.researchgate.net/publication/243012776_Linear_perturbations_of_a_nonoscillatory_second_order_difference_equation_II)
   treats convergence of $\sum\sigma_n v_n^2$ without an additional absolute
   condition. Chernyavskaya–Shuster's own Theorem 1.3 gives a necessary and sufficient condition.
   For the narrow problem, including the extra weighted square condition
   (1.*), require convergence of $J$ and finiteness of
   $\sum |C_{n+1}|^2/(r_nu_nv_{n+1})$ or the equivalent test using (1.15).
   Both the unknown and the norm tested are different. This result is useful
   evidence against attributing a new general signed-tail method to R2.
4. **Nonhomogeneous systems.** R. Medina and M. Pinto,
   [*Asymptotic constancy of solutions of systems of difference equations*](https://doi.org/10.1155/S0161171296000701)
   ([text](https://www.researchgate.net/publication/26536000_Asymptotic_Constancy_of_Solutions_of_Systems_of_Difference_Equations)),
   Theorem 1, (3.1)–(3.6), uses convergence of weighted tails for every
   perturbation in a weighted supremum ball and a contraction bound there.
   It gives an eventually unique solution approaching a prescribed vector at
   the specified weighted rate. It explicitly credits Trench's differential
   equations work. M. Pituk's [nonhomogeneous recurrence system](https://doi.org/10.1006/jmaa.2001.7797)
   ([abstract](https://www.researchgate.net/publication/243012753_Asymptotic_Behavior_of_a_Nonhomogeneous_Linear_Recurrence_System))
   has exactly the additive form $(A+B_n)x_n+g_n$ but requires a simple
   dominant eigenvalue $\lambda_0$, $\sum\|B_n\|<\infty$ and
   $\sum |\lambda_0|^{-n}\|g_n\|<\infty$ for its initial-data asymptotics.
   Again $B_n=-d_n$ fails the coefficient assumption.

## Coverage and limits

I searched by author, title, DOI and phrases including *conditional
summability*, *Poincaré recurrence systems*, *asymptotic equilibrium*,
*Hartman–Wintner*, *nonhomogeneous linear recurrence*, *iterated remainder*,
*difference asymptotic pairs*, *weighted mean*, *Hardy/Copson*, *Mercerian*
and *absolute summability*. I followed references from the papers above
and screened the OpenAlex citing lists for
[1992](https://api.openalex.org/works?filter=cites:W2036340571&per_page=100)
and [1993](https://api.openalex.org/works?filter=cites:W1996740555&per_page=100)
(6 and 17 records respectively at retrieval). These lists are incomplete.
Crossref, the Trinity and ResearchGate publication lists, Semantic Scholar and
publisher pages helped identify the records.

The AMS endpoint failed here, but the author's 1993 PDF was readable. For
1992, the [publisher](https://www.sciencedirect.com/science/article/pii/037704279290240X/pdf)
returned a download interstitial, the Elsevier API returned metadata and
both OpenAlex and Semantic Scholar pointed back to the publisher. The Trinity
personal site timed out. OpenAIRE linked an inaccessible file (HTTP 403),
and the Internet Archive title and journal-year query yielded indexes only.
I found no separate open copy. The original
Knopp–Lorentz article was subscription-only. The 1994, 2001, 2002 Trench
and Pituk comparisons above use abstracts or later statements as indicated.
For the downloaded preprints the SHA-256 digests were
`6bb55b07de3bb7c51d199cdcc358d63b6ced9e6c1d933fd0966b60307324bbe8`
(0705.3014v1) and
`98322c1249271436d9435dbb0ec3be1a097f1e5c0decc37b2c593396fb3e49ce`
(1501.06187v1). No third-party files are redistributed. A report of an
equivalent result should specify the treatment of the harmonic drift, the
additive error, and both directions for the given solution.
