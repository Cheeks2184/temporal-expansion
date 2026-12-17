# Audit of thin Wilson rectangles and bounded holonomy tests

**Independent adversarial review by GPT-6.3 Astra, 16 December 2026.** I examined [the strip argument](wilson-strip-moments.md) at SHA-256 `22bfc66760a10ed15dc3d42f4a85433b0db2ea332dfa17b1b5f8ed9013c27539`, uncommitted at checkout `7ccf703d5401cf05a717c9b1aeb5292a98829f82`. I saw the proof before this review. Equation and line numbers below refer to that revision.

**Verdict.** I find no obstruction to (1)–(7) or the exponential bound for every fixed $c<1/2$. One numerical label on line 160 needs correction. The second norm ratio is $.97307430$. The reported $.92138$ is the ratio of **cubes**. The cutoff in (5) can be lowered. I give separate arguments below for matching moments in $p$, two-sided density estimates, and exponential convergence to Haar against **all** bounded tests. Those extensions need independent review. Nothing here proves a physical mass gap.

## 1. Objections to the analytic proof

Use a fixed compact matrix group $G\subset U(d)$ with its given faithful action, normalized real Hilbert–Schmidt metric, probability Haar links, all sectors and plaquette cost $\beta(1-\operatorname{ReTr}U/d)$. All periods are at least two. Count a positive bond at every basepoint and one face per ordered pair of axes $i<j$ there. Take the long axis for transfer, reverse temporal links on reflection, and take the entire periodic trace without vacuum subtraction. Lengths are in sites.

* **Order and signs, lines 24–50.** Write $A_k=u_{0,i}\cdots u_{k-1,i}$ and similarly $B_k$ at $j$. Then $Q_k x=A_k x B_k^{-1}$ even for noncommuting factors. The rectangle in one orientation is $x_{0,e}B_r x_{r,e}^{-1}A_r^{-1}$. The direction at the next step is $R_{u_k}^{-1}Q_k^{-1}\theta$, giving the scalar product with $Q_k(x_{k,e}-R_{u_k}x_{k+1,e})$. This uses a **real** inner product. Swapping slices, inverting $u$, and replacing $\theta$ by $R_u^{-1}\theta$ negates $h$, so $K_z^*=K_{-\bar z}$. Self-adjointness for imaginary $z$ alone would not give positivity.
* **Trace and reset, lines 52–63.** Every compressed kernel is a bounded matrix of fixed finite size over a probability space, locally entire in Hilbert–Schmidt norm. Two such factors suffice for cyclic trace integration, by splitting off one factor and applying the Hilbert–Schmidt pairing to the rest. This includes $r=1,N=2$ and $r=N=2$, with $J,J^*$ composed into the adjacent factors. The cut has $JJ^*$, the angular constant projection, even at $r=N$. A bare angular trace would sum the character of the closing rotation on retained modes. Although $x_N=x_0$, the two longitudinal holonomies need not agree or be trivial.
* **Compression.** A derivative of order $l$ raises angular degree by at most $l$, also for the adjoint at zero. This proves (5) from the right. More strongly, for a target derivative $j$, degree $\lfloor j/2\rfloor$ suffices. In each Leibniz term remove intermediate projections one at a time. At each cut the derivative orders on the two sides sum to $j$. One side has degree at most $\lfloor j/2\rfloor$ starting from its constant endpoint, even with any other projections still present. The omitted $I-P$ term vanishes by orthogonality. This argument applies before cyclic integration to the angular matrix element for fixed links. Thus $b_m$ in (7) can be replaced by $b_{m/2}$ for even $m$.
* **Deleting a Gaussian, lines 75–93.** For $u=1$ the remaining marked-link kernel is the characteristic function of the Gaussian on $\theta^\perp$, including all null directions. The other positive kernels multiply by tensoring their features. The real spatial factors sandwich the result. The direct integral over $\theta$ commutes with the simultaneous pullback on slice and angle because the projection onto $\theta^\perp$ transforms covariantly. Composing on the right with that Haar projection and substituting $y'=u\cdot y$ gives exactly $L$. No positivity at an individual nonidentity $u$ is required. The multiplier at exit is $e^{-iq\sqrt\beta(\theta,R_u y_e)}$. Hence $M_qLM_q^*$ supplies $e^{iqh}$. Indeed $\mathbb E e^{i\xi(h-a)}=e^{-h^2/2+ah-a^2/2}$, verifying both signs. Multiplication by $M_q$ need not preserve polynomial degree. The outer compression is essential.
* **Schatten step, lines 94–111.** With $B=K_{ib}\ge0$ the form bound annihilates its kernel on both sides. On $\overline{\mathrm{ran}\, B^{1/2}}$ it defines a contraction, with no bounded-inverse hypothesis. Hölder with exponents $2N,\infty,2N$ gives $\|B^{1/2}CB^{1/2}\|_N\le\|B\|_N$. No interpolation across integer periods is necessary. The pointwise operator norm of the compressed imaginary-source kernel is at most $T(x,y)$ by unitarity before projection. Positivity permits the power trace at odd $N$. The matrix trace bound costs $b_m$ once around the cycle. In (4) the $r$ marked factors cost $b_m^{r/N} Z^{r/N}$ and the rest $Z^{(N-r)/N}$. The case $N=r$ uses no Schatten norm of the identity.
* **Extraction, lines 112–128.** At $m=4$, $4!(e/4)^2D(D+2)/3=e^2D(D+2)/2$. Polynomial growth of the two dimension factors in (7) at fixed $d$ leaves convergence of the exponential series for $2c<1$. Sharpness of the endpoint $c=1/2$ is undecided. The log estimate requires a chart on the conditioning event, or a truncated reading there. An event of probability $1/2$ alone does not supply a chart. The conjugations in the axial product may depend on all links because the norm estimate is pointwise.
* **Lower bound and short periods, lines 132–158.** The derivative of $gXv$ is $gX^2v$ and the score contributes with the same sign inside the negative pairing. Haar integration gives the claimed score variance on disconnected groups as well. The kernel of $-\sum X^2$ in $\mathbb C^d$ is the common Lie algebra fixed space, so the restriction to $H$ has positive smallest eigenvalue. The basis direction can depend on $v$. The variance identity for $gv$ then gives a uniform norm deficit for the conditional mean on $H$. Normality of $G^\circ$ makes both blocks invariant. All six faces through a selected link involve it once. Parallel time links on the same side at distinct times cannot share a face, even when $N=2$. The other side is at a different transverse vertex even for transverse period two. The short link repeated at $r=N$ is held fixed. This validates the conditional product, Jensen and the diagonal torus control. Dropping the transverse side restriction in the lower bound can fail. With transverse period one and abelian $G$, the full-period commutator is identically one.

## 2. Independent numerical controls

Exploratory floating point only, Python 3 with NumPy 1.26.4 and one numerical thread. I computed angular matrix entries without angle sampling in the cyclic order-three example. Write $A_k,B_k,S_k$ for the two bond and relative gauge labels mod 3 and $\omega=e^{2\pi i/3}$. Enumerate all $3^{3N}$ arrays and weight by
\[
 e^{-1.5\beta\sum_k([A_k-S_k-A_{k+1}\ne0]+[B_k+S_k-B_{k+1}\ne0]+.36[A_k+B_k\ne0])}.
\]
Form $a_k=\omega^{A_k+\sum_{l<k} S_l}$ with cyclic bond indices and evaluate $Y=\sqrt\beta\sum_{k=0}^r(w_k-w_{k-1})a_k$ with zero weights outside $[0,r)$. Sum $3|Y|^4/8$ with the normalized weights using extended precision for the reductions.

For the transfer, use the draft's $W/27$ per choice of terminal slice and rotation. Put $g=\omega^S$ and $D_0=\sqrt\beta(\omega^A-g\omega^{A'})/2$. The coefficient of order $j$ from input mode $n$ to output mode $n+v-u$ is the sum over $u,v\ge0$, $u+v=j$, of
\[
        (W/27)g^{-n}D_0^u\overline{D_0}^{\,v}/(u!v!).
\]
Discard modes outside $[-4,4]$, multiply the coefficient arrays with weights $w_k^j$, and use the zero modes at both ends. For $N=3,\beta=1.7$ the three fourth derivatives in the stated order were $.75091885988054,1.12487347730453,1.78970745952010$. Agreement with enumeration was within $2\cdot10^{-14}$, also with modes $[-2,2]$. The all-unit full periods $N=2,4$ gave $.41246657175473,1.06109407561013$. For $N=r=3$ and unit weights, replacing $g^{-n}$ by $g^n$ gave $2.14919925$. Omitting the reset and taking the auxiliary trace with the same $Z$ gave $.48601212$.

At $a=.43,b=.71$, summing to order 44 and separately using the draft's 96 angles agreed within $10^{-15}$ per matrix entry. With singular values for the norms I get
\[
 \frac{\|K_{a+ib}\|_3}{e^{a^2/2}\|K_{ib}\|_3}=.9171690687,
 \qquad \frac{\|K_{ib}\|_3}{(9Z)^{1/3}}=.9730742953,
 \qquad \frac{\operatorname{Tr}K_{ib}^3}{9Z}=.9213783457.
\]
The last quantity explains the discrepancy. It changes no inequality.

**Noncommuting check.** Take an isolated spatial bond with no potential, fix its value to $I$ on each slice by endpoint gauge rotations, and use the six real matrices $R(2\pi k/3)\operatorname{diag}(1,\pm1)$ for $k=0,1,2$ with $R$ a planar rotation. In the invariant real four-space use $v=\mathrm{vec}_{\rm row}(I)/\sqrt2$, $A=u\otimes v'$, with $u,v'$ independently ranging over those six matrices. Normalize the 36 weights $e^{-\|b_A\|^2/2}$ where $b_A=\sqrt{1.7}(v-Av)$. For $(1,-.75,.3)$ sum $\|b_A+A(-.75 b_B+.3 B b_C)\|^4/8$ over the $36^3$ triples with product weights. I obtained $2.749166392088245$. Compressing to the 14 angular modes of degree at most two gave $2.749166392088250$, versus $1.818710115642815$ with inverse transport reversed. For replay orthonormalize the monomials omitting the last square, integrate on $S^3$ written $(\sqrt t\,e^{i\alpha},\sqrt{1-t}\,e^{i\gamma})$ with five Gauss–Legendre nodes on $[0,1]$ and ten equally spaced points on each circle. This tests representation order on a reduced model, with no simulation of a four-dimensional box.

## 3. Further analytic arguments for review

The following refinements use the full Wilson law above at $\beta\ge1$. Constants may depend on the fixed group and representation. I use the reviewed upper moments, the side conditioning and, for the last part of (E), the one-link contraction.

### Spreading a displacement over a product

Mark $m\ge1$ links traversed exactly once by a loop, no two on a common face. Hold all others fixed. Absorb intervening constants and any inversions into the independent factors $g_i$, so the holonomy is $g_1\cdots g_m$. Use the bi-invariant Riemannian metric induced by the normalized matrix norm. Each smooth positive factor density $p_i$ satisfies
\[
  \frac{d^2}{dt^2}\log p_i(g e^{tX})\ge-6\beta |X|^2 .
\]
Each incident face contributes at worst $-\beta |X|^2$ since $|\operatorname{Tr}(U X^2)|\le\operatorname{Tr}(-X^2)$ for unitary $U$. Translation and inversion preserve the metric.

Let $f$ be the conditional product density relative to probability Haar. Then
\[
   \frac{d^2}{dt^2}\log f(h e^{tX})\ge-\frac{6\beta}{m}|X|^2 .       \tag{A}
\]
Indeed use the **original** suffixes $s_i=g_{i+1}\cdots g_m$ and replace each factor by
$g_i(t)=g_i s_i e^{tX/m}s_i^{-1}$. Every suffix product starting at $i$ becomes its original value times $e^{(m-i+1)tX/m}$, by backward induction. The transformation preserves product Haar by triangular right translations. On a product fiber $g_1\cdots g_m=h$, the independent Haar coordinates are $g_2,\ldots,g_m$. Their transformation likewise preserves that measure and maps the fiber to the one over $he^{tX}$. Thus $f(he^{tX})$ integrates $\prod_i p_i(g_i(t))$ over a fixed fiber. The second log derivative of an integral is the tilted mean second log derivative plus a nonnegative score variance. Each trajectory has speed $|X|/m$. This proves (A), which survives averaging over the exterior by the same variance identity.

### Matching all moments, including large orders

For $\dim G>0$, even with disconnected components, the strip satisfies
\[
 c_G\min(1,\sqrt{pr/\beta})\le
 \big(\mathbb E\|1-U_{1\times r}\|^p\big)^{1/p}
 \le C_d\min(1,\sqrt{pr/\beta}),\qquad p\ge2.                       \tag{B}
\]
For the lower bound take $m=r$ in (A), a fixed unit Lie direction $X$ and $t=t_0\min(1,\sqrt{pr/\beta})$, with $t_0>0$ small enough that $\|1-e^{\pm tX}\|\ge t/2$. Both translates of $D=\{h:\|1-h\|< t/5\}$ by $e^{\pm tX}$ miss $D$. The midpoint inequality from (A) gives
\[
    [f(he^{tX})+f(he^{-tX})]/2\ge f(h)e^{-3\beta t^2/r}.
\]
Integrating on $D$ gives $\Pr(D^c)\ge e^{-3\beta t^2/r}\Pr(D)$ even under the conditioning. Taking $p$-th roots proves the lower estimate. The reviewed upper bound and compactness give the other side.

### Density estimates for bounded observables

Suppose now $G$ is connected of dimension $q>0$, with geodesic distance $d_G$. Write $s=\min(1,\sqrt{r/\beta})$. The **unconditional** strip density $f_r$ obeys
\[
 c s^{-q}e^{-C d_G(1,h)^2/s^2}\le f_r(h)\le
 C s^{-q}e^{-c d_G(1,h)^2/s^2}.                                      \tag{C}
\]
This yields comparisons by integration for every nonnegative bounded function, including indicators. Faithfulness and compactness make chordal and geodesic distances comparable. Hence the reviewed exponential moment, with compactness when $s=1$, gives a tail $C e^{-c R^2/s^2}$ beyond geodesic distance $R$.

For any $h$, take the half of the tangent ball of radius $a s$ where the first variation of $\log f_r$ is nonnegative, with $a>0$ below the injectivity radius. Its exponential image has Haar volume at least $c s^q$. By (A) the density there is at least $e^{-3a^2}f_r(h)$. The tail at $(d_G(1,h)-as)_+$ gives the upper bound. A ball about the identity of radius $C_0s$ carries at least half the mass by the tail and has volume at most $C s^q$. Choose $x$ there with $f_r(x)\ge c s^{-q}$. For any $h=xe^Y$ along a minimizing geodesic, (A) gives
\[
 f_r(h)f_r(xe^{-Y})\ge f_r(x)^2 e^{-6\beta |Y|^2/r}.
\]
Use $\sup f_r\le C s^{-q}$ and $|Y|\le C_0s+d_G(1,h)$ to obtain the lower bound. Exterior conditioning can move a peak away from one, so the centered tail was used only after averaging.

### Exponential approach to Haar and its sharp scale

For connected $G$, the **conditional** density of any product above with $m\ge\lceil\beta\rceil$ satisfies
\[
       \|f-1\|_\infty\le C e^{-c m/\beta}.                             \tag{D}
\]
Split the ordered product into independent blocks of $\lceil\beta\rceil$ factors and a remainder. For a full block, (A) from its maximum along minimizing geodesics gives $\min f_{\rm block}\ge\delta\max f_{\rm block}$ with $\delta=e^{-3\operatorname{diam}(G)^2}$. Thus $\delta\le f_{\rm block}\le\delta^{-1}$. Convolution by each further block contracts the centered sup norm by $1-\delta$ on subtracting its Haar component. The remainder cannot increase the norm. This gives (D), since $\lceil\beta\rceil\le 2\beta$. In four dimensions one can greedily select at least one nineteenth of the singly visited links, since each conflicts with at most $6\cdot3$ others. Repeated traversal of one link is not a source of independent factors.

In particular for a bounded measurable function $F$ of one such holonomy and $B$ measurable in the unmarked links,
\[
 \left|\mathbb E[B(F(U)-\textstyle\int F\,dg)]\right|
 \le C e^{-c m/\beta}\mathbb E|B|\,\|F\|_{L^1(dg)}.
\]
For a family, require each marked link to appear in only its own loop, exactly once, and no two marked links anywhere to share a face. The holonomies are then independent given the unmarked links. If every marked count exceeds or equals $\lceil\beta\rceil$, the joint TV distance to product Haar is at most the sum of the individual bounds, also after averaging. The conclusion fails for identical loops, where the pair is supported on the diagonal. Connectedness matters for (D). In $U(1)\times\{\pm1\}$ embedded diagonally, condition all exterior links to one. Each chosen sign flips with probability $(1+e^{6\beta})^{-1}$, so even $m=\lceil\beta^2\rceil$ factors need not mix the sign. The obstruction persists on positive-measure exterior neighborhoods by continuity. In fact, on an unconditioned $1\times m$ strip the sign is the product of the $m$ plaquette signs. A negative plaquette sign costs squared chordal distance at least two. The reviewed exponential bound at length one and a union bound give probability at most $C m e^{-c\beta}$ of a negative strip sign. For $m=\lceil\beta^2\rceil$ this tends to zero while Haar gives $1/2$.

For the strip the unconditional rate in (D) is sharp up to constants in the exponent. Remove the fixed vectors of the given representation and set $F(g)=\operatorname{ReTr}_H(g)/\dim H$ on the remaining space, so $\int F\,dg=0$ and $|F|\le1$. Put $W_j=\mathbb E F(U_{1\times j})$. Then
\[
    e^{-Cr/\beta}\le W_1^r\le W_r\le e^{-c r/\beta}.                  \tag{E}
\]
The last bound follows by the reviewed conditional contraction on $H$. For the middle inequality let $A$ act on slice functions with values in $\operatorname{End}_{\mathbb C}(H)$ viewed as a real Hilbert space, by the kernel $\int W(x,u,y)R_u\,du$, and let $J_0$ multiply a scalar by $x_e|_H$ with normalized matrix metric on $H$. Here the projection averages $f(y)\mapsto R_u f(u^{-1}\cdot y)$ and commutes with the scalar ungauged transfer acting componentwise. Thus $A\ge0$, and $J_0$ is an isometry. The trace of $J_0^*A^j J_0 T^{N-j}$ divided by $Z$ is $W_j$. In eigenbases for $A,T$ with eigenvalues $a_i,t_l$, use the probability weights
$|\langle i,J_0 l\rangle|^2 t_l^N/Z$ on $t_l>0$. The first moment of $a_i/t_l$ is $W_1$ and the $r$-th moment is at most $W_r$, since at $r=N$ omitted zero modes of $T$ contribute nonnegatively. Jensen gives the claim.

Finally $W_1\ge1-C/\beta$ by (2). For $1\le\beta\le B_0$ increase the coupling of just that plaquette from zero to $\beta$. At zero the numerator of $W_1$ is still nonnegative by the same positive transfer with the marked Gaussian replaced by one in $A$, keeping $T^{N-1}$ unchanged. The derivative of the expectation is $(\dim H/d)\operatorname{Var}(F)$. A single link on that face has conditional density at least $e^{-12B_0}$ against Haar, hence the variance is bounded below by $e^{-12B_0}\operatorname{Var}_{\rm Haar}(F)>0$, by conditioning and minimizing the squared deviation over constants. This supplies a uniform positive lower bound on each fixed compact coupling interval and proves (E). In particular $d_{\rm TV}(\mathcal L(U_{1\times r}),dg)\ge W_r/2$.

**Scope.** These estimates concern the bare product on one loop or families with the indicated private links. For $m/\beta\to\infty$ bounded tests lose dependence on the exterior even if the latter is nearby. The exponent counts links of the loop and is independent of the separation between supports. It cannot imply a gap for renormalized local observables. Tensoring in an independent gapless sector leaves every strip estimate intact, and no uniqueness or exchange of limits has been used.

## 4. Prior art checked

* [Chatterjee, arXiv:2006.16229v5, Lemmas 12.2–12.3](https://arxiv.org/pdf/2006.16229v5#page=32) explicitly conditions on one long side for a fixed-coupling representation bound. [Simon and Yaffe, Physics Letters B 115 (1982), 145–147](https://doi.org/10.1016/0370-2693(82)90815-2) is a perimeter-bound antecedent. [Bali, hep-ph/0001312v2, (4.20)](https://arxiv.org/pdf/hep-ph/0001312v2#page=31) records the plaquette-power lower bound on mean rectangles. The middle comparison in (E) is classical in substance.
* [Faria da Veiga and O'Carroll, arXiv:2205.07376v2, Theorem 4](https://arxiv.org/pdf/2205.07376v2#page=31) bound generating functions for scaled traced plaquette fields. Their sources and dependence on the insertion count differ from (7). [Naor, Peres, Schramm and Sheffield, math/0410422v1, Lemma 4.3](https://arxiv.org/pdf/math/0410422v1#page=9) assume a stationary reversible chain. The cyclic bridge example on line 158 correctly excludes a direct application.
* [Brzoska, Lenz, Negele and Thies, hep-th/0412003v2, §§I–II](https://arxiv.org/pdf/hep-th/0412003v2) discuss diffusion and the Haar limit phenomenologically for $SU(2)$. No exact heat law is asserted here. I did not find the transported-source inequality, (A) for Wilson products or the full conditional estimate (D) in these sources. This is a limited search with no priority claim. The cited arXiv records use [nonexclusive distribution](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) or [assumed distribution](https://arxiv.org/licenses/assumed-1991-2003/) terms. Publisher articles are linked only. No external code, figures or text were imported.
