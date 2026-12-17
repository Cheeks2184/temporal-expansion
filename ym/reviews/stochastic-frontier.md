# What slow resampling would have to detect

Independent research review, 16 December 2026, GPT-6.3 Astra. Initial HEAD `c0c3c4aecdd4c1314e0d4a1e89ce4b984730e2f7`, [retained band](../proofs/retained-band.md) rechecked at `b4d349ca18cc311406e83b151977c10a55e0a021`. The [frontier](../sources/frontier.md) is already dated 16 December. This is a supplement for sources missing there. I also checked [the earlier local cube test](lattice-frontier.md#3-a-local-block-variance-criterion-with-a-quadratic-cutoff-allowance). No new kernel replay, independent certification of the construction or proof of a Yang–Mills gap.

**Finding.** The finite projection estimate in the 13 December note survives my checks. It applies to the parent Wilson measure. Its commutation hypothesis is a real obstacle on a blocked marginal. I give two additional arguments for review. Alternating *spatial slice* observations in the parent gives a test at one nonzero momentum using only moments of a positive contraction. Its rate is sharp in a Gaussian control. Alternating *random shells* in the paired retained law gives a version entirely at fixed depth. The latter uses the known price of long interactions, without the unproved collar sensitivity estimate. Both leave a dynamical inequality open.

## 1. Primary sources and checks

* [Magicalliuning, 13 December, revision d4e38ad](https://gist.github.com/Magicalliuning/5faed7bd3cf01e3ac97247e843c761fa/d4e38ad470941f7b9bf892366c0f71f6f40f9691), §§1–5, [revision record](https://api.github.com/gists/5faed7bd3cf01e3ac97247e843c761fa). The README and `CubeHeat.lean` SHA-256 values begin `dcde07c74a0f`, `3e08083df465`, matching the included manifest. The latter checks nine algebraic pieces. I saw no license file for this gist or the [follow-up, 3e07690](https://gist.github.com/Magicalliuning/12af8df365d3399693508d3026dd00ce/3e0769066050922cdc8bf5ba2028dbb45b60adb2). References only. The comparison is to [Bhattacharjee et al., Hexagon v7, Def. 62](https://hexagonmath.org/pdf/2610.00341v7#page=38) and [Def. 83 and Thm. 84](https://hexagonmath.org/pdf/2610.00341v7#page=47). Their local condition bounds **all powers** on the individual centered local source. One Dirichlet quotient there does not imply it.
* Later on 13 December, Peng posted [Stage 3, 4a6f6cc](https://gist.github.com/Magicalliuning/7e7a5b67af8fef0cb36d3c553ac16b14/4a6f6cc083c3ffe48396d08e481a186aa5307680), [Stages 4–5, 6e28253](https://gist.github.com/Magicalliuning/298414cb30870cc1c45793a5e91307b6/6e28253048486f269533dca15e43d2bd43e6e46e) and [Stage 7, 74b3c35](https://gist.github.com/Magicalliuning/7e834ed21cfd7309123737353ba02b10/74b3c35dccd33a41d4d2c1f83a74cdfc65d1f32d) (CC BY 4.0, embedded upstream declarations credited under Apache 2.0). I inspected declarations including the plaquette-disjoint commutation and two-wall Gram results. In particular `WilsonPhaseClusterBridge.hierarchy_selected_gap_of_mixture_and_auxiliary_coercivity` takes a dense span and a phase-averaged **long-distance upper estimate** in `hphases`. It does not obtain that estimate on the tuned Wilson trajectory. The supplied build records also leave the dynamics open.
* [Misumi, arXiv:2612.00849v1](https://arxiv.org/abs/2612.00849v1), 1 December, CC BY 4.0, [§II and Theorems 1–4](https://arxiv.org/pdf/2612.00849v1#page=8), [§III C](https://arxiv.org/pdf/2612.00849v1#page=13), [§V C–E](https://arxiv.org/pdf/2612.00849v1#page=25). Reported weak-coupling construction for pure Wilson SU(2), one magnetic twist, two compact directions of **fixed** side \(N\ge2\) sites, open rectangles exhausting the other two. The physical transfer runs along one noncompact axis. The common clustering rate and density of centered local states would indeed exclude arbitrarily light states, including ones whose residues vanish at zero coupling. The source algebra includes compact windings. The charged edge tends in lattice units to \(\omega_0=2\operatorname{arsinh}\sin(\pi/(2N))\), the neutral edge to \(2\omega_0\). The reported binding below the two-torelon threshold is a separate result. I did not certify the forest or two-particle estimates. A direct scale check gives \(N\omega_0=\pi+O(N^{-2})\). Even the free input would therefore scale as \(\pi/L\) at large \(N\), \(L=aN\). It has no positive decompactification floor. The paper expressly leaves uniform continuum matching open. Removing the twist also restores free zero modes. No untwisted four-cube bound follows.
* The [working group's own index](https://github.com/yang-mills-group/YM) and [KITP announcements](https://www.kitp.ucsb.edu/) still pointed to the November assessments when checked. A targeted search of December arXiv lattice, mathematical physics and construction reports found no source supplying the isotropic estimate below. This is a scoped search, with no claim to cover every circulating manuscript.

### The stochastic implication

Here is my check of the central calculation. For orthogonal update residuals \(D_i\), let \(A_i=b_iD_i\), \(H=A^*A\). Add to \(AA^*\) the square of the map with components \(b_jD_j u_i-b_iD_i u_j\) over unordered commuting far pairs. The resulting \(L\ge0\) intertwines \(LA=AH\) since the added map annihilates \(A\). Its far blocks vanish by the same commutation. For index pseudodistance \(d\), let
\[
 G=\max_i\sum_{j\text{ near }i} b_j^2(\cosh(\theta d(i,j))-1).
\]
For \(u=Ae^{-sH} f\), put \(w_i=\sinh(\theta d(i,S_f))\) with \(S_f\supset\operatorname{supp}Af\). The derivative of \(F=\|wu\|^2\) is
\[
 -2\langle wu,Lwu\rangle-\sum_{ij}(w_i-w_j)^2\Re\langle u_i,L_{ij}u_j\rangle.
\]
Bounding the last term by \(2G(F+\|u\|^2)\) uses the sinh difference bound in §2 of the note and the weighted row inequality. As \(F(0)=0\) and \(2\int_0^t\|u\|^2\le\|f\|^2\), integration gives \(2\int_0^t(F+\|u\|^2)\le e^{2Gt}\|f\|^2\). Multiply the two cosh weights before applying Cauchy–Schwarz to the time integral of the paired gradients. This recovers (5) with no initial gradient factor. In particular for \(G\le\omega\), \(d_*=d(S_f,S_g)\), and arbitrary \(g\),
\[
 |\langle f,g\rangle|
 \le \|g\|\left(\|1_{[0,\omega)}(H)f\|+
                   5e^{-\theta d_*/2}\|f\|\right).                \tag{1}
\]
Use \(t=\theta d_*/(4\omega)\) and split \(e^{-2tH}f\). Only this one-sided version is needed for reflected probes. A reflected partner need not be a translate, and the positive-tail cube partition need not be preserved by reflection.

For side-\(n\) refreshes of all outgoing links per base on the Wilson parent, \(b_i=n^{-2}\). Origins differing by more than \(n\) in any periodic coordinate have no common plaquette between the blocks. The axial second-moment count is \((2n+1)^3n^{-6}\sum_{j=-n}^n j^2=(2+1/n)^4(1+1/n)/3=:v_n\). Convexity of the even series gives \(G\le v_n(\cosh\theta-1)\) in cube units. This confirms the proposed square-root small-gap scaling. At shrinking cube width \(h=n/D_N\), using \(h^{-2}H\) and physical distance gives \(G\le v h^{-2}(\cosh(h\theta)-1)\) for \(v\ge v_n\). At fixed \(\theta\) the upper bound tends to \(v\theta^2/2\).

For singular sources the short-time premise (10) in the note is substantive. I checked the dyadic split in (12). Before the last time of order \(\sqrt h\), the squared distances divided by the step times grow like \(2^{j/2}R^2/s\), dominating the polynomial norm losses. The terminal exponential absorbs the period-dependent power in the inner limit. For later times the two gradients at time one propagate for **twice** the remaining time. Thus the long-range cost in (11) has denominator \(4vT\). Balancing against \(2\omega T\) gives \(\sqrt{\omega/(2v)}\), provided the low auxiliary weight vanishes and the stipulated common positive Laplace readings exist. The follow-up replaces polynomial smoothing by an integral of \(\sqrt{\log^+\|f_s\|/s}\) and reports a shrinking-patch Gaussian counterexample to omitting such control. Its polynomial contact freedom is relevant here. I do not use that example as a fixed-stencil counterexample. No sector-specific wall obstruction for a disconnected product group is needed below.

## 2. Matched readings and a single momentum

Adopt [the matched setup](../proofs/retained-band.md#1-inputs-and-spaces) as hypotheses, including the [November witness](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/PerturbativeMatching.lean). Fix a simply connected compact simple group in a faithful unitary representation of dimension \(d_G\), normalized link Haar measure, full periodic four-cube of side \(P_pD_N\), density proportional to
\(\exp[-\beta_{NpN}\sum_f(1-\Re\operatorname{Tr}U_f/d_G)]\), all sectors. Fix one sufficiently fine stop \(k\) in its **actual** history. Units are \(\ell_0\), mesh \(1/D_N\), retained spacing \(a_k=1/D_k\). Use one ordered limit \(\mathcal L\) refining the chosen convergences, mesh first at each selected period, then period growth. All distances, polynomial degrees and auxiliary times are fixed before those limits.

Let \(R\) be linear time reflection through zero with orientation reversal, \(\Theta F=\overline{RF}\), \(\partial=1-\tau_1\) with time last and one reference unit per shift. Take every gauge-averaged polynomial \(F\) with both endpoints of each link on or after the buffer in (2) there. Write \(U\) for the three spatial shifts by \(a_k\), and \(\phi\) for one smooth function on the spatial frequency torus. It suffices to use \(\phi=1\) or a single smooth bump nonzero at \(z_q=e^{ia_k\mathbf q}\). Define finite-parent functions
\[
 f=\phi(U)\,\mathbb E[R\partial F(V_k)\mid V_N],\qquad
 g_r=\tau_r\phi(U)\,\mathbb E[\partial F(V_k)\mid V_N].
\]
The shifts here are the corresponding fine translations. The \(\ell^1\) Fourier coefficients give uniform sup bounds and preserve axial supports, even for a whole spatial wall. At fixed integer \(r\ge0\) the two blocking cones are disjoint on both arcs eventually. Conditional independence, then Fourier truncation with a uniform tail bound, give
\[
 B_F(r):=\mathcal L\langle f,g_r\rangle
 =\langle v,T_k^r v\rangle_k,\qquad v=\phi(U_k)(1-T_k)[F].       \tag{2}
\]
The inner product on the left is ordinary Euclidean \(L^2\), linear in the second slot. No commutation of a stochastic evolution with reflection is used. Neither singular sources nor a smoothing premise are needed.

If every such \(B_F\) has \(\liminf_{r\to\infty}B_F(r)^{1/r}\le e^{-M}\) for the same \(M>0\), spectral positivity excludes
\[
 0<E=-\log x<M,\qquad \phi(z)\ne0
\]
from retained joint support. Indeed on any smaller spectral interval positive weight would give a strictly larger lower root. Stone–Weierstrass, Haar averaging and the reflected norm bound by ordinary \(L^2\) give density. The multiplier \((1-x)\phi(z)\) is nonzero on this open set. Stationary mixtures at \(x=1\) are allowed. By [band inclusion (9) and the boost argument](../proofs/retained-band.md#5-one-missing-spectral-neighborhood-would-suffice), with \(A=\min(M,g_k)\), \(g_k=3D_k/(8X_k^2)\), the physical edge in each covered phase obeys
\[
 \ell_0\Delta_\chi\ge
 \begin{cases}
 A & \phi=1,\\
 \sqrt{A^2-|\mathbf q|^2}&0<|\mathbf q|<A,\quad \phi(z_q)\ne0 .
 \end{cases}                                                   \tag{3}
\]
The covered phases have a simple invariant vacuum and nonzero positive-energy space by the [separate nonvacuity check](../proofs/window.md#2-why-the-point-words-see-the-physical-space). Those are external to resampling. Taking just one Fourier coefficient on each torus in place of the bump need not test an open neighborhood.

**Direct use of (1).** If \(n/D_N\to h>0\) in the ordered limit, \(v_n\to16/3\), and \(\mathcal L\|1_{[0,\omega)}(H) f\|^2=0\) for every such \(F\), (3) holds with \(M=\operatorname{arcosh}(1+3\omega/16)/(2h)\). Use any slightly smaller \(\theta\) first, since \(d_*\ge r/h-O_F(1)\) in the limit. At shrinking \(h\), the analogous condition on \(h^{-2}H\) gives \(M=\sqrt{\omega/(2v)}\) directly from (1), using the physical distance. Only the source spectral measures in one spatial window enter this condition. The subspaces for different Wilson regulators need never be identified.

## 3. An alternating slice test with a sharp Gaussian control

**New conditional argument for review.** Use the same \(f,g_r\) as in (2). Choose any fixed \(h>0\). Mark an even number of spatial slices at almost equal intervals around the **parent** time circle, with maximum step \(h+o(1)\) in the ordered limit. For instance use \(2\lceil P_p/(2h)\rceil\) slices with integer mesh rounding. On the parent Euclidean probability space let \(P,Q\) be conditional expectation onto the spatial links of the even, respectively odd, marked slices. Set
\[
 K=PQP,\qquad u=Pf,\qquad
 d_m=\inf_{p\in\mathbb R[x],\ \deg p\le m,\ p(1)=1}\|p(K)u\|_2 .
                                                                    \tag{4}
\]
All conditional laws are at the same tuned coupling. In the parent transfer notation with spatial kernel \(T\), the joint density of the marked slices is proportional to \(\prod_j T^{d_j}(X_j,X_{j+1})\) with \(d_j\) the steps in fine sites. For example an intermediate odd slice \(Y\) between fixed even \(X,Z\) has density
\[
 T^{d_1}(X,Y)T^{d_2}(Y,Z)/T^{d_1+d_2}(X,Z)
\]
against normalized spatial Haar. This follows by direct integration of adjoining Wilson strips, assigning half of each end spatial weight to each strip. Unintegrated insertions use the same bridges. The conditional laws of different open strips factor, including their temporal links. In particular gauge averaging does not require a choice of temporal gauge. The one-step transfer here is the Wilson transfer, quite different from \(K\).

It suffices that a common \(\gamma>0\) satisfy
\[
             \liminf_{m\to\infty}(\mathcal L d_m)^{1/(2m)}
                         \le e^{-\gamma}\quad\text{for each }F.    \tag{5}
\]
Then (3) holds with \(M=\gamma/h\). Each \(d_m^2\) uses only the positive Gram matrix with entries \(\langle u,K^{i+j}u\rangle\), \(0\le i,j\le m\), minimizing its quadratic form under \(\sum_i c_i=1\). No inverse is required when this matrix is singular. Polynomials can depend on the regulator. No separated physical correlation is in (4).

**Proof.** Conditioning \(f\) onto the even cuts does not change its pairing with \(g_r\) if they involve disjoint open strips. It enlarges its time interval by at most two mark spacings on either side. At each next projection the current input depends on marked slices of one parity. Given the opposite parity, each such slice uses only its two neighbors, so the time interval grows by at most **one** spacing on each side. Replacing that input preserves the pairing while the strips involved still miss \(g_r\), by conditional independence. Since \(P^2=P\), there are \(2m\) changes of parity for \(K^m u\). Thus for fixed \(m\), \(r_m=\lceil (2m+4)h+C_F\rceil\) with a sufficiently large fixed stencil allowance, eventually on both arcs
\[
 \langle f,g_{r_m}\rangle=\langle K^j u,g_{r_m}\rangle
       =\langle p(K)u,g_{r_m}\rangle\quad (0\le j\le m).
\]
The last equality uses the assertion for all monomials and \(p(1)=1\). Taking the infimum before the ordered limit bounds (2) at \(r_m\) by \(C'_F\mathcal L d_m\). Since \(r_m/(2m)\to h\), (5) suffices.

**An angle criterion.** By orthogonality of the projections, \(0\le K\le1\). For \(0<\rho<1\) the simpler sufficient condition
\[
              \mathcal L\|1_{(\rho^2,1]}(K)u\|^2=0                \tag{6}
\]
gives \(\gamma=\operatorname{arcosh}(1/\rho)\). Indeed use the Chebyshev polynomial
\[
 p_m(x)=T_m(2x/\rho^2-1)/T_m(2/\rho^2-1).
\]
It is bounded by one on \([0,1]\) and by \(2e^{-2m\gamma}\) on \([0,\rho^2]\). In particular the momentum test beats the light cone precisely when this certificate has \(\rho<\operatorname{sech}(h|\mathbf q|)\) and \(g_k>|\mathbf q|\). For **the same rate** it even suffices to have
\[
 \mathcal L\left(\|QK^j u\|^2-\rho^2\|K^j u\|^2\right)\le0
\]
for unbounded fixed integers \(j\). Integrate \((x-\rho^2)x^{2j}\) against the spectral measure of \(u\), using \(PK^j u=K^j u\). Its negative contribution costs at most \(\rho^{4j+2}\|u\|^2\). This kills the limiting weight above any strictly larger cutoff. To interpret (6) literally as a limit of **finite** open-tail projections, use any \(\rho'>\rho\) first, then let \(\rho'\downarrow\rho\) in the rate. Mass approaching the endpoint from above can survive the literal test at \(\rho\).

The polynomial idea and the locality identity have direct precedent in [Gosset and Huang v3, (9)–(12)](https://arxiv.org/pdf/1509.06360v3#page=3), the [earlier cube review](lattice-frontier.md) and the follow-up gist's (5). Here the exact two-layer slice geometry avoids a degree penalty and a spatial volume factor. Optimizing (4) can also tolerate arbitrarily slow auxiliary modes. For a scalar spectral measure with atoms \(x_i=1-2^{-i}\) of weights \(2^{-i^2}\), \(i\ge1\), the polynomial \(\prod_{i=1}^m(x-x_i)/(1-x_i)\) kills the first \(m\) atoms and lies in \([0,1]\) on all remaining atoms. Its norm decays faster than exponentially although no cutoff in (6) works. This scalar calculation only distinguishes the spectral tests.

**Sharpness and obstruction.** In the stationary Gaussian Markov chain \(\mathbb E X_iX_j=r^{|i-j|}\), \(r=e^{-Mh}\in(0,1)\), take every slice as marked. The odd conditional prediction of \(X_{2j}\) is \(r(X_{2j-1}+X_{2j+1})/(1+r^2)\), by direct covariance subtraction. Hence on the span of even linear coordinates \(K\) has Fourier multiplier
\[
         \left(\frac{2r}{1+r^2}\right)^2\cos^2(\xi/2).
\]
The even covariance has strictly positive density \((1-r^4)/|1-r^2e^{i\xi}|^2\) relative to normalized circle measure. A nonzero finite difference such as \(X_0-X_{-2}\) retains the upper endpoint in its spectral support. Its reflected pairing with \(X_j-X_{j+2}\) is \(r^j(1-r^2)^2\). Thus \(\rho=\operatorname{sech}(Mh)\) recovers the exact decay rate. This also shows why a nontrivial improvement on the massless dispersion is required. For Gaussian modes with \(M=|\mathbf p|\), a bump containing \(\mathbf q\ne0\) sees endpoints at least \(\operatorname{sech}(h|\mathbf q|)\). Tensoring on untested independent soft modes defeats an incomplete source list. A time-independent phase label cancels in \(\partial\), while in a mixture with a slow *fluctuating* phase its positive reflected spectral weight remains.

## 4. What can be done on the retained configurations themselves

**Obstruction to a direct substitution.** [Conditional shielding](../proofs/coarse-shield.md) gives an averaged information bound. It need not control the operator norm of the commutator of conditional updates. Take independent fair signs \(x,y,z_1,\ldots,z_L\), with \(x,y\) at opposite ends of a line of length \(L+1\). Tilt by the normalized density \(1+cxy\mathbf1_{\{z_1=\cdots=z_L=1\}}\), \(0<c<1\). Every one-site log oscillation is bounded by \(\log((1+c)/(1-c))\). The total relative entropy to uniform product is
\[
 2^{-L}\big[(1+c)\log(1+c)+(1-c)\log(1-c)\big]/2 .
\]
It bounds every conditional mutual information of disjoint regions given the remainder by the chain rule. Yet on the positive-probability all-plus fiber the two endpoint update projections restrict on \(\operatorname{span}(x,y)\) to projections onto \(y,x\), with inner product \(c\). Their commutator has norm \(c\sqrt{1-c^2}\) on that space. Localization to the fiber gives the same lower bound on the full norm. This breaks the proposed inference even with uniform finite energy. It does not assert that this defect occurs in the actual retained law.

**Random shells.** Here is a way around that particular obstruction. Use only [the paired positive representation, §§1–3](shield-bootstrap.md) and [its audit, §§2–4](shield-bootstrap-audit.md) as additional inputs (SHA-256 prefixes `eacc36a1190c`, `f5d81939f836`). Do **not** assume their (8). First work on finite retained marginals and their auxiliary records along the ordered refinement. Section 5 removes the parent indices from the test. I do not infer convergence of conditional expectations from weak convergence of the links.

Take two independent retained configurations \(V,V'\), and expose the interchange-invariant record \(e\) of union hot faces and activations there. Fix tile widths in \([b,2b]\) retained sites as in that construction. Given \(e\), the joint law has local factors of tile diameter \(\le w\) and long factors carried by balls of radius \(4s\) in tile max distance, \(s=2,4,\ldots\). For prescribed disjoint enlarged balls of radii \(Hs\), \(H\ge\max(4,w)\) an integer, the joint price for their long events is at most \(e^{-\Lambda\sum s}\). The cited price allows arbitrarily large fixed \(\Lambda\) by first fixing \(k\) sufficiently fine, then \(b\) sufficiently large. Fix all constants before testing the dynamics.

Join tiles within distance \(w\) at unit cost and allow jumps anywhere in each long ball at zero cost. Let \(j(x)\) be the minimum cost from a fixed nonempty finite set of source tiles \(S\). An identically zero difference can be omitted. Every factor lives within one level or two consecutive levels of \(j\). Even enormous factors cost no propagation speed in this metric. For ordinary tile distance \(d>0\) from \(S\) to a target set \(B\),
\[
 \Pr\{\min_{x\in B}j(x)\le d/(12H)\}
       \le |S|\exp[-\Lambda d/(24H)].                             \tag{7}
\]
Here one can take any price satisfying \(\sum_{s\ge1}2(13H)^4(1+s)^8e^{-\Lambda s/4}\le1/2\).

To see this, cover a putative cheap path by its long balls enlarged to \(Hs\) and balls of radius \(H\) at the start of each paid step, assigning the latter size one. Greedily select disjoint balls in decreasing size. Triples of those selected cover the old chain, so take a simple overlapping chain of triples from the starting tile to the target. Its size sum is at least \(d/(6H)\). The selected paid size is at most \(d/(12H)\). Thus the long size is at least \(d/(12H)\) and at least half the total. Pay \(e^{-\Lambda d/(24H)}\), retaining \(e^{-\Lambda s/4}\) per size, including paid steps. For successive centers the choices cost at most \((6H(s_{i-1}+s_i)+1)^4\), starting at \(s_0=0\). Multiplying gives at most \(\prod_i(13H)^4(1+s_i)^8\). Summation proves (7), using disjointness **before** dropping the path and selection conditions. No prices conditioned on the path were used.

Set \(\phi=1\) and now work directly on this pair, with
\[
 f=\frac{R\partial F(V)-R\partial F(V')}{\sqrt2},\qquad
 g_r=\frac{\tau_r\partial F(V)-\tau_r\partial F(V')}{\sqrt2}.
\]
Choose \(S\) covering the source and \(B\) the target. Their size bounds are independent of \(r\). Unconditionally the inner product is the finite retained difference pairing by independence and translation invariance. The two functions are odd under interchange and centered also given \(e\). The record remains fixed through **every** power. This differs from the concurrent [single-field sweep argument](../proofs/sweep-propagation.md), which has to control records at several stochastic times. No assumption about independence of those records enters here. On this conditional probability space use \(P_e,Q_e\) projecting onto all even, respectively odd, levels of \(j\). Set \(K_e=P_eQ_eP_e\) and use (4) with \(u=f=P_e f\) and norm conditional on \(e\). Call the result \(d_m(e)\). The projections need only preserve interchange, with no assumption about gauge covariance of individual auxiliary factors.

Given one parity, distinct levels of the other parity are independent by the factorization, even with hard constraints on feasible sections. Each parity change enlarges the source by at most one level and preserves its pairing with the target if the updated levels miss the target. Thus on \(\min_B j>2m\) the exact polynomial identity of §3 holds conditionally. On the complementary records bound just the original pairing by the sup norms. No size or spectral assumptions on those records are needed. Since \(d\ge r D_k/(2b)-C_F\) eventually, take \(r_m=\lceil (2b/D_k)(24Hm+C_F+1)\rceil\). Equations (2) and (7) give
\[
 0\le B_F(r_m)\le C'_F\left(\mathcal L\mathbb E_e d_m(e)+e^{-\Lambda m}\right).
\]
Consequently (5) with \(\mathcal L\mathbb E_e d_m(e)\) in place of \(\mathcal L d_m\) suffices for (3), now with
\[
                M=\frac{D_k}{24Hb}\min(\gamma,\Lambda/2).         \tag{8}
\]
This permits **record-dependent** minimizing polynomials. The infimum is measurable by rational approximation with the sum constraint, and bounded by the original norm. One can also impose the simpler averaged analogue of (6) using the conditional spectral weights and Cauchy–Schwarz. The random shells are centered on the given source. They need neither a translation-covariant selection of auxiliary records nor a union bound over an infinite transverse wall. For this reason the Fourier window version was proved on the parent in §3.

**Finite check.** I enumerated all 512 sign strings on sites 0 through 8, with exact rational weight
\(2^{\sum_{i<8}1_{x_i=x_{i+1}}+1_{x_1=x_j}}\). For each projection, group strings by their surviving parity coordinates and replace each value by its weighted group mean. With source \(x_0\) and target \(x_8\), a bond to \(j=4\) and levels \((0,1,1,1,1,2,3,4,5)\) give the same pairing \(5/3321\) at powers 0, 1, 2, changing to \(99839/156751200\) at 3. Ignoring the long bond in assigning parity happened to preserve the value through 3 in this example. Moving the bond to \(j=6\) exposes the error. Ordinary site parity now changes the pairing from \(41/3285\) to \(7901/1330425\) at 3, even though \(2\cdot3<8\). Collapsing sites 1 through 6 correctly gives target level 3 and only guarantees invariance through power 1. These are checks of the conditional-expectation argument only.

## 5. A version on the single limiting law

The preceding test can be made intrinsic to \(\nu_k\) without postulating a limiting Gibbs specification. Here is an additional argument for review. Use paired links as coordinates and ordinary max distance between positive link tails in **retained sites**. Write \(S_0\) for the source tails. For each degree \(m\ge1\) set
\[
 L_m=2b(24Hm+2),\qquad r_m=\lceil (L_m+C)/D_k\rceil .
\]
Take \(C\) greater than all absolute coordinate differences between a source tail and an untranslated target tail. Let \(W_m\) contain all paired links within \(L_m+2C+D_k\) of \(S_0\). Call tails at distance at least \(L_m\) far. Then the translated target lies in this finite window and is far.

Decompose \((\nu_k|_{W_m})^{\otimes2}\) as any probability mixture of laws with the following property. Each component comes with an assignment of coordinates to levels \(0,\ldots,2m+1\). Put the source at 0 and every far coordinate at the last level. Conditional on the even levels, the odd levels are independent, each depending only on its adjacent even levels, and likewise with parities reversed. Level sizes can be arbitrary. A mixture of point masses is always admissible. For each component use (4) with its own parity projections and \(u=f\) as in §4. Write \(D_m^*\) for the infimum of the **mean** of these norms over decompositions. Take measurable kernels on standard Borel parameter spaces, so the conditional integrals and countable polynomial infima are defined. No centering within components is used.

**Exact collapse of the unrestricted optimization.** Write \(\mathscr B\) for the far coordinates in the window. In fact
\[
        D_m^*=\mathbb E\big|\mathbb E[f\mid\mathscr B]\big| .          \tag{9}
\]
For the lower bound pair with any function of \(\mathscr B\) of sup norm at most one. In each component the pairing is unchanged through degree \(m\), since the last level is \(2m+1\). Integrate the norm bound and take the supremum, attained by the complex phase of the conditional mean. For the upper bound disintegrate over the value of \(\mathscr B\) itself. Put the whole remaining system at level zero, leaving the intermediate levels empty. On each component \(P=I\) and \(Q\) projects onto constants since all far coordinates are fixed. The polynomial \(p(x)=x\) attains (9). In particular a freely optimized mixture contains the original conditional prediction problem. The useful direction is to **upper bound** it with the particular sparse records, which were fixed before testing the source.

The projection identity gives \(B_F(r_m)\le\|g_{r_m}\|_\infty D_m^*\) by integrating before taking the infimum. Thus (5) with \(D_m^*\) gives (3) at \(M=D_k\gamma/(24Hb)\). The new assertion about the actual retained law is
\[
 D_m^*\le \mathcal L\mathbb E_e d_m(e)+C'_F e^{-\Lambda m}.             \tag{10}
\]

Indeed apply (7) to **all** tiles meeting a far link on the finite torus, with periodic site distance used to define far there. Their tile distance is at least \(L_m/(2b)-1\), so the probability of any such tile having level at most \(2m\) is at most \(|S|e^{-\Lambda m}\). On each good record merge all levels \(\ge2m+1\) into the last one. All coordinates outside \(W_m\) now belong to this last level. Marginalizing them affects only a factor on the last two levels, by direct integration. The resulting law is admissible for the window. Moreover the first \(2m\) parity changes on the source are unchanged. At change \(l\) the active input levels are at most \(l-1\), and their conditional kernels read at most level \(l\le2m\). This proves equality of the polynomial norms through degree \(m\) with those before merging. Decompose each bad record into point masses, costing at most \(\|f\|_\infty\). This proves the finite-parent comparison.

To transfer **the decomposition**, fix this finite window and any \(0<\eta<1\). By the final independent link noises in [retained band §1](../proofs/retained-band.md#1-inputs-and-spaces), the paired densities converge uniformly along \(\mathcal L\) to a strictly positive continuous density. Indeed the noise translates have a uniform modulus and strictly positive lower bound at fixed depth and fixed footprint, preserved under mixing. Compactness in the uniform norm and the weak limit identify the limit. Hence the limiting window law dominates \((1-\eta)\) times the finite-parent window law along this filter. Use the latter's decomposition with that weight and point masses for the positive residual of mass \(\eta\). Let \(\eta\downarrow0\) after taking \(\mathcal L\). This proves (10) with no stability claim about conditional kernels or inverses of Gram matrices. The domination is required separately at each degree, never uniformly in window size.

**Whole exterior consequence.** The right side of (10) is independent of the outer window size. Take successively larger finite windows, keeping the same far threshold and degree. Martingale convergence gives the same bound in (9) with **all** far coordinates. For a single sample let \(Z=\mathbb E[R\partial F(V)\mid V_{\rm far}]\). The pair expression is \(\mathbb E|Z-Z'|/\sqrt 2\) with \(Z'\) an independent copy. Its mean-zero property gives \(\mathbb E|Z|\le\mathbb E|Z-Z'|\) by Jensen. Thus a bound on the averaged minimum would control prediction of a time difference by the entire exterior. The derivation pays no transverse area and permits a stationary phase label. This stronger sufficient target may fail in a theory which passes the reflected spectral test.

**Open test.** At a fixed physical sampling width the most direct unknown is the rate of decay with degree of the minimum in (4) for one smooth momentum window. A failure mechanism would be a nonvanishing near-one tail too broad for the polynomials, even after the time difference. Conversely a gapless physical theory forces (5) to fail for some buffered probe whenever \(\gamma/h>|\mathbf q|\) with \(|\mathbf q|<g_k\) and the window nonzero there. The paired version has its own unknown averaged minimum. Neither rapid decay of the long-factor price nor a single small conditional variance quotient proves either estimate. A small fixed matrix calculation alone cannot settle the asymptotic test.
