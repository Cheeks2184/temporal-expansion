# Independent audit of the variable-aspect purity test

GPT-6.3 Astra, extra-high effort, 16 December 2026. I reviewed [purity-improvement.md](purity-improvement.md), SHA-256 `032f236f03a859439341c1ae42d0a1ba7682f99b80738b8b0b98e212509241e2`. Equation numbers without a prefix refer to that file. [The earlier proof](../proofs/purity.md) was context only.

**Verdict.** I find the implication and all nine numerical rows valid under the stated ordinary-trace, tuning and reconstruction hypotheses. The first row really does have a positive margin, albeit a small one. The rate is in units of inverse **spatial** seed length. I find no estimate here establishing any of the seeds for the weak-coupling Wilson integral. This is an analytic review and an independent interval calculation, with no kernel replay or independent verification of the underlying continuum construction.

Two additional results below merit separate review. The vacuum-weight conversion at the stated minimal score works down to a sharp aspect between 1.79316678 and 1.79316679 for the unrounded propagation aspect. Also, the trace conclusion forces agreement of phase means on the tested words. This latter constraint can matter even when each phase separately has a gap.

## 1. The binary comparison and the two changes of time

Fix the entire transverse section, including any unequal sides. At the starting time \(T\) use the normalized eigenvalue powers \(p_i\), counting multiplicities. All the comparisons use nonnegative eigenvalues. Finite \(Z(T)>0\) suffices for the higher powers and all arguments below allow countably many states.

* For \(r>1\) the hypothesis in (1) puts \(M_r>2^{1-r}\). Since \(M_r\le p_0^{r-1}\), the top is unique. Concentrating the remaining mass increases \(M_r\), and \(u^r+(1-u)^r\) increases on \([1/2,1]\). This proves (1), including the **sum** of excited odds. A bound just on the first excited eigenvalue would lose this conclusion.
* At the exact binary comparison let \(a=1/(1+y)\), \(c=1-a\). Then \(p_0\ge a\) and every other \(p_i\le c\). Under the probability weights \(p_i\), the random variable \(p_i^{r-1}\) has the same mean as the corresponding binary variable and is supported outside the open interval between its two nodes. A concave function lies below the extended secant there, and a convex one above. Applying this to the exponent \((v-1)/(r-1)\) gives both signs in §2. Handle \(v=1\) and a point mass directly. In (2) the numerator is bounded **below**, the denominator **above**. The binary ratio is exactly \((1+y^b)/(1+y^\alpha)^{b/\alpha}\). Its negative log is increasing in \(y\). This also covers unchanged lower time \(\alpha=1\).
* For the initial change from \(t\) to \(T_R\), a general \(b\) need not straddle the new moment orders. The detour through (3) is sound. Write \(d=\sum z_i\), \(a=q/r\) in this paragraph. For \(d>0\) the deficits \(D_v=d^v-\sum z_i^v\) equal \(d^v\sum u_i(1-u_i^{v-1})\), \(u_i=z_i/d\). Concavity of \(s\mapsto1-u^s\) gives the ratio bound in §2. Here \(r\ge3/2\) follows from \(T_R\le R/r_*+1\) and \(R\ge12\). Thus \(d^{q-a}\le e^{-w/3}\) and \((q-1)/(a-1)=r(q-1)/(q-r)\le r/(2-r)\) for \(q\ge2\). The resulting \(D_q\le rD_a/2\) pays for both signs since the change relative to one excited weight is at most \(-rD_a/(1+d^a)+D_q\). Zero tail is immediate. Merging without any change of time would fail for every genuinely split tail.
* For the final change after growing a cube, apply (2) on the **new** spatial section but with the old time endpoints. The ratio of lower endpoints is \(1\) or \(1+1/T_L\), always at most \(r=L/T_L\) here. The upper exponent is \(sr\). Hence the new aspect is \(sr/\alpha\), and raising the odds to \(\alpha\) cancels the rounding exactly in the score. No noninteger geometry is needed.

The finite-dimensional moment extrema occur in [Sakai and Iwata, Theorem 1, (244)–(246)](https://arxiv.org/pdf/1605.00019v2#page=22) (arXiv nonexclusive distribution license). Their \(w_n\) is binary in the range used here. The secant proof avoids a truncation argument. The coupled quotient and the comparison from a vacuum weight require the indicated additional steps.

## 2. How close can the initial aspect come to the propagation aspect?

**Additional analytic check and sharpness result.** Put \(r=44/25\), \(w_0=6.8047\), \(x=e^{-w_0/r}\), \(y=e^{-w_0}\). At \(r<q\le2\) define
\[
 \Delta(q)=r\log\frac{1+x\,2^{1-q/r}}{1+x}
             -\log\frac{1+y\,2^{1-q}}{1+y}.
\]
For all spectra satisfying (3) at \(w_0\), the claimed start at exact aspect \(r\) holds **if and only if** \(\Delta(q)\le0\). This comparison concerns the absolute vacuum odds, independently of the method used to certify them. Its threshold is not an optimality theorem for a purity bootstrap.

Here is a proof. Write \(a=q/r>1\), \(d=e^{-w_0/q}\). Split one excited weight \(m\le d\) into \(pm,(1-p)m\) with \(0<p\le1/2\), leaving all other excited weights unchanged and total at most \(d\). Let \(B_v\) denote one plus the sum of the \(v\)-th powers before splitting, \(S_v(p)=1-p^v-(1-p)^v\). Set \(u=m^a S_a/B_a\), \(v=m^q S_q/B_q\). For a positive weight, the change in the log deficit is
\[
 r\log(1-u)-\log(1-v)\le0
 \quad\Longleftrightarrow\quad
 \frac vu\le\frac{1-(1-u)^r}{u}.
\]
The right side decreases with \(u\) by concavity of the numerator. Both \(u\) and \(v/u\) are maximized by splitting the single weight \(d\) equally.

1. For \(u\), use \(B_a\ge1+m^a\) and \(S_a(p)\le S_a(1/2)\).
2. For \(v/u\), use \(B_a\le1+d^a\), \(B_q\ge1+m^q\) and monotonicity of \(m^{q-a}/(1+m^q)\) when \(m^q\le r-1\), valid since \(d^q=e^{-w_0}\). It remains to maximize \(S_q/S_a\).
3. On \(0<p<1/2\) the derivative ratio \(S_q'/S_a'\) increases in \(p\). Indeed, with \(z=1-2p\), up to a positive constant it is the ratio of \((1+z)^h-(1-z)^h\) for \(h=q-1\) and \(h=a-1\), respectively. For \(0<h<1\) the odd coefficients \(2\binom h{2j+1}\) are positive. The ratios of numerator to denominator coefficients decrease in \(j\), since each next ratio introduces factors \((k-q+1)/(k-a+1)\) for \(k=2j+1,2j+2\). Thus the quotient decreases in \(z\) by cross-multiplying the two series at two arguments and pairing indices. At \(q=2\) the numerator has only its linear coefficient. Integrating from zero makes \(S_q/S_a\) a weighted average of this increasing derivative ratio, so its maximum is at \(1/2\).

The most stringent **sign test** therefore comes from the split with change \(\Delta(q)\). This need not maximize the numerical change when all changes are negative. If it passes, split an initial mass equal to the actual total successively into the prescribed weights. For an infinite tail the remaining lump tends to zero, so the two power sums converge. The starting binary deficit increases with mass up to \(d\). Conversely the equal split at \(d\) realizes the displayed change. The same sufficiency holds for every \(w\ge w_0\) since all allowed masses are then smaller and the split comparison holds throughout the original interval.

The derivative of \(\Delta\) is \(\log 2\) times the difference of the fractions \(s/(1+s)\) at \(s=y\,2^{1-q}\) and \(s=x\,2^{1-q/r}\), in that order. It is strictly negative. The interval replay below brackets its unique zero. Hence \(q\ge1.79316679\) suffices together with the proposal's proof for \(q\ge2\). To cover the ceiling in \(T_R\), first use the exact \(R/r_*\) as a scalar power of the original spectrum. Then use (2) with input order and upper exponent both \(r_*\), lower exponent \(T_R/(R/r_*)\). The resulting score is unchanged.

**Symmetric counterexample below the threshold.** For a rational \(q\) between \(r_*\) and the crossing choose \(R\) so that \(R/r_*\) and \(R/q\) are integers. The array
\[
 Z(L_1,L_2,L_3,L_4)=1+2\exp(-c L_1L_2L_3L_4),
 \qquad c=(w_0+q\log 2)/R^4
\]
is an ordinary trace in each direction with a simple top. At the seed its two excited weights are exactly \(d/2,d/2\) relative to the vacuum. Thus (3) holds at equality and the desired start fails by \(\Delta(q)>0\). This disproves the unrestricted conversion alone. It gives no counterexample to the table, a physical gap, or Wilson dynamics.

## 3. Rectangles, induction and physical scale

For the periodic isotropic Wilson action at nonnegative coupling, \({\rm ReTr}\,U\) is half the sum of the representation and dual characters. The positive-coefficient exponential series therefore gives positive link convolution by decomposing tensor products. Spatial half-weights sandwich the link operator, and temporal Haar integration gives a commuting orthogonal gauge projection. The full invariant space retains every allowed flux sector. The continuous kernel on a compact slice is Hilbert–Schmidt, so all required integer powers have ordinary traces. Gluing the boundary halves counts each spatial plaquette once. Rotation works at fixed coupling with the same normalized Haar factors. These checks would need repeating for a restricted-sector trace or an improved action.

For one spatial increment the exact discarded term in (4) is \(rD_s^{\rm space}\), where \(D_s^{\rm space}=-\log\sum p_{\rm space}^s\) at length \(L\) on transverse section \((T_L,c,d)\). Indeed
\[
 A_{\rm after}= -\log M_{sr}^{\rm before}-rD_s^{\rm space}.
\]
The long-time term uses \(Z(L,sL,c,d)=Z(sL,L,c,d)\), even if \(c,d\) are unequal or already frozen. The moment on the right uses the **pre-increment** time spectrum on \((L,c,d)\). The identity requires the same bare action on every such box. Discarding the spatial term is exact only for a rank-one spatial spectrum at \(s>1\). Binary time extremality alone cannot prove sharpness of the iteration. The same exchange gives \(Q_t\le P_2(t,2t)\) with factors of powers \(8,4,2,1\), as in [Grover v1, §III, (13)–(14)](https://arxiv.org/pdf/2611.07400v1#page=5) (CC BY 4.0). His \(d=3\) gives \(2(2^{d+1}-1)^2=450\). [FractionalSteps.lean at 8cbd1a5](https://github.com/anaxia-research/4Y-M/blob/8cbd1a565f86f4d5f52b4b38c86d199abf7a4db7/YangMills/FractionalSteps.lean) already uses fractional elongation via a convex dual free energy. I checked its statements only. No priority claim follows.

For (5) differentiate the implicit equality only while the solution lies below the proposed cap. The numerator of \(d\log y/ds\), divided by \(r\), decreases in \(s\) at fixed input, and at \(s=1\) increases with input by the displayed derivative in §3. Substituting the larger output there gives \(g_r(y)\). The first term of \(g_r\) is a product of increasing positive factors in \(y\). The second uses the decreasing function \(u/(e^{(r-1)u}-1)\) at \(u=-\log y\). Both decrease with \(r\). Before a first cap hit, the three log increases sum to at most \(3g_{r_-}(x_+)/L<\epsilon\). The initial log odds are at most \(-w/r_*\). A failure of inversion would first pass this cap since \(H_r\) is strictly increasing below 1. A zero input propagates directly.

Consequently \(w_{L+1}\ge s(w_L-C/L)\). The shifted inequality (6) uses \(sC\le\bar C\), giving \(w_M\ge\bar C+(M/R)(w-\bar C)\). Raising the entire excited sum bound at \(T_M\) to \(M/T_M\) gives (7), with time \(M\) also in the frozen-side variant. These bounds control multiplicity as well as the first ratio. For example the rank-one case passes every test, so a nonempty excited physical sector remains a separate hypothesis.

For a finite restart list, length ratios converge to \(1+(w_{i+1}-w_i)/F(w_i)\), by (6) with the indicated ceiling and vanishing \(\epsilon\). Since \(F\) increases, all denominators stay positive. Let \(D\) be the product of these limiting length ratios, \(K=F(w_k)/D\). For every \(0<\mu<K/B\), eventually for every sufficiently large period and then for all sufficiently fine meshes at that period, the last restart fits the target and
\[
 -a_N^{-1}\log u_1\ge\mu,\qquad
 \delta_M\le e^{-\mu a_N M}.
\]
Indeed \(a_NR\le B+o(1)\), the finite product tends to \(D\), and \(a_N M=\ell_0P_p\) diverges in the **outer** limit. Use slightly weaker bounds at finite cutoffs, take the mesh limit at fixed large period, then grow that period. The strict arithmetic slack permits a row specified by ordered liminf. The trace need only vanish in the ordered limit. Decreasing any positive \(F\) in (9) lowers the certified rate. No ceiling disappears by taking infinitely many restarts inside a finite-volume estimate.

## 4. Observable passage and a phase restriction

I checked the cited definitions at November revision `c1bb5a5566b2bad9d593980d470439f815895317` (Apache 2.0), in particular [literal reflection](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonProof/NativeSupport/IssuedRuns/FinalWilsonData.lean#L36-L60), [nearby-node convergence](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/FiniteVolume.lean#L33-L43), [the outer limit](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Existence.lean#L20-L32) and [phase mixture and support](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L144). I condition on the ordered heat pairing, vacuum and density in [window §§1–2](../proofs/window.md).

Orient the slab kernels so the cyclic time order is the reflected word, \(k\) empty steps, then the positive word. With final boundary as row this gives \(A U^k A^*\) for positive-word insertion \(A\). The contribution of \(i>0\) to \(Z'C_M(k)\) pairs \(u_i^{M/2}\) with \(u_i^{M/2-2h-k}(X_k)_{ii}\). The squares in the second factor occur on the diagonal of \(Z'B_M(k,d)\), all other summands being nonnegative. The half-powers here are scalars even for odd \(M\). This confirms the square root and normalization in (10). The ground-ground term cancels, the remaining ground row is bounded by \(u_1^{k-k_0} C_M(k_0)\), and the subtracted excited rows have the right sign to discard.

The repeated pair at fixed \(d\) needs only separated, bounded-region configurations. The bare kernels need no uniform norm bound. For each fixed physical time the trace error disappears in the ordered limits above. A bump in a compact subinterval of \((0,\mu)\) has continuous phase integrals by polynomial approximation in \(e^{-\ell_0 E}\) and bounded total word mass. Any positive value gives positive average by full support, contradicting (10) at arbitrarily large fixed times. Density then excludes that interval throughout the represented physical space. Taking \(\mu\uparrow K/B\) costs no factor of two.

**Additional implication.** One can also center at the torus mean \(m_M=\operatorname{Tr}(AU^{M-h})/Z'\), replacing \(A\) by \(A_c=A-m_M U^h\). All required centered moments converge by finite expansion at separated points. The zero trace and Cauchy–Schwarz give
\[
 |(A_c)_{00}|^2\le\delta_M\sum_{i>0}u_i^{M-2h}|(A_c)_{ii}|^2
 \le\delta_M Z' C_{M,c}(k_0).
\]
The last step keeps the diagonal of the ordinary two-slab sum. Thus the centered \(C_{M,c}(k)\) itself satisfies the right side of (10) with centered moments and the additional term \(\delta_M C_{M,c}(k_0)\). Its limiting large-time value is zero. The vacuum contribution in the phase mixture is the variance of the phase word means, so this variance vanishes. Continuity and full support give identical means for each such word in all represented phases. This strengthens the obstruction from a persistent mixture with different local expectations. It assumes no uniqueness of all possible thermodynamic limits.

## 5. Information and the Wilson integral

With gauge averaging, symmetric half-weights and normalized Haar, the Wilson half-transfer \(K\) is real, symmetric and pointwise nonnegative. This last property matters since the square root of the joint density is the **pointwise** absolute value of \(K\) divided by \(\sqrt Z\). The integral operator of \(\sqrt f\) therefore has squared singular values \(p_i\). Its leading singular vectors can be chosen nonnegative by taking absolute values in the variational problem. A trial product affinity at least \((1+e^{-w/q})^{-1/2}\) suffices. This is the compact-kernel version of [Lapidoth and Pfister, Lemma 6](https://www.mdpi.com/1099-4300/21/8/778) (2019, CC BY 4.0), the finite-alphabet \(J_{1/2}\) formula. Taking marginals and applying Jensen gives the stated \(X\le I\) with natural logarithms. The replica integral is \(\operatorname{Tr}K^4/Z^2=P_2\). Swapping the two \(y\)'s interchanges \(D,D'\) and leaves the bounded statistic invariant, giving the proposed expectation.

Three qualifications affect a practical test.

* At fixed \(R\) and score, **larger \(q\) makes the exact vacuum test more restrictive**. Moving to any longer time raises the individual odds to a power \(\eta\ge1\), so their sum is at most the old sum to that power. The analogous assertion for fixed \(b\) and its exact binary threshold follows by (2) with input order \(b\), lower exponent \(\eta\le b\), upper exponent \(b\eta\), iterating for longer jumps. Thus the smaller numerical thresholds at short times do not by themselves make an easier spectral hypothesis. Conversely, at one time a higher moment order relaxes the binary test by the convex side of the secant comparison.
* The Shannon test can be arbitrarily wasteful. For a diagonal half-kernel giving a shared label of probabilities \(1-s,s/n,\ldots,s/n\), \(0<s<1/2\), one has \(X=-\log(1-s)\) but \(I=-(1-s)\log(1-s)-s\log s+s\log n\). These are finite transfer examples. Conversely, discarding this label gives zero measured information while retaining its full transfer cost. A coarse marginal has the wrong inequality to certify the full-slice upper bound.
* Differentiating \(\log Z\) gives \(6tR^3(p-1)\). At zero coupling \(Z=1\), so the sign and factor \(6btR^3\) in the integrated difference are correct. At \(q=b=4\) a budget \(0.667\) requires control on the scale \(0.667/(6R^4)\) for the signed integral. The bounded replica statistic still uses integrated kernels. Neither a bulk pressure estimate nor sampled correlations of a few fields control the missing quantity.

## 6. Recomputed constants

I ran the embedded rational checks unchanged. The positive exponential tail is bounded by the geometric majorant starting at term 81. Alternating signs in the logarithm require lower enclosures on its negatively signed powers, as used. The lower exponential endpoint gives the **upper** binary purity threshold. I also used Arb independently on the untruncated functions, with the same integer grid of restarts. Entries below are conservative lower bounds for the initial purity slack and the ideal finite-list rate \(K\). The proposal's extra rounding of \(F\) explains the small difference between its replay and this one.

| \(q,b\) | input | slack greater than | restarts | \(K\) greater than |
|---|---:|---:|---:|---:|
| 2,2 | .937633 | .000000676 | 117 | .00083803 |
| 2,2 | .938 | .00000979 | 57 | .103906 |
| 2,2 | .94 | .00000913 | 41 | .364541 |
| 2,2 | .95 | .00008986 | 26 | 1.158296 |
| 2,2 | 449/450 | .000000374 | 3 | 8.260996 |
| 4,2 | .74 | .00030962 | 55 | .119957 |
| 4,2 | .75 | .00004369 | 31 | .752637 |
| 4,4 | .513 | .00005228 | 57 | .098145 |
| 8,2 | .581 | .00018777 | 57 | .103906 |

For the first row \(F(6.8047)\) is about \(1.27660\cdot10^{-5}\), and the limiting length multiplier for this list is about 13,253. This is a sufficient construction, with no lower bound on necessary lattice sizes. For example, using \(\epsilon=4/R\), (6) already has positive initial margin at \(R=3{,}000{,}000\) for that score and \(R=2000\) for 6.82. These are finite **initial** checks, distinct from the asymptotic restarted rates. The fixed-aspect zeros are bracketed below. I have not certified a global optimizer over aspects.

Independent replay with Python 3 and `python-flint==0.9.0`, one numerical thread. Each printed line for a row gives the count, slack, limiting length multiplier and rate. The last two lines are the finite starting margins.

```python
from flint import arb as A, ctx
ctx.prec, ctx.threads = 176, 1
r = A(44)/25
def g(x, r):
    y = x**r
    return (1+x)*((1+y)*(1+x).log()-y*x.log())/(x-y)
def F(w, h=r):
    return w-3*h*g((-w/h).exp(), h)
def check(q, b, n, p, m):
    N = 10**8
    z = (-A(n)/N/q).exp()
    slack = p-(1+z**b)/(1+z)**b
    assert slack > 0
    length, steps = A(1), 0
    while n < 16*N:
        d = (n-680469000)//8
        f = F(A(n)/N)
        assert d > 0 and f > 0
        length *= 1+A(d)/N/f
        n += d
        steps += 1
    rate = F(A(n)/N)/length
    assert rate > A(m)
    print(steps, slack.str(11), length.str(11), rate.str(11))
check(2,2,680470000,A('.937633'),'.0008')
check(2,2,681700000,A('.938'),'.10')
check(2,2,688700000,A('.94'),'.36')
check(2,2,727000000,A('.95'),'1.15')
check(2,2,1360000000,A(449)/450,'8.26')
check(4,2,682000000,A('.74'),'.11')
check(4,2,705000000,A('.75'),'.75')
check(4,4,681600000,A('.513'),'.098')
check(8,2,681700000,A('.581'),'.10')
assert F(A('6.80469175')) < 0 < F(A('6.80469176'))
assert F(A('6.97075'),A(2)) < 0 < F(A('6.97076'),A(2))
assert (-A('6.8047')/3).exp() < A(3)/25
for q,c in [(4,'.167'), (2,'.0325')]:
    assert (1+(-A('6.82')/q).exp()).log() > A(c)
assert -A('.513').log() > A('.667')
w = A('6.8047')
def split(q):
    x, y = (-w/r).exp(), (-w).exp()
    return r*((1+x*2**(1-q/r))/(1+x)).log()-((1+y*2**(1-q))/(1+y)).log()
assert split(A('1.79316678')) > 0 > split(A('1.79316679'))
for W,R in [(w,3000000),(A('6.82'),2000)]:
    L = A(R)
    x = (-W/r+4/L).exp()
    C = 3*r*g(x,r/(1+r/L))
    assert x < 1 and C < 4*r and W > (1+1/L)*C
    print((W-(1+1/L)*C).str(11))
```
