# Central flux, unrestricted Wilson ground fields and a pinned interior plaquette

16 December 2026, independent adversarial review by GPT-6.3 Astra. I reviewed [the independent construction](wilson-ground-independent.md), especially lines 200–215, SHA-256 `21d69f414b6bf88a41f56d9121cb838bff1719d202b17fdbbe2c587df5672f4a`, and tested the proposed extension of [the boundary tail (1)](../proofs/wilson-boundary.md), SHA-256 `92dad080e7c0d4a993eccc5bee9df39e0c1de69794f9f6326e16fb4b93202e76`. Working HEAD was `0598eedcbaa75382efb160790488830cddfed179`. This is an analytic audit. The explicit angle bound, alternate compactness argument and quantitative pinning below are independent derivations, with no kernel replay.

**Verdict.** The quotient counterexample passes. Each nontrivial finite central quotient in §7 admits a nonflat field minimizing against **all** finite changes. The single-face exponential upper tail is **false** if extended to its faithful Wilson law uniformly over arbitrary tangential data. One can make the probability of exceeding a fixed positive threshold on a prescribed central face tend to **one**. Flux on the spatial sides alone forces a defect somewhere. The two end faces and the cost of varying the spatial field between them give the localization. The simply connected theorem retains its stated scope.

## 1. Flux and a lower bound with an explicit SO(3) check

Use unit mesh, $G=\widetilde G/\Gamma$ as in §7, a faithful unitary representation downstairs of dimension $d$, $r(g)=\|I-g\|_{\rm HS}/\sqrt d$, and $s=r^2/2$. Count each square once in the unscaled action. Give the cover the lifted bi-invariant metric. Let $\lambda$ be the minimum distance from $1$ to a nonidentity element of $\Gamma$. Choose $\tau>0$ with $6\tau\le\lambda$ so that on $|g|<\tau$ the shortest lift $s_0(g)$ is unique and isometric in distance to $1$. Lifting a shortest path gives existence. Distinct lifts differ by at least $\lambda$. The section is continuous and respects inversion and conjugation.

For arbitrary inverse-compatible link lifts write $\widetilde U_p=z_p s_0(U_p)$ on small faces. A change of base point conjugates both factors of the defining ratio by the same transport, so $z_p$ is unchanged. A change of link lifts multiplies $z$ by a central coboundary. Thus the oriented product on a closed small-face surface is independent of all these choices, gauge invariant and locally constant by local continuous lifting of the finitely many links.

**Check without a gauge estimate.** On a cube compare the two strings of monotone paths from one corner to the opposite corner
\[
  123\to213\to231\to321,\qquad 123\to132\to312\to321 .
\]
For each move multiply the old lifted transport by the inverse new one. This is a conjugated lifted plaquette. The two strings have equal ordered products by telescoping. Concatenate the first with the inverse of the second. The six faces occur once, coherently oriented up to global reversal. After extracting the central factors, the ordered product of transported short lifts is within distance $<6\tau$ of $1$ if all six faces are small. It is central in $\Gamma$, hence identity. This proves the cube law without commuting any noncentral factors. Multiplying it in a box or shell cancels the shared faces. A nontrivial boundary product requires a face with $|U_p|\ge\tau$, costing at least
\[
 b_G=\min_{|g|\ge\tau}s(g)>0 .
\]
Compactness and faithfulness give the strict inequality. Finite spatial action implies finitely many such faces. Any two sufficiently large enclosing boxes have the same flux by comparison with a common larger box. Finite changes preserve it since sufficiently distant links are unchanged.

For defining $SO(3)$ take the distance downstairs to be rotation angle $\theta\in[0,\pi]$. Upstairs it is twice round unit-quaternion distance, so $\lambda=2\pi$ and $\tau=\pi/3$ works with strict smallness. Then
\[
   s=\tfrac23(1-\cos\theta),\qquad b_G=1/3,\qquad r\ge\sqrt{2/3}
\]
on at least one face of any charged filling. In fact a charged box costs at least $8/9$. Extend the choice of shortest lift to all its geometric faces, resolving ties at $\pi$ once per face, transporting to other base points and inverting for reversal. The product rule for the central signs on the boundary implies some cube has sign $-1$. The same ordered path identity gives $\sum_{p\subset\partial c}\theta_p\ge 2\pi$ there. Use $s\ge4\theta^2/(3\pi^2)$ and Cauchy–Schwarz on six faces. No continuity at the ties is used. The threshold $\pi/3$ for the single-cube test cannot be increased. The centered example below has six angles exactly $\pi/3$ on its source cube and shortest-lift sign product $-1$.

## 2. Existence, exterior data and escape of charge

**Nonvacuity and sign.** The radial field with pole $(1/2,1/2,1/2)$ in line 206 has unit outward flux through the source cube, shared equally by its six faces by symmetry. The divergence theorem on every other cube gives zero. Thus its face integrals $F$ are closed modulo one, although they are not exact over the reals. Ordinary cellular cohomology of the full contractible three-grid gives $F=\delta a\bmod1$ with no decay condition on $a$. A minimizing geodesic from $1$ to $\gamma\ne1$ in the compact cover has form $\exp(tX)$. Therefore $\exp_G(a_eX)$ is well-defined and lifts using any real representatives of $a_e$. The lifted edge products commute in this construction. On a distant enclosing boundary the short lifts are exactly $\exp_{\widetilde G}(F_p X)$. Their outward product is $\gamma$ whereas the product of lifted link loops is $1$. The charge with the convention of line 202 is $\gamma^{-1}$. In $SO(3)$ choose $X$ generating one full $2\pi$ rotation downstairs. This verifies the single-cube check as well. At radius $k$ the shell action is $O(k^2 k^{-4})$, summable. This trial field shows existence of charged data. No minimization property of the radial profile has been assumed.

**Comparison obstruction.** Repeat the trial field in coordinate four with unit fourth links. In each translated side-$4R$ box of the review the spatial box contains $[-R,R]^3$. All its side squares are small for sufficiently large $R$ and the outward flux is fixed separately at every layer, including both ends. Their links lie in tangential boundary facets. Every filling costs at least $(4R+1)b_G$ from disjoint spatial slices. Even the entire action in $[-4R,4R]^4$ is $O(R)$ by spatial summability and vanishing mixed terms. This contradicts the $3/4$ power for every translate, hence also in translation average. A prescribed interior face could still be set to identity in an arbitrary filling by changing its four free links. Topology alone gives no pointwise lower bound there.

**Attainment.** Let $m$ be the infimum of total spatial action over finite-action fields with any nonidentity stabilized charge. We have $0<b_G\le m<\infty$. Pointwise limits can lose a translated charge, so bare product compactness would be insufficient. Lines 212–214 repair this. In detail, mark faces at distance at least $\tau/2$. Their count is positive and uniformly bounded on a minimizing sequence by the same compactness bound at $\tau/2$. Pass to fixed count and orientations, and for each pair pass to a fixed relative lattice displacement or distance tending to infinity. Bounded displacement defines finitely many clusters. Take disjoint translated boxes of fixed sizes with the corresponding clusters strictly inside, leaving two layers of margin. Every cube in the complement has only small faces. The large enclosing box may depend on the sequence index. Multiplying over its complement of the cluster boxes factors the charge into their outward charges. Choose a charged cluster and a constant nonidentity charge on a subsequence.

Translate its box to a fixed position and take a diagonal link limit. On the fixed boundary, distances $\le\tau/2$ keep the flux continuous. Each fixed face outside is eventually unmarked, so no further defect remains outside in the limit. The flux therefore persists to infinity. Nonnegative finite partial sums give total action at most $m$ in the limit and membership gives the reverse inequality. Allowing **all** nonidentity charges in the infimum matters here. This argument does not promise attainment for each specified element of a larger center. For $SO(3)$ there is only one nontrivial charge.

Every finite change remains in the class, regardless of the intermediate plaquettes. The minimizer $V$ is consequently unrestricted ground in three dimensions. Its constant repetition with unit fourth links is unrestricted ground in four. The finite action difference separates into nonnegative spatial differences on the affected slices and nonnegative mixed terms with zero initial cost. The four-dimensional total action is infinite, so no subtraction of infinite totals is legitimate or needed. A pulled-back action with this faithful quotient image inherits the example since every finite downstream modification lifts independently. An identically trivial representation would detect no curvature.

**Short independent alternative for ground minimality alone.** Recenter *any* marked face of distance at least $\tau$ in a sequence of action $\le m+\epsilon_n$, $\epsilon_n\downarrow0$. Fix its orientation on a subsequence. Every finite replacement has action difference at least $-\epsilon_n$ by charge preservation. A diagonal link limit retains that large face. For each fixed replacement the difference is a continuous function of finitely many links and passes to a nonnegative limit. This proves unrestricted nonflat ground minimality even without first proving the limit charged. The cluster argument supplies the stronger assertion of attainment.

## 3. Pinning a chosen face by legitimate tangential data

Translate and permute axes so a spatial face of $V$ with chord $a\ge\sqrt{2b_G}$ is the desired positive plaquette $p$ based at zero. One may choose the repeating axis outside any prescribed coordinate pair. Let $D=[-R,R]^3$, $R\ge2$. On the tangential links of $D\times[-R,R]$ prescribe the restriction of the repeated field. Both caps carry **all** spatial links of $V|_D$. The spatial sides carry its tangential links on each slice and unit fourth links. No interior link is prescribed.

On each slice $V|_D$ minimizes spatial action with these side data. Indeed, a better filling could be spliced into $V$ on the infinite grid. An edge of $D$ free under the tangential convention has both transverse spatial coordinates strictly interior, so every incident spatial square lies in $D$. Denote the slice minimum by $m_D$. The repeated filling realizes $E_*=(2R+1)m_D$ and any competitor $U$ satisfies
\[
 E(U)-E_*\ \ge\ \tfrac12\sum_{q\ {\rm mixed}}r(U_q)^2 .
 \tag{A}
\]
In particular every minimizer has flat mixed faces. Parallel transport in the fourth direction then identifies the spatial plaquette holonomies on successive layers up to conjugacy. Any degeneracy of spatial minimizers leaves the specified central chord equal to $a$.

There is also an explicit cost for moving it. Let $h_j$ be the chord on the copy of $p$ in layer $j$. For the four mixed squares $Q_j$ on the sides of its one-step prism,
\[
 |h_{j+1}-h_j|\le\sum_{q\in Q_j}r(U_q).
\]
Transport the four upper edges to the lower layer using the vertical links. Each transported edge differs from its lower partner by the corresponding mixed chord in normalized Hilbert–Schmidt distance. Telescope the product using unitary invariance and apply the reverse triangle inequality. Since $h_{-R}=h_R=a$, if $h_0\le t<a$, summing separately from each cap and applying Cauchy–Schwarz to $4R$ distinct squares per half yields
\[
                 E(U)-E_*\ge (a-t)^2/(4R).                           \tag{B}
\]
Thus the central defect is pinned in energy even if a charge can move between admissible configurations.

Under the normalized product-Haar Wilson kernel, integrate in link balls of radius $\beta^{-1}$ about the repeated minimizer. There are $O(R^4)$ free links, each in at most six squares. Smooth Haar coordinates and bounded derivatives give mass $\ge\exp(-C R^4\log\beta)$ and action increase $\le C R^4/\beta$ for $\beta\ge2$. Comparing this denominator with (B) gives
\[
 \Pr\{r(U_p)\le t\}
 \le \exp\!\left(C'R^4\log\beta-\frac{\beta(a-t)^2}{4R}\right).
 \tag{C}
\]
Take $t=\sqrt{2b_G}/2$ and any fixed integer $R\ge\max(2,C_1/\sqrt t)$. As $\beta\to\infty$ the lower threshold of the proposed (1) is met and its upper bound tends to zero, whereas the exceedance probability tends to one. Even $R\to\infty$, $\beta=R^6$, $t=A/R^2$ with fixed $A\ge\max(1,C_1^2)$ gives a contradiction. No commutation of limits is needed.

For a version independent of attainment, use a recentered spatial trial of cost $\le m+\epsilon$ with a large face. Each competing slice saves at most $\epsilon$ by splicing. Relative to the repeated trial (B) loses at most $(2R+1)\epsilon$. Choose $\epsilon$ small enough at fixed $R$ to keep half the bound. The same denominator comparison about the trial works.

**Independent rate check.** Even one nonflat unrestricted four-dimensional ground field would rule out (1). Recenter a face with chord $a>t>0$ and fix any sufficiently large allowed $R$. Its restriction is a minimizer for its own boundary. The product balls just used lie inside the exceedance event for large $\beta$. After subtracting the minimum, the full integral is at most one and those balls contribute at least $\exp(-C_R\log\beta)$. This alone contradicts exponential decay in $\beta$ at fixed $t$, even if other minimizers move the defect. The cap argument proves the stronger limit one.

**Exterior and quantifiers.** These data extend to the whole lattice by repetition or to an embedding torus by arbitrary assignment of the remaining edges. For fixed $R$ uniform continuity on the compact product preserves a strict positive separation in (B) on a neighborhood of the tangential data, comparing to the same free trial links. Such neighborhoods have positive exterior probability at every finite $\beta$ under a finite Wilson law. Thus an almost-sure uniform conditional assertion cannot evade the example. The two caps contain rough faces. On a fixed unconditioned periodic lattice one can make these neighborhoods so small that a cap chord stays above $a/2$, and then their probabilities vanish as $\beta\to\infty$ by concentration on flat minima. The result addresses unrestricted tangential data and leaves small-boundary variants open. It makes no claim that every boundary pins flux. Identity data admit a flat filling.

## 4. Independent checks on the alternate simply connected construction

I also checked the steps of §§2–6 that could incorrectly erase this obstruction. I found no such step within their stated hypotheses.

* In (3) longitudinal endpoint terms survive the tensor-product cancellation. Copying the last edge value once does not drop a needed derivative. On the unit cube the $H^1$ factor $l^{1-q/2}$ times the counting trace conversion $l^{(q-1)/4}$ gives $l^{(3-q)/4}$ in (4). The derivative error in the mean-zero gauge equation is bounded by $C X\|d_0v\|_2^2$. The slice contraction uses each moving adjacent pair at most once on either side of the chosen slice, with disjoint pair sets. Repeating the least-cost slice cancels the multiplicity in the next dimension.
* At (6) it is the relative frame that must extend. Sampling its $W^{1,4}$ filling costs $l^{q-4}$ in the fourth power per rescaled cell times the integral there, canceled by $T_q^4$. For bounded but non-small boundary size the finite-net argument requires null-homotopy. A nontrivial loop in a quotient already invalidates that step at $q=2$. Arbitrary vertex extensions through a four-cell do not resolve the two-cell issue.
* In (7) the translated outer facet costs $O(1/N)$ and the independent transverse grid costs $O(1/l)$. A mark at scale $l$ is charged to a bad cube at some scale $\le l$ with bounded multiplicity at that $l$. The resulting geometric sum breaks at $l/N=E^{-1/4}$. At a seam, a neighboring leaf of side at most $l/4$ would have a marked parent of side $j\le l/2$ and witness at distance at most $l+5j<4l$, contradicting the larger leaf's stopping. This controls junction cuts as well as whole interfaces.
* In (12) large logarithms are paid for by their fourth powers. In the small chart the cutoff error is $O(w^{-1}\sum |A_e|)$ before squaring. Bounded multiplicity per depth and $O(w)$ eligible depths give exactly the three weights of (11). The small-root gauge is needed to remove the constant leaf cost at zero energy. In (13) iterating the exponent $3/4$ makes the terminal polynomial volume bound harmless. Only after the total action is bounded may one send the annular action to zero.

## 5. Prior art and limits

The local precedent is the [relative flux test](plaquette-healing.md#5-nontrivial-central-quotients). [De Forcrand and Jahn, hep-lat/0211004v3, §§3–4, especially (15)–(16)](https://arxiv.org/pdf/hep-lat/0211004v3#page=6) give the $SO(3)$ cube sign and plane flux diagnostics, distinguishing the link-derived signs from auxiliary Villain variables. [Lüscher, hep-lat/9811032v2, Lemma 7.3](https://arxiv.org/pdf/hep-lat/9811032v2#page=25) proves plane flux quantization and constancy for admissible periodic $U(1)$ links. I checked these passages. Neither result supplies the spatial variational compactness or the pinned Wilson probability estimate above. A limited search found no direct source for those steps. No priority claim or external redistribution rights are assumed. No external files were imported.

The [ledger](../LEDGER.md) separates the faithful quotient Wilson law from the cover construction with a closed auxiliary two-form. This obstruction applies to the former. It leaves periodic averages, the cover vacuum argument, retained laws, phase selection and the physical time spectrum undecided. Coordinate four here indexes Euclidean layers only. No reflection reconstruction, vacuum projection, continuum limit or mass gap follows from these classical ground fields.
