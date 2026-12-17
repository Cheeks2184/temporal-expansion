# Integrated review of the microscopic Wilson–Maxwell comparison

**Assignment and revision.** Independent adversarial mathematical review, 16 December 2026, GPT-6.3 Astra. I checked [the proof](../proofs/maxwell-local.md) at SHA-256 `631a088d593afda5a78a807c87f83c268cec9af53ac0feb9a4b8af9277c6ab8e`, including the revised scale, all of (2)–(10), the periodic law, disconnected groups and the interpretation of the readings. I worked out the estimates and the periodic control before consulting the two earlier reports. This is an analytic review. There was no numerical or formal proof run.

**Verdict.** I find no blocking error in (1). It holds for the full periodic Wilson law with the stated normalization, a deterministic embedded patch, one fixed rooted tree and the fixed small chart, uniformly over the tree and the side lengths. In particular the exponent $1/32$ and the factor $k^4$ **inside** the square root survive. The proof gives an estimate of a marginal. It supplies neither a uniform conditional approximation nor an infrared bound. I give a separate proposed strengthening below that needs another reviewer.

## Checks on the submitted argument

1. **Measure and constants.** One positive link per bond and $i<j$ give $4V$ independent Haar coordinates and $6V$ action terms before tilting. At the identity $s(e^a)=|a|^2/2+O(|a|^3)$ in the real normalized Hilbert–Schmidt metric. Thus the scaled Gaussian has unit covariance on exact curvatures in an orthonormal color basis. The density at zero includes the Haar mass of the identity component. A compact Lie group has finitely many components, the complement of that component is separated from the identity, and the local inverse exponential agrees with the principal matrix logarithm near the identity. One can shrink the ball uniformly under all of $G$ by unitary invariance. A flat disconnected holonomy on a torus can remain on a cut. The argument never treats it as an infinitesimal variable. For example, in $O(2)$ the disconnected conjugations reverse the scalar color and preserve both the chart and the target law.

2. **Actual opening cost.** Writing $S_\times$ for the deleted terms gives exactly
   \[
   D(\mu\Vert\nu)=\sum_B\log Z_B-\log Z-\beta E_\mu S_\times .
   \]
   The preliminary all-link ball bound costs $O(V\log\beta)$ even with disconnected components. Since $-\beta E_\mu S-\log Z\ge0$, translating just one orientation through $V$ sites proves the one-face bound without any permutation symmetry of the rectangle. Splitting each side into $\lfloor n/M\rfloor$ intervals and adding the remainder to the last works even for a single interval. The cut estimate counts all the wraps. The link constraints near the identity in the lower bound are a subset integrated for a partition function bound only. The result applies without selecting a sector.

3. **Tree coordinates.** Given the forest variables, each other Haar variable is independently left and right translated, including links across the seams. Gauge invariance of the integrand then removes the forest integrations. An open box has no first cohomology, so killing the tree gives a bijection to exact two-cochains. For a tree of diameter $O(M)$ the interchange argument uses $O(M^2)$ internal squares with multiplicity. Commuting adjacent orthogonal steps changes the based loop by a conjugated square, with cancellations exact. Bi-invariance bounds the chord distance by the sum of the square distances. In the linear case the same filling bounds a coordinate by $CM^2\|d_1u\|_2$. Summing its square over $O(M^4)$ chords proves (3). The individual Gaussian variance is at most $CM^4$ by the squared norm of the filling functional, a better bound than the operator estimate alone. Pinning coordinates at zero projects the standard curvature Gaussian to a subspace.

4. **Scales.** With $L=\log\beta$ and $\delta=\beta^{-5/12}$ one has $\beta\delta^2=\beta^{1/6}$. The bad integral bound is unnormalized. It beats $J_B\ge\exp(-C M^4L)$ since $M^4\le\beta^{1/8}$. The Gaussian union bound has exponent at least $c\beta^{1/24}$. In (5) the two per-site errors times $M$ are bounded by $C M^7\beta^{-1/4}\le C\beta^{-1/32}$ and $C M^3\beta^{-5/12}=o(1)$. The cutoff implication follows by telescoping four unitary factors. The loss $\log 2$ for a Gaussian event of probability $1/2$ is absorbed by $C v_B/M$. Removing the actual conditioning at the end costs at most $CM^4\beta^{-1/6}L$. Its ratio to $\sqrt{L/M}$ is at most $C\beta^{-5/192}\sqrt L$. These estimates are simultaneous at the stated endpoint.

5. **Boundary determinant.** Every retained box link in a crossing square is tangential to a boundary. For $r$ pinned chords the ratio of the restricted Gaussian integral to $J_B$ is bounded below by
   \[
   e^{-Cr}\Pr_I(\text{cutoff})\,
   \left(\frac{\operatorname{vol}(\mathbb B^h)}{(2\pi)^{h/2}}\right)^r
   \left(\frac{\det H_B}{\det (H_B)_{II}}\right)^{h/2}.
   \]
   Here $\mathbb B^h$ is the Euclidean unit ball and $\Pr_I$ uses the pinned Gaussian. Averaging the two boundary signs is legitimate after the uniform Taylor lower bound. The Schur form is the minimum over the interior and lies between $cM^{-8}I$ and $CI$. Thus the loss is $O(r(1+\log M)+1)$, with the determinant in the displayed direction. The cut Haar balls still cost $O(VL/M)$. This proves the needed side of (2).

6. **Conditioning and patch placement.** Relative entropy against a product dominates the sum of the marginal costs, by the chain rule. Averaging with weights $v_B$ chooses a box before choosing its tree. The binary chain rule gives $p D(\mu_B^G\Vert\nu_B^G)\le D(\mu_B\Vert\nu_B)$ for $p=\mu_B(G_B)$. No control of the likelihood ratio outside $G_B$ is needed. Inside, its open-law comparison to the Gaussian uses $\log J_B-\log Z_B(G_B)+R_B$ after transformation. Thus (7) holds for the corridor tree. Each axis supplies $\lfloor n_j/(k+1)\rfloor\ge c n_j/k$ full cells. Each corridor vertex has a path of length $O(M)$ to the origin in the corridors. A cell tree costs at most $k^4-1$ steps to its unique attachment, allowable when $k^4\le M$. For $k^4>M$ the claimed bound already follows from $d_{\rm TV}\le1$. This gives $\gtrsim v_B/k^4$ full copies with disjoint faces, even for a very long prescribed local tree.

7. **Which logarithms.** The fundamental chord reading of $R_i d_1u$ is precisely $u_e$ by *linear* Stokes. No commutation of logarithms with multiplication is used. On a single tree the two rooted gauges differ by a common conjugation. If $Y=\operatorname{Ad}_{g(X,\ldots)}X$ and both vector laws are invariant, integrating a bounded test over constant conjugations gives the same orbit average pointwise, hence the same law. Invariance here follows by conjugating every link, also under $G_B$. The random conjugator need not be independent. A connected slice tree extends without altering the path between old vertices. Projection to its chords gives the claimed marginal. Only the unconditioned torus law is translated to the requested location.

8. **Extension and covariance.** The product cochain Laplacian on direction $j$ has a Dirichlet edge factor $dd^*$ with eigenvalues $4\sin^2(\pi m/(2k))$, $1\le m<k$, and nonnegative vertex factors. Orthogonality of the minimizing primitive to gradients gives $\|a\|_2\le Ck\|f\|_2$. The fold has period $2(k-1)$ in each coordinate and uniformly bounded multiplicity on the enlarged box, including $k=2$. Signs on reflected edges and faces give a cochain map. A midpoint cutoff varying by $O(1/k)$ from the face-center value adds at most $C\|a\|_2/k$ to the curl norm. Its compactly supported curl extends $f$ exactly. Pairing with this extension proves both lower bounds of (8) on the exact spaces. The infinite Gaussian is understood through its finite tests. There is no assertion that it is an $\ell^2$-valued sample.

9. **Entropy and boundary trace.** On the exact space $\sum_i R_i^*R_i\preceq I$ by disjoint face supports, so whitening costs only the reciprocal lower eigenvalue from (8). The conditional score identity, Jensen and the Ornstein–Uhlenbeck entropy derivative give (9). For the upper endpoint the Gaussian mixture entropy is bounded by the average divergence of $N(e^{-s}X,(1-e^{-2s})I)$ to the standard normal, tending to zero in fixed dimension. Lower semicontinuity and contraction at zero suffice. Independence of patch readings would be false and is unnecessary. The infinite compressed projector has range in the open exact space and is a positive contraction, so its difference below $P_B$ is positive. With $A=\sum_j v_B/n_j$ and $B_2=\sum_{j<l}v_B/(n_j n_l)$ the two traces to compare are $3v_B-A+1$ and $(6v_B-3A+B_2)/2$. The half comes from rank three at nonzero Fourier momentum and six equivalent orientations. This recovers the trace in §4. Whitening the positive difference by $\Sigma_i^\infty$ costs at most a constant in trace. The Gaussian divergence has integrand $(\lambda-1-\log\lambda)/2$, giving (10). Averaging the **sum** of costs finds one common patch. Two Pinsker inequalities and total variation contraction finish (1).

## Objections and controls

* The tagged convention is injective on the **tree-fixed chords** when every coordinate, including all other coordinates on failure, is retained. It cannot recover the original gauge variables. A joint TV error $\varepsilon$ permits conditional errors of order $\varepsilon/p$ on an event of probability $p$. Arbitrarily rare conditioning can lose all control. Likewise adding the log of a product of two noncommuting chords to their two logs can make the law singular against the proposed additive Gaussian triple. Near zero the bracket gives an analytic violation of the exact additive relation outside a null set. Independent root rotations also destroy a generic nonzero interpatch color covariance, as in the [frame check](maxwell-local.md#frame-and-rank-counterchecks).
* I recover the [periodic abelian obstruction](maxwell-entropy.md#a-counterexample-to-unrestricted-growth) even at $M=\lfloor\beta^{1/32}\rfloor$. On the equal-sided $U(1)$ torus the probability of any principal face angle exceeding $C\delta$ tends to zero by (4)'s action estimate. Cube sums and coordinate periods are multiples of $2\pi$ bounded by $6C\delta$ and $CM^2\delta$, hence zero. The Haar image of the plaquette homomorphism is uniform on its image subtorus. In the small cube the angles are exactly the real exact subspace intersected with the cube, because exponentiating an exact primitive realizes every such angle array. The density is constant there before tilting. The cosine remainder is $O(M^4\beta\delta^4)=o(1)$ and the periodic exact Gaussian misses the cutoff with probability $o(1)$. Even a length $O(k^4)$ tree cycle uses at most $O(k^8)$ squares by sorting, and $M^8\delta=o(1)$, so the scaled curl of the readings recovers the angles. The unit constant test on the common $(k-1)^4$ basepoints has squared constant Fourier weight $(k-1)^4/M^4$. Rank three off zero and permutation symmetry give the stated variances $[1-(k-1)^4/M^4]/2$ and $1/2$. A fixed nonzero fraction gives different limiting interval probabilities. This refutes a stronger unrestricted growth claim, without contradicting (1).
* The [November Wilson law](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonLattice.lean#L11-L57) has exactly the reviewed normalization. [WilsonData](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/LatticeFields.lean#L49-L54) supplies positive logarithmic running. Fixed positive physical sides therefore dominate $\beta^{1/32}$ in sites. The formal family is cubic. Read the rectangular application as auxiliary Wilson tori at the same $\beta_{Np}$, without claiming a separate rectangular continuum construction. The fixed chart can affect the onset of the bound. Specify the tree independently of the sample.

## Separate proposed sharpening

**New argument in this review, pending independent check.** I obtain, under the same conventions and with every side at least $M$,
\[
 \log\beta\le M\le\beta^{1/10}
 \quad\Longrightarrow\quad
 d_{\rm TV}\le C_G\sqrt{k^4/M}.                                      \tag{A}
\]
In particular this would allow $k^4=o(\beta^{1/10})$ on sufficiently large tori. The proof below replaces (2)–(7). It uses a one-plaquette exponential moment on the actual torus, estimates the Taylor error in expectation and keeps the entropy of the integrated cut links. Write $L=\log\beta$ and assume $k^4\le M$.

### One-plaquette estimate

For any face $f$ write $Z_F$ for the integral with coupling halved on a face set $F$, all other couplings unchanged. Then
\[
 E_\mu e^{\beta s_f/2}=Z_{\{f\}}/Z
 \le (Z_{\text{all translates of }f}/Z)^{1/V}
 \le (Z(\beta/2)/Z(\beta))^{1/V}\le C.                                \tag{B}
\]
For the replication step choose any axis of length $n$ not yet replicated. The current copies of $f$ lie in one time step if they use this axis and in one slice otherwise. Let $T$ be ordinary transfer along this axis, with half spatial weights. It is positive and Hilbert–Schmidt. Indeed each link kernel is convolution by $e^{-b s}$, positive for $b>0$ by expanding the exponential of the real character in tensor powers of the representation and its conjugate. The tensor product commutes with the slice gauge projection since each kernel is bi-invariant under simultaneous endpoint transformations of its arguments. Integrating the temporal links inserts this projection. Sandwiching by the spatial weights preserves positivity. This also proves positivity with any selection of halved **temporal** face couplings in a step. In this case let $Q$ be that modified transfer. For purely spatial changes let $A$ multiply by the compensating positive factor $e^{\beta\sum_{f'\in F}s_{f'}/2}$ on the slice and take $Q=T^{1/2} A T^{1/2}$. In both cases the modified integral is $\operatorname{Tr}(Q T^{n-1})$, and replication through the axis gives $\operatorname{Tr}Q^n$ by cyclicity. Schatten Hölder gives
\[
 \operatorname{Tr}(Q T^{n-1})\le
 (\operatorname{Tr}Q^n)^{1/n}(\operatorname{Tr}T^n)^{1-1/n}.
\]
All factors have the needed Schatten classes since $n\ge2$ and the multipliers are bounded at each cutoff. Iterating in the four axes gives (B) without a parity assumption.

For the last bound in (B), fix one global spanning tree and restrict all $3V+1$ other links to radius $\beta^{-1/2}$. This gives $Z(\beta)\ge e^{-CV}\beta^{-h(3V+1)/2}$. For the upper bound take an axis of length $n$, gauge all nonwrapping axial links to one as a forest, and keep just the nonwrapping mixed plaquettes, including all transverse positions. Successive transverse link integrations down the open chains give $Z(\beta/2)\le (C\beta^{-h/2})^{3V(1-1/n)}$. The one-link integral bound follows from the isolated quadratic minimum of $s$. The leftover log ratio per site is $O(1+L/n+L/V)=O(1)$.

### Comparison in expectation

Use the original partition and let $b$ be the number of boxes and $q$ the number of cut links. In any diameter-$O(M)$ tree let
\[
 E_B=\{\max_{f\subset B}|1-U_f|\le c/M^2\},\qquad p_B=\mu(E_B).
\]
Choose $c$ small enough to put all chords in the chart. By (B), $1-p_B\le C v_B e^{-c'\beta/M^4}$. On $E_B$ the logarithm $a_e$ is bounded by a constant times a sum of $O(M^2)$ face distances. Minkowski and (B) give $\|1_{E_B}a_e\|_{L^4(\mu)}\le CM^2/\sqrt\beta$. For each face let $A_f$ be the largest of its four log norms. Multiplication near the identity gives $|(U_f-I)-(d_1a)_f|\le C A_f^2$, hence
\[
 \left|s_f-\tfrac12|(d_1a)_f|^2\right|
 \le C(|U_f-I|A_f^2+A_f^4).
\]
Using Cauchy–Schwarz, the expected absolute error on $E_B$ after multiplying by $\beta$ is $O(M^4/\sqrt\beta+M^8/\beta)=O(1/M)$ per face. The expected absolute log Haar density change per chord is $O(M^2/\sqrt\beta)$. Thus $E_\mu[1_{E_B}|R_B|]\le C v_B/M$ for the remainder defined by the identity in (5).

### Lower bound without a boundary logarithm

The Gaussian integral $J_B$ is independent of the tree. Changing trees by subtracting a gradient sends integral chord coordinates to integral chord coordinates and has an integral inverse. Its absolute determinant is one. For this lower bound only, take a shortest-path tree on the boundary of $B$, join a shortest-path tree of the interior by one edge and pin the remaining boundary chords as in §1. The diameter is $O(M)$. The scalar Schur form dominates the sum of squares of boundary face curls, since those faces do not involve interior variables. This latter Gram matrix is positive definite because the box boundary is a cubical $3$-sphere with $H^1=0$ and its tree is fixed. It has integer entries, so its determinant is at least one. Consequently the Schur determinant is at least one, avoiding a loss of $\log M$ per boundary variable.

For the restricted integral take independent uniform scaled boundary balls and the pinned interior Gaussian, the latter conditioned on each $u_e/\sqrt\beta$ for $e\in I$ being in a fixed small ball. The conditioning probability is at least $1/2$ by the variance bound and $C M^4e^{-c'\beta/M^4}=o(1)$. Under this product law each scaled chord has $L^4$ norm $O(M^2)$ and each scaled linear curl has $L^2$ norm $O(1)$, since the unconditioned pinned curls are a standard Gaussian on a subspace and the added boundary entries are bounded. The scaled-chord bound here follows by the filling estimate, the Gaussian fourth moment and the conditioning probability. The preceding Taylor estimate with $|(d_1a)_f|$ in place of $|U_f-I|$ therefore gives $E|R_B|\le C v_B/M$. In the Gaussian exponent the interior-boundary cross term has mean zero, and the boundary quadratic costs $O(v_B/M)$. Jensen applied to the exponential of these corrections, with the determinant ratio above, gives a lower factor $e^{-C v_B/M}$ relative to $J_B$. Restrict every cut link to radius $\beta^{-1/2}$ as before. It follows that
\[
 \log Z\ge\sum_B\log J_B-\tfrac h2 q L-CV/M .                          \tag{C}
\]

### Restoring the entropy of the cuts

For internal links $U$ put $H(U)=\int e^{-\beta S_\times}\,dU_{\rm cut}$. There are $4b$ oriented interfaces, one from each box in each positive direction, including self-wraps. In each interface the parallel cut links are indexed by a connected transverse grid. Keep only the crossing plaquettes pairing nearest cut links along a spanning tree of that grid. The other two links in each such face are internal. Integrating leaves successively gives one factor $\int_G e^{-\beta s(g)}dg\le C\beta^{-h/2}$ per tree edge by Haar invariance. These trees use disjoint sets of cut variables. Thus
\[
 \log H(U)\le-\tfrac h2(q-4b)L+Cq.                                    \tag{D}
\]
Let $\lambda_B$ be product Haar on all internal links of $B$, $\mu_{\rm int}$ the joint internal marginal, and $\rho_B$ the conditioned linear curvature law in the corridor gauge. Relative entropy against product Haar and the exact internal density give
\[
 \sum_B D(\mu_B\Vert\lambda_B)
 \le D(\mu_{\rm int}\Vert\otimes_B\lambda_B)
 =-\log Z-\beta E_\mu\sum_B S_B+E_\mu\log H.
\]
On the other hand $p_B D(\mu_B(\cdot\mid E_B)\Vert\lambda_B)\le D(\mu_B\Vert\lambda_B)+\log2$ by splitting the density on the two events. After tree fixing, Haar becomes product chord Haar. In scaled log coordinates its local density on the chart divided by the Gaussian density is $J_B e^{\beta S_B+R_B}$. Data processing and the expected error estimate imply
\[
 p_B D(\rho_B\Vert\gamma_B^{\rm ex})
 \le D(\mu_B\Vert\lambda_B)+\log2+p_B\log J_B+
       \beta E_\mu[1_{E_B}S_B]+C v_B/M ,
\]
where $\gamma_B^{\rm ex}$ is standard Gaussian on the exact space with colors. In the sum the action contribution left over is nonpositive. Replacing $p_B\log J_B$ by $\log J_B$ costs at most $C(1-p_B)v_BL$ using the lower bound on $J_B$. Combining (C) and (D) cancels the $qL$ terms and gives
\[
 \sum_B p_B D(\rho_B\Vert\gamma_B^{\rm ex})\le C(V/M+bL)\le C' V/M .
\]
Here $b=O(V/M^4)$ and $M\ge L$. Select one box as in (7), now with cost $C v_B/M$. The unchanged (8)–(10), averaging, and removal of $E_B$ give (A). No upper bound on the unconditioned open-box integral beyond its good region is needed. Even this improvement would leave the physical diameter vanishing on logarithmic running.

## Sources and priority

* [Chatterjee, arXiv:1602.01222v6](https://arxiv.org/pdf/1602.01222v6), Theorem 2.1, Theorem 14.1, §§15–16 and Lemma 16.2, gives the $U(N)$ box free energy and precedents for gauge fixing, Gaussian boundary costs and action expansion. [Brennecke, arXiv:2511.07297v2](https://arxiv.org/pdf/2511.07297v2), Theorem 2, evaluates the Maxwell determinant constant. The determinant comparison in the submitted proof needs no value of that constant.
* [Carlen and Cordero-Erausquin, arXiv:0710.0870v2](https://arxiv.org/pdf/0710.0870v2) establish the entropy duality. More directly, [Barthe, Cordero-Erausquin, Ledoux and Maurey, arXiv:0907.2858v1](https://arxiv.org/pdf/0907.2858v1), Fact 5, the Gaussian example on p. 5 and §6, Proposition 23, give the frame and marginal entropy argument. Equation (9) is established machinery.
* [Faria da Veiga and O’Carroll, arXiv:2205.07376v2](https://arxiv.org/pdf/2205.07376v2), Theorem 4 and its proof, use multireflection for scaled traced plaquette sources on periodic even cubes. The energy insertion and rectangular replication in (B) are derived above. The source's traced observable alone would not compare the full common-frame color vector.
* The arXiv records give [nonexclusive distribution](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) for Chatterjee, Barthe et al. and Faria da Veiga–O’Carroll, an [assumed nonexclusive notice](https://arxiv.org/licenses/assumed-1991-2003/) for Carlen–Cordero-Erausquin, and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for Brennecke. The linked November definitions were checked at Apache-2.0 revision `c1bb5a5566b2bad9d593980d470439f815895317`. No external source text or code is reproduced.

I did not locate the same quantitative, growing-patch, common-tree TV statement in the primary work checked. The combination of entropy localization, uniform extension and boundary trace control is the distinguishing feature here. This limited search establishes no priority or optimal exponent. Neither the reviewed theorem nor the proposed strengthening controls the order-one free-energy difference, information on a whole slice, or the positive spectrum of the physical Hamiltonian.
