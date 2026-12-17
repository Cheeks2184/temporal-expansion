# A microscopic total-variation comparison for Wilson measure

**Research theorem, analytic proof for review.** This estimate concerns the actual unmodified lattice action. It does not require a continuum construction or an infrared hypothesis. Its purpose here is to test approximations to a vacuum wavefunction used in a finite-volume gap criterion. The length scale of the result is microscopic. It does not imply a gap or describe a probe of fixed positive physical diameter.

## Statement

Let $G$ be a fixed compact matrix Lie group of positive dimension $h$, faithfully represented in $U(d)$. Use probability Haar on one orientation of each bond and inverse matrices on reversal. On a rectangular periodic four-lattice, take one plaquette per unoriented face and weight
\[
 e^{-\beta S},\qquad S=\sum_f s(U_f),\quad
 s(U)=1-\operatorname{ReTr}U/d=\tfrac12\|1-U\|^2,\quad
 (X,Y)=d^{-1}\operatorname{ReTr}(X^*Y).
\]
Use this same real inner product on the Lie algebra. Let $\beta$ tend to infinity. Let $M$ be an integer with $2\le M\le\beta^{1/32}$ and no side shorter than $M$. Write $D$ for a box with $k$ vertices in each direction, $2\le k\le M/4$. All boxes use open edges and faces internally. Choose any rooted spanning tree of $D$. Gauge its links to one with the gauge fixed at the root. At the remaining edges read $\sqrt\beta$ times the principal logarithms in a fixed small identity chart, sending the vector to a failure mark if necessary. Choose the chart invariant under conjugation.

Use the cellular coboundary $d_1$ from real edge to face cochains with each positive orientation counted once, and let $P$ be the orthogonal projection onto $\overline{\operatorname{im}d_1}$ on the infinite lattice $\mathbb Z^4$. The comparison law is the centered Gaussian curvature with covariance $P\otimes I_h$, read on the fundamental cycles of the tree by Stokes' rule. Equivalently, for each chord, sum the curvature on a signed filling of that chord closed by its tree path. The restricted curvature is exact, so the filling does not matter.

**Claim.** For some $C_G<\infty$ and all sufficiently large $\beta$, the total-variation distance, defined as the supremum over events, is at most
\[
                    C_G\sqrt{\frac{k^4\log\beta}{M}} .                  \tag{1}
\]
In particular one may take $M=\lfloor\beta^{1/32}\rfloor$ on the November trajectory at any fixed physical rectangle of positive sides. This gives joint convergence for $k^4\log\beta=o(\beta^{1/32})$. A tree on a connected spatial patch of a time slice can be extended to a spanning tree of $D$ without changing its cycles. The estimate passes to that marginal. No smallness is asserted when the right side is order one or larger. The powers are conservative.

**Related work.** The weak-coupling comparison of partition functions with lattice Maxwell theory using gauge fixing and boxes follows [Chatterjee, Theorem 2.1 and §§9–10](https://arxiv.org/pdf/1602.01222) for $U(N)$. See also [Brennecke](https://arxiv.org/abs/2511.07297) for the Gaussian free energy. The argument below uses only finite boxes, keeping track of the error in relative entropy on patches. The projection inequality is Gaussian entropy subadditivity, related to [Carlen and Cordero-Erausquin](https://arxiv.org/abs/0710.0870). We include a proof. We make no priority claim.

## 1. Cost of opening the torus

In the rest of the proof constants can depend on $G$, the representation and the fixed dimension only. The case $k^4>M$ follows from TV at most one. Assume $k^4\le M$. Partition each periodic direction into intervals with numbers of vertices in $[M,2M]$, cutting the wrap also when there is a single interval. The Cartesian boxes $B$ have volumes $v_B\asymp M^4$. Write $V=\sum_B v_B$. There are $O(V/M)$ cut bonds and faces crossing cuts. Let $\mu$ be the full Wilson law and $\nu$ the product of the open Wilson laws and independent Haar on cut links. For their unnormalized integrals $Z$ and $\prod Z_B$ we prove
\[
  D(\mu\Vert\nu)\le \sum_B\log Z_B-\log Z
             \le C V\log\beta/M .                                      \tag{2}
\]
The first inequality follows from the nonnegative crossing cost. Restricting every torus link to a ball of radius $\beta^{-1/2}$ already gives $-\log Z\le C V\log\beta$. Jensen at the tilted law, or $D(\mu\Vert\mathrm{Haar})\ge0$, gives $\beta\,\mathbb E_\mu S\le-\log Z$. Translation invariance then gives $\mathbb E_\mu s_f\le C\log\beta/\beta$ for each orientation, even on unequal rectangles.

Gauge fix a spanning tree in each $B$. Haar integration on each tree produces a factor one, leaving product Haar on chords and on transformed cut links. Indeed, condition on the tree variables and apply the corresponding left and right translations to every other link. Gauge-invariant weights are unchanged. Use trees of diameter at most $C M$. One can use a tree of shortest paths for (2). We will also use other trees with this diameter.

Let $m_B$ be the number of chords and $H_B$ the scalar matrix of the quadratic form $\|d_1 u\|^2$ with $u$ zero on the tree. Thus $H_B$ is strictly positive by contractibility. Every chord cycle has length $O(M)$ and has a filling of area $O(M^2)$ counted with multiplicity. Reorder steps by coordinate by adjacent interchanges, then cancel opposite steps. Each interchange uses an internal square, since swapping distinct coordinate steps in a Cartesian box remains in the box. Consequently every coordinate of $u$ is bounded by $CM^2\max_f|(d_1 u)_f|$. It follows that
\[
                     c M^{-8}I\le H_B\le CI.                          \tag{3}
\]
The upper bound uses bounded incidence. The same word reordering multiplicatively expresses each tree-gauged chord as a product of $O(M^2)$ conjugates of plaquettes or their inverses. The chordal metric is bi-invariant.

Call $G_B$ the event that $\|1-U_f\|\le\beta^{-5/12}$ throughout $B$. Then
\[
 \mu(G_B^c)\le C M^4\beta^{-1/6}\log\beta ,\qquad
 \int_{G_B^c} e^{-\beta S_B}dU\le e^{-\beta^{1/6}/2}.                \tag{4}
\]
On $G_B$, all gauge-fixed chord logarithms $a$ are in a fixed chart with $\max|a|\le CM^2\beta^{-5/12}$. Write $u=\sqrt\beta\,a$. By the Taylor formula on a fixed neighborhood of the identity, in scaled Lebesgue coordinates relative to an orthonormal Lie basis the open integrand equals
\[
  \left(j_0\beta^{-h/2}\right)^{m_B}
      \exp\{-\tfrac12\|d_1 u\|^2+R_B(u)\}\,du,\qquad
  |R_B|\le C v_B (M^6\beta^{-1/4}+M^2\beta^{-5/12})\le C v_B/M .       \tag{5}
\]
Here $j_0>0$ is Haar density at zero. The plaquette remainder before multiplication by $\beta$ is at most a fixed constant times the cube of the largest of its four log norms, and the change in log Haar density is at most linear. Formula (5) also holds when every $|u_e|\le c_0\beta^{1/12}$ for a sufficiently small fixed $c_0>0$, since that event implies $G_B$.

Denote by $\gamma_B$ the normalized Gaussian in (5), by $J_B$ the full Gaussian integral with the displayed prefactor. A chord coordinate has variance at most $CM^4$. Indeed the Gaussian curvature is standard on the exact face space $S_B^{\rm ex}=\operatorname{im}d_1$, and a filling with $\ell^1$ norm $CM^2$ reads this coordinate. The same variance bound holds conditionally when some chords are set to zero in the Gaussian, by orthogonal projection. Thus the simultaneous cutoff $|u_e|\le c_0\beta^{1/12}$ has probability at least $1-CM^4 e^{-c\beta^{1/6}/M^4}\ge1/2$ for the Gaussian and any such restriction. The lower bound $J_B\ge e^{-C v_B\log\beta}$ from (3) makes the bad integral in (4) negligible. In particular
\[
 e^{-C v_B/M} J_B\le Z_B(G_B)\le Z_B\le e^{C v_B/M} J_B.             \tag{6}
\]

To lower bound the full integral in the same gauge, restrict all cut links to a ball of radius $\beta^{-1/2}$ and all non-tree links joining two boundary vertices of a box to $|u_e|\le1$. Tree links are already one. Every crossing face contains only these kinds of links, so its weighted action costs $O(1)$. There are $O(v_B/M)$ restricted chords per box. For the rest use the cutoff in (5). Split $u=u_I+u_{\partial}$ by unrestricted and restricted chord coordinates, extending each by zero. In the integral of the Gaussian over the symmetric boundary domain average $u_{\partial}$ and $-u_{\partial}$. The cross term produces a hyperbolic cosine at least one. The boundary Gaussian cost is bounded by $C v_B/M$, and ball volumes cost at most the same in negative log. The interior determinant is the principal minor $(H_B)_{II}$. The determinant ratio $\det H_B/\det (H_B)_{II}$ is the determinant of the boundary Schur complement, with eigenvalues in the bounds (3) by minimization. Thus the loss in the Gaussian integral relative to $J_B$ is at most $C v_B(1+\log M)/M$ in negative log, including the cutoff probability. The cut links cost $O(V\log\beta/M)$ in negative log. This proves (2).

## 2. An entropy bound on exact linear curvatures

Use entropy subadditivity against the product in (2), first discarding the cut links. For some box $B$ its actual marginal $\mu_B$ and open Wilson law $\nu_B$ satisfy
\[
                      D(\mu_B\Vert\nu_B)\le C v_B\log\beta/M .
\]
The probability of $G_B$ under $\mu_B$ is at least $1/2$ by (4) since $M^4\le\beta^{1/8}$. The chain rule on this binary event bounds the divergence of the two conditioned laws by twice the last display. Gauge fix and take chord logarithms, which cannot increase the divergence. On the support of the open conditioned density its log ratio to $\gamma_B$ has absolute value at most $C v_B/M$ by (5) and (6). Thus, writing $\rho$ for the law of $F=d_1u$ under the transformed $\mu_B(\cdot\mid G_B)$ and $\gamma$ for standard Gaussian on $S_B^{\rm ex}\otimes\mathbb R^h$, we obtain
\[
                   D(\rho\Vert\gamma)\le C v_B\log\beta/M.            \tag{7}
\]
Here $F$ is a linear coordinate on the gauge slice. It need not equal a logarithm of the group plaquette. The exact isomorphism from tree-zero potentials to exact curvatures sends $\gamma_B$ to $\gamma$.

We need many disjoint translates $D_i$ of $D$ on which this linear coordinate reads the desired chords. In each direction numbered from zero, keep every $(k+1)$st vertex plane as a corridor. Their union is connected and has a shortest-path tree rooted at the origin of diameter $O(M)$. From any corridor vertex keep one corridor coordinate while bringing the others to zero, then bring it to zero. In each full intervening cell use the prescribed translated tree and attach it by one edge to the corridors. Fill partial cells by shortest-path trees attached once in the same way. There are at least $c v_B/k^4$ full cells. This tree of $B$ still has diameter $O(M)$ since $k^4\le M$. Use it in (7), which is uniform over such trees.

Write $R_i$ for restriction from the exact space on $B$ to that on $D_i$, suppressing the identical color factors. The chord readings from $R_i F$ are exactly $u_e$ on the chords in $D_i$ by linear Stokes, since the local tree edges are zero. The gauge on $B$ and the intrinsic rooted gauge on $D_i$ differ on the latter's tree-fixed links by one simultaneous conjugation. Although this conjugating matrix can be random, both joint laws within one patch are invariant under constant conjugation, also after conditioning on $G_B$. This follows by conjugating all original links. Averaging any test function over constant conjugation therefore shows equality of the two laws. For joint readings in several patches we use one connected tree on a larger patch whenever relative color alignment matters.

## 3. A dimension-independent restriction estimate

Let $S_D^{\rm ex}$ denote the scalar exact space on a $k$-cube. Any $f\in S_D^{\rm ex}$ has an extension in the infinite exact space of norm at most $C\|f\|_2$ with $C$ independent of $k$. To see this, take the least-norm primitive $a$ with $d_1a=f$. It obeys $d_0^*a=0$, where $d_0$ is the vertex difference. The open product Hodge Laplacian on edges is $d_1^*d_1+d_0 d_0^*$. On the component in direction $j$ it is a sum of one-dimensional path Laplacians, $dd^*$ in direction $j$ and $d^*d$ elsewhere, with $d$ the difference on a path of $k$ vertices. Mixed terms cancel by commutation of differences in distinct directions. The edge factor has lowest eigenvalue $4\sin^2(\pi/(2k))$, by the sine eigenvectors on the $k-1$ edges. This proves $\|a\|_2\le C k\|f\|_2$.

Fold each infinite coordinate back into $[0,k-1]$ by successive reflections, retaining edge signs in the pullback. Pullback commutes with $d_1$ since each square maps to a square with its induced orientation. On a collar of width $2k$ all multiplicities are bounded by an absolute constant. Multiply the pulled-back primitive by a cutoff sampled at edge midpoints, one on $D$, zero outside the collar of width $k$ and Lipschitz with constant $C/k$. Take its curl. Subtracting the face-center cutoff times the unmodified curl on each face bounds the error in $\ell^2$ by $C\|a\|_2/k$, by bounded incidence. This yields the asserted extension, with finite support.

Restriction to $B$ of the extension furnishes the same bound for a right inverse of $R_i$. By duality both the open and infinite compressed covariances on $S_{D_i}^{\rm ex}$ satisfy
\[
 c I\preceq \Sigma_i=R_i R_i^*\preceq I,\qquad
 c I\preceq \Sigma_i^\infty=\operatorname{res}_{D_i}P
                       \operatorname{res}_{D_i}^*\preceq I .           \tag{8}
\]
Here $\operatorname{res}$ on the full face array has adjoint extension by zero. For example pairing a test vector with its extension gives $\|R_i^* f\|\ge \|f\|/C$. The same argument applies to restrictions of the closed infinite exact space. All restrictions lie in the exact spaces since those spaces are finite-dimensional on finite boxes.

## 4. Entropy per patch and the infinite comparison

Whiten the restrictions by $W_i=\Sigma_i^{-1/2}R_i$. They are coisometries, and by (8) and disjointness of the face sets, $\sum_i W_i^* W_i\preceq C I$. Consequently
\[
 \sum_i D((R_i)_*\rho\Vert N(0,\Sigma_i))\le C D(\rho\Vert\gamma).     \tag{9}
\]
For completeness, interpolate $X\sim\rho$ by $X_s=e^{-s}X+\sqrt{1-e^{-2s}}Z$ with independent standard Gaussian $Z$. Projection by any $W_i$ commutes with this flow. In orthogonal coordinates beginning with the rows of $W_i$, differentiating the marginal density relative to standard Gaussian shows that its relative score is the conditional expectation of $W_i$ applied to the full relative score, given $W_iX_s$. Jensen and the operator sum bound give the corresponding sum inequality for relative Fisher informations. For $s>0$ the density solves the Ornstein–Uhlenbeck equation, so Gaussian integration by parts gives the entropy derivative equal to minus that information. The original law has bounded support for each finite box on $G_B$, hence the Gaussian convolution justifies the differentiations and integrations by parts away from $s=0$. At infinity the entropy goes to zero by convexity applied to the Gaussian mixture conditional on $X$. At zero use lower semicontinuity of entropy and contraction under the flow. Integration and invariance under invertible whitening give (9).

Let $P_B$ denote the orthogonal projection onto $S_B^{\rm ex}$ on the full face array of $B$. The operator $\operatorname{res}_B P\operatorname{res}_B^*$ is a positive contraction with range in $S_B^{\rm ex}$. Therefore its difference from $P_B$, taken as $P_B-\operatorname{res}_B P\operatorname{res}_B^*$, is positive semidefinite. Its trace is only of boundary order. In Fourier variables $d_1$ is exterior multiplication by $(e^{ip_j}-1)_{j=1}^4$ with rank three almost everywhere. All six face orientations have the same infinite diagonal by symmetry, so each contributes $1/2$. For sides $n_j$ of $B$ the trace per color is exactly
\[
 m_B-\tfrac12\#\mathrm{faces}(B)
  =1+\tfrac12\sum_j v_B/n_j-\tfrac12\sum_{j<l}v_B/(n_j n_l)
  =O(v_B/M).
\]
Disjointness bounds the sum of the nonnegative traces $\operatorname{tr}(\Sigma_i-\Sigma_i^\infty)$ by this trace times the number of colors. The Gaussian entropy formula and (8) now give
\[
 \sum_i D(N(0,\Sigma_i)\Vert N(0,\Sigma_i^\infty))\le C v_B/M .       \tag{10}
\]
Indeed each whitened eigenvalue $\lambda$ is at least one, so $\lambda-1-\log\lambda\le\lambda-1$.

Choose a single patch on which the sum of the two costs in (9) and (10) is at most $C k^4\log\beta/M$, using (7) and the number of patches. Apply Pinsker's inequality twice and take chord readings. The conjugation argument in §2 identifies these with the conditioned local logs. Removing the conditioning costs at most $C M^4\beta^{-1/6}\log\beta\le C\sqrt{\log\beta/M}$ in TV by the chosen range of $M$. Translation invariance of the unconditioned law moves the patch to the desired position. This proves (1). One can retain all individual off-chart group values with a separate tag, because on $G_B$ every selected chord is in the chart. This injective convention is useful for conditioning on a set of links.

## Scope and tests

- No estimate on a sum over physical-size distances follows from (1). For $\beta$ of logarithmic order in the inverse lattice spacing, even the largest patch justified here has vanishing physical side.
- The [independent entropy derivation](../reviews/maxwell-entropy.md) gives a periodic $U(1)$ control. In the small-angle sector the Bianchi identity and zero periods select the exact periodic Gaussian up to a vanishing error at its stated box scale. A common unit-norm average over $(k-1)^4$ face basepoints then has variance $(1-(k-1)^4/M^4)/2$ per orientation, against $1/2$ in infinite volume. If $k/M$ stays positive, the missing constant mode is detectable. The unrestricted claim of convergence for every $k\le M/4$ would be false. This control does not decide the best scale for simple groups.
- A [separate fixed-patch argument](../reviews/maxwell-local.md) investigates the pressure and the harmonic part by a different route. Its warning about unaligned roots matters even for finitely many separated measurements. The present proof uses a single common tree for the whole vector. The stronger size and exponent ranges in this draft should be judged by (2)–(10), independently of any qualitative result.
