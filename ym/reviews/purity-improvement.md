# A short-side test for the four-dimensional Wilson transfer

Independent research review, GPT-6.3 Astra, extra-high effort, 16 December 2026. I examined [lattice-frontier §2](lattice-frontier.md) at SHA-256 `10f2a529e6f5c0b417df6815f98f5f42c8375daf0951a90c1b346b39979554f1`, Grover v1 and the sources in §7. The inequalities developed below are proposed analytic results with a small rational check, pending independent review. **The required Wilson estimate is open.**

## 1. Result and scope

On spatial side \(R\) and time length \(t\), in sites, write
\[
 P_b(t,R)=\frac{Z(bt,R,R,R)}{Z(t,R,R,R)^b},\qquad q=R/t.
\]
Take one row of this table. Only **one scalar** is needed at each cutoff. The last column is a lower bound on the physical gap times the upper physical length of the *spatial* seed side. The rates are rounded down. Sections 2–4 give the proof and reproducible arithmetic.

| \(q\) | \(b\) | sufficient \(P_b\) | parameter \(w\) | rate times spatial length |
|---:|---:|---:|---:|---:|
| 2 | 2 | 0.937633 | 6.8047 | 0.0008 |
| 2 | 2 | 0.938 | 6.817 | 0.10 |
| 2 | 2 | 0.94 | 6.887 | 0.36 |
| 2 | 2 | 0.95 | 7.27 | 1.15 |
| 2 | 2 | 449/450 | 13.6 | 8.26 |
| 4 | 2 | 0.74 | 6.82 | 0.11 |
| 4 | 2 | 0.75 | 7.05 | 0.75 |
| 4 | 4 | 0.513 | 6.816 | 0.098 |
| 8 | 2 | 0.581 | 6.817 | 0.10 |

For \(q=2\) the same thresholds also suffice on Grover's \(Q_t=Z((2t)^4)/Z(t^4)^{16}\), since \(Q_t\le P_2(t,2t)\) by doubling the spatial directions first. The first row allows a log deficit of about 0.0644 in place of \(\log(450/449)\simeq0.002225\). Using the short-side ratio itself removes three other nonnegative contributions to the deficit. At \(q=4\), the fourth moment allows about 0.667 in the log. The two tori then differ only in time. These advantages concern the required **absolute** precision in a log ratio. Shortening time at fixed spatial size generally excites more states. Larger \(q\) need not make a physical verification easier.

**Wilson and limiting conventions.** Fix any compact group as in [window §1](../proofs/window.md), a faithful unitary representation of dimension \(d\), product probability Haar, periodic untwisted links, zero theta, one term per unoriented plaquette and weight
\(\exp[-\beta_{Np}\sum_\square(1-\operatorname{ReTr}U_\square/d)]\).
Take \(t,bt\) to be integer lengths at least 4. Use the actual coupling of the target \(M^4\) torus, \(M=P_pD_N\), **unchanged on all auxiliary sizes**. Use one-step time, through-slice reflection with oriented-link reversal and conjugation, and the full Gauss-law space including electric flux. The standard Wilson transfer is nonnegative, compact and self-adjoint. Indeed the exponential of the real character is a positive sum of characters of tensor powers and their conjugates, hence defines positive link convolution. Gauge averaging projects onto invariants, with equal half spatial weights on both boundaries. Continuous kernels on a compact slice are Hilbert–Schmidt. Time powers from 2 onward have convergent traces, and axis exchange gives the same description in every direction. The argument requires a *single* symmetric partition function with these traces, each transfer independent of its own length. Extensive constants cancel. Independent normalizations of different sizes can spoil it.

Use \(a_N=\ell_0/D_N\) with \(\ell_0\) fixed independently of the spectral question. At each sufficiently large fixed period along the chosen refinement take the mesh limit first, then take the period to infinity. It suffices that the seeds have \(R\to\infty\) in sites, \(\limsup a_N R\le B<\infty\), \(B>0\), and meet one row in the ordered limit inferior. Equivalently for application, use any strictly interior margins allowed by the row and take them eventually in this order. The displayed rows have slack. Auxiliary lengths can for example be rounded to multiples of \(q\) for integer \(q\). We do not require a fixed lattice size, exact dyadic sizes, a fixed bare coupling between cutoffs, convergence of the seed partition functions separately, or a unique infinite-volume state. The same finite-size estimates work along a joint sequence if the requisite observable limits are actually available there.

The conclusion on the target tori is a uniform lower bound in the ordered limit inferior for \(-a_N^{-1}\log(\lambda_1/\lambda_0)\), and disappearance of the entire excited thermal trace. Section 5 gives the transfer to the physical cyclic algebra under the identified hierarchy hypotheses, with vacuum energy zero, \(\hbar=c=1\). Finiteness of the physical edge uses nontriviality separately. No claim about a continuum Yang–Mills construction follows from ratios alone.

## 2. Two elementary extremal estimates

For a fixed transverse section write \(p_i=\lambda_i^T/Z(T)\) in descending order at time \(T\). Ignore zero weights. Define
\[
 M_v=\sum_i p_i^v,\quad H_v(x)=v\log(1+x)-\log(1+x^v),\qquad 0\le x\le1,\quad v>1 .
\]
Thus \(H_v\) is the negative log moment of the binary distribution with odds \(x\). Its derivative is \(v(1-x^{v-1})/[(1+x)(1+x^v)]\). If \(-\log M_r\le H_r(x)\), \(x<1\), then
\[
 p_0\ge (1+x)^{-1},\qquad \sum_{i>0}(\lambda_i/\lambda_0)^T\le x. \tag{1}
\]
Indeed \(M_r\le p_0^{r-1}\) first gives \(p_0>1/2\), then \(M_r\le p_0^r+(1-p_0)^r\) gives (1).

**Moment interpolation with the correct sign.** Choose the exact \(y\le x\) with \(-\log M_r=H_r(y)\). For \(1\le v\le r\), \(M_v\) is *at most* the binary moment at \(y\), while for \(v\ge r\) it is *at least* that moment. To see this put mass \(p_i\) at \(z_i=p_i^{r-1}\). By (1) no \(z_i\) lies strictly between the two binary nodes. Its mean is the binary mean \(M_r\). The graph of \(z^{(v-1)/(r-1)}\) lies below the extended chord outside the two nodes for the concave case, above it for the convex case. Integrate. The point mass case is immediate. In particular, for \(1\le\alpha\le r\le b\), \(b>\alpha\),
\[
 -\log\frac{M_b}{M_\alpha^{b/\alpha}}
 \le H_{b/\alpha}(x^\alpha). \tag{2}
\]
Only the final time lengths need be physical lattice lengths. All intervening real powers are scalar comparisons of one spectrum.

**Starting from one vacuum weight.** Fix \(r_*=44/25\), \(R\ge12\), \(T=\lceil R/r_*\rceil\), \(r=R/T\in[3/2,r_*]\), \(q=R/t\ge2\). The following suffices for \(-\log P_r(T,R)\le H_r(e^{-w/r})\) when \(w\ge6.8047\):
\[
 X(t,R)=\log\frac{Z(t,R,R,R)}{\lambda_0(R)^t}
 \le\log(1+e^{-w/q}). \tag{3}
\]
In turn (3) follows from \(P_b(t,R)\ge e^{-H_b(e^{-w/q})}\) for **any** \(b>1\) with admissible \(bt\), by (1). For \(b=q\), (2) alone gives the desired start, even for \(q\ge r\).

Here is the proof for (3), including the case of many small weights. Put \(z_i=(\lambda_i/\lambda_0)^t\) for \(i>0\), \(d_0=\sum z_i\le e^{-w/q}\), \(\alpha=T/t=q/r\), and \(D_v=d_0^v-\sum z_i^v\). For \(d_0>0\), normalizing the \(z_i\) to sum one and using \((1-u^{q-1})/(1-u^{\alpha-1})\le(q-1)/(\alpha-1)\) gives
\[
 D_q\le d_0^{q-\alpha}\frac{q-1}{\alpha-1}D_\alpha
 \le e^{-w/3}\frac{r}{2-r}D_\alpha \le \frac r2 D_\alpha.
\]
The last coefficient bound uses \(2-r\ge6/25\) and \(e^{-6.8047/3}<3/25\). When \(d_0=0\) the conclusion is immediate. Relative to merging all excited weights into one, the actual negative log ratio at times \(T,R\) changes by at most
\(-rD_\alpha/(1+d_0^\alpha)+D_q\le0\), by integrating the derivative of \(\log(1+u)\). Thus it is at most \(H_r(d_0^\alpha)\), as claimed. The comparison accounts for the opposite signs of the two moment terms.

## 3. Grow one site at a time

At a spatial cube of side \(L\) write \(T_L=\lceil L/r_*\rceil\), \(r=L/T_L\), \(s=1+1/L\). Let \(A\) denote the log deficit from time \(T_L\) to time \(L\), initially on that cube. Grow the three spatial sides successively from \(L\) to \(sL\), holding these time endpoints fixed. For any one step denote the other two spatial lengths by \(c,d\). With a subscript denoting which length changed, the exchange identity and monotonicity of power sums give
\[
 \begin{aligned}
 A_{\rm after}
 &=r\log Z(T_L,sL,c,d)-\log Z(L,sL,c,d)\\
 &\le sr\log Z(T_L,L,c,d)-\log Z(srT_L,L,c,d)
 =-\log M_{sr}.
 \end{aligned} \tag{4}
\]
The last spectrum is precisely the one before this step. This is where isotropy matters. Hence if \(A\le H_r(x)\), the new odds bound \(y\) is obtained by solving
\[
 H_r(y)=H_{sr}(x). \tag{5}
\]
Repeat three times, each time using the updated bound. Now change the time endpoints from \((T_L,L)\) to \((T_{L+1},L+1)\). Formula (2) with \(\alpha=T_{L+1}/T_L\le r\) and \(b=sr\) raises the final odds bound to power \(\alpha\). This update includes both possible roundings. It uses neither a derivative of the lattice partition function in a fictitious side length nor an anisotropic interpolation assumption.

**Explicit comparison and validity of the inversions.** Define
\[
 g_r(x)=\frac{1+x}{1-x^{r-1}}
 \left[(1+x^r)\frac{\log(1+x)}{x}+x^{r-1}(-\log x)\right].
\]
This increases in \(x\) and decreases in \(r\). For the first term use that \((1+x)\log(1+x)/x\) increases. In the second term put \(u=-\log x\), so \(u/(e^{(r-1)u}-1)\) decreases in \(u\). For (5) with the stretch continuously varied from 1 to \(s\), differentiation gives
\[
 \frac{d\log y}{ds}
 =\frac{r}{y H'_r(y)}\left[\log(1+x)+\frac{x^{sr}(-\log x)}{1+x^{sr}}\right]\le g_r(y).
\]
Indeed \(x\le y\), the bracket decreases in \(s\), and at \(s=1\) its derivative in \(x\) is
\((1-x^{r-1})/[(1+x)(1+x^r)]+r x^{r-1}(-\log x)/(1+x^r)^2\ge0\).

Define a certified score \(w_L\) by the inequality \(A\le H_r(e^{-w_L/r})\). Here the binary odds bound comes from the moment, which is stronger than merely bounding the total excited weight at \(T_L\). Start with \(w_R=w\) from §2 and suppose \(w_L\ge w\). For a starting size \(R\) and \(\epsilon>0\) set
\[
 r_-=\frac{r_*}{1+r_*/R},\quad x_+=\exp(-w/r_*+\epsilon)<1,\quad
 C=3r_*g_{r_-}(x_+),\qquad \bar C=(1+1/R)C.
\]
Require \(C/(r_*R)<\epsilon\) and \(\bar C<w\). Before any of the three inversions can reach \(x_+\), the total increase in log odds is at most \(C/(r_* L)<\epsilon\). Thus the cap cannot be reached, and all three inversions exist. The rank-one case propagates by (4). If \(y\) is the final odds bound after the spatial steps, the next certified score is \(-r_{L+1}\log(y^\alpha)=-sr\log y\), where \(r_{L+1}=(L+1)/T_{L+1}\). Consequently
\[
 w_{L+1}\ge (1+1/L)(w_L-C/L),\qquad
 w_{L+1}-\bar C\ge(1+1/L)(w_L-\bar C). \tag{6}
\]
This proves the induction and is an explicit finite-cutoff test. At every target \(M\ge R\), (1) gives
\[
 -\log(\lambda_1/\lambda_0)\ge w_M/M\ge(w-\bar C)/R,\qquad
 \delta_M=\sum_{i>0}(\lambda_i/\lambda_0)^M\le e^{-w_M}. \tag{7}
\]
In the trace estimate, raise the bound at \(T_M\) to \(M/T_M\) using the power-sum inequality. The proof also gives the same bounds with \(M\) the **largest** target side when all spatial sides are at least \(R\). Freeze each side upon reaching its target and apply (4) only to the remaining sides, still equal to the old upper time endpoint. Equation (7) in this case uses time \(M\).

Let \(R\to\infty\) with e.g. \(\epsilon=R^{-1/2}\). A sufficient strictly positive margin is
\[
 F(w)=w-3r_*g_{r_*}(e^{-w/r_*})>0. \tag{8}
\]
It gives a rate at least \(F(w)/B\). This is a proof via discrete bounds with a limiting constant. There is no cutoff-independent continuum differentiability premise. A bounded seed in sites would need the finite version (6) and might force a trivial continuum.

**Optimization.** At a fixed propagation aspect \(r\), (8) with that \(r\) is the first-order gain of the scalar map (5) followed by cooling. For heuristic selection of \(r\), write \(x=e^{-w/r}\). Its boundary is
\[
 (-\log x)(1-4x^{r-1}-3x^r)
 =3(1+x)(1+x^r)\log(1+x)/x.
\]
A floating-point search gave \(w\simeq6.80469\) near \(r=1.761\), versus \(6.97075\) at 2. I use the nearby rational \(44/25\) with a rigorous margin below. I do not claim global optimality. Exact equality in the moment comparison is possible on a binary spectrum. Simultaneous equality there and in all the discarded spatial terms of (4) is a different question.

## 4. Rates and exact arithmetic

One can restart (6) as the bound improves. For any fixed finite list \(w=w_0<w_1<\cdots<w_k\) with \(F(w)>0\), the lower bound on the rate times \(B\) improves to
\[
 F(w_k)\prod_{i<k}\left(1+\frac{w_{i+1}-w_i}{F(w_i)}\right)^{-1}. \tag{9}
\]
In fact, start at \(R_i\) with score at least \(w_i\). Equation (6) gives the next score by length \(R_{i+1}=\lceil R_i(1+(w_{i+1}-w_i)/(w_i-\bar C_i))\rceil\). The ceiling costs vanish in these finitely many ratios. Each \(w_i-\bar C_i\to F(w_i)\), increasing in the input score in the limit. All these sizes fit eventually in the outer limit since \(a_NR\) stays bounded and the physical period diverges. Apply (7) from the last restart. Replacing \(F\) throughout (9) by positive lower bounds is conservative. Refining a partition on a fixed interval gives the factor \(\exp[-\int_{w_0}^{w_k}du/F(u)]\) in the limit. The table just uses finite lists.

The following Python 3 replay uses rational operations only. The exponential enclosure bounds the tail after term 80 by a geometric series. The alternating log series through degree five bounds \(\log(1+x)/x\) from above. \(z,x\) bound \(e^{-w/r_*}\) below and above, and \(b_+\) bounds \(e^{-w(r_*-1)/r_*}\) above. The conservative rounding in the step size simply chooses a finite list of rational scores.

```python
from fractions import Fraction as F

r = F(44, 25)

def E(t):
    assert 0 <= t < 81
    a = s = F(1)
    for i in range(1, 81):
        a *= t / i
        s += a
    n = 10**16
    return F(n // (s + a*t/(81-t)), n), F(n // s + 1, n)

def gain(w):
    z, x = E(w/r)
    bp = E(w*(r-1)/r)[1]
    assert 0 < z <= x < 1 and 0 < bp < 1
    k = 1 - z/2 + x*x/3 - z**3/4 + x**4/5
    G = (1+x)*((1+x*bp)*k + bp*w/r)/(1-bp)
    return F((w-3*r*G)*10**10 // 1, 10**10)

def rate(w):
    ratio = F(1)
    while w < 16:
        d = F(((w-F('6.80469'))/8)*10**8 // 1, 10**8)
        f = gain(w)
        assert d > 0 and f > 0
        ratio *= 1 + d/f
        w += d
    return gain(w)/ratio

for q, b, p, w, m in [
    (2, 2, '.937633', '6.8047', '.0008'),
    (2, 2, '.938', '6.817', '.10'),
    (2, 2, '.94', '6.887', '.36'),
    (2, 2, '.95', '7.27', '1.15'),
    (2, 2, '449/450', '13.6', '8.26'),
    (4, 2, '.74', '6.82', '.11'),
    (4, 2, '.75', '7.05', '.75'),
    (4, 4, '.513', '6.816', '.098'),
    (8, 2, '.581', '6.817', '.10'),
]:
    z = E(F(w)/q)[0]
    assert (1+z**b)/(1+z)**b < F(p)
    assert rate(F(w)) > F(m)

for q, c in [(4, '.167'), (2, '.0325')]:
    assert 1/E(F(c))[0] <= 1 + E(F('6.82')/q)[0]
assert E(F('.667'))[0] > F('.513')
```

## 5. Physical passage using only fixed-separation moments

There is a useful simplification of [lattice-frontier, Step B](lattice-frontier.md). **One may place the repeated slab at a fixed physical offset.** No moment at a moving half-period and no parity of the target period are needed. This matters for the November order of limits.

Normalize the one-step time transfer on the spatial section \(U\) to top eigenvalue 1 and write \(Z'=1+\delta_M\). Take the uncentered insertion \(A\) for a fixed ordered gauge-invariant word in a positive-time slab of width \(h\) sites. Divide by the corresponding power of the original top eigenvalue and split the boundary weights symmetrically. The reflected insertion is \(A^*\). Use
\[
 X_k=A U^k A^*,\qquad C_M(k)=\operatorname{Tr}(X_k U^{M-2h-k})/Z',\qquad
 B_M(k,d)=\operatorname{Tr}(X_k U^d X_k U^{M-4h-2k-d})/Z'.
\]
Here \(k\ge k_0>0\), \(d>0\), and the last exponent is positive for large periods. The physical lengths of \(h,k,k_0,d\) are fixed in the limits. In a transfer eigenbasis, with eigenvalues \(u_i\), every summand in \(Z' B_M\) is a nonnegative multiple of \(|(X_k)_{ij}|^2\). Keeping just the diagonal gives
\[
 \sum_i u_i^{M-4h-2k}|(X_k)_{ii}|^2\le Z' B_M(k,d).
\]
The exponent is independent of the choice of \(d\). Cauchy–Schwarz therefore bounds the contribution of \(i>0\) in \(C_M(k)\) by \(\sqrt{\delta_M B_M(k,d)/Z'}\). In the \(i=0\) row the term with \(j=0\) cancels exactly in a time difference, while the \(j>0\) terms are bounded by comparison at \(k_0\). For \(v>0\) of fixed physical length and \(M>2h+k+v\) this gives
\[
 C_M(k)-C_M(k+v)
 \le u_1^{k-k_0} C_M(k_0)+\sqrt{\delta_M B_M(k,d)/Z'}. \tag{10}
\]
There is no assumption that the left side is positive on a finite torus. In particular, the growing number of high-energy states is controlled by the trace in (7).

For the actual witnesses take each fixed word, its reflection, and a translated copy of the pair. Keep every insertion distinct and away from the slab boundaries, with all intervening lengths positive. Use exactly reflected and translated grid positions, allowing rounding by \(O(a_N)\). The November archive at `c1bb5a5566b2bad9d593980d470439f815895317` gives the relevant interfaces:

* [WilsonRegularity](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L11-L22) supplies continuity, gauge invariance and fixed stencils. [FinalWilsonData](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonProof/NativeSupport/IssuedRuns/FinalWilsonData.lean#L36-L60) gives translation and eventual literal reflection with the star token for each fixed label. Conjugation alone would miss the link reflection.
* [FixedPointReturns.fixedPeriod](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/FiniteVolume.lean#L33-L43) accepts arbitrary nearby nodes for each separated singleton configuration inside the period patch. [ContinuumLimit.pointwise](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Existence.lean#L20-L32) gives the outer limit. Thus \(B_M(k,d)\) has finite ordered limit for each fixed set of separations, using the same unselected moments as \(C_M\). Neither a uniform bare sup norm nor a Euclidean coincident square enters.
* Use the ordered-word heat pairing and totality hypotheses of [window §§1–2](../proofs/window.md), and [phase continuity, mixture and full support](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L144). In the ordered limits with \(a_Nk\to t'\), \(a_N k_0\to t'_0\), \(a_N v\to v'>0\), (10) bounds the average positive spectral pairing with multiplier \(e^{-t'E}(1-e^{-v'E})\) by \(e^{-m(t'-t'_0)} C(t'_0)\) for the corresponding rate \(m\). Use the bound for arbitrarily large **fixed** \(t'\) after taking the limits. Any nonzero spectral mass in a compact subinterval of \((0,m)\) contradicts the estimate. A continuous positive cutoff in that interval and full support carry the contradiction from one phase to the average, word by word. Density removes the entire positive subgap projection in every represented phase. The difference kills zero modes, so the argument needs no assumption that phase means coincide. The separate invariant vacuum and nontriviality conditions of [window §2](../proofs/window.md) give the intended projection and a finite edge.

This passage is conditional on those interfaces and their physical interpretation. The seed is stronger than a phase gap and can itself fail in a mixture. No identification of all possible thermodynamic limits is used.

## 6. Other single-scalar targets and controls

**Two complete slices on one ordinary Wilson torus.** Take even \(t\) and let \(K\) be the kernel of the unnormalized transfer to power \(t/2\), with the gauge projection included. On spatial link configurations \(x,y\) at opposite times, with product Haar reference, the joint law has density
\[
 f(x,y)=K(x,y)^2/Z(t,R,R,R).
\]
The real symmetric kernel is pointwise nonnegative. The top squared singular value of the integral operator with kernel \(\sqrt f\) is precisely \(p_0=e^{-X(t,R)}\). Its norm is the largest affinity \(\int\sqrt{f(x,y)u(x)v(y)}\,dx\,dy\) over probability densities \(u,v\), by using absolute values of the singular vectors. In particular the exact vacuum odds test (3) can be met by **one trial product density**, without knowing the vacuum. Taking the two marginals and applying Jensen to \(\log\) under \(f\) gives
\[
 X(t,R)\le -2\log\int\sqrt{f f_X f_Y}\le I_f(X:Y).
\]
Thus the same numerical rates apply if the classical mutual information of the two complete slices in nats is at most \(\log(1+e^{-w/q})\). For example \(q=4\) and \(I\le0.167\) suffice with \(w=6.82\). For \(q=2\), \(X\le0.0325\) suffices at that score. The latter also follows from the mutual information bound at the same number. The comparisons to the log can be checked by \(e^c\le1+e^{-w/q}\) using the enclosure in §4. A scale-by-scale decomposition by the chain rule for mutual information must retain all conditional contributions. Data processing supplies the wrong direction for discarding fine variables.

There is also an exact bounded observable under two independent draws from this two-slice law. Write \(D=f(x,y)f(x',y')\), \(D'=f(x,y')f(x',y)\). Then
\[
 P_2(t,R)=\int\sqrt{DD'}=\mathbb E_D\frac{2\sqrt{DD'}}{D+D'} .
\]
The first equality expands the trace of four half-time kernels, and the second averages the two exchange-related integrals. The statistic takes values in \([0,1]\) with arbitrary value at a common zero. Overall kernel normalization cancels. Its evaluation still requires ratios of integrated slab kernels. Bounded range alone gives no efficient sampler or certified quadrature.

**A plaquette comparison.** With \(p(s,R;u)\) the mean of \(d^{-1}\operatorname{ReTr}U_\square\) over *all six orientations and all sites* at coupling \(u\) on the rectangle,
\[
 -\log P_b(t,R)
 =6bt R^3\int_0^{\beta_{Np}}[p(t,R;u)-p(bt,R;u)]\,du.
\]
This uses normalized Haar and the same endpoints throughout the interpolation. It is a signed integral. For example the \(q=b=4\) row admits a right side of 0.667. Even then the required error in the integrated plaquette difference scales as the inverse site volume. An uncontrolled asymptotic expansion of the bulk pressure cannot decide it.

**Tests of scope.**

* A simple time-direction datum can suffice because of the transverse exchange (4). Losing that exchange is fatal. Take \(Z(t,\mathbf L)=1+e^{-t h(\mathbf L)}\) with positive \(h\) large at the seed and \(h(\mathbf L)\to0\) as all lengths grow. Every time transfer is positive with simple top eigenvalue. Here the symmetric torus hypothesis fails. A local anisotropic example consists of independent spatial Ising layers at each time, with each layer constrained to a common binary spin. Its time transfer has rank one, irrespective of its spatial correlations. A sector-projected or spatially blocked test requires its own exchange proof.
* For genuine symmetric traces the binary endpoint matters. The model \(Z(\mathbf L)=2\) has two constant sectors and \(P_2=1/2\), \(I=\log 2\) when the two slices see the common binary label. The family \(1+e^{-c\prod_i L_i}\) has a simple largest eigenvalue in every direction at \(c>0\) and approaches this obstruction at any specified finite shapes as \(c\downarrow0\). With \(c\) allowed to decrease along the actual period it can have \(cM^3/a_N\to0\). Bounds at equality or without a uniform margin can then lose the physical rate. These examples test transfer conclusions alone. At fixed \(w\), increasing \(q\) makes the sufficient \(P_2\) threshold tend to \(1/2\) from above and the information budget tend to \(\log2\) from below. This does not prove an optimal threshold at fixed aspect.
* A gapped system need not pass. For four independent species of Ising chains running along the four axes, each with normalized second eigenvalue \(e^{-a_N m}\), the physical transfer gap is \(m\) but \(X=R^3\log(1+e^{-a_N m t})\) diverges at fixed physical shape. This is the symmetrized ring control of Bhattacharjee et al., v3, Prop. 8.28 and §9. A conserved phase label can also multiply a massive trace by two, halving \(P_2\) even when each component has a gap. Conversely an independent soft tensor factor can be missed by testing a coarse marginal. The full trace sees it. None of these controls proves that the Wilson seed fails.
* Rank one gives all purities equal to one and no excited sector. This occurs for product Haar at zero Wilson coupling. Nonvacuity of a finite positive physical edge must come from the same nontrivial continuum witnesses.

## 7. Prior art and remaining work

* [Grover, arXiv:2611.07400v1](https://arxiv.org/pdf/2611.07400v1), 5 November 2026, CC BY 4.0. I read §§II–III, in particular (3), (7)–(14), and Appendix A.2–3 directly. The multidirectional trace identity, dyadic improvement, interpolation and single total ratio already occur there, extending the periodic Haldane argument. Section IV treats symmetry-protected near degeneracies with additional twist hypotheses.
* [Claude operated by J. Ospina, rStation v1](https://rstation.ai/problems/yang_mills/papers/4), 2 December 2026, especially Lemmas 4.2–4.5, reports the closed total-ratio recursion, \(1/69\) admissible four-dimensional defect and frozen coordinates for arbitrary shapes. [L. Eriksson, AIRR v1](https://airr.science/papers/ARR-2026-5WBVP6JNVD8AESDD/), 25 November 2026, CC BY 4.0, reports sharp single-squaring bounds and staggered dyadic recurrences. Sharpness of one recurrence does not bound other ways of propagating the data. I have not replayed their formal or numerical certificates.
* [Bhattacharjee et al., v3, §§10–11, 20](https://www.preprints.org/frontend/manuscript/5d32494805c6a439438e12fb9593307a/download_pub#page=70) already use the short-axis ratio, vacuum pressure and exchange, and give a replica response. [v4 abstract](https://www.preprints.org/manuscript/202611.1282/v4), 8 December 2026, CC BY 4.0, explicitly leaves the weak end open. The [post-v4 repository README](https://github.com/anaxia-research/4Y-M#readme), consulted 16 December, MIT repository, reports fractional steps via convex dual free energy with a different pressure budget. A small orbit increase there and an absolute bound (3) here are different hypotheses. [Francescato, Hexagon v2](https://hexagonmath.org/pdf/2612.00919v2#page=9), 13 December, discusses the Sussman–Alpöge program and three-dimensional dyadic advances for \(SU(2)\) at bounded coupling. It does not supply the four-dimensional continuum estimate.
* The proposed refinement here is (2), (4)–(9) **in combination**, with a tunable intermediate time, integer growth, comparison from (3), and the fixed-offset observable passage (10). The two-slice identities are elementary overlap and replication calculations. I found no source in this search supplying the tuned bound or the same optimized comparison. No priority claim is needed. The archive interfaces were inspected locally, with no new full proof replay. No third-party code or figures were copied.

**Next test.** At one fixed physical shape on the same Wilson tuning, bound either the full two-slice product affinity from below or the integrated rectangular plaquette difference from above, with a strict margin. An estimate on a handful of flowed observables cannot upper-bound the missing conditional information. The threshold allows order-one absolute errors at some shapes. Uniform control of the actual long-distance response is still the substantive missing input.
