# Removing coherent curvature by a comparison of local entropies

**Analytic theorem, independently reviewed.** Use the compact simply connected group, representation, Wilson action, arbitrary tangential boundary and open box $B_n$ from the [moment theorem](wilson-moments.md). Let $a=\beta^{1/4}$ in lattice sites. The question here is whether data at distance $n\gg a$ can sustain a coherent bias in the interior plaquette fluctuations, whose natural size is $a^{-2}$. The proof works on mesoscopic boxes directly. There is no translation averaging of the law and no gauge fixing at the outer boundary.

Let $m=\lfloor\beta^{1/1000}\rfloor$, $\gamma=m^{-1/2}$, $C_x=x+\{0,\ldots,m-1\}^4$ and write $\omega_m$ for the **open**, free-boundary Wilson probability on its internal links at the same $\beta$. Denote the given law by $\mu$. With relative entropy in nats define
\[
 d(x)=m^{-4}D(\mu_{C_x}\Vert\omega_m),\qquad
 D_*(r)=\beta^{-1}\sum_{x\in B_r}d(x),\qquad
 T=\left\lfloor\min\{n/16,a\gamma^{-1/8}\}\right\rfloor .
\]
Use only $x$ for which all block links are interior. If $n\ge 32a$ and $\beta$ is sufficiently large, then with constants independent of $n,\beta$ and all boundary links,
\[
         D_*(r)\le C(r/T)^\sigma,\qquad
       \beta^{1/5}\le r\le T,\qquad 0<\sigma<1 .                     \tag{1}
\]
In particular $D_*(\lfloor A a\rfloor)\to0$ for each fixed $A>0$ when $\beta\to\infty$ and $n/a\to\infty$, at any relative speed. This is a bound on an **average of local entropies**, so its application to a specified central face needs another step.

Here and throughout, constants implicit in inequalities and the threshold for $\beta$ may depend on the representation. Integer roundings cost numerical factors. The exponent $1/1000$ is for crude polynomial estimates. It is not intended as an optimized comparison range.

## 1. One free block

Choose a spanning tree of $C_x$ containing a spanning tree of the boundary. The boundary complex is connected. Gauging along the tree from one root leaves product Haar on the chord variables for the Haar reference. In real tree coordinates set tree edges to zero and put $\mathcal Q(A)=\frac12\sum_f |(d_1 A)_f|^2$ over the internal unit faces. Use the inner product from the representation, let $q$ be the number of chords and $g$ the dimension of the group. Define
\[
 J_m=(j(0)\beta^{-g/2})^q \int_{\mathbb R^{gq}} e^{-\mathcal Q(A)}\,dA ,
\]
with $j$ the Haar density in exponential coordinates. We will use
\[
            \left|\log Z^{\rm open}_m-\log J_m\right|\le 1 .          \tag{2}
\]
The following details also give an exponential-moment comparison for observables below.

Each tree cycle is a path of at most $C m^4$ edges. Contract it to a point by sliding one coordinate at a time to a fixed coordinate value. Each stage inserts at most $C m^5$ unit squares counted with multiplicity. The product inequality bounds any tree-gauged link chord by $C m^5$ times the largest face chord. It also bounds it by $C m^5$ times the square root of twice the total action. The linear version holds for the norm of a linear chord in terms of the curls. The precision of $\mathcal Q$ is positive definite by contractibility and the tree, its top eigenvalue is bounded by incidence, and the norm of its inverse is at most $C m^{14}$ by summing this last linear bound over $q\le C m^4$ chords. Thus $|\log J_m|\le C m^4\log\beta$.

On the event that all face chords are at most $\beta^{-2/5}$ the chord variables have unique small exponential coordinates $A_e/\sqrt\beta$ with $|A_e|\le C m^5\beta^{1/10}$. In these coordinates
\[
 \left|\beta E-\mathcal Q(A)\right|\le C m^{19}\beta^{-1/5},
 \qquad \left|\sum_e\log(j(A_e/\sqrt\beta)/j(0))\right|
                     \le C m^9\beta^{-2/5}.
\]
Indeed expand the face price to second order with cubic remainder and use the chart derivative bound for Haar. Off this event the integral with weight $e^{-\beta E/2}$ is at most $\exp(-\beta^{1/5}/4)$. For the Gaussian lower estimate restrict $|A_e|\le m^{10}$, which is inside the event for large $\beta$. The discarded Gaussian probability is at most $C m^4 e^{-c m^6}$ by the covariance bound, also when any subset of chords is pinned to zero. These facts prove (2).

For each fixed pair of side lengths $1\le u,v\le m/2$ and one plane orientation let $\mathcal R$ consist of all such positive rectangles inside the block. Then
\[
       \log\mathbb E_{\omega_m}\exp\!\left(\frac{c\beta}{m^4}
                      \sum_{P\in\mathcal R} r(U_P)^2\right)\le C m^2 . \tag{3}
\]
A unit face occurs in at most $m^2$ of these rectangles, each having area at most $m^2$. Consequently the exponent costs at most $\beta E/2$ for small $c$ by tiling, which handles the discarded event. On the good event the scaled matrix differences $\sqrt\beta(U_P-I)$ differ from the linear sums of curls by at most $C m^{12}\beta^{-3/10}$ per rectangle. This follows by the product expansion along the perimeter of length at most $4m$ in tree gauge. The exponent incurred by these squared errors, after doubling the linear contribution, is $o(1)$. Gaussian curls have covariance the orthogonal projection onto exact curls in each color. The operator taking the sums of curls has squared norm at most $m^4$ by incidence and squared Hilbert–Schmidt norm at most $C m^6$. After division by $m^4$ the nonnegative quadratic form in standard normals has bounded norm and trace at most $C m^2$. Taking $c$ small and multiplying the one-dimensional Gaussian integrals proves (3) by (2).

One further test will be useful. Let $\widetilde F$ denote the projected plaquette curvature in the block tree frame, transported from its base to the root. For any subset of the internal face bases in one orientation,
\[
       \log \mathbb E_{\omega_m}\exp\!\left(
             \frac{c\beta}{m^4}\left|\sum_{x\ {\rm in\ subset}}
                              \widetilde F_{ij}(x)\right|^2\right)\le C. \tag{4}
\]
The bad-event bound follows by Cauchy–Schwarz. In the chart the scaled additive error per term is at most $C m^{10}\beta^{-3/10}$. After squaring the sum and dividing by $m^4$ the error cost is $o(1)$. The normalized Gaussian linear sum has covariance bounded by identity. This proves (4). All the tests are gauge invariant after taking the displayed norms.

## 2. Retaining the bulk partition function around a filling

Let $Q$ be an integer cube of side comparable to $r$, with $r\ge\beta^{1/5}$, in the central half of $B_n$. Take the blocks $C_x$ strictly inside $Q$ with $x$ in one prescribed residue class modulo $m$ in each coordinate. These are disjoint vertex sets. Write $b$ for their count, $V=|Q|$ for vertex count, $a_Q$ for the minimum at the given tangential boundary. We first show, pointwise in those boundary links,
\[
 \log Z_Q\ge b\log Z^{\rm open}_m-\beta a_Q
    -C\left(\frac{\log\beta}{m}V+m^{27}\sqrt{V a_Q}
                                      +\frac{m^{35}}{\sqrt\beta}V\right). \tag{5}
\]
Here $Z_Q$ includes all costs in the closed box and integrates just its free links. In particular we must pay the interior curvature of the reference filling without losing a constant per site of thermal entropy.

Take a minimizing field $\bar U$, tree-gauged within every block. These gauges are allowed because the vertices are strictly interior. By product Haar invariance we can integrate with all these tree edges set to identity. One can condition on all tree coordinates and perform their uniquely specified root-fixed gauge changes on the remaining integration variables. In the resulting coordinates perturb every block chord by $U_e=\exp(A_e/\sqrt\beta)\bar U_e$. In each block use the following independent integrations.

* Pin the boundary chords to zero in $\mathcal Q$ and integrate the other $A_e$ with density proportional to $e^{-\mathcal Q(A^{\rm int})}$, truncated at $|A_e|\le m^{10}$. Here $A^{\rm int}$ includes only the unpinned entries and is zero elsewhere. The resulting law is symmetric. Its untruncated Gaussian integral differs from the full one by a factor whose logarithm is bounded by $C m^3\log m$. Indeed the Schur complement at the $O(m^3)$ boundary coordinates has eigenvalues between $c m^{-14}$ and $C$ by §1. Truncation costs at most a further constant in the logarithm.
* Integrate the boundary chords over independent Euclidean balls $|A_e|\le\beta^{-1/2}$ with uniform density. Use Haar balls of radius $\beta^{-1}$ about $\bar U_e$ on all free links outside the internal link sets of the blocks. There are $O(V/m)$ of these remaining links since $r\ge m^2$. The boundary chord integrals lose at most $C m^3\log\beta$ per block **in addition** to the common chart factor in $J_m$. The remaining link integrals lose at most $C(V/m)\log\beta$ in total. The logarithmic variation of the Haar factors on the chords costs at most $C V m^{10}/\sqrt\beta$.

To see the energy cost, write $U$ for this random competitor in fixed tree frames. For a face completely inside a block, expand its price along the simultaneous exponential paths. The linear term has expectation zero. In the scaled action $\beta E$ the quadratic term at identity background is $\frac12|(d_1 A)_f|^2$. Replacing it by the one at $\bar U$ costs at most $C m^{20}\sum_{e\subset f} r(\bar U_e)$ by differentiating the finite matrix product. The sum of these chord factors over the internal faces is at most $C m^7\sqrt{V a_Q}$. For this last bound use the contraction of the tree loops on each block from §1, then Cauchy–Schwarz over blocks with at most $C m^4$ links apiece. Replacing $A$ in the identity quadratic by $A^{\rm int}$ costs $C m^{10}/\sqrt\beta$ per face, and the cubic remainder costs $C m^{30}/\sqrt\beta$ per face. Every face outside the internal face sets uses only cut links, fixed links and links lying in block boundaries. The perturbation on each such link is at most $C/\beta$. Bounded first derivative suffices on these $O(V/m)$ faces. Hence the expected difference
\[
       \mathbb E\left[\beta E(U)-\beta a_Q-\sum_{\rm blocks}
                 \mathcal Q(A^{\rm int})\right]
\]
is at most the error in (5). In the restricted integral, extract the pinned Gaussian normalizers and use Jensen on the exponent left after adding back $\sum\mathcal Q(A^{\rm int})$. This proves (5) by (2). This procedure uses a boundary tree so no large interior fluctuation is used on a cut face.

For the conditional Wilson law on $Q$, compare its density to the product of the $b$ open probabilities and Haar on the remaining free links. The relative entropy is exactly
\[
       b\log Z^{\rm open}_m-\log Z_Q
            -\beta\mathbb E\!\left[E(Q)-\sum_{\rm blocks}E(C_x)
                                       \mid\text{exterior}\right].
\]
The last term is nonpositive. By superadditivity relative to products and convexity after averaging over the exterior, the sum of the $b$ individual unconditional relative entropies is bounded by the expectation of this display. The [moment bound](wilson-moments.md) implies $\mathbb E a_Q\le\mathbb E E(Q)\le C V/\beta$ since the faces are in the central half and $n\ge32a$. Thus the error in (5) has expectation at most $C\gamma V$.

Average the inequalities over the $m^4$ residues. For every fixed $Q$ containing $B_{r+2m}$ and of side comparable to $r$ in the above range, this yields
\[
                   D_*(r)\le\mathbb E a_Q+C\gamma r^4/\beta .         \tag{6}
\]
We can average (6) over any field-independent selection of such cubes. One cannot use (6) conditionally on the event that a given box has unusually cheap boundary data.

## 3. Reading the boundary cost from the same entropy

Take $\beta^{1/5}\le r\le 2T$ and integers $4m\le w\le r$. As in the [geometric comparison](wilson-filling.md#3-averaging-the-skeleton-and-iterating), take side $2(r+2m)+w$ with the four lower coordinates independently uniform from $-r-2m-w$ to $-r-2m$. All boxes contain $B_{r+2m}$. Their boundaries are outside the interior of this latter cube, and the sampled boxes are in the central half of $B_n$. The full sum in (9) below may use origins out to $8T$, so their blocks can reach $8T+m-1<3n/4$, still strictly interior. Put
\[
            H=(r/w)^4\left[D_*(r+3w)-D_*(r)
                                         +\gamma r^4/\beta\right].
\]
We show
\[
       D_*(r)\le C\gamma r^4/\beta+C\min\{H,H^{3/4}\}.                \tag{7}
\]
Here the factor $(r/w)^4$ deliberately uses a crude translation bound. Its fourth power costs only a linear function of the scale index after taking logarithms.

In the dyadic comparison each pitch $h$ contributes $S_h$, the action sum of at most $C(r/h)^3$ rectangles in the original boundary after the padding map. Each has side lengths at most $h$. With both the field and the box translation averaged,
\[
        \mathbb E S_h\le C\min\{(r/h)^3,(h/r)H\}
                                  \qquad (h\ge m).                   \tag{8}
\]
The first estimate is boundedness. For the second, one boundary rectangle has fixed dimensions and fixed displacement from the lower corner, independent of the random translation. Tile it by at most $C(h/m)^2$ rectangles of side lengths at most $m/2$ each, using the same relative cuts at every offset. Ignore degenerate tiles. The squared chord is at most this number times the sum of the squared tile chords, using the noncommutative product bound. We claim for each such tile, with its particular fixed lengths $u,v$,
\[
     \mathbb E r(U_{\rm tile})^2
       \le C (m/w)^4\left[D_*(r+3w)-D_*(r)+m^{-2}r^4/\beta\right].   \tag{9}
\]
Indeed sum (3) via the entropy inequality over all blocks $C_x$ with $x$ in $B_{r+3w}\setminus B_r$. The sum of the expectations of the squared rectangle chords (including multiplicity in the blocks) is at most
\[
             C m^4\beta^{-1}
                 \sum_x\big(m^4 d(x)+ m^2\big).
\]
Every possible tile position lies in at least $c m^4$ such blocks. For example shift its lower corner back by zero to $\lfloor m/4\rfloor$ in each coordinate to choose the block origin. The $2m$ margin in the inner radius ensures the annular restriction even on lower faces. Each position has probability at most $w^{-4}$ under translation. This gives (9). Multiplying by the square of the number of tiles and by the number of rectangles proves (8).

For $h<m$ the [single-face moments](wilson-moments.md) and direct tiling give $\mathbb E S_h\le C (r/h)^3 h^4/\beta$. Summing costs at most $C(m/r)r^4/\beta\le C\gamma r^4/\beta$. Summing (8) on the other pitches costs $C\min(H,H^{3/4})$ by splitting at $h/r=H^{-1/4}$ when $H\ge1$. The [deterministic filling on each box](wilson-filling.md) has action at most $C\sum_h S_h$. Thus the averaged minimum in (6) satisfies the required bound. This proves (7). The input distribution can depend on all the boundary values. The translation used in this estimate is an independent averaging of inequalities, not a symmetry assumption.

## 4. Iteration

First $D_*(T)\le C$. To see this take $r_j=2T-\lfloor T/2^j\rfloor$ starting at $T$. Stop just before the next difference would be smaller than $24m$. For every completed step take $w_j=\lfloor(r_{j+1}-r_j)/3\rfloor$. Thus $4m\le w_j\le r_j$ and $r_j/w_j\le C 2^j$. Since $\gamma(2T)^4/\beta\le16\sqrt\gamma$, (7) gives
\[
       \log(1+D_*(r_j))\le C(1+j)+\tfrac34\log(1+D_*(r_{j+1})).
\]
The last logarithm is $O(\log\beta)$ by a crude bound. For example a block marginal has density relative to product Haar at most $e^{C\beta m^4}$ by bounded incidence applied conditionally on all other links, while the open reference density is at least $e^{-C\beta m^4}$. This gives $d(x)\le C\beta$. There are $\log_2(T/m)+O(1)$ completed steps, so the terminal contribution vanishes uniformly since $T\ge c\beta^{1/4}$. Sum the weighted series.

Finally use $w=r$ in (7) for $4r\le T$, and the linear side of the minimum. Move $C D_*(r)$ to the left to obtain
\[
                 D_*(r)\le q D_*(4r)+C\gamma r^4/\beta,\quad q<1 .
\]
Increase $q$ if necessary so $1/4<q<1$. Iterating up to $T$ gives (1) with $\sigma=-\log q/\log4$, since $\gamma T^4/\beta\le1$ and the accumulated error is bounded by a constant times $(r/T)^\sigma$. This completes the comparison.

**Dependencies and scope.** The proof builds on the [open block comparison](maxwell-scale.md#2-a-lower-bound-with-the-exact-number-of-cut-links) and the axial free-energy method of [Chatterjee, §§9–10](https://arxiv.org/pdf/1602.01222v6). The new use of the minimum in (5) retains the thermal volume normalization while the large boundary squares in (8) charge entropy in an annulus. It uses the simply connected filling theorem and the uniform bare moments. No phase, retained action, correlation rate in physical units or claim of priority is involved.

**Checks.** The [independent audit](../reviews/wilson-interior-entropy-audit.md) records the proof hash before the outer-endpoint clarification. A [separate calculation](../reviews/wilson-entropy-interior.md) treats a range of observation block sizes. The [pointwise application](wilson-centered.md) uses (1) and (4) above.
