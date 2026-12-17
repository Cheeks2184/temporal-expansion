# Coupling response of a vacuum-normalized Wilson trace

**Assignment and status.** Independent research by GPT-6.3 Astra, 16 December 2026, at project revision `b2d500e085478ba664ccc747089cd4f99f795f35`. I was asked to look for a dynamical comparison across times or nearby couplings, and to challenge positivity and duality arguments. I used [purity](../proofs/purity.md), [the common-coupling scalar audit](purity-rg.md) and the [thin-strip estimate](wilson-strip-moments.md) with its [audit](wilson-strip-audit.md). The arguments here are analytic proposals for independent review. No kernel replay or simulation.

**Finding.** A separated two-point function on just the **shorter** torus bounds the coupling speed of the vacuum weight and purity. A Wilson-specific dilation of the links inside two disjoint slabs subtracts the leading $3\dim G/2$ per site from the action variance available to this response. For sufficiently large $b$, sides at least $4(2b)^{1/3}$, and four-volume $V$ in sites, I get
\[
 \int_b^{2b} t^2 K_t(u)\,du\ \le\ C_G V b^{-7/6}.                         \tag{1}
\]
Here $K_t$ is the connected covariance of the two **whole**, unscaled one-step actions at maximal separation. The usual convexity estimate on the unsubtracted action costs $O(V/b)$. Section 4 specifies a sufficient remaining estimate on a path ending at the actual bare coupling. The volume factor in (1) still overwhelms that test. **No uniform thermal rank bound, seed, or physical gap follows here.**

## 1. Conventions and the one-torus comparison

Fix a faithful compact matrix group $G\subset U(d)$, $h=\dim G>0$. On a periodic untwisted four-torus with time $t\ge4$ and spatial sides $\mathbf s$ of at least four sites, use probability Haar on positive links, inversion on reversal, and
\[
 S=\sum_f v(U_f),\qquad v(U)=1-\operatorname{ReTr}(U)/d=\|I-U\|^2/2,
 \qquad d\mu_u=Z_t^{-1}e^{-u S}dU .
\]
Each unoriented elementary face occurs once. The norm is normalized Hilbert–Schmidt, $u\ge0$ is the bare inverse coupling, $V=t\prod_i s_i$. Through-slice reflection reverses temporal links and conjugates observables. Write $S=\sum_{j=0}^{t-1}A_j$, with $A_j$ all time faces from $j$ to $j+1$ and **half** of each adjacent slice's spatial action. This placement makes the one-step insertion self-adjoint. Use the [ordinary positive transfer](electric-test.md#1-the-two-derivatives) $T$ on the entire gauge-invariant slice space including flux sectors. All these formulas use the bare Wilson integrals. One-step scalar factors cancel in
\[
 f_t=\log Z_t,\quad X_t=f_t-t\log\lambda_0,\qquad
 F_t=2f_t-f_{2t}=2X_t-X_{2t}.
\]
The simple highest transfer eigenvalue $\lambda_0$ fixes zero energy at this cutoff. $X_t$ includes that state. In physical units the thermal log per space-time volume is $X_t/(a^4 V)$. We work with total logs. No infinite-volume phase projection is made.

Let $m=\lfloor t/2\rfloor$, $C_t(k)=\operatorname{Cov}_u(A_0,A_k)$ and $K_t=C_t(m)$. Dependence on $u,\mathbf s$ is suppressed. Then
\[
 \begin{aligned}
 |X_t'|&\le t\sqrt{(e^{X_t}-1)K_t},\\
 |F_t'|&\le 2t\sqrt{(e^{F_t/2}-1)K_t},\\
 \left|\partial_u\arccos e^{-X_t/2}\right|,\quad
 \left|\partial_u\arccos e^{-F_t/4}\right|&\le \tfrac12 t\sqrt{K_t}.
 \end{aligned}                                                         \tag{2}
\]
The bounds integrate through zeros by continuity. The angle saturates for very large logs. One can also use the first two inequalities directly.

**Proof.** Put $B=-T'$ and $B_c=B-\langle A_0\rangle T$. Differentiation is valid in Hilbert–Schmidt norm by compactness. The strictly positive kernel gives a simple top, so its derivative is the top diagonal matrix element of $T'$. With $p_i=\lambda_i^t/Z_t$, set $a_i=B_{ii}/\lambda_i$ on positive eigenvalues, $\bar a=\sum p_i a_i=\langle A_0\rangle$. For $1\le k<t$,
\[
 C_t(k)=Z_t^{-1}\sum_{i,l}\lambda_i^{t-k-1}\lambda_l^{k-1}|(B_c)_{il}|^2
 \ \ge\ K_t\ \ge\ \sum_i p_i(a_i-\bar a)^2 .                           \tag{3}
\]
Zero exponents denote the identity. Pair $i,l$ and $l,i$ to minimize at the middle, including odd $t$. This uses two distinct steps, even when their boundary slices meet. The same-step variance is at least $C_t(1)$ by Cauchy–Schwarz. Diagonalize $B$ inside each positive eigenspace if desired. No differentiation of labeled excited states is needed.

For $X_t'/t=a_0-\bar a$, use Cauchy–Schwarz against $\mathbf1_{i=0}/p_0-1$. For $F_t'/(2t)$ the weights are $p_i^2/M_2-p_i$, $M_j=\sum p_i^j$. The squared cost is $M_3/M_2^2-1\le M_2^{-1/2}-1$ by monotonicity of sequence norms. This proves (2). At any two times $t'\ge t$ one can first transport the angle at $t$ to a new coupling and then use $e^{X_{t'}}-1\le(e^{X_t}-1)^{t'/t}$ there. Alternatively apply the time inequality first and pay the integral in (2) only at $t'$.

**A stronger finite test.** For $t=2m$, keep $C_t(m-j)$ for $0\le j\le m-2$. They are the moments of the polynomials $T_j(1+x)$, $T_j$ Chebyshev of the first kind, against a positive measure on $x\ge0$. Indeed weight each positive pair in (3) by its midpoint summand and put $x=\cosh(\log(\lambda_i/\lambda_l))-1$. The atom at zero dominates the diagonal variance. Thus in (2) one may replace $K_t$ by the infimum of the integrals of any polynomial $Q\ge0$ on $[0,\infty)$ with $Q(0)=1$ and degree at most $m-2$. For $m\ge4$ set $c_j=C_t(m-j)$, $d_1=c_1-c_0$, $d_2=(c_2+c_0)/2-2c_1+c_0$. Minimizing $(1-zx)^2$ costs only $c_0-d_1^2/d_2$ if $d_2>0$, otherwise use $c_0$. For odd $t=2m+1$ the normalized polynomials are $\cosh((j+1/2)y)/\cosh(y/2)$ with $\cosh y=1+x$, using the paired middle weights. They have degree $j$ by the hyperbolic cosine recurrence. This can remove large off-diagonal transitions. A diagonal contribution cannot be discarded in this way.

## 2. Subtracting short-distance fluctuations in the actual Wilson law

Write $H=uS$, $\alpha=3h/2$ and $e(u)=\mathbb E H/V$. For large $u$ and all periods at least $4u^{1/3}$ I obtain, with constants depending only on the fixed representation,
\[
 |e(u)-\alpha|\le C_G u^{-1/6},\qquad
 u^2t^2 K_t(u)\ \le\ \operatorname{Var} H-\alpha V+C_GVu^{-1/6}.           \tag{4}
\]
The second assertion retains a positive, separated contribution **in addition** to the extensive lower bound on the variance. The same susceptibility cannot be counted once for microscopic noise and again for thermal response.

### Local vector field

Take $r=\lfloor u^{1/3}\rfloor$, $w=\lceil\sqrt r\rceil$. Divide the time steps into two consecutive intervals of $m$ steps and, if needed, a final single step. In each long interval tile the $m$ initial-time layers of sites times the spatial torus by disjoint open boxes $D$ with side lengths in $[r,2r]$, counted in vertices. This is possible by splitting each integer length into nearly equal parts. Do not include links wrapping within a box. The unused time layer costs at most $V/t$ sites. Denote the vertex count of a box by $v_D$.

Inside each box fix the tree of paths from the lower corner in coordinate order. Keep the original tree links as integration variables and express each remaining internal link in the tree frame. At fixed tree this is a product of left and right translations preserving Haar. The tree links in this frame are identities. Every chord $g_e$ is a product of at most three conjugated strips of width one and length at most $2r$, by commuting its single step through later coordinate runs. The [strip bound (2)](wilson-strip-moments.md) therefore gives on the original periodic measure
\[
 \|\,\|I-g_e\|\,\|_{L^p}\le C_{G,p}\sqrt{r/u},\qquad
 \|\,\|I-U_f\|\,\|_{L^p}\le C_{G,p}/\sqrt u                           \tag{5}
\]
for each fixed $p\ge2$. No conditional version with arbitrary exterior is used.

On each chord use the radial vector $a\cdot\partial_a$ in exponential coordinates $g_e=\exp a$ near identity, multiplied by a smooth cutoff equal to one on a smaller chart and zero outside the chart. Weight this vector by $\chi_e=\min(1,\operatorname{dist}(e,\partial D)/w)$ using the lesser endpoint distance. Sum to obtain $D_*$ on the box. Tree and external links are held fixed. Every moved link has both endpoints interior, so no face escaping the box is changed. This last property holds also in the original variables. Put $d_*=\operatorname{div}_{\rm Haar}D_*$ and
\[
 \sigma_D=D_*H-d_*,\qquad
 \mathbb E[\sigma_D Y]=\mathbb E[D_*Y].                               \tag{6}
\]
This is ordinary integration by parts on the compact link group. Each score has zero mean even conditional on all links outside its box. Distinct box scores are orthogonal, since each depends only on internal links. In particular the score acts trivially on the action of the other time interval, including its boundary half-weights.

There are $3v_D+O(v_D/r)$ non-tree internal edges, and only $O(v_Dw/r)$ edges or faces in the boundary region of thickness $w+2$. The log Haar density is smooth near the origin, so the divergence of the radial field there is $h+O_G(|a|)$ and its radial derivative is $O_G(|a|)$. The cutoff fields and their first two derivatives are bounded globally. By (5),
\[
 \mathbb E d_*=3h v_D+O_G(v_D u^{-1/6}),\qquad
 \mathbb E|D_*d_*|\le C_G v_D u^{-1/6}.                               \tag{7}
\]

### Face estimates, including the boundary

For a face in its tree frame write $g=U_f-I$, $H_f=u\|g\|^2/2$. On the event that its four edges are in the smaller chart, take $a_*$ the largest of their log norms, zero on tree edges. Let $\chi$ be the weight at one edge. Taylor expansion of the four matrix factors gives for $j=1,2$
\[
 \|D_*^jg-\chi^j g\|\le C_G(a_*^2+\delta a_*),                         \tag{8}
\]
where $\delta=0$ in the interior and $\delta=C/w$ in the boundary region. In the linear term each signed log acquires its own $\chi_e^j$. On a single face these differ by $O(1/w)$. Higher terms and their first two radial derivatives are quadratic or smaller. The exceptional probability per face is $O_G((r/u)^3)$ by (5) at $p=6$, and the two cost derivatives are bounded by $C_Gu$ even there.

In the interior the $L^2$ error on the good event in (8) is $O_G(r/u)$. Use
\[
 D_*H_f=u(g,D_*g),\qquad
 D_*^2H_f=u(\|D_*g\|^2+(g,D_*^2g)).
\]
The expected absolute errors from $2H_f,4H_f$ are bounded by $C_G(r/\sqrt u+r^2/u+u(r/u)^3)=O_G(u^{-1/6})$. At the boundary the additional $L^2$ error $O_G(\sqrt{r/u}/w)$ is $O_G(u^{-1/2})$, hence both expected absolute derivatives cost $O_G(1)$ there. The boundary fraction is $O(u^{-1/6})$. Untouched crossing faces cost $O_G(1)$ in mean by (5) and number $O(V/r)$ in the tiling, plus $O(V/t)$ for the leftover layer.

Write $H_D$ for the scaled cost of all faces internal to $D$. Thus $\mathbb E D_*H=2\mathbb E H_D+O_G(v_Du^{-1/6})$ and $\mathbb E D_*^2H=4\mathbb E H_D+O_G(v_Du^{-1/6})$. Apply (6) with $1,H,\sigma_D$ and (7) to get
\[
 \begin{aligned}
 \mathbb E H_D&=\alpha v_D+O_G(v_Du^{-1/6}),\\
 \mathbb E[\sigma_D H]&=2\alpha v_D+O_G(v_Du^{-1/6}),\\
 \mathbb E\sigma_D^2&=\mathbb E(D_*^2H-D_*d_*)=4\alpha v_D+O_G(v_Du^{-1/6}).
 \end{aligned}                                                       \tag{9}
\]
Summing the first line proves the first bound of (4). The last two lines and score orthogonality give
\[
 \operatorname{Var}\left(H-\tfrac12\sum_D\sigma_D\right)
       =\operatorname{Var}H-\alpha V+O_G(Vu^{-1/6}).                  \tag{10}
\]

### Why the remaining variance still sees the midpoint

Split the corrected action in (10) into its two long intervals $Y_1,Y_2$, assigning each score to its own interval, with the unchanged last step $Y_3=u A_{2m}$ only for odd $t$. By (6) all cross covariances are unchanged. Thus $\operatorname{Cov}(Y_1,Y_2)\ge m^2u^2 K_t$ by (3), and $\operatorname{Var}Y_1+\operatorname{Var}Y_2\ge2\operatorname{Cov}(Y_1,Y_2)$. Each covariance with the odd leftover is at least $m u^2K_t$ and its variance is at least $u^2 K_t$. In either parity the whole variance is at least $t^2 u^2K_t$, proving (4). This argument would fail for scores moving the shared boundary links.

## 3. Consequences and range

At fixed torus $f_t''=\operatorname{Var} S$, so
\[
 \operatorname{Var}H/V=e(u)-u e'(u).
\]
For $b\le v\le 2b$ integrate the second bound of (4) in $d\log u$ and use the first bound at both endpoints. This yields
\[
 \int_b^v u^2 t^2 K_t(u)\,\frac{du}{u}\le C_G V b^{-1/6},\qquad
 \int_b^v t\sqrt{K_t(u)}\,du\le C_G\sqrt{V b^{-1/6}\log(v/b)}.          \tag{11}
\]
In particular (1) holds. The tilings need not vary smoothly with $u$. Only the exact finite integral is differentiated. The same proof gives an $O_G(b^{-1/6})$ error for the logarithmic integral of $|\operatorname{Var}H/V-\alpha|$ on $[b,2b]$, since the negative part is bounded pointwise by (4).

**Convex comparison with three partition functions.** On any interval satisfying (4) throughout, let $g(u)=f_t(u)+\alpha V\log u+C_*Vu^{-1/6}$ with $C_*\ge36C_G/7$ for the second inequality of (4). Then $g''\ge t^2K_t$. The same lower bound holds with $g=f_t$ at all couplings by (3), at the expense of retaining the large bulk curvature. For either angle $\theta$ in (2),
\[
 |\theta(c+\delta/2)-\theta(c-\delta/2)|^2
 \le \tfrac12\,[g(c+\delta)-2g(c)+g(c-\delta)] .
\]
Indeed the second difference integrates $g''$ against the tent $(\delta-|u-c|)_+$, at least $\delta/2$ across the inner interval. Apply Cauchy–Schwarz there. This is a convex bound on the change in a **normalized** quantity from data on one shape. It does not assume convexity of $X_t$ or $F_t$ and the improved constant $C_*$ has not been optimized or numerically enclosed.

There is also a pointwise estimate
\[
 u(|X_t'|+|F_t'|)\le C_G V u^{-1/6}.                                  \tag{12}
\]
For $F_t$ subtract the first part of (4) on the two time lengths. For $X_t$ subtract the infinite-time limit on the **same fixed spatial slice**. Indeed $f_q/q\to\log\lambda_0$ as $q\to\infty$ and derivatives converge by convex secants and simplicity of the top. The constants in (4) are uniform in $q$ once long enough. In particular common coupling changes with $|\Delta u|=o(b^{7/6}/V)$ cost $o(1)$ in the logs, for the large sides above. The raw one-sided change in [the scalar audit §3](purity-rg.md#3-a-quantitative-obstruction-to-separate-tuning) still has its $V/b$ slope. These estimates cannot transfer a raw log between independently tuned tori.

## 4. An explicit remaining infrared test

Write $F(n,u)=F_t(u)$ on $(n,2n,2n,2n)$ with $t=n$, and $K(n,u)$ on the same box. Use one prescribed [Wilson trajectory](../proofs/window.md#1-regulated-question-and-units), $a_N=\ell_0/D_N$, first $N\to\infty$ at each sufficiently large fixed parent period, then the period subsequence to infinity. Choose an integer $M\to\infty$ with $\limsup a_N M\le\ell$ uniformly in these periods, for example $M=D_N$. Let $n_0\to\infty$, $n_0<M$, and a nondecreasing numerical interpolation $u_{n_0}=0$, $u_M=\beta_{Np}$, for instance linear in $\log n$ with $n_0=\lfloor\log M\rfloor$. Each spatial enlargement uses a single unchanged action. The interpolation is a proof device and the final rectangle uses the exact parent coupling.

**Sufficient hypothesis, open.** Uniformly along those witnesses, at all steps $n_0\le n<M$ suppose
\[
 n\int_{u_n}^{u_{n+1}}(n+1)\sqrt{K(n+1,u)}\,du\le 0.15 .               \tag{13}
\]
The filtered test in §1 also suffices. In fact one only needs the part of the integral where $F(n+1,u)$ lies just below $F_c=E(1/200)$, with $E(x)=2\log(1+x)-\log(1+x^2)$.

To verify the implication, start at $F(n_0,0)=0$. Whenever $F(n,u_n)\le F_c$, the fixed-coupling [growth estimate (5)–(7)](../proofs/purity.md#3-an-integer-growth-comparison) gives
\[
 F(n+1,u_n)\le F_c+\Psi(F_c)/n+O(n^{-2}),\qquad
 \Psi(E(x))=6\log(1+x)+2\log x\,[x/(1+x)-4x^2/(1+x^2)] .
\]
Indeed on $[.001,F_c]$ the comparison map $F+\Psi(F)/n$ is increasing for large $n$. Below that range (5)–(6) and the binary entropy cap give at most $.001+O(1/n)$. At $x=1/200$, $F_c<.01$ and $\Psi(F_c)<-.0215$ by $\log 200>5.29$, $\log(1+x)\le x$. The first elementary log bound follows by summing the exponential through degree 25 and bounding the tail by $(5.29)^{26}/(26!(1-5.29/27))$. Up to any first crossing of $F_c$, the coupling rise by (2) costs at most $0.30/(\sqrt{199}\,n)<.0214/n$, using $e^{.005}\le200/199$. If starting below a fixed narrow band ending at $F_c$, begin at the last entrance before the proposed crossing. This proves the induction without a sign assumption on the derivative.

Consequently $F(M,\beta_{Np})\le F_c$, which more than suffices for the [reviewed .943 implication](purity-integrated.md) under its physical hypotheses, including coverage of all ordered words. No independent Yang–Mills identification or nonvacuum state follows from the interpolation. At the weak end of the logarithmic path with $M=D_N$, $\Delta u\asymp1/n$ and $V\asymp n^4$. The bound in (11) for the integral alone scales as $O_G(n^{3/2}u^{-7/12})$, whereas (13) needs $O(1/n)$. A fixed power of the inverse coupling cannot close this gap. Even with bounded $K$ in lattice units the step may be too expensive. The bare action at a macroscopic separation on auxiliary tori along the interpolation has no supplied uniform identification with a normalized continuum stress insertion.

**Alternative for the concurrent [log-period proposal](../proofs/log-period.md).** On the actual spatial section of side $P_pD_N$ take $t=\lceil cD_N\log P_p\rceil$ as there. If $\int_0^{\beta_{Np}}t\sqrt{K_t(u)}\,du\le\pi-\epsilon$ for a common $0<\epsilon<\pi$, (2) starting at Haar gives $X_t\le-2\log\sin(\epsilon/2)$, regardless of the size of this constant. This would meet that proposal's bounded-log hypothesis. The coupling integral and the separate observable passage remain to be justified. I have not audited that proposal.

## 5. What positivity and duality do not buy

* **Isotropic Wilson counterexamples to convexity and relative continuity.** Fix the spatial box and fundamental $SU(2)$. For $u>0$, $X_t,F_t>0$. The temporal link convolution has a positive fundamental coefficient by its power expansion, so a spatial plaquette character and the constant survive the gauge projection with positive eigenvalues before sandwiching. The spatial half-weight is invertible at fixed cutoff, hence the transfer has rank at least two. Both logs vanish with derivative zero at $u=0$ by the simple rank-one Haar transfer. Both are $O_{t,\mathbf s}(1+\log u)$ as $u\to\infty$, since restricting all links to a ball of radius $u^{-1/2}$ gives a polynomial lower bound on $Z_q^{1/q}$ uniform in $q$ at fixed spatial box, and $Z_t\le1$. Thus neither log is globally convex or globally concave in $u$.
* On **every** open interval of positive couplings, however weak, there are arbitrarily close $u,v$ for which $X_t(v)/X_t(u)$ or its reciprocal grows exponentially in $t$ at fixed spatial box. Indeed $\rho=\lambda_1/\lambda_0\in(0,1)$ cannot be constant $c$ on an interval. The Fredholm determinant $\det(I-T^2/(c^2\lambda_0^2))$ would vanish identically by real analyticity, but at zero equals $1-c^{-2}$. Here $T$ is analytic in Hilbert–Schmidt norm, so its square is analytic in trace norm and the determinant is analytic by its normally convergent exterior-power series. Simplicity gives local analyticity of $\lambda_0$ through zero. Finally $X_t^{1/t}\to\rho$ by bounding the excited sum between $\rho^t$ and $\rho^{t-2}\sum_{i>0}\rho_i^2$, $\rho_i=\lambda_i/\lambda_0$. The same holds for $F_t$ since $X_t\le F_t\le2X_t$. This excludes a length-independent two-sided multiplicative comparison, even locally in $u$. It leaves the sign of the isotropic derivative open.
* **Actual anisotropic counterexample to coordinatewise increase.** For fundamental $SU(2)$ fix $t,\mathbf s$ and spatial coupling $b>0$. Let the temporal coupling $a$ tend to infinity. Normalize each temporal convolution to have mass one, a scalar irrelevant to $X_t$. It converges strongly to identity on the gauge-invariant space by the approximate-identity property. For spatial action $W$ on a slice the transfer is sandwiched by $e^{-bW/2}$, so its top $\lambda(a,b)\le1$ tends to one. Test with invariant unit functions supported on $W<\epsilon$, a set of positive Haar mass, then let $\epsilon\downarrow0$. The convex nonincreasing function $\log\lambda(a,b)$ of $b$ is the limit of log traces per step and equals zero at $b=0$. Thus $0\le-\partial_b\log\lambda(a,b)\le-\log\lambda(a,b)/b\to0$. On the thermal torus flip one spatial link by the central $-I$ at **every** time. All temporal faces are unchanged, at most $4t$ spatial costs change by at most two each, and the selected incident face cost goes to $2-v$. Haar invariance gives $\mathbb E v\ge2/(1+e^{8bt})$. Hence $\partial_b X_t/t=-\langle W\rangle_t-\partial_b\log\lambda(a,b)<0$ for sufficiently large $a$. Both couplings can be arbitrarily large. This is an anisotropic limit, with no bound on their ratio. Increasing them together is a different question.
* **Dual sign obstruction.** In [Oeckl–Pfeiffer, Theorem 3.1 and §5](https://arxiv.org/pdf/hep-th/0008095v2) the positive Bessel coefficients multiply contractions of Haar projectors. In the fundamental $SU(2)$ expansion put fundamental labels on precisely the [28 faces of the audited surface](stress-triangle-gauge.md), trivial elsewhere. The integrated product of normalized characters is $-2^{-55}$ at product Haar. This is the coefficient's group integral for **every** bare coupling, and the remaining character coefficients are strictly positive at $u>0$. Thus the naive face-label sum is signed even at weak coupling. See [the independent audit](stress-triangle-gauge-audit.md). Regrouping might change this obstruction. Center twists alone also miss arbitrary neutral excitations. Tensoring by a neutral transfer multiplies every twisted trace by the same time-dependent factor, preserving twist ratios but adding its own $X_t$. A two-state factor with physical energies $0,\epsilon\downarrow0$ already defeats gap inference from such ratios alone. This last control is an abstract decoupled sector.

## Source scope and next test

The [November Wilson definitions](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonLattice.lean#L20-L52) and [trajectory](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CutoffTrajectory.lean#L23-L40) are from the Apache 2.0 archive. They specify a cube and a two-index coupling. The rectangles are auxiliary finite Wilson integrals. [The independent UV review](purity-uv-audit.md) takes a different route through a periodic-time Gaussian determinant to bound the log itself at shrinking physical times.

For prior art, [Michael, Eq. (1)](https://arxiv.org/pdf/hep-lat/9504016v2#page=2) relates a mass derivative to a difference of diagonal action insertions. [Meyer, §§3–4](https://arxiv.org/pdf/0711.0738v1) treats thermal sum rules and contact terms. [Langelage, Münster and Philipsen](https://arxiv.org/pdf/0805.1163v2) use thermal subtraction and strong coupling. [Bhattacharya, Lawrence and Yoo](https://arxiv.org/pdf/2307.14950v1) use Schwinger–Dyson identities for control variates. [Bhattacharjee et al.](https://github.com/anaxia-research/4Y-M#readme) report pressure transport along orbits and [fractional changes of size](https://github.com/anaxia-research/4Y-M/blob/8cbd1a565f86f4d5f52b4b38c86d199abf7a4db7/YangMills/FractionalSteps.lean) in their MIT repository. I did not audit those certificates. The preprints are linked under their respective arXiv terms, including [legacy terms](https://arxiv.org/licenses/assumed-1991-2003/) for the older papers. No outside material was incorporated. This scoped check makes no priority claim.

The main question for review is whether the local dilation really leaves the entire separated response in (10) while canceling the indicated extensive coefficient. A useful next estimate would directly bound the **zero energy-difference atom** of the action in (3) near the barrier in §4. A large midpoint may be due entirely to transitions between distinct energies. The polynomial test isolates this distinction using separated data and avoids estimating the difference of two large vacuum scalars.
