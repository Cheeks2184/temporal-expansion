# Adversarial review of the sixth-power Wilson comparison

**Verdict.** I recover (2) throughout (1), including at the upper endpoint, for every prescribed rooted spanning tree of a single open patch. I found no blocking objection. This is an independent analytic check by GPT-6.3 Astra, without a formal proof. It certifies no physical gap, optimal exponent or priority.

| Text examined | SHA-256 |
| --- | --- |
| [Larger patches](../proofs/maxwell-scale.md) | `fecdae7ce0664f64802d6fbadea0e118a62fe9e064efa378015f359c4bd7c2d0` |
| [Original comparison](../proofs/maxwell-local.md) | `631a088d593afda5a78a807c87f83c268cec9af53ac0feb9a4b8af9277c6ab8e` |
| [Integrated review](maxwell-integrated.md), especially (B)–(D) and the entropy sum | `867b242ead9d201bf730f0ad5a2b4ccdee0c2076d7d76f82f8d57af5f46cfe85` |

I use the unrestricted probability law with density proportional to $e^{-\beta\sum_f s_f}$ against product probability Haar, one square per unoriented face, $s(U)=\|I-U\|^2/2$ in normalized Hilbert–Schmidt norm. The Lie algebra has that real metric. $G\subset U(d)$ is fixed, compact and faithfully represented, $h=\dim G>0$. The chart is fixed, small and invariant under all conjugations. Constants can depend on this setup. $k,M,L_j$ count vertices, with $\log\beta\le M\le\beta^{1/6}$, $L_j\ge M$, $2\le k\le M/4$ and $\beta$ sufficiently large. TV is the supremum over events. Only $k^4\le M$ needs proof. The comparison uses the restriction of the infinite exact-curvature projector with $h$ independent colors, read by linear tree cycles. Periodic boundary conditions concern the sampling law. The measured cube has open internal edges even when its translate straddles a seam.

## Replication and the interface count

**Objection to (3).** Reflection across opposite cuts can fail to tile an odd period. The one-step proof avoids that assumption. At a new axis all copies of the original face have their basepoints at one value of that coordinate. For in-step changes, convolution by each central link weight is positive because the exponential expands in characters of tensor powers of the representation and its conjugate with nonnegative coefficients. The kernels are invariant under simultaneous endpoint gauge transformations of the two slices, also for link-dependent couplings. The tensor product therefore commutes with the gauge average. Sandwiching the projected operator by the two spatial half-weights gives a positive modified step $A$. For in-slice changes, $g$ is the compensating multiplier and $A=T^{1/2}gT^{1/2}$. Cyclicity gives the single change $\operatorname{Tr}(AT^{L-1})$ and its full replication $\operatorname{Tr}A^L$. Hilbert–Schmidt kernels suffice since $L\ge2$ and $T^{1/2}\in S_4$. Schatten Hölder iterated along all four axes gives the $1/V$ power for one entire orientation. Halving the other costs only increases that partition function.

The global tree leaves $3V+1$ links. The axial forest leaves $3V/L$ transverse chains, each giving $L-1$ independent single-link integrations in the upper bound after deleting the other costs. Thus the residual exponent of $\beta$ in the partition ratio per site is $h(3/L+1/V)/2$. This proves (3) uniformly in every other side. It gives $L^p$ face distances $O_p(\beta^{-1/2})$ for fixed finite $p$ and a failure probability $O(M^4e^{-c\beta/M^2})$ per box at threshold $c_0/M$. A union bound over the full torus could be vacuous and is unnecessary.

**Objection to (4) and (6).** Ignoring self-interfaces or charging two forests for the same cut would leave a logarithmic error. Index a cut by the direction, its departing box and the three transverse coordinates in that box. These sets partition the $q$ cut variables. A step within their transverse grid uses one square with exactly two parallel cuts and two internal bonds, even if both internal bonds belong to the same box. Leaf integration by Haar translation and inversion gives $\int e^{-\beta s}\le C\beta^{-h/2}$ per forest edge, uniformly in internal bonds. There are exactly $q-4b$ such edges. Squares crossing cuts in both of their coordinate directions can be discarded for this upper bound. For the lower bound each of their bonds is a cut, and every retained internal bond of any crossing square is tangential on the boundary. This includes the case $b=1$ and all four interfaces wrapping.

For (4) use the boundary tree, interior tree and one bridge only in the lower bound. Both trees can have diameter $O(M)$. For the scalar chord Gram matrix $H$, with $r$ boundary chords and interior indices $I$, the Schur form dominates the boundary curl Gram matrix. A boundary one-cocycle is a gradient on this subdivided three-sphere and fixing the boundary tree kills it. Integrality and positive definiteness give $\det H/\det H_{II}\ge1$. With $u=\sqrt\beta\,a$, the restricted integral before exponential corrections, divided by $J_B$, has factor
\[
 \Pr_I(\text{chart})\,
 \left(\frac{\operatorname{vol}(\mathbb B^h)}{(2\pi)^{h/2}}\right)^r
 \left(\frac{\det H}{\det H_{II}}\right)^{h/2}.
\]
The determinant sign favors the lower bound. Passing to the later ordered tree preserves $J_B$ because the integral cycle bases are unimodular.

To check the cutoff, a cycle $j$ is orthogonal to gradients, so $d_1\Delta_1^{-1}j$ is its minimum-norm filling. Its squared norm is $j^*\Delta_1^{-1}j$. On open edges one path factor is the edge Dirichlet Laplacian and three are vertex Neumann Laplacians. For side lengths in $[M,2M]$ the product eigenfunctions have squared sup norm $O(M^{-4})$ and the eigenvalues are at least $c|n|^2/M^2$, with no all-zero index. Shell counting gives an inverse diagonal bounded by $CM^{-2}\sum_{m\le CM}m=O(1)$. Positivity and $\|j\|_1=O(M)$ give variance $O(M^2)$, also after pinning by Gaussian projection. The chart probability is at least $1-CM^4 e^{-c\beta/M^2}>1/2$ for large $\beta$. Conditioning increases the fourth moments by at most a factor of two. Linear pinned curl covariance is a projection before this truncation, and bounded boundary entries add only $O(1)$ per face.

For (5) write $U_f-I=(d_1a)_f+E_f$ with $\|E_f\|\le C A_f^2$. Either linear term or actual face distance may be used in the cross term. Cauchy–Schwarz gives a scaled mean error $O(M^2/\sqrt\beta+M^4/\beta)$ per face and smooth log Haar costs $O(M/\sqrt\beta)$ per chord. The independent centered boundary balls kill the quadratic cross term in expectation and cost $O(r)$ energy. Jensen, $r=O(v_B/M)$ and the cut balls now give (4), including the full $-hq\log\beta/2$.

## Ordered gauges and the cost of mixed squares

An ordered path to $x+e_j$ differs from that to $x$ by sliding the extra $j$ step across precisely $\sum_{\ell>j}x_\ell$ later steps in coordinates measured from the lower corner. This supplies both the conjugated plaquette product and its linear version. On $G_B$ it puts global chords in the chart for small fixed $c_0$ and gives conditional $L^p$ bounds $CM/\sqrt\beta$ by Minkowski. Applying the expansion above to the actual holonomy gives (7). Discarding the bottom last-coordinate plane leaves $\lfloor(n_4-1)/k\rfloor\prod_{j<4}\lfloor n_j/k\rfloor\gtrsim v_B/k^4$ disjoint cubes. Every global tree edge inside one is a last-coordinate edge and belongs to the local ordered tree.

**Objection to (8).** A nonlinear switch of every link to the local gauge could destroy the global coordinates. Instead write $t_x$ for the sum of $a$ and $g_x$ for the ordered product of its exponentials along the local tree from its root. For a chord $e=(x,y)$,
\[
 b'_e=t_x+a_e-t_y,\qquad
 a'_e=\log(g_x e^{a_e}g_y^{-1}),\qquad
 \widetilde a_e=a'_e-t_x+t_y.
\]
The last equality also holds on the local tree, where it leaves $a_e$ unchanged. All $t,g$ depend only on retained variables. Thus linear local fixing gives $a'$ exactly, and the inverse on the image recovers $a_e$ by undoing the two translations and taking the original chart log. Holding retained coordinates fixed gives
\[
 j(a'_e)\,|\det D_{a_e}\widetilde a_e|=j(a_e).
\]
The triangular determinant multiplies across chords. There is no Haar factor at $\widetilde a_e$, which need not be a chart coordinate. The argument is on the open set where both logs exist, restricted to the good event.

For (9), $\|g_x-I\|_4\le CkM/\sqrt\beta$, while $\|U_f-I\|_4\le C/\sqrt\beta$ conditionally. Conjugation changes $U_f-I$ by $O(kM/\beta)$ in $L^2$. The two product remainders are $O((M^2+k^2)/\beta)$ there, using the local strip bound for $a'$. This proves (9) since $d_1b'=d_1a$. Put $w=\widetilde a-a$. It vanishes on the local tree, so the linear strip gives $\|w_e\|_2\le CkM^2/\beta$. If a square contains a changed bond but leaves its cube, that bond is on the boundary of the cube. Each cube contributes at most $Ck^3$ such incidences, even for adjacent cubes. Combining up to four contributions per square costs a fixed factor. With $R=M^2/\sqrt\beta$ the per-site scaled quadratic error is bounded by
\[
 C\big[R+R^2+k^{-1}(kR+k^2R^2)\big]\le C/M,
\]
because $R\le1/M$ and $k\le M$. This verifies (10) without assuming independence or extending an internal curl identity across an interface.

## Entropy and selection

The joint interior density is $H e^{-\beta\sum S_B}/Z$. Its divergence to product Haar dominates the marginal sum, giving (11) with **plus** $\mathbb E\log H$. For (12) the displayed Haar density is understood as the pushforward of Haar **restricted without renormalizing** to the chart event, on its image. Equivalently one can send the complement to a cemetery state when applying data processing. Binary splitting against the original probability Haar costs at most $\log 2$. The inverse determinant above cancels the original $j(a_e)$ on every changed chord and leaves $j(a'_e)$. Gaussian volume contributes $J_B$ and the positive quadratic exponent. Equations (5), (7) and (10) thus give (12). Summation leaves $-\beta\sum_B\mathbb E[1_{G_B^c} S_B]\le0$. Bounded incidence gives $\log J_B\ge-Cv_B\log\beta$, enough for the exponentially small replacement loss. The leftover cut term is $2hb\log\beta=O(V/M)$, proving the weighted entropy bound. Since $p_B\ge1/2$, one box has cost $O(v_B/M)$.

Only the scale-free parts of [the original proof, §§3–4](../proofs/maxwell-local.md#3-a-dimension-independent-restriction-estimate) enter here. The least-norm primitive obeys $\|a\|_2\le Ck\|d_1a\|_2$ by the edge eigenvalue above. Signed folding and a collar cutoff of slope $O(1/k)$ give a compact exact extension of bounded norm even at $k=2$. Duality gives both covariance lower bounds. Disjoint restrictions whiten to coisometries with $\sum W_i^*W_i\le CI$, so integrating the conditional Gaussian score bound along Ornstein–Uhlenbeck flow gives the marginal entropy sum. At each fixed cutoff the transformed support is bounded, which suffices at both endpoints of that argument. The infinite projector compressed to $B$ lies below the open exact projector. Its diagonal is $3/6$ by Fourier rank and axis symmetry. The difference has scalar trace $1+(\sum v_B/n_j-\sum_{j<l}v_B/(n_jn_l))/2$. Whitening its patch restrictions costs a bounded factor, so the Gaussian divergence sum is also $O(v_B/M)$. Averaging their **sum** selects a common cube, then two Pinsker bounds give $C\sqrt{k^4/M}$.

The local readings in the global frame and the intrinsic readings differ by common conjugation. Even for a sample-dependent conjugator, their orbit averages agree pointwise and both laws are invariant by constant conjugation. This gives equality of laws, also for rerooting the ordered tree. Remove $G_B$ at its single-box probability cost before translating. These arguments neither condition on a chosen distant sector nor assert independence across cubes.

## Arbitrary tree comparison

I checked §5 separately because a small change in every coordinate alone would give no TV control. Let $F\sim N(0,\Sigma)$ on the patch exact space, $cI\le\Sigma\le I$. A simple cycle current has Euclidean norm at most $Ck^2$. Pairing it with the least-norm primitive of a test curvature gives operator norm at most $Ck^3$ for any one linear reading. This proves the needed variance bound without an aspect or depth hypothesis on the tree. For ordered readings a strip already gives norm at most $Ck$. Gaussian tails over $O(k^4)$ coordinates give (13) with failure $O(\beta^{-5})$, uniformly for each chosen tree. There is no union over all trees.

Use the prescribed root for both gauges. Put $\eta=\sqrt{\log\beta/\beta}$. The root-to-chord word including the return path has total input log norm $O(k^5\eta)$. Expanding a product with sum of norms $s$ leaves remainder $O(s^2)$ uniformly for small $s$, by the exponential series in operator norm and fixed-dimensional norm equivalence. Its chart log has the same bound. The linear term cancels the shared path exactly. Thus the output unscaled log is $O(k^3\eta+k^{10}\eta^2)=O(k^3\eta)$. The original face distance is $O(\eta+k^2\eta^2)$. Conjugation by the tree path and the two face remainders give an unscaled curl difference $O(k^6\eta^2)$. Writing $F'$ for the new scaled curl,
\[
 \|F'-F\|_2\le Ck^8\sqrt\beta\,\eta^2,\qquad
 \|F\|_2\le Ck^2\sqrt\beta\,\eta .
\]
Here $k^7\eta=o(1)$. Consequently the absolute Gaussian log-density change is at most $Ck^{10}\beta\eta^3$.

The common-root group tree change is a smooth bijection with inverse the opposite fixing. Both coordinate systems push product link Haar to product chord Haar and the two fixings compose exactly at that root. Linear changes have determinant of modulus one, so the Euclidean volume factors from the two curl maps cancel. The resulting map $T:F\mapsto F'$ on the good set $A$ is injective with absolute log Jacobian at most $Ck^7\eta$. The two log costs divided by $k^4/M$ are bounded by
\[
 C M k^6(\log\beta)^{3/2}/\sqrt\beta
   +C M k^3\sqrt{\log\beta/\beta}
 \le C\big(\beta^{-1/12}(\log\beta)^{3/2}
           +\beta^{-5/24}\sqrt{\log\beta}\big).
\]
For Gaussian density $\phi$ and any test event $E$, any measurable extension of $T$ outside $A$ gives
\[
 \Pr(TF\in E)-\Pr(F\in E)
 \le \Pr(A^c)+\int_A [\phi(F)-\phi(TF)|\det DT(F)|]_+\,dF .
\]
The right side is $O(\beta^{-5}+k^4/M)$. Complements give the reverse bound, with no surjectivity requirement on $T(A)$. Apply the new linear primitive to compare readings. On successful ordered Wilson inputs the same nonlinear map returns the actual new gauge, with a mark or tagged group values if needed. An ordered failure can be charged by the ordered TV error because its Gaussian probability is zero. TV contraction and $k^4/M\le1$ finish (2).

## Scope tests and prior work

* A disconnected $G$ has finitely many compact components. Faithfulness gives a unique zero of $s$ and a strictly positive minimum away from an identity neighborhood. The probability Haar density includes the component weight in $j(0)$. Small contractible loops on $G_B$ enter that chart regardless of the components of tree links. Haar translations, character positivity and orthogonal conjugation use the whole group. Global flat holonomies, including discrete ones, can remain unrestricted. A gradient Poincaré inequality across components would fail and is never invoked.
* The $U(1)$ periodic missing-mode test in [the earlier audit](maxwell-integrated.md#objections-and-controls) concerns $k/M$ bounded away from zero, where (2) is vacuous. A fixed patch, $M=\lfloor\beta^{1/6}\rfloor$ and minimum side at least $M$ give a nonvacuous $O(\beta^{-1/12})$ bound up to rounding. At logarithmic running even $k=o(\beta^{1/24})$ covers vanishing physical lengths. The estimate gives no uniform TV control under rare conditioning or spectral conclusion at fixed physical length.
* [Mack, DESY 80/03, p. 8, (3.8)–(3.9)](https://www-library.desy.de/preparch/desy/scan/1980/desy80-003.kek.pdf#page=7) gives a chessboard bound on simultaneous large $SU(2)$ plaquette deviations with a per-plaquette factor $C\beta e^{-\beta\xi/48}$ in that trace convention. The prefactor matters at $\xi\asymp1/\beta$. [Faria da Veiga and O’Carroll v2, Theorem 4](https://arxiv.org/pdf/2205.07376v2#page=31) bound generating functions of scaled traced plaquette fields on even periodic cubes. Neither bound supplies the joint vector law used here.
* [Chatterjee v6, Proposition 9.2, Lemmas 9.3 and 10.2](https://arxiv.org/pdf/1602.01222v6#page=20) already gives the ordered gauge, product Haar and the linear-length plaquette control for $U(N)$ in a free-energy argument. [Chatterjee v4, Lemmas 5.9 and 5.14](https://arxiv.org/pdf/2401.10507v4#page=41) gives a close TV precedent for small-field, boundary-conditioned boxes in Yang–Mills–Higgs theory against discrete **Proca** fields. Its Higgs scaling and massive reference differ from this pure Wilson law and compressed Maxwell covariance.
* [Barthe, Cordero-Erausquin, Ledoux and Maurey v1, Fact 5 and §6](https://arxiv.org/pdf/0907.2858v1) give the Gaussian frame and marginal entropy machinery. The four linked arXiv versions carry [nonexclusive distribution terms](https://arxiv.org/licenses/nonexclusive-distrib/1.0/). I identified no open reuse grant for the DESY scan. No external text or code is reproduced. My targeted search found no direct match for this quantitative joint TV theorem on growing open patches of arbitrary periodic rectangles.
