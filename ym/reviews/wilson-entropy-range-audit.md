# Audit of the Wilson entropy range and the open boundary

**Adversarial reviewer, GPT-6.3 Astra, 16 December 2026.** I read the completed [interior entropy report](wilson-entropy-interior.md), SHA-256 `d998db97e3279ae367d6a4e09d5fba82816fe0f957c75fb304438c06b414a24a`, in the checkout at `f166708e3733efa2b56e39a4b32bf1ab41c602ae`. Numbers in parentheses without a letter refer to that report. I take the [moment bound](../proofs/wilson-moments.md) and [dyadic filling bound](../proofs/wilson-filling.md) as inputs, with SHA-256 `be92e55316ad9427f0ba321074de09cfecb22a09457baa2210a7d6b38a0e5d16` and `59017b98d7a688d146ea1615a27a0ccdbed3aee1c50b31cb65568459160136b9` respectively. I checked their statements and application here.

**Disposition.** I find no blocking defect in (1)–(15), including the endpoint $m=\lfloor\beta^{1/4}\rfloor$ and the slow-collar lower example. The rate has **two** parameters. The reported extraction permits the boundary to depend on the block size. Sections 4–6 below are additional analytic arguments for separate scrutiny. I obtain an extension to any $m\to\infty$ through that endpoint, one adverse boundary working for the entire reported range, and distinct total variation conclusions. A fixed bulk reading tends to the centered Maxwell law, including at the middle of the open reference as $m$ grows. The full growing block at a specified position has TV distance **tending to one** from the open reference. Even a single corner plaquette distinguishes the laws.

## 1. Scope and quantifiers

Use a fixed compact simply connected simple group in a fixed faithful unitary representation of dimension $d$, $g=\dim G$, real normalized Hilbert–Schmidt inner product, $r(U)=|I-U|$, $s=r^2/2$. Count each positive link and $ij$ plaquette, $i<j$, once, with inverses on reversal. Work on the unit lattice in $B_n=[-n,n]^4$ with every tangential boundary link prescribed, all other links weighted by $\exp(-\beta E)$ relative to product probability Haar, $E=\sum_p s(U_p)$ including fixed faces. No sector restriction. Write $T=\beta^{1/4}$, $Q_{x,m}=x+\{0,\ldots,m-1\}^4$, $\nu_m$ the Wilson law with all links free and only internal faces in this cube, and
\[
 d_m(x)=m^{-4} D(\mu_{Q_{x,m}}\Vert\nu_m),\qquad
 F_m(R)=\beta^{-1}\sum_{x\in B_R}d_m(x).
\]
All links of an observed cube are read. For fixed $A>0$ the number of starts in $B_{\lfloor AT\rfloor}$ divided by $\beta$ tends to $(2A)^4$. At $A=0$ this is a single term divided by $\beta$, with no comparable lower conclusion.

There are group-dependent $\theta>0$ and, for fixed $A$, thresholds and constants such that for **each** sufficiently large $\beta$, every $n\ge C_A T$, every boundary and every integer $\lceil\log^2\beta\rceil\le m\le T$,
\[
 F_m(\lfloor AT\rfloor)\le C_A[(T/n)^\theta+(\log\beta/k)^{\theta/4}],
 \qquad k=m\ \text{if }m\le\beta^{1/32},\quad
 k=\lfloor\beta^{1/64}\rfloor\ \text{otherwise}.
\]
Thus one can take a supremum over the boundary, $m$ and $n\ge L(\beta)T$ for **any** $L(\beta)\to\infty$, then let $\beta\to\infty$. For $m=\lfloor\beta^a\rfloor$, $0<a\le1/4$ fixed, the second error is $O(\beta^{-p})$ for every $p<\theta b/4$, where $b=a$ for $a\le1/32$ and $b=1/64$ otherwise. A power for the sum follows if the collar ratio also grows at least as a positive power. No power of $\beta$ alone works uniformly under mere divergence of that ratio. Taking $a$ arbitrarily close to zero with $\beta$ is a different assertion.

## 2. Upper bound under hostile boundary data

**Gaussian estimate and the background.** A diameter-$O(k)$ tree exists by ordered coordinate paths. In tree gauge each chord is a loop filled by $O(k^2)$ faces with multiplicity, also for the linear map. This implies $\|H^{-1}\|\le Ck^8$ and diagonal variances at most $Ck^4$ for the unit Gaussian, since the curl covariance is a projection. Pinning coordinates to zero decreases covariance on the others. All the following errors are uniform for $k\le\beta^{1/32}$.

* The high-plaquette integral even with half the action retained costs at most $e^{-\beta^{1/6}/4}$. In the log normalization its competitor costs $O(k^4\log\beta)=o(\beta^{1/6})$. On the complementary chart the scaled Taylor error per face is $Ck^6\beta^{-1/4}\le C/k$. The Haar log error per variable is bounded by $C k^2\beta^{-5/12}$. A scaled cutoff $c\beta^{1/12}$ in each chord loses Gaussian mass at most $C k^4 e^{-c'\beta^{1/6}/k^4}=o(1)$ and places the whole small box in this chart for small fixed $c$. This proves the needed two-sided (3).
* Gauge fixing the disjoint trees uses only strictly interior vertices, translating the joining links as well. The background can be put in this gauge separately. Perturbing on the left about this background preserves the exponential-coordinate Haar factor. The Schur complement on the $O(k^3)$ boundary variables has eigenvalues at least $ck^{-8}$ by minimizing the full quadratic form with these variables fixed. Thus the **lower** volume bound loses at most $C k^3\log k$ in the log when replacing them by unit balls. A boundary edge in the tree stays at its gauged value.
* Symmetry kills the linear term even at a nonstationary background. The expected Hessian error per box is $C k^4 k^2\sqrt{E_D(V)} k^4$. Absorption costs $C\beta E_D(V)+Ck^{20}/\beta$. The cubic error is $C k^{10}/\sqrt\beta$. Both remainders are $O(k^3)$. Independence and centering remove the mixed term of the identity quadratic. The pinned quadratic cancels the density used in Jensen's lower bound. Any internal link touching a face that leaves the box is tangential to its boundary. Thus only bounded scaled increments enter such faces and their expected excess is $O(1)$ per face. No smallness of the background on crossing faces is needed. This proves (5), with the constant in front of $\beta E_P(V)$ allowed to exceed one.

**Packing and relative entropy.** For fixed residues of $m$-starts, all complete selected boxes are disjoint in vertices. Cutting their intervals and the end intervals into $k$-runs leaves $O(L^4 k/m+L^3 k)$ vertices if $m>k$. In this case $m\ge k^2$. For $m=k$ only the end loss occurs. Inter-box links cost another $O(L^4/k)$ and $L\ge k^2$ suffices. For the product reference $\rho$ of selected open $m$-boxes, the other packed $k$-boxes and leftover Haar, the exact formula is
\[
 D(\pi\Vert\rho)=\sum_{D\text{ of }\rho}\log Z_D-\log Z_P
       -\beta\,\mathbb E_\pi(E_P-\textstyle\sum_{D\text{ of }\rho} E_D).
\]
The last term is nonpositive, including any fixed faces. Dropping further faces gives $\log Z_m\le\sum_{D\subset Q_m}\log Z_k$ on a refinement with Haar on unused links. The relative entropy chain rule against a product bounds the marginal sum from above by the joint divergence. Averaging $m^4$ residues gives precisely $m^{-4}$ per marginal. The external conditional is exact because no free link of $P$ touches an outside face. Convexity in the first law allows averaging **after** applying the deterministic bound, with the minimum taken at each inherited boundary. These signs give (2). Nothing identifies a product of the true marginals with the joint law.

**Loop multiplicities and translation.** For $Y$ in (6) before taking expectation, unit tiling and the two incidence counts give $Y\le\beta E_D$. On the good chart the loop remainder before squaring is $O(\ell^2 k^4\beta^{-5/6})$. Multiplication by $\beta/\ell^4$ after squaring gives $O(k^8\beta^{-2/3})$ per loop. The normalized planar summation has row and column sums at most one, with trace of the Gaussian output covariance at most $g k^4/\ell^2$. The exponential moment of the **sum** at a small fixed tilt costs $C k^4(\ell^{-2}+k^{-1})$ in log, including the chart normalization. Applying $t\mathbb E_{P'}Y\le D(P'\Vert\nu_k)+\log\mathbb E_{\nu_k} e^{tY}$ and counting $(k-\ell)^2k^2$ containing boxes proves (7).

For the dyadic side $8R$ no padding is needed. Every possible subtile start has a normal coordinate of absolute value at least $3R$. Enlargement by $k$ stays in $B_{8R}\setminus B_R$, and all its tested boxes fit strictly inside $B_n$. A fixed subtile has point probabilities at most $(2R+1)^{-4}$. At $h\ge\ell$, the tiling count and the Cauchy–Schwarz loss each give $(h/\ell)^2$. Multiplying by $(R/h)^3R^{-4}\ell^4$ gives $h/R$. At $h<\ell$ each involved elementary face has a radius-$\lceil T\rceil$ subbox available. The sum costs $C R^3 k/\beta\le C (\log\beta/k)R^4/\beta$. The elementary cap and the $h/R$ bound cross at $h/R=X_R^{-1/4}$, giving the stated two geometric sums. This proves (8)–(9) with exactly the annular subtraction on **starts**, independent of boundary symmetry.

**Iteration.** With $e_j=\epsilon R_j^4/\beta$, $f_j=F_k(R_j)$, apply the recurrence only at $j<J$. The terminal estimate uses (2) with the actual field as competitor in $B_{3R_J}$ and the second moments, so $\log(1+f_J)\le C_A(1+J)$ even for extremely slow $n/T$. The sublinear inequality gives $\log(1+f_i)\le C+C_A(3/4)^{J-i}(1+J)$ for $i=\lfloor J/2\rfloor$. The linear inequality is $(1+C)f_j\le C f_{j+1}+C'e_j$ after enlarging constants. For $1/2\le q<1$ as in (10), $\sum_{1\le j<i}q^{j-1} e_j\le C q^{i-1}e_i$. The $m$-test at zero index needs only $f_1$ and $e_0$. This yields $C_A q^{J/2}$ and (1) with $\theta=-\log q/(2\log 8)$. The ceiling on $R_0$ and integer floors cost fixed factors. One can ensure $J\ge2$ by enlarging the two thresholds in §1. The proof never requires $\beta$ large in terms of $n$.

## 3. Lower example and possible failures

For $n=\lceil T\log\log\beta\rceil$, $N=\lceil D n\rceil$, the report's commuting field has full $12$-plane perimeter $\exp X$ with chord $\rho>0$ and $E(V)=O(1)$. Every perimeter edge is fixed. Summing over planes with the two transverse coordinates in $[-N/2,N/2]$ gives $\gtrsim N^2$ copies. The estimate (2) over all strict $k$-boxes gives (11). The error is $O_D(\epsilon(\log\log\beta)^4)=o(1)$ **uniformly** in the allowed $m$. Also $\beta\mathbb E E\le-\log Z$ by positivity of divergence to Haar. Formula (5) gives $\mathbb E E\le C(1+N^4\log\beta/\beta)$. In fact the two-temperature bound in the moment proof would remove this log.

For $H=B_{N-2k}$ the farthest enlarged box reaches at most $N-1$, so (7) applies. This gives (12) since $N^4/(k\beta)=o(1)$. On each plane the complete $\ell$-squares of a randomly shifted grid form a rectangle, and the complement is tiled by units in strips of width $O(k)$. Cancellation after transporting the faces to a common base proves the perimeter inequality for this nonabelian tiling. Each full tile has selection probability at most $\ell^{-2}$. The unit error in (13), divided by $N^2$, is bounded by
\[
 C\sqrt{(k/N)(1+N^4\log\beta/\beta)}=o(1).
\]
This uses the **total** energy, including the outer strips. The large tiles in a fractional outer collar cost $C\sqrt\alpha N^2$ by Cauchy–Schwarz and (12). A second Cauchy–Schwarz after removing the collar forces the lower squared sum on the interior. The enlargement by $k$ now fits inside $B_{\lfloor(1-\alpha/2)N\rfloor}$ and (7) gives (14).

For the transfer in (15), writing $\tau$ for the $k$-product with leftover Haar,
\[
 D(P'\Vert\nu_m)-D(P'\Vert\tau)
 =\beta\mathbb E_{P'}(E_m-\textstyle\sum_D E_D)+\log Z_m-\sum_D\log Z_k .
\]
Here the omitted-action sign is **positive**. The lower bound on $\log Z_m$ uses the open version of (5) with identity background. The residue average divides individual divergences by $k^4$, giving the sum of $d_k$ on the right of (15). There are $(m-k+1)^4\gtrsim m^4$ containing starts for $m>k$ in the reported range. The extra collar suffices since $m/N\to0$ uniformly. The error after summing is $O(\epsilon N^4/\beta)=o(1)$. The $m=k$ case needs no transfer.

The constants can be chosen in the correct order. Bound (11) by a fixed constant once its second term is at most one. Choose $\alpha$ using that constant, then $D>16/\alpha$, then $\beta$ sufficiently large for this fixed $D$ and $A$. The cover needs only $C_A(N/T)^4$ windows, overlap allowed by nonnegativity. Select a window from **unconditional** divergences. Conditioning the concentric $n$-box exterior increases the expected sum by convexity. A deterministic boundary achieves at least that value, giving $c_A(T/n)^4$. This is an existence proof for the recentered boundary. It imposes no flux at the center of a prescribed homogeneous box and gives no matching upper exponent.

## 4. Additional transfer with no $\log\beta$ in the surface error

For any law $P'$ on an open $M$-vertex cube, let $d_k$ use its marginals. For $2\le k\le\min(M,\beta^{1/32})$ I obtain
\[
 \sum_{y:\ Q_{y,k}\subset Q_M} d_k(y)
 \le D(P'\Vert\nu_M)+C M^4\frac{1+\log k}{k}.                      \tag{A}
\]
The numerator counts **all** internal positions. One must account for the cut links on both sides of the density ratio.

Fix the $k$-residues and partition into Cartesian products of runs, keeping all clipped pieces at both ends as separate open rectangles. Write $a$ for the number of pieces, $b$ for the number of cut links, $s$ for the number of adjacent piece pairs and $u=b-a+1$. We have $a\le C(M/k)^4$ and $b\le CM^4/k$. The piece adjacency graph is itself a rectangular grid.

*Lower partition estimate.* Fix an internal tree of diameter $O(k)$ in each piece and $a-1$ connecting links giving a spanning tree on the whole cube. There remain $u$ free cut links. With identity background the argument of (5) gives
\[
 Z_M\ge (\beta^{-g/2})^u \prod_D Z_D\,
       \exp[-C(b+a k^3(1+\log k))].
\]
Indeed keep the common chart power for each cut chord and pay only a constant in its scaled unit ball. Piece boundary chords cost $C k^3(1+\log k)$ beyond the full piece normalizer by the pinned Gaussian comparison. All internal chart and variance bounds in §2 hold for rectangles with sides at most $k$ by the same paths and incidence upper counts. In a dimension of width one the entire piece can be boundary and then it has at most $k^3$ vertices. Pieces with zero chords have unit open integral. Each crossing face uses a cut edge, so only $O(b)$ such costs remain.

*Upper conditional integral.* Hold the internal links of all pieces fixed. Integrate the exponential of minus $\beta$ times the crossing energy. I bound this uniformly by $z_\beta^u$, $z_\beta=\int_G e^{-\beta s(H)}dH\le C\beta^{-g/2}$. For each interface the parallel connectors form a transverse rectangular grid. Keep the mixed faces corresponding to a spanning tree on this grid. Change variables from connectors to one root connector and the face holonomies of this tree. This preserves product Haar by solving successively for the children, using left and right translations and possibly inversion. With the increments fixed, every connector in the positive normal direction is a left and right translate of the root connector, because the two connectors occur with opposite signs in each face. There are $b-s$ increments.

Keep also one unit square crossing both cuts for each of the following coarse plaquettes. At a grid vertex $x$ indexed from zero, the positive coarse edges of direction $j$ with all earlier coordinates zero form a spanning tree. For each other $j$-edge take the first $i<j$ with $x_i>0$ and the $ij$ square just below in direction $i$. Both $i$-edges are tree edges and the other $j$-edge has lower coordinate sum. The required unit square exists at the junction of the four pieces, using any common transverse coordinates. These squares are distinct and none is a one-interface face. Drop all other costs. Integrate the non-tree root connectors in decreasing coordinate sum. After the earlier integrations each appears once in one surviving square, giving $z_\beta$ regardless of the fixed translations. This supplies $s-a+1$ further factors. Integrate the increments last. The total exponent is $b-s+s-a+1=u$.

Consequently the marginal of $\nu_M$ on **all piece interiors** (all their internal links) has density relative to $\bigotimes_D\nu_D$ bounded above by $\exp[C M^4(1+\log k)/k]$. The powers of $\beta$ have canceled. Data processing from $P'$ to those links, the log density bound and the chain rule against the product bound the sum of full-piece divergences. Drop clipped pieces by nonnegativity. Average over residues to get (A).

Two consequences of (A) follow.

1. Set $K=\lfloor\beta^{1/32}\rfloor$. For $m\le K/2$, sum (A) with outer side $K$ and inner side $m$ over starts in $B_{\lfloor(A+1)T\rfloor}$. Every desired $m$-box is in at least $(K/2)^4$ enclosing boxes. Apply (1) at $K$. For $m>K/2$ use (1) directly. For instance $c=\theta/512$ gives, uniformly for **all** $2\le m\le T$,
\[
 F_m(\lfloor AT\rfloor)\le C_A\left[(T/n)^\theta+\beta^{-c}
                                      +\frac{1+\log m}{m}\right].     \tag{B}
\]
Thus arbitrarily slowly growing block lengths suffice. Section 6 explains the need to let the size grow for a vanishing bound against this reference.
2. In §3 use just $k=\lfloor(\log\beta)^{3/2}\rfloor$. Equations (2)–(7) and (11)–(14) still apply directly, since $\epsilon(\log\log\beta)^4\to0$ and the chart and packing conditions hold. Extract the window and boundary for this **one** $k$ with radius $\lfloor AT/2\rfloor$. For the resulting law sum (A) with outer side $m$ over $B_{\lfloor AT\rfloor}$. Every $k$-box in the smaller window has at least $c_A m^4$ enclosing starts for every $\lceil\log^2\beta\rceil\le m\le T$. Indeed in each coordinate one may subtract from zero up to $\min(m-k,\lfloor AT/2\rfloor)$. The error after division by $\beta m^4$ is $O_A((1+\log k)/k)=o((\log\log\beta)^{-4})$. Hence for each sufficiently large $\beta$ **one boundary** on $B_n$ realizes the claimed lower rate simultaneously throughout the stated range.

**A separate pointwise consequence of the original packing.** For $m>\beta^{1/32}$ put $k=\lfloor\beta^{1/64}\rfloor$. Keep just the residue containing a specified $x\in B_{\lfloor AT\rfloor}$ in the proof of (2), and retain its full divergence, before any residue average. Take $R$ the first dyadic integer at least $\max(4,A)T$ in (8). All translates contain $Q_{x,m}$ strictly. The same estimates as for (9), now using the linear branch and (1) on $F_k(8R)$ with enlarged fixed $A$, give
\[
 \sup_{x\in B_{\lfloor AT\rfloor}}d_m(x)
 \le C_A(T/m)^4\left[(T/n)^\theta+(\log\beta/k)^{\theta/4}\right].
\]
In particular, for $m$ comparable to $T$ even the **specified** block has vanishing specific entropy in the stated joint limit. The factor $(T/m)^4$ prevents using this argument for arbitrarily small patches.

## 5. A bulk observation at one specified position

The entropy average by itself allows exceptional origins. For instance, for an independent Gaussian reference one can shift a single site by a constant. At most $m^4$ tested starts are affected, each with $d_m=O(m^{-4})$. The sum divided by $\beta$ vanishes while the one-site TV stays positive. For the actual Wilson law one can use the equations of motion. I compared the pre-integration [centered argument](../proofs/wilson-centered.md), SHA-256 `b9c7fc3ed364639918fe5dd65a754aa7c5616baf9ecd87c3be0e7fc82353c1c5`, and [independent derivation](wilson-centered-independent.md). Here is a quantitative variant using (1) of **the reviewed report**. I use a weighted all-translates estimate, an extension bound for fillings, and individual chord variations to remove test derivatives. Compare the [open-box extension](../proofs/maxwell-local.md#3-a-dimension-independent-restriction-estimate) and concurrent [quantitative audit, §6](wilson-centered-quantitative-audit.md#6-proposed-strengthening-by-exact-differentiation-in-the-observed-coordinates) for related projection and differentiation arguments. The latter proposes a different entropy comparison to exponentiated Gaussian chords.

Take the origin, or translate to any specified $x\in B_{\lfloor AT\rfloor}$ and use an embedded box of radius $\lfloor n/2\rfloor$ by conditioning. Use $k=\lfloor\beta^{1/32}\rfloor$ and
\[
 \eta=(T/n)^\theta+(\log\beta/k)^{\theta/4},\qquad
 R=\lfloor T\eta^{1/8}\rfloor .
\]
Read the scaled identity-chart logarithms of all fundamental loops of any deterministic rooted spanning tree of $B_j$ rooted at the observation point, with a failure mark outside the chart. Let $P$ be the infinite-volume orthogonal projection on the closure of exact square-summable curls, in each orthonormal color. The Maxwell target reads the same cycles by linear Stokes from centered curvature of covariance $P$. For $n\ge C_A T$, $1\le j$ with the observation inside the volume, I obtain
\[
 d_{\rm TV}(\mathcal L,\Gamma)\le C_A(j^2\eta^{1/4}+j^{22}/\sqrt\beta).
                                                                        \tag{C}
\]
Only fixed $j$ is needed below. We can assume $\eta\le1$ and $j^{22}\le\sqrt\beta$ since otherwise the bound is trivial. Then $k+j=o(R)$ uniformly, using $0<\theta\le1/6$. All arguments below can be made on the smaller conditional box with constants enlarged.

**Weighted average.** In an open $k$-box use the tree frame of §2. For one orientation let $\widetilde X_p=\sqrt\beta\,\pi(U_p^{\rm tree}-I)$ with $\pi$ the real orthogonal projection to the Lie algebra. For arbitrary deterministic real $|t_p|\le1$,
\[
 \left\| k^{-4}\sum_{p\subset Q_{y,k}}t_p\widetilde X_p\right\|_{L^2(\mu)}
              \le C\sqrt{d_k(y)+1/k}.                                  \tag{D}
\]
Indeed the squared norm of $k^{-2}\sum t_p\widetilde X_p$ is bounded by $C\beta E$ on the whole space. On the good chart its linear part has covariance bounded by identity by the curl projection. The squared remainder costs $C k^{12}\beta^{-2/3}$ since the scaled error per face is $O(k^4\beta^{-1/3})$. Thus the log exponential moment at a fixed small tilt is $O(k^3)$ by (3), with the bad part absorbed as in (6). The entropy inequality gives (D).

Use ordered coordinate paths from zero for a common frame and write $V_e$ for its links and $X_p=\sqrt\beta\,\pi(V_p-I)$. For $p=2,4$ as moment orders in $B_{3R}$, the moment theorem and commuting one step past the later coordinate runs give $\|r(V_e)\|_p\le C(1+|x_e|)/\sqrt\beta$, $\|X_f\|_p\le C$. Passing from a block frame to this frame costs one common rotation and a transport on at most $C k$ links in the latter gauge. The error per scaled face in $L^2$ after removing that transport is $O(kR/\sqrt\beta)$ by Hölder. For any deterministic weights $|W_p|\le C R^{-4}$ supported in $B_{2R}$,
\[
 \left\|\sum W_p X_p\right\|_2
   \le C\left[(T/R)^2\sqrt\eta+k^{-1/2}+k R/\sqrt\beta\right]
   \le C\eta^{1/4}.                                                    \tag{E}
\]
To check, sum the block tests with $t_p$ proportional to $R^4 W_p$ over **every** intersecting origin. Divide by the exact multiplicity $(k-1)^2 k^2$ of each internal face. The common random rotation does not change the block norm. Apply Minkowski and Cauchy–Schwarz to (D) over $O(R^4)$ origins, using $\sum d_k\le C\beta\eta$ by (1) on a fixed multiple of $T$. This works componentwise for finitely many colors and orientations. No regularity of $W$ is needed.

**Point sources.** For a color face $p$ in $B_j$, truncate the ordinary scalar lattice Green function with source $e_p$ by a smooth cutoff of radius $R$, one on the half cube, and call this two-form $v$. Put $b=\delta v$, $W=\Delta v-e_p$, with $d,\delta$ ordinary exterior difference and adjoint, $\Delta=d\delta+\delta d$. Then $\|b\|_1+\|dv\|_1\le CR$ in counting norm, $\|b\|_\infty\le C$ and $W$ satisfies (E). The order-$s$ Green differences for $s\le2$ have decay $C(1+|y-p|)^{-2-s}$ by the [dyadic Fourier bound](../proofs/wilson-curvature.md#3-green-functions-and-the-center), inserting $s$ frequency factors and integrating six times. On the patch $db=P e_p$ by the Fourier multiplier $d\delta/\Delta$ away from zero.

Define $A_p$ by left velocities $\operatorname{Ad}_{g_y^{-1}} b_e$ on original positive edges based at $y$, $g_y$ the ordered path product. Its divergence is zero. A path using its outgoing edge must end in its inverse, turning that velocity into a right velocity independent of that link. Otherwise the left coefficient is independent of it. For the action and based cycles freeze the gauge at the given sample. The first variation and [cube identity](../proofs/wilson-curvature.md#2-a-covariant-elliptic-estimate) give
\[
 \|\sqrt\beta A_p E-X_p\|_{L^2}\le C\eta^{1/4}.                        \tag{F}
\]
Here $X_p$ is the indicated real color component. Indeed $\sqrt\beta A_p E=\langle X,d_V b\rangle$. Replacing transports by ordinary shifts costs $O(R/\sqrt\beta)$ in $L^2$ per unit of $|b|$ by the fourth moments. The cube identity similarly gives $\|(dX)_y\|_2\le C(1+R)/\sqrt\beta$ by first using the covariant quadratic error and then removing transport. Now $db=e_p+W-\delta dv$, so (E) and $R^2/\sqrt\beta\le\eta^{1/4}$ yield (F).

**Filling norm.** On $B_j$ choose for each colored fundamental cycle $c_i$ its minimum Euclidean norm filling $f_i$ with $d^* f_i=c_i$ on the finite complex. Write $B$ for the matrix with rows $f_i$, extending by zero. Then
\[
 \Sigma=BPB^*,\qquad \Sigma\ge cI,\qquad
 \|\Sigma^{-1/2}B\|_{2\to2}\le C,\qquad \|f_i\|_1\le Cj^5.            \tag{G}
\]
The lower covariance bound follows since $d^*Pf=d^*f$ on the full lattice, and the nontree coordinates of $d^*B^*t$ record exactly $t$. Here and below the extension by zero preserves these boundaries.

For details of the uniform comparison, contract a cycle to a vertex by moving coordinates one at a time, sweeping each transverse edge along a strip, with parallel edges sweeping zero. The chain boundary identity for a strip gives a filling by summing over the cycle and telescoping over the four stages. Average this linear map on edges over independent uniform target coordinates. Its absolute column sums are $O(j)$ by strip length. At stage $r$ a given output face fixes all input base coordinates except the first $r$, up to bounded choices of direction. Its first $r-1$ coordinates require the corresponding targets to match. Thus the absolute row sum is at most $C(2j+1)^r(2j+1)^{-(r-1)}$. The averaged map $H$ has norm $O(j)$, so $\|f_i\|_2\le C j\|c_i\|_2\le C j^3$, giving the last bound in (G).

For $f=B^*t$ we have $f\in\operatorname{im}d$ in the finite box by minimality. Then $h=H^* f$ satisfies $d h=f$ there, by pairing with each face since $H$ fills its boundary. Extend $h$ by reflection in all coordinate walls with oriented signs, then multiply by a cutoff equal to one on $B_j$ and zero outside $B_{2j}$, with differences $O(1/j)$. Reflection maps each unit square to an oriented unit square with bounded multiplicity on this enlarged box. The product rule gives $\|d\bar h\|_2\le C(\|f\|_2+j^{-1}\|h\|_2)\le C'\|f\|_2$. Hence $\|f\|_2^2=\langle P f,d\bar h\rangle\le C\|P f\|_2\|f\|_2$. This proves the remaining bound in (G).

**A derivative-free error bound.** Let $Y_i$ be the scaled components of a smooth extension of log near identity on the fundamental words. Use a product cutoff $\psi$ supported in this chart on every word and equal to one in a smaller chart. Write $A_i'=\sum_p B_{ip}A_p$, $K_{il}=\beta^{-1/2}A_i' Y_l$. There are $O(j^4)$ components. The estimates hold uniformly for each deterministic tree.
\[
 \begin{split}
  \mathbb E(1-\psi)&\le C j^{14}/\beta,\\
  \|Y_i-(BX)_i\|_2&\le Cj^{10}/\sqrt\beta,\\
  \|K_{il}-\Sigma_{il}\|_2&\le Cj^{14}/\sqrt\beta,\qquad
  |A_i'\psi|\le Cj^{13}.
 \end{split}                                                         \tag{H}
\]
Each word has length $O(j^4)$, each ordered-frame link has chord $O(j/\sqrt\beta)$ in $L^4$. The sum of chords controls the chart failure and its square controls the Taylor error, also for the extended log away from the chart by boundedness. Linear terms agree by the chain boundary. The face errors, summed with $\|f_i\|_1$, cost $Cj^7/\sqrt\beta$. The derivative of one word with respect to $A_p$ differs from its identity derivative by at most $Cj^4$ times the sum of chords, by differentiating the product. The identity derivative uses $db=P e_p$. Summing with $\|f_i\|_1$ proves the matrix estimate. For the cutoff use the length, the same coefficient sum and $O(j^4)$ factors.

For every coordinate $l$ use a vector field $V_l$ on just its nontree link such that $V_l Y_h=\sqrt\beta\,1_{l=h}$ on the support of $\psi$. Tree paths avoid this link and the corresponding word is a translated copy of this link or its inverse. Pull back the unscaled chart derivative and extend with a smooth cutoff. Its norm and Haar divergence are $O(1)$, $|V_l\psi|\le C$ and $\|\sqrt\beta V_l E\|_2\le C$ by incidence and the moments. Also $|V_l K_{il}|\le Cj^{13}$. Indeed two derivatives of a word of length $O(j^4)$ cost at most $Cj^8$ before the filling weights. A derivative of an ordered frame coefficient costs a constant since each frame path uses this link at most once.

For a bounded smooth vector test $h$ with bounded derivatives, integration by parts against $\psi h_i(Y)$ gives
\[
 \left|\mathbb E\psi\,[Y\cdot h(Y)-\textstyle\sum_{il}\Sigma_{il}\partial_l h_i(Y)]\right|
 \le C (j^2\eta^{1/4}+j^{22}/\sqrt\beta)
                  \sup_y|\Sigma^{1/2}h(y)| .                          \tag{I}
\]
In detail, the drift discrepancy from (F) is $B$ applied to $O(j^4)$ errors of $L^2$ size $C\eta^{1/4}$, so after multiplying by $\Sigma^{-1/2}$ its expected norm is at most $Cj^2\eta^{1/4}$ by (G). The other drift and cutoff errors are bounded by (H) after summing over $i$. For the matrix discrepancy transfer each derivative off $h_i$ by a second integration by parts. With $a=\psi(K_{il}-\Sigma_{il})$, the term is exactly
\[
 \mathbb E[a\,\partial_l h_i(Y)]=\mathbb E\left[h_i(Y)
       \left(a\sqrt\beta V_l E-\beta^{-1/2}\operatorname{div}(aV_l)\right)\right].
\]
The coefficient has $L^1$ norm $O(j^{14}/\sqrt\beta)$ by (H) and the preceding derivative bounds. Summing $O(j^8)$ terms and using $\Sigma\ge cI$ proves (I).

Finally interpolate $\mathbb E\psi f(\sqrt{s}Y+\sqrt{1-s}Z)$ for independent $Z\sim N(0,\Sigma)$ and smooth compactly supported $|f|\le1$. Differentiate and integrate the Gaussian term by parts. The result is the left expression inside (I) divided by $2\sqrt{s}$, with $h(y)=\mathbb E_Z\nabla f(\sqrt{s}y+\sqrt{1-s}Z)$. Gaussian integration in any unit direction after whitening gives $\sup|\Sigma^{1/2}h|\le C/\sqrt{1-s}$. The two endpoint singularities are integrable together. Taking the supremum by regularity of finite measures and adding the lost cutoff mass proves (C), without a derivative loss in the power of $\eta$. This argument requires distinct fundamental chords in one frame. It does not assert joint TV of redundant nonlinear plaquette coordinates.

### Comparing the same interior patch with the open reference

There is also a positive TV statement **against $\nu_m$ itself** away from its walls, even for $m/T\to0$. Take $m\to\infty$, $m\le T$ and a point of $Q_m$ at distance at least $a m$ from its boundary for fixed $0<a<1/2$. I obtain (C) for this open law with
\[
     k=\lfloor m^{1/10}\rfloor,\qquad \eta_m=(1+\log k)/k
\]
in place of $k,\eta$ and constants depending on $a$. Only patches inside the volume are considered.

First, writing $h$ for the open chord count, $Z_m(b)$ lies between $(c b^{-g/2})^h$ and $(C b^{-g/2})^h$ for $b\ge1$. Gauge a spanning tree to identity and restrict all chords to radius $b^{-1/2}$ for the lower bound. For the upper bound integrate the triangular plaquette selection of §4 directly on the open grid with individual vertices as pieces. Comparing $b=\beta/2,\beta$ and integrating the resulting exponential tail gives
\[
                    \|E(Q_m)\|_{p}\le C(m^4+p)/\beta .
\]
In particular for fixed $p=2,4$ I claim $\|M(y)\|_p\le C_a/\sqrt\beta$ in the interior fraction of this open box, where $M$ is the largest elementary chord at the site. Here the previously reviewed arbitrary-boundary estimate alone would leave an $m^{-2}$ error.

Use (5) of the [moment proof](../proofs/wilson-moments.md#3-one-smooth-variation-at-the-center) about $y$ with a dyadic radius $r\asymp_a m$ small enough that all stencils are interior at distance at least $a m/2$. Its cutoff term has $p$-norm at most $C_a m^{-2}\|E(Q_m)\|_{p/2}^{1/2}\le C_a/\sqrt\beta$. On shells of dyadic radius $s$, the weighted sum of squared chords in its nonlinear term has $p$-norm at most
\[
 C_a s^{-2}\min\{m^4/\beta,\ s^4(m^{-4}+1/\beta)\}.
\]
The first estimate uses the entire open action. The second uses the arbitrary-boundary moments at order $2p$ in embedded subboxes. Summing both geometric tails at their crossover gives at most $C_a\sqrt{(m^4/\beta)(m^{-4}+1/\beta)}\le C'_a/\sqrt\beta$. For each projected central component of norm $u=\|Y\|_p$, the same integration by parts with $Y|Y|^{p-2}$ therefore gives
\[
 u^2\le C_a u(\beta^{-1/2}+m^2/\beta)+C_a/\beta .
\]
The variation is supported inside the open box and the formula holds without constraining its walls. Finally $r(H)\le C(|\pi(H-I)|+r(H)^2)$ globally by the identity chart and compactness. The quadratic term has $p$-norm at most $C_a\min(m^4/\beta,m^{-4}+1/\beta)\le C'_a/\sqrt\beta$ by the same two estimates. This proves the claim.

Apply (A) to $P'=\nu_m$ itself. Then $\sum d_k\le C m^4\eta_m$. Use $R=\lfloor c_a m\eta_m^{1/8}\rfloor$ with $c_a$ sufficiently small. The weighted estimate (E) now costs
\[
 C_a[(m/R)^2\sqrt{\eta_m}+k^{-1/2}+kR/\sqrt\beta]\le C'_a\eta_m^{1/4}.
\]
All stencils in (F) lie in a fixed interior fraction and $R^2/\sqrt\beta\le C_a\eta_m^{1/4}$. Equations (G)–(I) then give the asserted form of (C). For the support check with growing $j$, the estimate is trivial unless $j^2\eta_m^{1/4}\le1$, in which case $j+k=o(R)$.

Thus if $n/T\to\infty$, $m\to\infty$ and $m\le T$, the restrictions of $\mu_{Q_{x,m}}$ and $\nu_m$ to any **fixed-size patch in this interior fraction** have TV tending to zero, uniformly at $|x|_\infty\le AT$. Apply (C) twice and use the same Maxwell target. This even holds for the raw internal links of that patch. Indeed both laws are invariant under its vertex gauges fixing the root. Integrating those gauges supplies independent probability Haar tree coordinates given the based chord values. On chart success the scaled logarithms determine the chords exactly, and the lost mass tends to zero for both laws. No independent Haar rotation of unaligned cycle roots is inserted.

## 6. A fixed open corner separates the laws, and a face gives surface entropy

Here TV is the supremum over events. Suppose $n/T\to\infty$, $\beta\to\infty$, $|x|_\infty\le AT$, $2\le m\le T$, with any deterministic boundary. Write $\lambda=\mu_{Q_{x,m}}$. Uniformly in these choices, once both $n/T$ and $\beta$ are sufficiently large, I obtain
\[
 D(\lambda\Vert\nu_m)\ge c m^3,\qquad
 d_{\rm TV}(\lambda_{U_p},(\nu_m)_{U_p})\ge c                         \tag{J}
\]
for the $12$ plaquette $p$ based at the lower corner of the observed cube. Moreover
\[
             d_{\rm TV}(\lambda,\nu_m)\to1\quad\text{if }m\to\infty. \tag{K}
\]
This is compatible with (1), (B) and (C). In particular a corner of the observation is deep in the original Wilson box and on the boundary of the comparison box. The proof below uses only the **fixed-patch** Maxwell convergence of §5, also obtained by the separate centered arguments.

**A strict one-plaquette test.** Work in the coordinates of the open cube. Choose $p$ in the $12$ orientation at $y=(y_1,y_2,y_3,0)$ with $0\le y_i\le m-2$. Write $H=U_p$. For a unit Lie vector $A$ define a divergence-free field $L_A$ as follows. For the four factors $P_i$ in traversal order including inverses, write $T_i=P_1\cdots P_{i-1}$. Vary each by
\[
             \dot P_i=(T_i^{-1} A T_i)P_i.
\]
This is triangular in independent Haar coordinates, including when the positive link is inverted. Each prefix evolves by $T_i(t)=e^{(i-1)tA}T_i$, so all velocities are constant in the relevant invariant frames and $H(t)=e^{4tA}H$. Also vary the direction-one link at $y+\hat3$ by left velocity $\tfrac16 U_3(y)^{-1} A U_3(y)$. The connector $U_3(y)$ is unchanged. This extra component has zero divergence as well.

For a face with one unit-speed variation the second derivative of its price is at most one by the normalized trace Cauchy–Schwarz inequality. The target face costs at most 16. Each of its four links is on at most five internal faces since $y_4=0$. No other face uses two target edges. Thus without the extra variation the bound would be $16+4\cdot4=32$, exactly inconclusive. The extra link shares just one face with the original four, the $13$ face at $y$. Along this flow its holonomy changes as $e^{tA}U_{13}(y)e^{-tA/6}$. Cyclicity in the trace reduces the cost there from one to $(1-1/6)^2$. The other at most five incident faces of the extra link cost at most $1/36$ apiece. Hence
\[
              L_A^2 E\le 32-2/6+6/36=191/6=:C_0<32.                  \tag{L}
\]
Here $E$ is the **open** action. This deterministic improvement avoids any assumption about concentration of neighboring open faces.

Condition in $\nu_m$ on all except these five links. The divergence calculation still applies. For an orthonormal basis $A_a$ put $S_a=\sqrt\beta L_{A_a}E$, $Z=\sqrt\beta\,\pi(H-I)$ and $M(H)A=4\pi(AH)$. Haar integration by parts gives, conditionally,
\[
 \mathbb E|S|^2\le C_0 g,\qquad
 \mathbb E[S\cdot h(Z)]=\mathbb E\operatorname{tr}(Dh(Z)M(H))
\]
for smooth bounded vector $h$ with bounded derivative. The first identity before the inequality is $\mathbb E S_a^2=\mathbb E L_{A_a}^2 E$. Completing a square bounds the conditional mean of the following plaquette statistic by $b=C_0g/8$.
\[
       f_\beta(H)=2\operatorname{tr}(Dh(Z)M(H))-8|h(Z)|^2.           \tag{M}
\]
Take $h(z)=z\chi(|z|^2/L^2)$ for a smooth compactly supported cutoff equal to one near zero. This statistic is invariant under conjugation, since $\pi$ is equivariant and $h$ is radial in this sense.

At this same location under $\lambda$, $H\to I$ and the scaled curvature in a based frame tends to $Z_*\sim N(0,I_g/2)$ by the fixed-patch result. The variance follows from rank three of the projection at each nonzero Fourier frequency and equality of the six integrated diagonal entries by lattice symmetry. Equivalently read the face by a tree containing three of its links. The limiting mean of (M) is
\[
        8\mathbb E\operatorname{tr}Dh(Z_*)-8\mathbb E|h(Z_*)|^2
                       \longrightarrow 4g\quad(L\to\infty).
\]
The derivative is uniformly bounded as $L$ varies and $|h(z)|\le |z|$ for a cutoff between zero and one. Since $b=(4-1/48)g$, fix $L$ large once. For some $\delta>0$, all sufficiently large $\beta,n/T$ give $\mathbb E_\lambda f_\beta\ge b+2\delta$ uniformly over these plaquettes, by applying (C) at each of their bases within $(A+1)T$. The test now has a fixed bound independent of $\beta,m$. This proves the corner assertion of (J).

**Many tests.** Select $y_1,y_2,y_3$ multiples of three in the displayed range, giving $N\ge c m^3$ disjoint five-link sets. For $0<t\le1$ the conditional exponential moment of $t(f_\beta-b)$ is at most $e^{C t^2}$ by boundedness, the conditional mean bound and Taylor's formula. Every other statistic is measurable off the five links. Successive conditional estimates give
\[
 \log\mathbb E_{\nu_m}\exp\left(t\sum_{i=1}^N(f_{\beta,i}-b)\right)
 \le C N t^2 .
\]
The entropy inequality gives $D(\lambda\Vert\nu_m)\ge N(2t\delta-Ct^2)$ and proves (J) for small fixed $t$. No product assumption on the observed plaquettes is used.

For (K) first take any fixed number $q$ of positions $y=(0,0,3i,0)$, $0\le i<q$. For large $m$ they all fit. Under $\nu_m$ the probability of their average exceeding $b+\delta$ is at most $e^{-c q}$ by the same conditional estimate. Under $\lambda$ their joint limiting statistics are bounded continuous radial functions of the corresponding Maxwell curvatures, with mean at least $b+2\delta$. Indeed in a common tree frame the fixed words linearize jointly by Stokes and the matrix $M(H)$ tends to $4I$. Conjugation invariance removes any individual root rotations. Their limiting covariances tend to zero with separation because the Fourier multiplier of $P$ is bounded and integrable, so the cross covariances of the Gaussian vectors vanish at infinity and pairs converge to independent copies. Thus the limiting variance of the average goes to zero as $q\to\infty$ by Cesàro summation. At fixed $q$ the bounded first and second moments converge. Apply Chebyshev, first taking the joint large-$\beta,m,n/T$ limit inferior at this fixed $q$, then sending $q\to\infty$. This proves (K) even for a prescribed block origin. A lower bound on KL alone would not prove it.

## 7. Prior art, checks and limits

I searched for weak-coupling Wilson free energy, Maxwell approximation, plaquette bounds and arbitrary-boundary local limits. [Chatterjee, arXiv:1602.01222v6](https://arxiv.org/pdf/1602.01222v6), Theorem 2.1, Lemma 15.4 and §16, treats the $U(N)$ free energy, Gaussian boundary restrictions and Wilson expansion. [Brennecke, arXiv:2511.07297v2](https://arxiv.org/pdf/2511.07297v2), Theorem 2 and (14), computes the limiting Maxwell constant. [O'Carroll and Faria da Veiga, arXiv:2005.00899v1](https://arxiv.org/abs/2005.00899v1) study stability and periodic plaquette generating functions. The first and third use the [arXiv distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/), the second [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). These results do not by themselves establish the local entropy bound at a rough prescribed boundary or the distinction in (J)–(K). I also compared the concurrent [entropy proof](../proofs/wilson-interior-entropy.md), earlier [Maxwell comparison](../proofs/maxwell-scale.md) and [fixed-set argument](maxwell-local.md). No external text or code was imported. The search is limited and implies no priority claim.

For an exact finite indexing check I enumerated the $4^4=256$ rectangular coarse grid shapes with one through four vertices per axis. For each nontree edge in §4 I formed the stated plaquette, checked uniqueness and checked that its other edges are tree edges or have lower base coordinate sum. Separately for $2\le m\le11$ I enumerated all $\sum_{m=2}^{11}(m-1)^3=3025$ bases of §6. For each varied edge list the faces based at its base or one transverse step below when internal. Their union has only the claimed shared $13$ face involving the extra edge. Charging this face $25/36$ and every other face the square of the sum of the varied speeds gives at most $191/6$ in all cases. Both single-thread checks passed. They test incidence only. No simulation, kernel replay or second review of the additional arguments is claimed.

These are finite bare Euclidean statements. They use no time reflection, physical Hamiltonian, vacuum projection, selected infinite-volume phase or exchange of limits. A massless Maxwell field is the local comparison itself. An independent gapless sector or a phase label invisible in these links would not be detected by such tests. Neither the averaged entropy nor (C) controls arbitrary retained marginals, physical correlation lengths or the mass gap.
