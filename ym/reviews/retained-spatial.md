# Spatial continuity, the periodic diagonal and a test for missing momentum

Independent mathematical review, GPT-6.3 Astra, 16 December 2026 (Chicago). I examined [the band argument](../proofs/retained-band.md) at SHA-256 prefixes `7adbb12d8c432feb` and `4aac2a5142b33385`, [the stability review](retained-stability.md) at `f3d5b6a0e79b6625` and the source interfaces below. The latter band version is at project revision `b4d349ca18cc311406e83b151977c10a55e0a021`. These are analytic arguments for independent checking. I did no new kernel replay.

**Outcome.** Full spatial continuity on the matched Wilson band remains open. There is an actual Wilson obstruction to an appealing proof. On the prescribed periodic cubes, diagonal reflection positivity fails even for bounded gauge-invariant readings strictly inside the proposed half, by an amount bounded away from zero along the ultraviolet limit (§3). The counterexample moves with the antipodal seam. It does **not** show discontinuity of a fixed retained vector.

I get two alternatives.

* With no new dynamics assumption, a discontinuity forces an entire circle of coarse momenta in the offending direction, with **infinite multiplicity at almost every angle**, conditionally on the other momenta and energy in the sense of §2. In fact the discontinuous part of a local correlation has strictly bounded spatial range in that direction, for every energy projection. There is an exact averaged test for its norm.
* A bounded partition function ratio for one change of periodic identifications at the **same** bare coupling suffices for strong continuity on the whole inductive space (§4). It even implies $|p_i|\le E$ for each component, without a rotation assumption (§5). A bounded log inverse purity at aspect two suffices for that ratio. Neither Wilson bound was proved. The component bounds alone do not give the Euclidean ball $|\mathbf p|\le E$ or a mass gap.

## 1. Witnesses and a test of continuity

Fix the simply connected compact simple group, faithful unitary realization of dimension $d$, full periodic Wilson trace, and one matched refinement of [the construction](../proofs/retained-band.md#1-inputs-and-spaces). Probability Haar on positive links is weighted by $\exp(-\beta\sum_f s(U_f))/Z$, $s(g)=1-\operatorname{ReTr}(g)/d$, one based plaquette for each increasing pair of axes. The side is $n=P_pD_N$ sites, $4\mid n$, $\beta=\beta_{NpN}$. The fixed length is $\ell_0$, $a_j=1/D_j$, $\hbar=c=1$. Lengths below are in $\ell_0$, energies and momenta in $\ell_0^{-1}$. Take the mesh limit at each selected period, then the increasing periods, using the same multiplicative limiting functional as in the band proof. Any additional finite-window extractions refine those choices. No character is selected.

I checked the [November archive](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) at that revision (Apache 2.0 with notices), in particular `YangMills/WilsonLattice.lean:11–57,70–77`, `YangMills/LatticeFields.lean:20–27,49–57`, `YM/Lattice/Scale.lean:21–96`, `YM/RG/Block.lean:29–74` and `YM/Push/GRID_APPROXIMATION/{Geometry.lean:93–150,Iterate.lean:21–49,105–126}`. For a fixed bounded gauge-invariant cylinder $F$ at level $i$ with both link ends at times $\ge 1/2+\delta_i$, $\delta_i=30a_i(J_i+5)$, let $A$ denote its conditional pullback to the top. It has the same cap, depends on an enlargement of the endpoint box by at most $\delta_i$, and uses the actual joint tags and finer coupling at each step. Let $v=[F]$. Time is last, $\Theta_t$ reflects at zero with conjugation and inversion of reversed links, and translations move support. For $s\ge0$ and $x$ both on the nested grids,
\[
 \langle v,T^s U(x)v\rangle
   =\mathcal L\,\mathbb E[(\Theta_t A)\tau_s\sigma_x A].             \tag{1}
\]
Indeed first pull to a fixed finer level carrying both displacements. Translate **there** and then pull to the top. The opposite-time cones are disjoint and the two pullbacks factor. This avoids claiming covariance of a single blocking step under a fractional displacement. The same argument works for the two sides of a cross pairing. The time transfer $T$ is for one reference unit. Native shifts are its positive roots. All arguments on the band allow the entire stationary projection $1_{\{1\}}(T)$. No mean subtraction or unique mixed vacuum is implicit.

Write $L=\bigcup_{j\ge k}a_j\mathbb Z$. Fix one spatial direction, write $U(h)=U(h e_1)$ here, and set $U_j=U(a_j)$. On the simultaneous spectral representation of these countably many commuting unitaries put
\[
 q_j=a_j^{-1}\operatorname{Arg}U_j,\qquad -\pi<\operatorname{Arg}\le\pi .
\]
These are real spectral coordinates. The relation $U_{j+1}^{D_{j+1}/D_j}=U_j$ implies $q_{j+1}=q_j\pmod{2\pi/a_j}$, hence $|q_j|$ is nondecreasing. A bounded sequence is eventually constant. Define $C$ to be the projection onto $\sup_j|q_j|<\infty$ and $D=1-C$. Both commute with all translations and $T$.

**Exact projection by small translations.** For fixed $r>0$ set $m_j=\lfloor r/a_j\rfloor$ and
\[
 M_{r,j}=\frac1{2m_j+1}\sum_{l=-m_j}^{m_j} U(l a_j).
\]
On $C$ its limiting multiplier is $\operatorname{sinc}(r\lim q_j)$, with value one at zero. On $D$ the geometric sum is bounded in modulus by $\pi/((2m_j+1)a_j|q_j|)$ once $q_j\ne0$, hence tends to zero. Dominated convergence twice gives $\lim_{r\downarrow0}\lim_{j\to\infty}M_{r,j}=C$ strongly. On $C$ the action is $e^{ih\lim q_j}$ and is strongly continuous. Any vector continuous at zero is fixed by this double limit. Thus $D$ detects precisely the orthogonal complement of the continuous vectors, without assuming measurability in a real translation parameter.

For $P=1_B(T)$ one obtains the exact test
\[
 \|DPv\|^2=\lim_{r\downarrow0}\lim_{j\to\infty}
    \frac{1}{2(2m_j+1)}\sum_{l=-m_j}^{m_j}
                    \|(1-U(l a_j))Pv\|^2 .                         \tag{2}
\]
All the Wilson limits in (1) precede both limits in (2). Energy cutoffs can be read by spectral calculus from all integer heat moments. By [band equality](../proofs/retained-band.md#3-exact-band-identity) it suffices to use $B=(e^{-g_k},1]$, $g_k=3D_k/(8X_k^2)$, $X_k=\bar\beta+b_G\log D_k$, and a dense polynomial list **at $k$ alone** for the unshifted $v$. Repeat in the three directions, or use cubic symmetry of the law and the full list. Continuity on the three axes implies continuity on $L^3$ by the unitary triangle inequality, then a unique strongly continuous extension to $\mathbb R^3$ by completion.

The [physical subspace](../proofs/retained-band.md#4-physical-words-enter-in-norm) already lies in all three $C$'s by its intertwined real translations. This uses the mixed isometry. It supplies no such conclusion on its orthogonal complement.

## 2. What a discontinuity forces in the actual retained spectrum

Let $W$ be the width of the top endpoint box of $A$ in direction one, bounded by the original width plus $2\delta_i$. The coordinate Wilson transfer, (1) and nesting imply
\[
 \boxed{\quad \langle v, D U(x) U_\perp(y) f(T)v\rangle=0
       \quad (x\in L,\ |x|>W,\ y\in L^2) .\quad}                  \tag{3}
\]
Here $U_\perp$ denotes the other two spatial translations and $f$ can be any bounded Borel function. No exponential clustering, summation over fields or control of derivatives of growing stencils is required.

To see this first take $f(T)=T^l$, $l$ a nonnegative integer. The coefficient **without** $D$ is continuous in $x$ on $|x|>W$. Indeed now use direction one as Euclidean time. On a small interval around such an $x$ the two lifted probes in (1) are strictly separated in that coordinate. Cut in the gap at a fixed grid plane. Reflect the left probe into the positive side with the coordinate conjugation. The right probe can be shifted backward by some fixed grid length $b>0$ and still lie strictly on that side. Its small displacement $h$ now enters through a forward heat factor of length $b+h$. For precision one may take the quotient of **bounded arrays on the top fields**, with fixed lifted supports strictly inside this half-space, by the ordered limit of the coordinate reflected pairing. This is positive by the [two free arcs and the Wilson gauge projection](thermal-wilson-audit.md#1-the-trace-and-the-seam). On the quotient a forward shift $S_h$ for positive $h\in L$ is symmetric and positive, also for an odd number of top steps. Norms of successive shifts are bounded by the cap and log convex by reflected Schwarz, hence nonincreasing. This proves descent and contractivity. The positive roots consequently give $S_h=S_1^h$ for $h>0$, allowing a kernel at zero. In particular $\|S_{b+h}-S_b\|\le 2|h|/(e b)$ for $|h|<b/2$, by scalar spectral calculus. Use the opposite cut orientation when needed. All supports here are fixed in physical coordinates, though they can contain arbitrarily many fine links.

Average the coefficient at $x+h$ as in (2). The double limit gives its original value by this continuity and also its value with $C$ inserted. This proves (3) for every $l$. Moment uniqueness on $[0,1]$ for the complex matrix-element measure gives the Borel assertion. The same proof allows cross terms with a separation of the two different projected support intervals. Only the discontinuous **component** has this bounded range.

**Multiplicity consequence.** Suppose $w=DPv\ne0$ for a cylinder at $k$ and a Borel band $B\subset(e^{-g_k},1]$. Let $Y=(T,U_2(a_k),U_3(a_k))$ denote the heat and the other two coarse shifts, with the subscripts here indicating axes, and let $\lambda$ be its joint scalar measure on $w$. Write $z_j$ for the phase of $U(a_j e_1)$, and $dm$ for normalized Haar on the circle. Then for every $j\ge k$ the joint measure of $(Y,z_j)$ on $w$ is **equivalent** to $d\lambda\,dm$.

In fact its $z_j$ Fourier coefficient measures on $Y$ vanish for $|l|a_j>W$ by (3), using all perpendicular integer translates and all heat moments. Each coefficient is absolutely continuous with respect to $\lambda$ by the spectral theorem. Disintegrating, the conditional measure on the circle has a nonnegative trigonometric polynomial density of degree at most $\lfloor W/a_j\rfloor$ and constant coefficient one, for $\lambda$-almost every $Y$. This follows also by Fourier uniqueness applied to the finite list of Radon–Nikodym derivatives. Such a polynomial is strictly positive apart from finitely many zeros.

Put $b_j=D_j/D_k$. On the cyclic space of $(Y,z_j)$ generated by $w$, removing the density by a square-root unitary leaves a product measure. The coarse observables there are $(Y,z_j^{b_j})$. Splitting the circle into its $b_j$ equal arcs gives multiplicity $b_j$ relative to $d\lambda\,dm$ for these observables. The cyclic space lies in the **same level-$k$ band** by exact retention and commutation. As $b_j\to\infty$, the full coarse joint spectral representation must have infinite multiplicity relative to this product measure almost everywhere. Equivalently it contains $b_j$ mutually orthogonal product-measure copies for each $j$. Separability and the ordinary spectral multiplicity theorem justify the almost-everywhere assertion by taking a countable intersection.

Thus missing even a set of angles of positive Haar measure on each relevant spectator fiber would suffice to kill this defect. More precisely, take a finite maximal spectator measure on the band. If for almost every spectator value the conditional coarse angular measure fails to dominate Haar, or its multiplicity on its absolutely continuous part is finite on a set of positive Haar measure where that density is positive, the defect vanishes there. Otherwise a nonzero $\lambda$ as above would contradict that condition on a set of positive spectator measure. A simpler sufficient test is a missing fixed open arc for the entire band in one axis, with cubic symmetry. The same applies to the stationary space separately. This tests for discontinuity. A continuous representation can itself have large multiplicities and full folded angular support. I have no such exclusion on the actual band.

## 3. A strictly interior counterexample to global diagonal positivity

Use site coordinates $(t,x)$ in the time and first spatial directions, suppressing the remaining two. Set $n=2m$ and $R(t,x)=(x,t)$, $q=t-x\pmod n$. The proposed positive half is $0<q<m$. The line $q=0$ is fixed pointwise, whereas on $q=m$ the reflection acts as translation by $(m,m)$. If the boundary is included, a nonconstant transverse plaquette reading minus its glide already has strictly negative reflected square, by full support. Here is a violation with **neither boundary included**.

For each $z$ put $A_z=\exp[-\beta s(U_{23}(z))]$, where $23$ is the purely transverse plane. Fix the same transverse basepoint throughout. Write $C_n(t,x)=\operatorname{Cov}(A_0,A_{(t,x)})$. Take
\[
 z=(m-1,0),\qquad z'=z+(m,m)\pmod n,\qquad F=A_z-A_{z'} .
\]
All links lie on $q=m-1$. Reflection acts trivially on the transverse indices. Translation invariance and coordinate reflections give
\[
 \mathbb E[(\Theta_R F) F]
       =2\{C_n(m-1,m-1)-C_n(1,1)\}.                              \tag{4}
\]
I claim this tends to a **strictly negative constant** already in the inner limit on the matched trajectory.

For fixed integer $t,x$ the [microscopic Wilson comparison](../proofs/maxwell-local.md) and [its independent check](maxwell-integrated.md) give
\[
 C_n(t,x)\longrightarrow
 C_\infty(t,x)=\big[(1+v_0)^2-c(t,x)^2\big]^{-h_G/2}
                          -(1+v_0)^{-h_G},\qquad h_G=\dim G ,
\]
where $v_0=1/2$ and
\[
 c(t,x)=\int_{[-\pi,\pi]^4} e^{i(t p_t+x p_1)}
 \frac{\widehat p_2^2+\widehat p_3^2}{\sum_\mu \widehat p_\mu^2}
                  \frac{d^4p}{(2\pi)^4},\qquad \widehat p_\mu=2\sin(p_\mu/2).
\]
Indeed take one fixed tree box containing the two plaquettes. At each fixed vector of scaled tree logs the scaled price tends to half the squared linear curvature. The test is bounded, so total variation followed by Gaussian dominated convergence suffices, with no unbounded moment claim. Exterior multiplication by the lattice difference symbol gives the displayed diagonal of the orthogonal projection onto exact curvatures. The Gaussian determinant of the two scalar components per color gives the formula. The running in `LatticeFields.lean:49–54` gives $\beta\to\infty$ and periods in sites much larger than $\beta^{1/32}$, as required.

For $t=x=1$ write the denominator inverse as the integral of $\exp(-u\sum\widehat p_\mu^2)$ over $u>0$. Absolute integration is justified by the bounded original nonnegative multiplier before the phase. Each of the two longitudinal integrals is $e^{-2u}I_1(2u)>0$ by the positive series for the modified Bessel function. The remaining transverse integral has a nonnegative, nonzero integrand. Thus $c(1,1)>0$ and $C_\infty(1,1)>0$. Meanwhile $C_\infty(R,0)\to0$ as the integer $R\to\infty$ by Riemann–Lebesgue.

No microscopic comparison over a half-period is needed. For $0<t\le m$,
\[
 |C_n(t,x)|\le C_n(t,0),\qquad C_n(t,0)\le C_n(R,0)\quad(0<R\le t).
\]
Use the centered real slice multiplier and a simultaneous eigenbasis of the nonnegative coordinate transfer and the spatial shift. The terms at $x=0$ are $|A_{ab}^{\rm cen}|^2\lambda_a^{n-t}\lambda_b^t/Z$. A displacement only adds phases. These sums are log convex in $t$ and symmetric about $m$, giving monotonicity on the first half, with zeros harmless. First fix $R$, then pass to the mesh limit and increase $R$. This makes the far term in (4) vanish and proves the claim. Taking $q=m-d_0$ instead works with every fixed positive integer $d_0$, since the same Bessel argument uses $I_{d_0}$.

This rules out a global half-torus inequality even with a fixed number of sites of clearance on the original weak-coupling Wilson cubes. It leaves open positivity for each **fixed lifted window** after the ordered limits. In (4) the mutual displacement along the seam grows with the period. The insertions are also microscopic and depend on $\beta$. They do not define a counterexample to (2) for a fixed retained $F$.

**Another failed shortcut.** Splitting the Cartesian torus into four equal squares and integrating the other three does not preserve diagonal positivity by a general matrix argument. In an abstract two-state boundary model let $X_{BT,LR}$ be the weight of one square with bottom, top, left, right indices. For order $00,01,10,11$ take
\[
 X=\begin{pmatrix}2&1&1&1\\1&2&2&1\\1&2&2&1\\1&1&1&5\end{pmatrix},
 \qquad \mathcal R(X)_{BR,LT}=X_{BT,LR}.
\]
It is invariant under both axis flips and interchange of axes. The leading principal minors of $\mathcal R(X)$ are $2,3,4,12$. But the three-square environment is $XX^tX=X^3$ in the original ordering. The middle two by two block of $\mathcal R(X^3)$ has diagonal 57 and off-diagonal 66, hence is indefinite. The realignment of the single square involves the reversed order on one boundary pair compared with the positive matrix criterion for a completely positive map. This check concerns the gluing argument alone. Equation (4) is the Wilson result.

## 4. A sufficient comparison that keeps the original law

Here is a way to use diagonal reflection **without** presupposing it on the square torus. Let $d_+=(1,-1)$, $d_-=(1,1)$ in $(t,x)$, so $q=t-x$ increases by two along $d_+$. Write $Z_\square$ for the original partition function. Let $Z_\diamond$ use periods $m d_+, n d_-$ in this plane, leaving the other periods $n$ and the same $\beta$. Both lattices have the same number of sites. This auxiliary torus is used only to estimate coefficients of the original law. In particular its coupling is never shot again. Define
\[
 \mathscr R=Z_\diamond/Z_\square .
\]

For bounded arrays $A_1,A_2$ supported strictly in the lifted strip $0<q<m$, with room to identify all links on both tori, one has
\[
 \left|\mathbb E_\square[(\Theta_R A_1)A_2]\right|
 \le \mathscr R\,
       \mathbb E_\diamond[(\Theta_R A_1)A_1]^{1/2}
       \mathbb E_\diamond[(\Theta_R A_2)A_2]^{1/2}.                  \tag{5}
\]
The two right-hand forms are positive. The same formula holds with the two diagonals interchanged by reversing $x$.

**Derivation.** Use the common infinite cylinder with tangent period $n d_-$ and transverse periods $n$. Cut at $q=0,m$. The second identification across a normal period $n$ in $q$ is by $m d_+$ on the diamond, by $n e_t=m d_++m d_-$ on the square. Thus the open halves are identical. At $q=m$ the square gluing translates the tangent coordinate by $m d_-$, an involution of the boundary circle, while the diamond gluing fixes the boundary pointwise.

Only links along the other two axes lie inside a seam. Keep these variables with their product Haar integrals, splitting all wholly boundary plaquette weights into equal positive square roots. A plaquette involving just one of $t,x$ and a spectator lies on one side, possibly with an edge in the seam. A $tx$ plaquette crossing the seam has opposite vertices on it and two two-link paths $P,Q$ between those same vertices on opposite sides. Its weight is
\[
     e^{-\beta}\exp\!\big((\beta/d)\operatorname{ReTr}(P Q^*)\big).
\]
This is a positive definite kernel on paths. For example use the real and imaginary matrix coordinates with the real Euclidean product, then all tensor powers with coefficients $e^{-\beta}(\beta/d)^l/l!$. The feature vector has norm one. Order the endpoints by the positive tangent step, which the glide preserves. The orientation of the plaquette does not affect its real trace. These are all crossing terms. The cuts are far apart on the tails used here.

Integrating one open half against its interior weights, square roots and the tensor product of the path features gives a vector $\psi(A)$ in the Hilbert space of the two boundary link sets and feature indices. Finite products of norm-one features and bounded weights suffice for Fubini. Gluing on the diamond gives $\langle\psi(A_1),\psi(A_2)\rangle$. Gluing on the original square gives $\langle\psi(A_1),J\psi(A_2)\rangle$, where $J$ translates the second seam variables **and feature indices** by $m d_-$. This is unitary by Haar invariance and permutation of tensor factors. These are unnormalized formulas, so Schwarz gives (5), and taking both readings equal to one gives $\mathscr R\ge1$. The sign issue is the insertion of $J$, which cannot in general be replaced by the identity.

**A scalar sufficient hypothesis.** Suppose along the chosen ordered refinement
\[
                  \mathscr R\le K<\infty                         \tag{6}
\]
on an eventual set of the limiting functional. An ordinary uniform bound on the ordered upper limits suffices after increasing $K$. More locally, the following proof only needs a bounded sesquilinear estimate as in (5) **after passage to the limit** on the spans of the tested arrays and their diagonal translates, including positive normal delays and tangent translations. Constants depending on the initial probe are allowed, provided they are uniform in those translates. The global scalar estimate is convenient but stronger.

For the limiting diamond form take the same quotient as for the coordinate form in §2, now on top arrays with fixed lifted supports strictly in $q>0$. A local array on the original torus is read by its very same function of the lifted links on the auxiliary torus. This requires no history there. Finite sums and translates have bounded caps and eventual room. Tangent translations act unitarily. For $h\in L$, $h>0$, translation by $h d_+$ is symmetric, and positive since translating the pair back by $h e_t$ puts its reflection through $q=0$ again. Equivalently the original pair uses the mirror $q=h$ on the right reading translated by $h d_+$. That mirror is a lattice symmetry and a translate of $R$. This uses no $h/2\in L$ assumption. The same bounded log-convex norm argument gives a positive contraction $S_h=S_1^h$. Even if there is a zero-transfer kernel, for $\operatorname{Re} z>0$ the multipliers $s^z$ extended by zero at $s=0$ are bounded holomorphic operators on that half-plane.

By (5)–(6) the original square pairing descends to a form of norm at most $K$ on the diamond quotient. Its value when the second entry is translated by $h d_+$ with an arbitrary fixed tangent translation therefore extends holomorphically to $\operatorname{Re} h>0$, bounded by $K$ times the two original caps. No positivity of the descended square pairing is required. Alternatively, positive diagonal reflection forms directly in the lifted square limit would give this conclusion using that quotient and $K=1$.

One can bound (6) by an ordinary aspect test. The diamond has a purely spatial period $2n e_x$ and a time period $m$ with a spatial shift of $m$ up to sign, by the same two period vectors. Cartesian transfer therefore yields
\[
 Z_\diamond\le Z(m,2n,n,n)\le Z(m,n,n,n)^2,\qquad
 0\le\log\mathscr R\le 2\log Z(m,n,n,n)-\log Z(n,n,n,n).          \tag{7}
\]
The first inequality drops the unitary in the trace against a positive power. The second doubles a pure spatial period and uses $\sum\lambda^{2n}\le(\sum\lambda^n)^2$ in that direction. Thus **any** uniform upper bound on the right of (7) would do, even much larger than the [purity seed](../proofs/purity.md). The bound is required at the actual growing sides for this particular comparison. The [vacuum scalar issue](purity-rg.md) persists. In particular changing the action separately on the two shapes, or a bound diverging in the outer period, does not establish (6).

## 5. From the two diagonal bounds to a component cone

This is a conditional analytic deduction. Fix $F,A,v$ as in (1). Choose an integer $b$ so large that $\tau_b A$ lies strictly in both $t\pm x>0$ and $\Theta_t\tau_b A$ strictly in both opposite halves, uniformly in the parents. For positive $s,r\in L$ consider
\[
 H(s,r)=\langle v,T^{2b+s+r} U(r-s)v\rangle .
\]
In the top expectation the two readings are $\Theta_t\tau_b A$ and $\tau_b A$ translated by $s d_++r d_-$. In the first diagonal quotient use $A_1=\Theta_R\Theta_t\tau_b A$ and $A_2=\tau_b A$ in (5), translating the second as displayed. The $r$ displacement is tangent, so at fixed $r$ we have a holomorphic extension in $\operatorname{Re}s>0$ with a common bound $M=K\|F\|_\infty^2$. The other diagonal gives the reverse at fixed $s$. **Only these separate bounds on the coefficients are needed** below. In particular full diagonal positivity would be more than necessary.

Cauchy estimates give uniform Lipschitz bounds on compact subintervals of each positive real variable, uniformly in the other real variable. Telescoping gives a jointly continuous extension to the real quadrant. For each new fixed real argument the separate holomorphic extension follows by normal families and uniqueness on the dense real set, with bound $M$. For $a>0$ with $a/2\in L$, take $s=(a-u)/2,r=(a+u)/2$ for $u\in 2L$ first. Because $2L$ need not equal $L$, this alone would give continuity on the wrong subgroup. Instead for **every** small $u\in L$ use $s=a/2$, $r=a/2+u$. Then
\[
  H(a/2,a/2+u)=\langle v,T^{2b+a+u}U(u)v\rangle .
\]
Norm continuity of the positive heat powers at $2b+a>0$ removes the extra $u$ in time. It follows that $T^{b+a/2}v$ is a continuous vector. Thus $Dv$ has no spectral weight at positive transfer. The band is covered immediately. On the entire inductive space there is no atom at transfer zero either. For sufficiently fine $i$ each buffered cylinder can be moved back one native step in the larger space with buffer $\delta_i+a_i$, and the original space includes isometrically there. In the larger space the cylinder is in the range of the self-adjoint native shift, hence orthogonal to its kernel. The smaller space reduces that shift. Apply this to the dense union, as in [the injectivity argument](retained-stability.md#2-collars-isometries-and-the-generator). This proves the claimed continuous extension.

**Component bound.** Let $d\mu_v(E,p)$ be the joint scalar spectral measure for $-\log T$ and the resulting real generator in this direction, $U(x)=e^{ixp}$. By continuity on the real quadrant,
\[
 H(s,r)=\int e^{-(2b+s+r)E+i(r-s)p}\,d\mu_v(E,p).
\]
The next elementary extension argument uses both diagonals. For any real $a>0$ define on $\mathbb R^2$
\[
 G(u,w)=e^{-u^2-w^2} H((a/2)e^u,(a/2)e^w).
\]
Holding the other variable real, each variable separately extends to $|\operatorname{Im}|<\pi/2$. With Fourier kernel $e^{-i(\xi u+\eta w)}$ move the contour of the larger absolute frequency in the favorable direction by $\pi/2-\epsilon$. The Gaussian bounds both the vertical ends and the integral, uniformly in $a,\epsilon$. One may perform the one-dimensional estimate before integrating in the other real variable. Sending $\epsilon\downarrow0$ yields
\[
 |\widehat G(\xi,\eta)|\le \pi e^{\pi^2/4} M
                      e^{-(\pi/2)\max(|\xi|,|\eta|)} .
\]
Fourier inversion is holomorphic for $|\operatorname{Im}u|+|\operatorname{Im}w|<\pi/2$. Divide out the Gaussian and substitute $u=\log(1-z/a),w=\log(1+z/a)$ using the principal logarithms. For $|z|<a$ the two arguments have opposite signs or are zero, and the real part of $(1-z/a)\overline{(1+z/a)}$ is $1-|z/a|^2>0$. Thus the sum of their absolute angles is strictly less than $\pi/2$. On $|z|\le\rho a$ for each $0<\rho<1$, both logarithms stay in a compact subset of this domain independent of $a$. This extends
\[
 f_a(x)=\int e^{-(2b+a)E+ixp}\,d\mu_v
\]
from the real interval $|x|<a$ to its complex disk, bounded on the smaller disk by $C_\rho M$.

For clarity, finiteness of higher moments has not been assumed. Apply the $j$th power of the centered difference operator $(2-\mathrm{shift}_h-\mathrm{shift}_{-h})/h^2$ to $f_a$ at zero. The nonnegative multiplier is $(4\sin^2(hp/2)/h^2)^j$. Fatou followed by the analytic derivative and Cauchy bounds gives
\[
 \int e^{-(2b+a)E}p^{2j}\,d\mu_v
 \le (-1)^j f_a^{(2j)}(0)\le C_\rho M(2j)!/(\rho a)^{2j}.
\]
Consequently for $0<c<\rho<1$ the integral of $e^{-(2b+a)E}\cosh(c a p)$ is bounded independently of $a$. Let $a\to\infty$ and use Fatou on $c|p|>E$, then take countably many $c\uparrow1$. It follows that
\[
                         |p|\le E .                                \tag{8}
\]
A dense list of such $v$ kills the whole complementary projection. The argument is repeated in each spatial coordinate, without identifying rotations of arbitrary retained fields. In particular this would force all stationary vectors to be spatially invariant and give $\|(U(y)-1)1_{[0,u]}(-\log T)\|\le u\|y\|_1$. There would be no spatial folding ambiguity below $g_k<\pi/a_k$ at a sufficiently fine stop. Even a free massless scalar passes (8).

## 6. Controls, scope and reopening conditions

**Off-grid localization.** A tempting use of [the recovery estimate](../proofs/retained-band.md#2-approximation-after-time-translation) is to substitute $F_{j,u}=\sigma_u K_{ji}F$ at a grid carrying $u$, with $K_{ji}$ the conditional pullback. For each nonzero $u$ separately the band identity already puts its projected class in the retained space. It gives no uniform control as $u\to0$ through increasing $j$. The pullback has bounded physical diameter and cap, but the number of input links grows. The regular and forced marker costs, including the exponential of the stencil cover number in [the initialization](retained-stability.md#3-unmasked-inputs-at-any-fixed-finer-level), are not bounded by those two facts. Even identifying common bounded approximating footprints would require relating the **offset-dependent** functions to the aligned one. An additional sufficient estimate is vanishing of the averaged translation error (2) for $T^b v$ for any fixed positive $b$ per test, measured on the band. Inverting on the band costs at most $e^{b g_k}$. This asks for smallness on average over a short interval, with no pointwise rate in the displacement.

**A noisy control with signed coordinate symmetry.** The [independent chain example](retained-stability.md#6-spatial-translations-examples-and-scope) exhibits discontinuity at positive energy. The following variant also allows strictly positive continuous output densities on a compact product alphabet, signed coordinate permutations and arbitrarily fast localization on a dense test list. It illustrates why these properties in isolation do not settle (2). Its alphabet contains infinitely many bits and its top law is artificial.

Use the nested grids with odd subdivisions. For each axis $\mu$ and coordinate $z\in L$ put an independent fair sign $\xi_{\mu,z}$. At level $i$, a site $x$ has one list per axis, indexed by $z$ in the centered cell of width $a_i$ about $x_\mu$. Cell boundaries contain no grid point of $L$, and coarser cells split into finer cells. Work first on the corresponding circles modulo $P_p$ if desired. An output bit for $(x,\mu,z)$ reads the corresponding bit for $(x',\mu,z)$ at the next finer level, where $x'_\mu$ is the finer cell center containing $z$ and all other coordinates are those of $x$. Multiply it by an independent sign of mean $r_i(z-x_\mu)$. The child addresses are distinct across output bits. Use $r_i(0)=1-2^{-i-2}$ and assign the nonzero pairs of opposite offsets, enumerated at each level by $l\ge1$, the values $2^{-l-3}$. The rule is equivariant under axis permutations and coordinate reflections with the lists relabeled. Each site has a continuous strictly positive transition density relative to fair product bits, since the product of factors $1+r_i\,\text{input}\,\text{output}$ converges uniformly with a positive lower bound at fixed $i$. The kernel is local and factors across distinct output sites.

At top level $N$ take the bits equal to their $\xi_{\mu,z}$, or add independent noise of any fixed positive fidelity $d_*<1$ there. Given all hidden signs, each lower level consists of independent noisy bits. For each fixed bit its limiting fidelity is $d_*$ times the product of the $r_i$ along its address (use $d_*=1$ in the noiseless case). This is strictly positive because $z$ eventually becomes a center and the center losses are summable. Given a fixed level, every sign is determined almost surely by averaging its copies over the three transverse grid coordinates. The same holds using only the positive-time half for the three spatial lists.

In the time-reflected pairing on strictly separated halves, the time-list signs on the two sides are disjoint and the spatial signs are common. Conditional independence and reflection give precisely the ordinary inner product of conditional means given all the spatial signs. The same works in every coordinate. Hence every buffered space is the full $L^2$ of the three spatial lists, the embeddings preserve these representatives, and $T=1$. A one-sign vector translates to an orthogonal one for every nonzero displacement in its axis. The coarse angular spectrum and infinite multiplicity here agree with §2.

To check the localization claim, fix a cylinder in finitely many individual bits at a finer level $j$. All used paths to a coarser $k$ are nonbranching and disjoint, and the paths of sufficiently separated reflected tests do not meet. Conditional on the hidden signs and all level-$k$ outputs the tests are then independent. Their conditional means need only finitely many signs and the finitely many corresponding descendant bits at $k$, if present. Each such sign can be estimated from a radius-$R$ box using at least $c_k R^3$ independent copies given the sign, for large fixed $R$ and sufficiently large periods. The elementary exponential bound for a majority of biased independent signs gives error $C_{Fjk}e^{-c_{Fjk}R^3}$. Replacing the needed signs by these estimates and applying conditional $L^1$ contraction gives at most twice the bounded replacement error for prediction given the box versus the entire field. For a pair, apply conditional covariance decomposition given the signs and the coarse field. The first term is zero, and for the second subtract such a coarse-measurable estimator from one conditional mean and bound the other by its cap. A box of radius proportional to the lag suffices on the ordered tails. This gives any fixed exponential rate with probe-dependent prefactors as in the band estimate. Finite-bit cylinders are dense. No analogue of the actual Wilson action, finite-dimensional Lie link, or its special averaged predictor has been proved for this control. It does not contradict the matched physical inclusion.

**Prior art.** [Lüscher](https://bib-pubdb1.desy.de/record/396349?ln=en) gives the classical coordinate transfer construction. [Kazakov and Zheng, §3.2, equations (3.9)–(3.13)](https://arxiv.org/pdf/2404.16925v4#page=20) discuss the diagonal path splitting. [Biskup, §§5.4–5.5, pp. 56–57](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=56) explicitly warns about simultaneous direct and diagonal torus reflections and changes the period geometry in a thermodynamic chessboard argument. That pressure comparison does not give (6) at fixed bare action in the ordered limits here. The continuation in §5 is a special case of the ideas behind [cross theorems for separate analyticity](https://ems.press/books/etm/94), with the Fourier argument included to specify the disk and uniform constant. Compare also the use of heat bounds for a basis of normals in [the November manuscript, §42.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=377), which there uses continuous rotations on the physical words. No priority claim is intended.

The remaining question is whether the matched bounded pullbacks satisfy (2) with zero right side. Routes that would settle it include the measured multiplicity exclusion in §2, a uniform comparison (5) on the indicated translated spans, or the separate half-plane bounds for $H$ directly. The gliding-seam example rules out one global premise, leaving all three local routes open. None establishes positive energy separation from the vacuum.
