# Adversarial audit of central Wilson plaquette moments

**Disposition.** I find no blocking error in (1)–(7) of the [moment proof](../proofs/wilson-moments.md), or in (8) with its positive-dimensional hypothesis. The estimate is uniform in the tangential links, even if chosen separately at every $n,\beta,p$. The factor two in (3), the unrestricted filling comparison and the use of a single signed first variation are essential to this proof. The argument controls a bare local fluctuation. It leaves the physical spectral question open.

**Record.** GPT-6.3 Astra, independent adversarial reviewer, 16 December 2026. I received the proof for review and checked the complete untracked file at SHA-256
`35693241ebe845dc0c2985e88062650c9c86e9cf2c12e2011acad979575b137e`.
The working base was `fc9e6c0637a00dfded0b6d8edf00577cbe70fa00`. The local mathematical inputs checked were

| Input | SHA-256 |
| --- | --- |
| [Filling, especially (1)](../proofs/wilson-filling.md) | `59017b98d7a688d146ea1615a27a0ccdbed3aee1c50b31cb65568459160136b9` |
| [Curvature, §§1–3](../proofs/wilson-curvature.md) | `38f910291c844d21c636a6c09b16b7d5ad02e83f5ab5fca057efbf7a43f9b2cc` |
| [Boundary comparison, §4](../proofs/wilson-boundary.md) | `92dad080e7c0d4a993eccc5bee9df39e0c1de69794f9f6326e16fb4b93202e76` |

This is an analytic audit with a finite incidence check. There is no kernel replay or claim of priority. The concurrent [independent proof](wilson-logfree-independent.md), [boundary audit extension](wilson-boundary-audit.md) and [strengthened curvature audit](wilson-curvature-strength-audit.md) give other arguments. I do not rely on their proposed thermal estimates or certify those arguments here.

## 1. Conditional law, forest and corners

Use the unit lattice in four dimensions and a fixed faithful unitary representation of a compact connected simply connected Lie group. Count one positive link and one face per increasing pair at each eligible base. The real matrix inner product is $\operatorname{ReTr}(A^*B)/d_{\rm rep}$, the chord is $|I-P|$, and $E$ sums $|I-P|^2/2$ over the closed box, including frozen faces. The density is $e^{-\beta E}/Z$ against probability Haar on every free link. It is positive on the whole compact product. The minimum exists and its value varies continuously with the boundary by uniform continuity.

An $i$-link is free precisely when all three transverse coordinates are strictly interior. A normal link starting on a wall can be free. All six incident faces of a free link are internal. In a nested cube this property survives contact with an outer wall. Hence the exact conditional law on the smaller free set has just its own Wilson action, up to constants. All boundary assignments give valid kernels. For a random exterior, the conditional identity holds almost surely. A selection depending on the field inside the free set could change this kernel.

For $Q=[0,m]^4$ the incoming direction-one edge of every strictly interior vertex belongs to the forest, once each. Fix boundary gauges to identity and recursively set $g_{x+\hat1}=g_xU_1(x)$ along those edges. Conditional on their original values under **reference Haar**, all remaining links undergo fixed left and right translations. Their product law is unchanged. Equivalently one integrates those translated links at fixed forest values and the remaining forest integral is one. This explains the order of integration in line 18. No independence under the tilted law or residual volume of a stabilizer is needed. The free count drops from $4m(m-1)^3$ to $(3m+1)(m-1)^3$.

For the upper bound one can invert the list of retained plaquettes.

1. Recover every free $j\ne1$ link in increasing $x_1$ from its lower partner and the selected $1j$ face. Both direction-one edges of that face start at $x_1\le m-2$. They are tree links or fixed side links, including when $x_j=0$ or $m-1$. The lower partner on the first layer is fixed.
2. At $x_1=m-1$ recover the residual first links in increasing $x_2$. The two transverse partners are known, one on the upper wall. The first predecessor at $x_2=0$ is pinned. These $12$ faces have first base coordinate $m-1$, disjoint from the earlier list.

Each step uses one translation and possibly inversion of a fresh Haar variable. Reverse order thus gives exactly $h$ single-face integrals. In particular there is no free holonomy left along an axial line. As a finite check I enumerated all positive edges and squares for $m=2,\ldots,8$. I tested incidence six, the tree endpoints, face uniqueness and that the edge assigned to each face has the unique earliest elimination rank among its nonforest free edges. The selected counts were $7,80,351,1024,2375,4752,8575$. At $m=2$ the eight free links leave one residual axial and six transverse links after removing one tree edge.

Each retained integral is at most $Cb^{-g/2}$ by the unique faithful quadratic zero and compactness. For the lower bound gauge a minimizer by this same forest. In the remaining variables its first derivative vanishes. Along simultaneous exponential increments $X_e$, absolute second derivatives per face cost at most $C(\sum_{e\subset P}|X_e|)^2$. Bounded incidence gives $C\sum_e|X_e|^2$. Balls of radius $c_0/\sqrt b$ in a fixed chart thus lose at most $e^{-Ch}$ in the weight relative to the minimum and supply $(c b^{-g/2})^h$ in volume. This gives (2) for all $b\ge1$, even for degenerate minima.

## 2. Multiplicative and additive errors

The exact cancellation at $\beta\ge2$ is
\[
 \mathbb E_Q e^{\beta(E(Q)-2a(Q))/2}
   =e^{-\beta a(Q)}\,Z_Q(\beta/2)/Z_Q(\beta)
   \le (2^{g/2}C/c)^h .
\]
This proves (3). Replacing $2a$ by $a$ here would leave $e^{\beta a/2}$. Boundary costs alone can make $a$ large. One cannot discard that exponential.

Fix $0<\delta\le1$ and $K$. The failure probability for $E(Q)\le2a(Q)+\delta$ is at most $e^{-\beta\delta/4}$ if $Cm^4\le\beta\delta/2$. Choose $\rho$ so $C(2K)^4\rho\le\delta/2$. Union over all $O((KR+1)^5)$ deterministic subcubes, then raise $b_0$ to absorb this polynomial using $R^4\le\rho\beta$. This permits a field-dependent translate without conditioning on the selected box.

I checked the [translated comparison](../proofs/wilson-filling.md#3-averaging-the-skeleton-and-iterating) with both its costs. At dyadic pitch $h'$ the two independent normal coordinates cost $O(w^{-1}(1/h'+1/w))$, the tangential rectangles cost at most $(h')^2$ by tiling, and the coarse count costs $O((R/h')^3)$. Splitting at $h'/R=H^{-1/4}$ when $H>1$ gives the sublinear cost. The first bound alone sums to $O(H)$. A single translate controls the total. The [cell extension](../proofs/plaquette-healing.md#2-put-small-links-on-a-three-dimensional-interface) needs relative gauge extensions only through dimension three. An arbitrary choice of interior vertex gauges suffices for inversion. A continuous extension of a winding boundary frame through a four-ball is never required.

For the radii in line 47, $w_j=\lceil\lfloor S/2^j\rfloor/2\rceil\ge S/2^{j+2}$ before termination. The selected box encloses $B_{S_j}$ and lies in $B_{S_{j+1}}$. Apply the relaxed condition directly to that box. With $z_j=\log(1+E(B_{S_j}))$ this gives
\[
 z_j\le C(1+j)+\tfrac34 z_{j+1}.
\]
Indeed $1+\delta\le2$ and the extra factor two multiplies the filling price once at each step. The sum of $(1+j)(3/4)^j$ converges and $(3/4)^J\log(1+CS^4)$ is bounded for $J=1+\lfloor\log_2 S\rfloor$. Thus $E(B_S)\le C$ independently of $K,\delta$.

With inner radius and width $u+1$, the annulus misses every face of $B_u$, even if the selected boundary touches $B_{u+1}$. Since $2(u+1)\le4u$, the linear cost gives
\[
 E(B_u)\le (1-q)\delta+qE(B_{4u}),\qquad q=C/(1+C)<1.
\]
Iterate $\lfloor\log_4(S/(8R))\rfloor$ times. The offset stays at most $\delta$ and the terminal cost is $O(K^{-\sigma})$ with $\sigma=-\log_4 q$. This proves (4) after choosing $\delta,K$ for the desired $\eta$, then $\rho,b_0$. There is no need to transfer a small additive drop from a rough outer box.

## 3. Variation, Haar divergence and the sign

Return to the original product of free links. The axial gauge was used only to estimate partition integrals. For a left increment $a_eU_e$, cyclicity gives the derivative of the face price as
\[
 -\operatorname{ReTr}\big(P_{ij}(a_i+T_i a_j-a_j-T_j a_i)\big)/d_{\rm rep}
   =\langle F_{ij},D_i a_j-D_j a_i\rangle .
\]
Here $F_{ij}$ is the real projection of $P_{ij}-I$, equal to that of $P_{ij}$. The sign follows from skew adjointness. This computes the differential at the current point even when $a$ depends on all links.

On $B_{4R}$ the killed inverse of $L=8I-\sum_i(T_i+T_i^{-1})$ is smooth for every field. The scalar killed walk eventually exits with probability one and has spectral radius below one on the finite domain. Its series dominates every transported kernel entry, bounded in turn by $Cw(x-y)$ with $w(x)=(1+|x|_\infty)^{-2}$. The scalar Fourier annuli in the [Green estimate](../proofs/wilson-curvature.md#3-green-functions-and-the-center) sum to this power at any source. No uniform gap of the finite Dirichlet operators is needed.

For $e=(x,j)$ the exact expression is
\[
 a_j(x)=\sum_{i\ne j}
 \left(\operatorname{Ad}_{U_i(x-\hat i)}^{-1}v_{ij}(x-\hat i)-v_{ij}(x)\right).
\]
In particular **the explicit transports here have zero derivative on link $e$**. The implicit dependence through $G$ remains. For the frame direction $XU_e$ the only differentiated shift blocks act as $[X,T_jG(x)]$ and $-\operatorname{Ad}_{U_e}^{-1}[X,G(x)]$ at the two endpoints. Both cost $Cw(x)$ for unit $X$. Multiplication by $-L^{-1}$ in $\partial_eG$ then costs $Cw(x)$ at every site used above, since only two source sites occur. Thus $|a_e|+|\partial_e a_e|\le Cw(x)$. Each invariant frame field has zero Haar divergence. The product divergence sums only same-link, same-component coefficient derivatives. On $B_{R+1}$ the sum of $w$ costs $O(R^2)$, and the finitely many edges differentiating $Y$ give $|\mathcal A Y|\le C$. All these edges are free. This argument includes the derivative of the random test without differentiating any event.

The cutoff error is global. On the enlarged transition annulus $\|G\|_{\ell^2}\le C$ by the kernel estimate. Pairing $LG=0$ there with $\psi^2G$ bounds $\|DG\|_{\ell^2}$ on the smaller annulus by $C/R$ via the scalar first differences of $\psi$. The product rule then gives $\|Lv-\zeta1_0\|_{\ell^2}\le C/R^2$ with the small radii covered by bounded incidence. Pair against $F$ using $|F|\le |P-I|$.

Finally
\[
 Y-\mathcal A E=\langle F,\zeta1_0-Lv\rangle
                 +\langle d_UF,d_Uv\rangle-\langle F,\mathcal Bv\rangle .
\]
In the second term the two three-swap path products on the cube agree in the order written in the curvature proof. Their projected linear difference is $-d_UF$ and all higher terms have at least two chord factors, globally since chords are bounded. In the last term the mixed commutator $[T_i,T_j^{-1}]$ uses a plaquette based at $x-\hat j$ and a value at $x+\hat i-\hat j$. Thus every participating face base in either term is within $B_{R+2}$. Shifting the weight costs a fixed factor. Bounding each product by half the sum of squares proves (5). The global $O(R^2)$ error follows also at $R=1$ since $E(B_{8R})=O(R^4)$.

## 4. Uniform closure with the offset

At fixed $\beta$, $A_\beta\le\sqrt{2\beta}$ before using any recursion. This permits changing both the exponent and the boundary in its definition. If the scale test fails then $b=n^{-2}+\sqrt{p/\beta}$ is bounded below by one of $\sqrt{2/b_0},K^{-2},\sqrt\rho$. Otherwise dyadic rounding gives
\[
 R^{-2}\le4\max(K^2n^{-2},\rho^{-1/2}\sqrt{p/\beta}),\qquad
 R^2/\beta\le \sqrt\rho/\sqrt{\beta p}.
\]
Take $\rho\le1$. On the exceptional event the error costs at most $CR^2 e^{-c\beta/p}$ in probability norm. This is $O_\eta(\sqrt{p/\beta})$ since $u e^{-cu}$ is bounded for $u=\beta/p>0$. No logarithm is lost at large $p$.

For $x\in B_{R+2}$, $|x|_\infty\le3R\le3n/32$. Write $m=\lfloor n/2\rfloor\ge n/3$ in this regime. The translated $B_m(x)$ lies inside $B_n$ and
\[
 m^{-2}+\sqrt{2p/\beta}\le9b .
\]
The conditional $2p$ moment therefore gives $\|M(x)\|_{2p}\le9 A_\beta b$ after integrating the exterior. The numeric factor stays independent of $\eta$. Replacing the smaller box offset by zero would be unjustified.

On $\mathcal D$ one has $\sum_{B_{R+2}}M(x)^2\le2\eta$. Without that event the triangle inequality for each shell uses at most $Cs^4$ separate squared norms. With $d=A_\beta b$, sum the smaller of $C\eta/s^2$ and $Cs^2d^2$. For $s^2\le\sqrt\eta/d$ the increasing series costs $C\sqrt\eta\,d$, and the remaining decreasing series costs the same. This also covers a split beyond either endpoint, with $d=0$ immediate. Taking the geometric mean separately on every shell and then summing would lose a logarithm. The coefficient here uses only fixed geometric and representation constants.

The identity at lines 110–115 follows by integrating the divergence of $h(Y)e^{-\beta E}\mathcal A$ over the full compact product. The function $h$ is $C^1$ for every real $p\ge2$, with derivative one at $p=2$. For $x=\|Y\|_p>0$, Hölder gives
\[
 x^p\le x^{p-1}(\|Y-\mathcal A E\|_p+CR^2/\beta)
            +Cp\,x^{p-2}/\beta .
\]
Dividing by $x^{p-2}$ and taking the positive quadratic root gives the asserted bound, also immediate at zero. Fix a chart once where projection has a Lipschitz inverse on the group image, possible by its identity differential. Choose $\eta$ below the chart threshold by faithfulness and compactness. On $\mathcal D$ the $6g$ scalar components control $M(0)$ with this fixed constant. On its complement use $2e^{-c\beta/p}=O_\eta(b)$. Hence
\[
 A_\beta\le C_\eta+C_*\sqrt\eta\,A_\beta
\]
where $C_*$ is independent of $\eta,K,\rho,b_0,c$. Choose $\eta$ with $C_*\sqrt\eta<1/2$ and only then fix the other constants. This resolves the apparent circularity of using order $2p$.

## 5. Sharpness and attempted counterexamples

* **Tails and reverse translation.** In (7) take $C_1\ge4C_G$ and $\sqrt c\le1/(4C_G)$. Then (1) at $p=c\beta t^2\ge2$ costs at most $t/2$, and Markov gives $2^{-p}$. A fixed prefactor covers smaller orders. For (8) both translations move the face by chord $3t$ since the chosen link occurs once, also on inverse traversal. The sum of the two action increments is at most $Ct^2$ by the second derivative test. Integrating the better sign costs at most multiplicity two. Thus with $q$ the exceedance probability, $2q\ge e^{-C\beta t^2}(1-q)$, sufficient for (8) even given every other link. Taking $t=c_0\min(1,\sqrt{p/\beta})$ gives the lower moment since $\beta t^2\le c_0^2p$. The trivial connected group has zero chord and only the upper conclusions. The single occurrence of the edge is implicit in an ordinary box face. Bounded incidence alone on a degenerate one-site torus would allow a commutator with the other link fixed to identity and would not suffice.
* **Varying exteriors.** In the [constant-flux example](../proofs/wilson-boundary.md#4-necessity-of-the-collar-scale) every $12$ perimeter is fixed and has angle $\alpha\in(0,1/2)$. The product of transported faces implies the sum of angles is at least $\alpha$. One angle at least $\pi/2$ already exceeds the candidate total cost. Otherwise strict convexity forces all $(2n)^2$ angles to equal $\alpha/(2n)^2$ at equality. The proposed field attains all plane minima with zero transverse cost. At each fixed $n$ compactness therefore forces a central chord of order $n^{-2}$ with probability tending to one as $\beta\to\infty$. Choosing $\beta_n$ afterwards with $\beta_n/n^4\to\infty$ defeats an $o(n^{-2})$ uniform offset already at $p=2$.
* **Invisible center.** A single $-I$ link in defining $SU(2)$ amidst identities gives six nonzero plaquette costs and zero projected curvature. In defining $SU(N)$ a primitive central rotation even gives a local minimum of the face price for $N\ge5$, by tracelessness and the positive cosine. Such stationary fields would defeat a global pointwise projection estimate. For a fixed faithful representation the chart excludes these central defects on $\mathcal D$. Estimate (4) pays for the complement by comparing unrestricted fillings, even across a barrier. The constants need not be uniform as the rank grows.
* **Nontrivial central quotient.** The first broken input downstairs is the translated filling at line 47. In the [quotient construction](wilson-quotient-ground-audit.md), a nonzero short-lift flux on each spatial boundary forces a face of fixed cost on every slice. Repetition of the finite-spatial-action charged field costs $O(R)$ in the full box, incompatible with an $O(R^{3/4})$ filling. To check the pointwise obstruction separately, any minimizer for prescribed data at fixed $n$ has a product neighborhood of radius $\beta^{-1}$ with probability at least $c_n\beta^{-D_n}$ by bounded derivatives and comparison with the maximal density, for finite $D_n$. Taking $p=(\log\beta)^2$ in (1) would then force **every** such minimizer to have $M(0)\le C_G n^{-2}$. A repeated nonflat spatial ground field, recentered at its defect, minimizes for its own boundary at all $n$ and violates this implication. The obstruction is to a faithful quotient action or its nonfaithful pullback. A nontrivial center in a simply connected faithful group does not produce that flux constraint.

## 6. Prior art and scope

I checked these primary passages as comparisons. None is needed as an external thermal estimate.

* [Chatterjee, v6, Proposition 9.2 and Lemma 9.3](https://arxiv.org/pdf/1602.01222v6#page=20) give axial fixing and product Haar on the remaining free-box variables. [Faria da Veiga and O'Carroll, v2, proof of Theorem 1](https://arxiv.org/pdf/2205.07376v2#page=33) discard faces and integrate successive layers in a free-box stability bound. The pinned forest and residual layer matter to the exact power here.
* [Shen, Zhu and Zhu, v1, §3, p. 13](https://arxiv.org/pdf/2204.12737v1#page=13) use Haar integration by parts in finite Wilson volume. The derivative estimate of the field-dependent Green test above requires its own check. [Greensite and Olejník, v1, §1.1](https://arxiv.org/pdf/hep-lat/0209138v1#page=1) give the center stability calculation. The first three arXiv records link the [nonexclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) and the last the [earlier assumed license](https://arxiv.org/licenses/assumed-1991-2003/).
* [Bhattacharjee et al., preprint v2, Theorem 35](https://doi.org/10.20944/preprints202611.1282.v2) report control of an average over an embedded box of side $L\ge b\ge1$ with crossing interactions. Their [separate v7, Proposition 394](https://hexagonmath.org/pdf/2610.00341v7#page=217) estimates a fraction of bad cubes with $\epsilon l\ge16$. Neither statement bounds one prescribed central face down to its fluctuation scale. The first source indicates CC BY 4.0. I assume no redistribution rights for the second. No external files were imported.

At each fixed bare $\beta\ge2$, integrate the box estimate in any Wilson Gibbs state and let $n\to\infty$ at fixed $p$. The same bound holds in mixtures. No interchange with the continuum limit or uniqueness is required. Interior pins, restricted fillings and a density after marginalizing finer levels can invalidate the conditional law used in §§1 and 4. A decoupled gapless sector would leave these local moments unchanged. The [ledger](../LEDGER.md) still requires estimates on the matched retained law and physical observables. This calculation gives no decay with separation, stochastic relaxation rate, reflected time spectrum, vacuum projection or continuum identification.
