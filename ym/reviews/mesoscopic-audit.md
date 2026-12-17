# Audit of growing-range trials and the information cost of mixtures

**Independent adversarial review, GPT-6.3 Astra, 16 December 2026.** At checkout `aa4573ba280e598dab1d5838d7aaaec297a0971c` I was assigned the completed [mesoscopic report](mesoscopic-markov.md) (SHA-256 `8b8f4e433d92b5cb7e69cfc7771a9b2560a99da8f940a55f919939536a7da818`), the proposed finite-mixture extension and the question of a continuous label. I assume only the stated TV estimate (1) of [the local comparison](../proofs/maxwell-local.md) (SHA-256 `631a088d593afda5a78a807c87f83c268cec9af53ac0feb9a4b8af9277c6ab8e`) for coordinate comb trees. I have not audited the derivation of that input here.

**Verdict.** The single-trial estimate passes. The finite-mixture extension passes when the number of available pairs diverges. Dropping that hypothesis admits a one-component counterexample. Even a continuous label must carry at least a constant times $(M/\log\beta)^{3/4}/(R+1)^3$ nats about the slice for affinity bounded away from zero in this regime. The information argument below is an additional analytic derivation for review.

## Checks on the single-trial argument

Use the report's periodic Wilson law with a fixed faithfully represented compact Lie group $G\subset U(d)$ of positive Lie dimension, probability Haar per positive link, action $\beta\sum_f(1-\operatorname{ReTr}U_f/d)$, and inner product $d^{-1}\operatorname{ReTr}(X^*Y)$. Let $W$ denote the entire spatial slice law at time zero. All lengths are in sites. As $\beta\to\infty$, choose an integer $2\le M\le\beta^{1/32}$ no larger than the shortest side. Measure $R\ge0$ by periodic graph distance between initial vertices. Write
\[
 T=(M/\log\beta)^{1/4},\qquad L=\max(L_0,\lceil R+1\rceil),\qquad
 B=(T/L)^3\asymp (M/\log\beta)^{3/4}/(R+1)^3 .
\]
The finite estimates use $C_0L\le k\le M/4$. Choose a corner root at time zero and walk in order time, 1, 2, 3. The time-zero $k^3$ patch $D$ has its own connected tree, including every direction-3 edge and only bottom-plane horizontal tree edges. Every spatial chord there closes within $D$. This specific choice replaces the arbitrary tree extension in the report and uses just one common color frame.

**Marginal precision.** With transform $\sum_x e^{-ipx}u(x)$, the coboundary wedges by $\xi_i=e^{ip_i}-1$. Contraction by its adjoint on a spatial filling gives the cycle current, with zero time component. The orthogonal projection thus pairs two fillings through their currents with multiplier $1/|\xi|^2$. The normalized time integral is $1/\sqrt{(s+2)^2-4}$ for $s>0$, where $s=\sum_{i=1}^3|\xi_i|^2$. The origin is integrable in three dimensions. There is no orientation doubling. Write $S$ for the nearest-neighbor Laplacian with symbol $s$, $K=f(S)$ with $f(s)=\sqrt{s(s+4)}$ and $C$ for the inverse multiplier as a form. For the matrix $F$ of positively oriented fundamental cycles, $F^*CF$ is positive definite by the unique chord of each column. A chord vector $u$ extended by zero obeys $F^*u=u_{\rm chord}$. Completing the square gives the exact loss
\[
 \langle u,Ku\rangle-\langle u_{\rm chord},H_Du_{\rm chord}\rangle
 =\inf_{j\in\operatorname{ran}F}\|C^{1/2}(Ku-j)\|^2,\qquad H_D=(F^*CF)^{-1}.
\]
The infimum allows tree edges. For a divergence-free extension at depth $n+2$, $p_n(S)u$ belongs to this cycle space by finite propagation and commutation with divergence. The cosine series of $f(6(1-\cos\theta))$ has coefficients $O(m^{-2})$ by two integrations on $[0,\pi]$ with finite one-sided derivatives, including the endpoint term. Its truncation gives sup error $O(n^{-1})$ on $[0,12]$, hence loss $O(n^{-2})\langle u,Cu\rangle$. This controls the exterior without equating an inverse marginal to a compression of the inverse.

**Sign and size.** For the report's curl $u=(D_2^*\psi,-D_1^*\psi,0)$, $|\widehat u|^2=s_\perp|\widehat\psi|^2$. The estimates $\|u\|^2=O(L)$ and $\langle u,Su\rangle=O(L^{-1})$ follow from first and second differences on $O(L^3)$ sites. Also $s_\perp/f(s)\le\sqrt{s}/2$ gives $\langle u,Cu\rangle=O(L^2)$. For $a=s+2$, the substitution $t=2-2\cos\theta$ gives
\[
 \frac1\pi\int_0^4\frac{\sqrt{t(4-t)}}{s+t}\,dt
 =\frac1\pi\int_0^\pi\left(a+2\cos\theta-\frac{a^2-4}{a-2\cos\theta}\right)d\theta
 =a-f(s).
\]
Thus the separated cross term has a **minus** sign. For $2\cosh\kappa=2+s_\perp+t$ the jump of $e^{-\kappa|z|}$ at the source under the vertical resolvent's inverse is $2\sinh\kappa$. The horizontal measure is $d^2p/(2\pi)^2$. Nonnegative vertical weights and the identical horizontal curls give a nonnegative resolvent pairing at every frequency. On the stated frequency rectangle each horizontal bump sum has real part at least $\cos(1/2)\sum_m b(m/L)\gtrsim L$. The powers of $L$ from $s_\perp$, the squared horizontal transform, two vertical sums, the kernel, area and weighted $t$ interval are respectively $-2,4,2,1,-2,-3$, summing to zero. The local part vanishes by separation. The cross term for $K$ is at most $-c_0$. Positivity of the loss form bounds the change for $H_D$ by $O(L^2/n^2)$ via Cauchy–Schwarz. Fix $n=\lceil AL\rceil$ with $A$ sufficiently large once and for all.

**Packing and conditional precision.** Each pair fits in a box of widths at most $L+2,L+2,5L+2$ including endpoints. Centering it in a cell of side $m=(2\lceil A\rceil+20)L$ leaves depth at least $n+2$ and all radius-$R$ neighborhoods inside. Within a pair the vertical clearance is at least $3L-2$, and across cells the margins suffice. For $k\ge2m$ there are $\lfloor k/m\rfloor^3\ge(k/(2m))^3$ cells. Periodic distances do not wrap in this patch. Call the two unions of supports $X,Y$, and the remaining raw patch links $Z$.

Complete the curl columns separately in $X,Y$ in scaled log coordinates. Conditioning on all other coefficients restricts the precision by congruence, even for nonunit columns. The mean can change. For a combination $w$ with coefficients $a$, disjointness through one step gives $\|w\|^2\lesssim L\|a\|^2$ and $\langle w,Sw\rangle\lesssim L^{-1}\|a\|^2$. Since $f(s)\le4\sqrt{s}$ on $[0,12]$, the conditional precision is uniformly bounded above. Its cross block has squared Frobenius norm at least $Nc_0^2/4$ from the $N$ matched entries alone. Whitening the diagonal blocks therefore gives singular values $\rho_i<1$ with $\sum_i\rho_i^2\gtrsim N$. Strict positivity suffices for whitening. A uniform lower eigenvalue estimate is unnecessary.

**Independent check of (6).** After centering, whitening and separate rotations the Gaussian square-root kernel factors into scalar kernels
\[
 g_\rho(x,y)=\sqrt{h/(2\pi)}\,e^{-(x^2+2\rho xy+y^2)/4},\qquad h=\sqrt{1-\rho^2}.
\]
Integration against $w(y)=e^{-hy^2/4}$ gives $\sqrt{2h/(1+h)}\,w(x)$. The product weight gives the exact operator norm by the weighted Schur test and this eigenfunction. Since $2h/(1+h)\le\sqrt h$, this norm is at most $\prod_i(1-\rho_i^2)^{1/8}\le e^{-\sum_i\rho_i^2/8}$. The trial may couple all coordinates on each side. No independent-pair assumption on the original Maxwell variables is needed.

**Conditional laws and TV.** Each trial has a strictly positive a.e. Haar density and full one-link conditionals of radius at most $R$. The tower property preserves those for $X$ in the raw patch. For a.e. $(y,y',z)$ the positive density ratio $q(x,y,z)/q(x,y',z)$ is invariant a.e. under replacement of any one $x$ coordinate, by cancellation of its conditional density. Fubini and finite successive replacements make the ratio constant in $x$ a.e. Thus $X\perp Y\mid Z$. With hard constraints, two separated pairs carrying the same bit can defeat that cancellation, as the report observes.

Let $\Phi$ retain the raw tree and take scaled tree-gauged chord logs, marking spatial chart failure. The tree is in $Z$. Given it, translations act separately on each chord. Chart success is a product restriction, and conditioning on the unused coordinates of separate basis changes preserves the product on the free coefficients. Hence for **any raw patch density** $P$ with $X\perp Y\mid Z$, disintegration over the retained conditioning variables yields
\[
 \mathcal A(\Gamma,\Phi_*P)\le e^{-d_k},\qquad d_k=c(k/L)^3,                 \tag{A}
\]
where $\Gamma$ is tree Haar times the full comparison chord Gaussian. The successful conditioning marginals have affinity at most one and failure has zero Gaussian mass. This stronger formulation needs no locality of $P$ elsewhere.

For Wilson, averaging over vertex gauges fixing the root shows that raw tree values have product Haar law independent of the gauged chords. A match in a maximal coupling of the four-dimensional marked readout with the Gaussian implies chart success and agreement of the spatial readouts. One may lift the coupled Wilson readout to the full patch by disintegration, then attach the independent spatial tree values to both spatial outputs. This costs at most $C_G(k/T)^2$ in supremum-over-events TV. No conditional Wilson TV estimate is used. By projection and the square-root $L^2$ inequality, for any slice density $Q$,
\[
 \mathcal A(W,Q)\le C_1 k/T+\mathcal A(\Gamma,\Phi_*Q_D).                   \tag{B}
\]
The constants are uniform in $Q,R$ and all allowed lengths. Equations (A) and (B) prove the report's bound, including the stated optimized order by taking $k\asymp L(1+\log(T/L))^{1/3}$ with a sufficiently large prefactor when $B\to\infty$.

## Finite mixtures

Let $Q=\sum_{j=1}^J p_j Q_j$ with arbitrary global probability weights and admissible component densities, using one common upper bound $R$. Apply (B) once, then the pointwise subadditivity of the square root and (A). This gives
\[
 \mathcal A(W,Q)\le C_1 k/T+ e^{-d_k}\sum_j\sqrt{p_j}
 \le C_1 k/T+\exp\{\tfrac12\log J-d_k\}.                                  \tag{C}
\]
If $1+\log J=o(B)$ take $k=\lceil D L(1+\log J+\log B)^{1/3}\rceil$ with fixed $cD^3\ge1$. Then $k/L\to\infty$, $k/T\to0$, $T=o(M)$ and the exponential term is at most $1/B$ eventually. Thus affinity vanishes uniformly and $\operatorname{TV}(W,Q)\to1$ by $1-\operatorname{TV}\le\mathcal A$. With $B\to\infty$ already assumed, the proposed $\log J=o(B)$ suffices. Taken alone it is false. For $J=1$ and $R$ covering the slice one can take $Q_1=W$, a positive density with affinity one, while $\log J/B=0$. The estimate concerns convex mixtures of densities. Coherent amplitude sums can have interference terms.

## Information required even of a continuous label

Use natural logarithms and measure information under the **trial joint law**. A standard Borel label $H$ has arbitrary distribution, with the raw slice $U$ drawn from an admissible trial conditional on $H$ almost surely. Write $Q$ for its slice marginal. The block argument gives $X\perp Y\mid(Z,H)$. The chain rule and conditional data processing imply
\[
 I(H;U)\ \ge\ I(H;X,Y\mid Z)\ \ge\ I_Q(X;Y\mid Z).
\]
The latter bound also holds for each of $I(H;X\mid Z)$ and $I(H;Y\mid Z)$. In fact the next estimate of $I_Q$ holds for any slice density, even $Q=W$.

Form the raw patch law $P=Q_Z Q_{X\mid Z} Q_{Y\mid Z}$. It has a density and satisfies (A). If $D(Q_D\Vert P)=\infty$ the desired lower bound is automatic. Otherwise set $r=dQ_D/dP$ and $E=\{r>e^t\}$ for $t\ge1$. Split the two submeasures of $Q_D$ **before** mapping by $\Phi$. The part on $E^c$ is at most $e^tP$, and the part on $E$ contributes at most $\sqrt{Q_D(E)}$ to Gaussian affinity. Thus
\[
 \mathcal A(W,Q)\le C_1 k/T+e^{t/2-d_k}+\sqrt{Q_D(E)} .
\]
Since $r\log r-r+1$ is nonnegative everywhere and at least $(t-1)r$ on $E$, this proves the quantitative bound
\[
 I_Q(X;Y\mid Z)=D(Q_D\Vert P)
 \ \ge\ (t-1)\big[\mathcal A(W,Q)- C_1 k/T-e^{t/2-d_k}\big]_+^2.          \tag{D}
\]
This avoids any continuity assumption on information in growing dimension and any discretization of $H$.

For fixed $0<\alpha\le1$, suppose $\mathcal A(W,Q)\ge\alpha$ and $B\to\infty$. Choose $k=\lfloor\alpha T/(4\max(1,C_1))\rfloor$ and $t=d_k$. Eventually $k$ is admissible, $d_k\gtrsim\alpha^3 B$ diverges and $e^{-d_k/2}\le\alpha/4$. Consequently
\[
                I(H;U)\ \ge\ I_Q(X;Y\mid Z)\ \ge\ c'\alpha^5 B .
\]
The same proof with imperfect conditional independence bounds $I(H;U)+I(X;Y\mid Z,H)$ below by the right side. In particular, when $B\to\infty$, $I(H;U)=o(B)$ forces vanishing affinity for admissible mixtures. Positive overlap here means a fixed lower bound along the sequence or subsequence in question. Mere strict positivity at each finite cutoff would allow a constant label and product Haar.

This is a mutual information constraint. A single uniform real can encode arbitrarily large finite mixtures by an interval partition and has differential entropy zero. Such approximations are nonvacuous at every finite cutoff. Average the continuous Wilson slice density on small product cells to approximate it in $L^1$. The result is a mixture of products of normalized Haar restrictions. Mixing an arbitrarily small Haar fraction into each factor gives strictly positive range-zero components and arbitrarily small additional TV error at that cutoff. No label dimension bound, optimal exponent, or sum over unrelated patches follows.

## Prior art and physical scope

* [Besag (1974)](https://doi.org/10.1111/j.2517-6161.1974.tb00999.x) treats one-site specifications and positivity. [Greensite and Olejník, v1, (1)–(2)](https://arxiv.org/pdf/1310.6706v1#page=2) distinguish a long-wavelength local ansatz from the free nonlocal kernel. [Bogdanov et al., §2.2 and (16)–(17)](https://arxiv.org/pdf/1701.01883) give related Gaussian Schmidt coefficients. The [fixed-range review](slice-markov.md) uses the scalar kernel argument.
* [Graczyk, Lapidoth and Wigger (2022), (2.1) and (2.6)](https://www.isiweb.ee.ethz.ch/papers/docu/rgra-alap-mwig-2022-2.pdf#page=7) formulate conditional common information and its conditional mutual information lower bound for finite alphabets. [Sula and Gastpar, v2, Theorem 7](https://arxiv.org/pdf/1912.07083v2#page=8) treat relaxed common information for jointly Gaussian vectors. [Yu and Tan, v3, §I.B and Theorem 3](https://arxiv.org/pdf/1709.02168v3#page=5) give a strong converse for finite-alphabet memoryless synthesis. The approximate trial here may be non-Gaussian, inhomogeneous and dependent across blocks. Equation (D) derives the requisite robustness directly. No priority claim or external code import.

All conclusions are conditional ultraviolet statements about one periodic time slice. The massless comparison already exhibits the obstruction. Extra decoupled sectors or mixtures of phases need no change in the tested marginal. This calculation neither identifies the square root of the slice density as a vacuum nor supplies a physical spectral threshold, phase selection or a fixed-distance estimate. No Lean verification is claimed.
