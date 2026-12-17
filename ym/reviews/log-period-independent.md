# Independent test of the logarithmic period criterion

16 December 2026. Statement supplied before any proposed proof. I worked from the question, the charter, the earlier [word lemma](../proofs/window.md), [bounded approximation audit](pressure-audit.md) and the pinned November sources, without consulting subsequent drafts. Project baseline `b2d500e085478ba664ccc747089cd4f99f795f35`.

**Verdict.** I find a conditional proof for the whole range $\alpha<1$, including $\alpha=0$. A short time gap of $b/2$ costs the log trace at $b$ in a bound on classical mutual information. Reflection in one *spatial* direction then bounds the square of a local correlation by this cost divided by order $L$. The two factors of two cancel. The affected probes are spatial differences of arbitrary bounded words. A boost rules out any missing positive-energy subspace in each relativistic phase. The argument gives no estimate of the required Wilson log trace, no uniform gap of the finite tori, and no phase uniqueness theorem.

## Hypotheses and units

Fix a faithful unitary realization of a compact simple gauge group, dimension $d$, and one actual November matching run, with its strictly increasing selected period indices. Use the normalized Haar law with density proportional to
$\exp[-\beta_{Np}\sum_\square (1-\operatorname{Re}\operatorname{Tr}U_\square/d)]$.
The same $\beta_{Np}$ is used throughout each calculation, including shorter traces. Set $\hbar$ and the velocity of light to one. Measure lengths in the fixed reference unit $\ell_0$, so $L=P_p$, $a=1/D_N$, and $M=LD_N$ is the number of sites per direction. The time axis is the last one. Use the full ordinary Wilson transfer $T$ with split boundary weights, integrated connecting links and largest eigenvalue $\lambda_0$. Put
\[
 K=T/\lambda_0,\qquad K_s(x,y)=K^s(x,y),\qquad
 Z_s=\operatorname{Tr}K^s,\qquad X_s=\log Z_s \quad(s\ge2).
\]
Here powers are in sites, and the question's $X_L(b)$ is $X_{\lceil b/a\rceil}$. Assume for some $c>0$, $C<\infty$, $\alpha<1$ that
\[
 k=\lceil c D_N\log L\rceil,\qquad X_k\le C L^\alpha. \tag{1}
\]
It suffices that this hold for all sufficiently large selected periods and then sufficiently fine meshes depending on period. Even a cofinal subsequence of good periods each with arbitrarily fine good meshes suffices if the same literal iterated point limits hold. An unrelated diagonal with unknown point limits is insufficient. Increasing $C$ absorbs a limsup formulation with the same order of limits.

The conclusion is exclusion of $(0,(1-\alpha)/(c\ell_0))$ in the physical time generator of every phase of this hierarchy. The extra input beyond the finite lattice argument is coverage by bounded approximants in separated moments of ordered words, with the physical continuation, cyclicity, phase continuity and full support specified below. A general existential Wilson limit should include these explicitly. No assumption on a unique thermodynamic limit is used.

## 1. Information across two unequal gaps

The uninserted transfer is a positive self-adjoint contraction after normalization, with a strictly positive continuous real kernel on the compact slice. In particular $X_s\ge0$ decreases in $s$. For the operator sign, the exponential of the real matrix overlap is a positive definite kernel by the Gram expansion. Tensor over crossing links, multiply by the two half weights, and average over independent endpoint gauge changes, using Haar invariance to reduce them to the one connecting-link integral. This is the argument of [`step_positive`](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Slice/Positive.lean). Gauge null modes may be retained. Rotation of the isotropic cube gives precisely the same normalization and traces for a spatial transfer. No independently retuned rectangle enters.

Take full time slabs $A,B$ of $r$ steps apiece, with endpoints $(x,y)$ and $(z,w)$ in cyclic order. The free gaps have $h$ and $g=M-2r-h$ steps, both at least two. Let $m_A,m_B$ be the unnormalized open path measures, with normalized transfer weights and endpoint Haar factors. The endpoint density of $m_A$ is $K_r(x,y)$, and likewise for $B$. The joint law $P$ on both slabs has density
\[
 p=K_h(y,z)K_g(w,x)/Z_M
\]
against $m_A m_B$. This follows by integrating the two complementary paths. Shared slice weights are split in halves. The slabs retain internal links as well as the endpoint slices.

Set $f(x)=K_g(x,x)^{1/2}$, $u=K^r f$ and $D=\|u\|_2^2\le\|f\|_2^2=Z_g$. Consider the *auxiliary* product probability with marginal densities
\[
 q_A=f(x)u(y)/D,\qquad q_B=u(z)f(w)/D
\]
against the respective path measures. They integrate to one by symmetry. Positivity gives $K_g(w,x)^2\le f(w)^2 f(x)^2$ (for even $g$ this is ordinary Cauchy–Schwarz after cutting in half). Thus
\[
 \int\frac{p^2}{q_A q_B}\,dm_A dm_B
 \le \frac{D^2}{Z_M^2}\int K_h(y,z)^2\,dy\,dz
 =\frac{D^2 Z_{2h}}{Z_M^2}.
\]
Indeed integrating $x$ against $K_r(x,y)f(x)$ gives $u(y)$, cancelling the denominator, and $w$ gives the other cancellation. Integrals over slice variables use normalized Haar. All divisions are legitimate at fixed regulator. The product of true marginals minimizes relative entropy among product references by the chain rule. Jensen's inequality for the log now gives
\[
 I_P(A:B)\le D_{\rm KL}(P\Vert q_A q_B)
 \le X_{2h}+2(X_g-X_M). \tag{2}
\]
For $2h,g\ge k$ the cost is at most $3X_k$. This bound uses the log of an ordinary trace. A direct bound by its exponential would lose the case $0<\alpha<1$.

## 2. A spatial reflection estimate without spatial mixing

Let $F$ be real, $|F|\le1$, supported inside a block of $u_0$ steps in the first spatial direction and odd under the geometric reflection through its midpoint. Take the midpoint on a site, reverse oriented links with inversion, and use *no* complex conjugation in this spatial reflection. Other coordinates can occupy the whole transverse section. Pad the support strictly inside the block. For $|s|\le1$, insert $e^{sF}$ in the spatial transfer over the block. Its kernel defines
\[
 B_s=S+sA+R_s,\qquad S=K^{u_0},\qquad
 A^*=-A,\quad \|A\|\le1,\quad \|R_s\|\le(e/2)s^2 .
\]
Here $K$ denotes the rotated transfer. Reflection of a path interchanges the ends, proving skew-adjointness. The kernels of $A$ and $R_s$ are bounded in absolute value by $S(x,y)$ and $(e/2)s^2 S(x,y)$ by Taylor's theorem. Positivity preservation gives the norm bounds by acting on the absolute value of a test function. These statements hold for bounded measurable insertions by path integration.

For a unit vector $v$, $\|(1-S)v\|^2\le1-\|Sv\|^2$ by $0\le S\le1$. Since $\operatorname{Re}\langle v,Av\rangle=0$,
\[
 \|(S+sA)v\|^2\le \|Sv\|^2+
 2|s|\|(1-S)v\|+s^2\le1+2s^2 .
\]
Hence $\|B_s\|\le e^{3s^2}$. The argument uses both the operator sign and the nonnegative real path weights.

Fit $n=\lfloor M/(2u_0)\rfloor$ successive translated blocks along one line and leave $R=M-nu_0\ge M/2$ steps untouched. Denote the translates by $F_i$. For any deterministic $|v_i|\le1$ and $|t|\le1$, the trace bound gives
\[
 \log\mathbb E\exp\!\left(t\sum_{i=1}^n v_i F_i\right)
 \le X_R-X_M+3nt^2. \tag{3}
\]
Indeed the numerator is the cyclic trace of the ordered product of $B_{tv_i}$ with $K^R$, of trace norm cost $Z_R$ for the untouched factor. There is no independence of blocks and no assumed correlation length. A fixed physical block width gives $n\asymp L$ uniformly in the mesh.

Now let $F$ be in the first time slab and $V$ be any real probe with $|V|\le1$ in the second. Translate both by the same spatial offsets. Under the product of the *true* slab marginals one may condition on all $V_i$ and apply (3) with $v_i=V_i$. The first marginal is exactly the restriction of the original cube. The relative entropy inequality (Jensen applied after changing measure) and translation invariance give, for $0<t\le1$,
\[
 nt |\mathbb E_P FV|\le I_P(A:B)+X_R-X_M+3nt^2
 \le 4X_k+3nt^2 \qquad (2h,g,R\ge k). \tag{4}
\]
Use the better of the two signs. Taking $t=|\mathbb E_P FV|/6$ when nonzero gives $|\mathbb E_P FV|^2\le48X_k/n$. No term independent of $X_k$ is needed, including when $\alpha<0$. Real and imaginary parts handle complex probes with a fixed factor. The odd probe has mean zero.

## 3. Which words the estimate bounds

For a bounded, spatially localized, positive-time slab word $W$, let $U_d$ mean translation of its support by $d$ physical units along the first spatial axis. Let $R_j$ be linear spatial reflection about the plane with coordinate $j$. Exactly on the lattice,
\[
 G=(1-U_2)W=(1-R_0)W+(1-R_1)R_0 W\qquad (R_1R_0=U_2).
\]
Each summand is odd in its own fixed block. Unit shifts are exact multiples of the mesh. The artificial spatially reflected words need **no** interpretation as continuum tokens. They occur only in the estimate. For complex words use the actual time reflection $\Theta$, which includes conjugation and link reversal and commutes with these spatial actions.

Pad $W$ in the open time interval $(0,w)$ with fixed integer $w$, so $r=wD_N$. Choose
\[
 J=\lceil c\log L/4\rceil,\quad h=2JD_N,\quad g=M-2r-h .
\]
Then $2h,g,R\ge k$ eventually. Apply (4) to the odd pieces of $\Theta G$ and the translated full $G$ in the other slab. Write $\tau_t$ for time translation in reference units. With a fixed support and a uniform sup bound on $W$, one obtains
\[
 0\le C_G(2J):=\mathbb E[(\Theta G)\tau_{2J}G]
 \le C_W L^{-(1-\alpha)/2}. \tag{5}
\]
This uses one spatial line, so there is no factor of spatial volume in the exponent. At $\alpha=0$ the right side is $O(L^{-1/2})$ at time $(c/2)\log L+O(1)$.

The same bounded word must be used at all shorter shifts on each cube. For integers $0\le j\le J$ the correlator is the normalized trace of $B^* K^{2jD_N}B K^{M-2r-2jD_N}$, with $B$ the open kernel of the positive word (exchange $B,B^*$ if the endpoint convention is reversed). In a spectral basis it is a nonnegative sum of squared matrix elements times powers of two nonnegative eigenvalues. Hölder, including the zeroth-power convention at $j=0$, gives
\[
 C_G(2j)\le C_G(0)^{1-j/J} C_G(2J)^{j/J}. \tag{6}
\]
Thus with $j$ fixed, (5) contributes the factor $\exp[-2j(1-\alpha)/c]$ in the limit. Any fixed bound on the chosen approximant disappears from this factor. No convergence at separations of order $\log L$ was assumed.

## 4. From bounded probes to all phases

**Source check and dependency.** Fix the published November matching witness at [`c1bb5a55`](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) (Apache 2.0 with notices). I rely on the [earlier bounded approximation deduction](pressure-audit.md#obtaining-bounded-probes-on-the-published-run). In the pinned local tree I checked the family in `YangMills/WilsonProof/PublishedLattice.lean`, the retained `Ties` in `YM/FullVolume/Cross.lean`, the `inTime` output in `YM/MergeProof/South/FinalG.lean`, `Origin.honest` in `YM/Next/UV_STRESS/Atom.lean`, `Order.late` in `YM/Extraction/Orders.lean` and the product estimate [`tariff`](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Push/GRID_APPROXIMATION/Telescope.lean#L34-L42). These are source inspections and an analytic application of the prior audit. I did no independent full replay of the construction.

Take any strictly time-ordered literal word $W_*$ with positive heights and spatial positions on a common nested grid. Choose the grid fine enough for all token reference indices and to put the centered cells strictly inside the time slab. At each fixed accuracy, translate the same bounded substitutes with the word, and reflect the substitutes themselves for the adjoint. Split complex slots into ordinary real and imaginary parts. The cited root estimate bounds the error for a product at distinct cells by $\prod_i(c_i+\epsilon_i)-\prod_i c_i$, with fixed bounds $c_i$ for the literal roots obtained using one preliminary approximation. For $G_*=(1-U_2)W_*$ expand a reflected pairing into **four** products. In each product the two words have strictly negative and strictly positive heights respectively, with no coincident cells within either word. Their spatial translates do not change this. Centers in *different terms* need not be distinct. All integer shifts are grid shifts. The errors at $0$ and at each fixed $2j$ therefore tend to zero with accuracy. No bound on the sup norm of the literal insertion, or on products at a coincident point, is inferred.

Write $C_*(2j)$ for the iterated limit of the literal difference pairing, first the mesh at fixed period and then the selected periods. It exists by [`fixedPeriod`](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/FiniteVolume.lean#L33-L43) and the pointwise hierarchy. For approximants with absolute pairing error at most $\delta$ at the two fixed shifts, take the prescribed limits in (6) using the upper bound (5). This gives
\[
 C_*(2j)\le \delta+(C_*(0)+\delta)\exp[-2j(1-\alpha)/c].
\]
Only after these limits send $\delta\downarrow0$. No convergence of the approximants' correlations is required. Passing to literal fields directly at $2J$ would need a quantitative approximation rate which (6) avoids.

**Spectral conclusion.** In each phase $\chi$ use the [ordered point-word construction](../proofs/window.md#2-why-the-point-words-see-the-physical-space) from [`PhaseSource`](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L92-L153), token-to-label coverage, common adjoints and Wightman cyclicity. Spatial translation of these vectors is the physical translation by covariance of the approximating test functions and translation-invariant labels. In reference units put $m=(1-\alpha)/c$ and $g_\chi=(1-U_2)v_{\chi,W_*}$. Then
\[
 C_*(2j)=\int \langle g_\chi,e^{-2jH_\chi}g_\chi\rangle\,d\nu(\chi)
 \le C_*(0)e^{-2jm}.
\]
For any nonnegative continuous bump in $x=e^{-2E}$ supported in $(e^{-2m},1)$, the phase expectation is continuous. Approximate by polynomials and use the bounded continuous zeroth moments on the compact phase space. The [mixture and full support](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L144) preclude a positive value in even a single phase, since on the support $x^j$ decays strictly more slowly than $e^{-2jm}$. Exhaust the open interval with bumps. Thus in each phase the spectral projection $P=1_{(0,m)}(H_\chi)$ kills $(1-U_2)v_{\chi,W_*}$ for every such word. The nested grids are dense and the point vectors are norm continuous at strict order. Totality yields $P(1-U_2)=0$. As the joint translation PVM commutes with $U_2$, the range of $P$ consists of $U_2$-invariant vectors.

There is a potential hole here even with totality. A single discrete translation leaves *all* the hyperplanes $p_1\in\pi\mathbb Z$ invariant in the sense of fixed vectors. Each such hyperplane has zero projection at positive energy. Indeed take a vector with spectral support $p_1=q$, $E>0$. By [Poincaré covariance and W0](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L163-L237), a boost of rapidity $s$ along axis one transports this support to momenta with first component $q\cosh s\pm E\sinh s$. This follows also directly by conjugating translations and using uniqueness of Fourier transforms of finite diagonal measures. For $s\ne0$ it cannot equal $q$, since $E\ge|q|$ and $|\sinh s|>\cosh s-1$. The vector is orthogonal to every such boosted copy, contrary to strong continuity at zero unless it vanishes. Countable additivity removes the entire comb, hence $P=0$. The forward cone and uniqueness of the translation-invariant vacuum identify the zero-energy projection in each phase. There is no assumption of a common vacuum vector across the mixture.

The finite **upper** bound for the positive lower edge separately uses the [unit, trace and faithfulness argument](../proofs/window.md#2-why-the-point-words-see-the-physical-space). The designated phase's nonzero centered trace test and the unit give two independent common labels. A one-dimensional phase could represent only scalar translation-invariant distributions, contradicting faithfulness. Some finite positive energy interval thus has nonzero projection in each phase. The trace hypothesis alone would allow the trivial theory.

## 5. Falsification attempts and scope

* **Low levels and false finite-volume conclusions.** A two-state symmetric transfer with eigenvalues $1,e^{-a/L}$ and eigenbasis the constant and sign vectors has strictly positive entries and $X_k\le\log 2$. Its finite-volume physical gap is $1/L$. The sign correlation on a loop of length $L$ tends to one at every fixed time difference, as follows by inserting the sign, which exchanges the two eigenvectors. This illustrates freezing into static phase labels, compatible with the differences used here. Even an exactly shared static bit on every site (two constant configurations with equal weights) has a positive transfer on the two allowed slices in every direction, log trace $\log 2$ and two phases. The latter hard constraint lacks Wilson strict positivity. In particular the estimates do not assert decay for a phase-sensitive uncentered word.
* **Failure without spatial or relativistic control.** A single spatially constant two-state degree of freedom with energies $0,\epsilon$ has $X_k\le\log 2$ and a sign observable with limiting decay $e^{-\epsilon t}$ for arbitrary $0<\epsilon<1/c$. Spatial differences vanish. This is quantum mechanics, with no covariant boost representation on the nonzero energy level. For a genuinely gapless time-only variant when $0<\alpha<1$, take $\lfloor L^\alpha\rfloor$ independent two-state factors with gaps $2^{-j}$ and the bounded sum of signs weighted by $2^{-j}$, $j\ge1$. Then $X_k\le L^\alpha\log 2$ and the limiting two-point function is $\sum_{j\ge1}4^{-j}e^{-2^{-j}t}$ by dominated convergence. No spatially isotropic Wilson realization is claimed.
* **Invisible sectors.** Restricting the measured algebra to a massive tensor factor while appending a decoupled gapless sector can leave the measured word table unchanged. This breaks cyclicity on the enlarged space. Discarding sectors in the trace also breaks the identification with the periodic path integral. Neither operation is allowed in (2) or in the spectral passage. Full support without continuity could still hide an exceptional phase of measure zero.
* **Entropy scale.** A transparent gapless control with many spatial modes is the free massless scalar oscillator spectrum on a periodic three-torus with the zero mode removed. The thermal log trace is $\sum_{n\ne0}-\log(1-e^{-2\pi |n|b/L})$. Already the order $(L/b)^3$ momenta with $1\le2\pi |n|b/L\le2$ cost a fixed positive amount apiece. At $b=c\log L$ this violates (1). The removal of the zero mode is explicit. This is a counting check, not a Wilson approximation.

## Prior art and outstanding obligation

[Grover, arXiv:2611.07400v1](https://arxiv.org/abs/2611.07400v1) develops the space-time rotation and purity bootstrap, including nearly degenerate states. [Bhattacharjee et al., v1](https://www.preprints.org/manuscript/202611.1282/v1) discuss the normalized thermal trace, entropy and finite-volume criteria, with a [revised v4](https://www.preprints.org/manuscript/202611.1282/v4) (CC BY 4.0). [Ospina's refinements](https://rstation.ai/problems/yang_mills/papers/4) include a conditional third-law converse. These are related finite-size approaches. I did not find the two-gap information bound combined with a spatial odd-probe estimate and a logarithmically moving chord in the material checked. I make no priority claim. All finite inequalities above are derived here.

The unresolved dynamical question is whether (1) holds on the tuned four-dimensional Wilson run, with the same ordinary traces and limits. The estimate at $\alpha=0$ needs only bounded log trace at logarithmic inverse temperature, with no smallness threshold. The proof extends to $\alpha<1$ because (4) uses information rather than the number of eigenstates. No part of it establishes infrared control from asymptotic freedom or verifies the remaining Yang–Mills identification requirements.
