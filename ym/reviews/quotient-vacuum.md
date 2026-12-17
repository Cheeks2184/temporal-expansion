# Central quotients and the local Yang–Mills vacuum

Independent research review, 16 December 2026, GPT-6.3 Astra. Base revision `60b15c4c9f2e39c0269ea2306ddd4a2fe70993b2`. I examined the [local repair](../proofs/plaquette-healing.md), [flux obstruction](plaquette-healing.md#5-nontrivial-central-quotients), [word criterion](../proofs/window.md), [phase test](phase-selection.md), [coarse readings](coarse-information.md) and the working [retained-grid proposal](../proofs/retained-gap.md). I did not audit its dynamical hypothesis. This is an analytic argument requiring independent review, with source inspection and no kernel replay.

**Decision.** For the local vacuum and identification tests stated by Jaffe and Witten, one fully identified gapped witness per simply connected compact simple group suffices for every **connected** form. The same local witness works. Section 2 gives a quotient regularization with exactly those readings in the liftable sector. Section 3 gives a stronger conditional argument for summing **all** obstruction classes with positive weights at zero discrete angle. It preserves the support of the phase measure under stated cover hypotheses. None of these statements identifies the November faithful Wilson run for the quotient with the cover run. Nontrivial component actions require another step (§5). No gap estimate is supplied here.

## 1. What descends without a lattice comparison

[Jaffe–Witten, pp. 2, 5–7, especially §4 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) specify a theory on flat four-space, a local gauge-invariant polynomial correspondence with renormalization subtleties, the ultraviolet singularities, stress tensor and OPE, axiomatic strength and a strictly positive **finite** physical spectral edge. They allow an invariant quadratic form in the action. They list extension to arbitrary four-manifolds and confinement among further problems. I find no prescribed lattice action, sum over torus bundles, charged-line spectrum or identification of theories on punctured spacetime. This reading of the explicit tests is not an advance ruling by CMI on physical correspondence.

Let $K$ be a simply connected compact group with simple nonabelian Lie algebra, $\Gamma\le Z(K)$ finite, $G=K/\Gamma$ and $q:K\to G$. These exhaust the connected compact simple Lie forms by the universal covering theorem. Transport the bracket and invariant quadratic form by $dq$. In a fixed faithful unitary cover realization of dimension $d$, use $-\operatorname{ReTr}(XY)/d$. It need not be the trace of a representation of $G$. Any other invariant positive form on this simple algebra is a positive multiple, with a corresponding conversion of coupling and field coordinates required. Fix the same continuous angle (zero for the positive Wilson example), physical reference length $\ell_0$, coupling convention and renormalization scheme.

* Every smooth bundle on $\mathbb R^4$ trivializes. Every smooth gauge map there lifts, uniquely after choosing a lift at one point, by the lifting criterion and local diffeomorphism property. The ambiguity acts trivially on connections. In these trivializations the spaces of smooth connections modulo effective gauge transformations coincide. On a ball the same proof applies to germs. The images in the adjoint group are identical. Hence all invariant curvature jets, relations, covariant derivatives and engineering filtrations coincide. This argument uses invariance under simultaneous conjugation and works without a trace-generation theorem in any selected representation.
* Perturbative pure local vertices, contractions and invariant insertions use this metric Lie algebra. Transport a scheme for precisely these data, including mixing and contact prescriptions. Color-index expressions agree graph by graph. This transfers whatever correspondence was proved for the cover. It cannot promote a finite-order comparison or an unaudited formal reference to a full identification.
* Given a **complete** cover solution to the local tests in one vacuum, use its full filtered field spaces with the above classical identification, its quantum fields, common domain, distributions, continuation, Ward implementation and OPE data unchanged. Every local test has the same inputs. Equivalently the map on all smeared field words applied to the vacuum preserves every Gram matrix, factors through the null spaces and is unitary by cyclicity on both sides. It intertwines translations, the vacuum projection and all spectral projections. With time last and $\hbar=c=1$, the edge of $H$ on $\Omega^\perp$ is unchanged in $\ell_0^{-1}$, including finiteness. No new sector orthogonal to the cyclic local words is adjoined.

This is an existence implication for the stated local problem. The smooth argument alone would say nothing about measures on rough connections. The witness argument uses a complete quantum theory as input. Neither gives uniqueness among all completions. In particular, $H^2(S^4;\Gamma)=0$ also permits lifting after compactification, but $\pi_3(K)\simeq\pi_3(G)$ survives. Framing, winding and instanton number cannot be discarded by invoking contractibility of the open chart. The local argument keeps the chosen vacuum and its boundary prescription.

## 2. A regulator which realizes the quotient locally

Here is a second, constructive version if the input solution comes from the cover Wilson trajectory. Give the oriented links $U_e$ of a finite four-dimensional cubical complex values in $K$ with inverse on reversal and probability Haar per positive link. Add a multiplicative $\Gamma$ two-cochain $B$ with $\delta B=1$ on every cube. Use counting measure on these cocycles and the weight
\[
  \prod_f w(B_f^{-1} U_{\partial f}),\qquad
  w(V)=\exp\{-\beta(1-\operatorname{ReTr} V/d)\}.
  \tag{1}
\]
There is ordinary vertex gauge invariance and one-form gauge invariance
\[
             (U,B)\longmapsto(\lambda U,(\delta\lambda)B),
             \qquad \lambda\in C^1(\Gamma).
\]
Here $C^1(\Gamma)$ denotes cochains on the displayed complex. The redundant volume is constant for normalized expectations. Projecting links gives $G$ links. Equivalently choose any lifts of those links and sum over $B$ with (1), independent of the lift choices. The closed finite two-form describes the obstruction to lifting, with no propagating local field of its own. We allow all obstruction classes and take no discrete topological phase. On rough configurations $B$ is additional data. The projected links alone need not determine it.

For every cover gauge-invariant cylinder $F$ supported inside a filled box $D$, choose $\delta b=B|_D$ and set
\[
                         F^\downarrow(U,B)=F(b^{-1}U|_D).
\]
A different $b$ differs by a one-cocycle, hence a vertex coboundary there. This proves independence, one-form invariance and compatibility with restrictions, products, translates and reflected conjugation inside a common contractible chart. Use a contractible hull even for a disconnected or hollow stencil. It may be chosen of fixed lattice size for a fixed microscopic token, once the period fits. On such a box this is a bijection of invariant cylinder algebras by setting $B=1$ in the inverse direction. It includes the *actual* counterterms and linear combinations. Replacing a fundamental trace by an adjoint trace instead would generally change its value.

On a contractible complex, or in the sector $[B]=0$ on any complex, the change of variables $U\mapsto b^{-1}U$ with a global primitive reduces **each** integral to the cover integral. The number of cocycles in a class is $|\operatorname{im}\delta_1|$, independent of the class. On a four-torus the classes are $H^2(T^4;\Gamma)\simeq\Gamma^6$. Write $Z_\alpha(F)$ for the unnormalized integral in one representative of class $\alpha$ with $F^\downarrow$ inserted, $Z_\alpha=Z_\alpha(1)$. The full expectation is $\sum_\alpha Z_\alpha(F)/\sum_\alpha Z_\alpha$. The equality $Z_0(F)/Z_0=\langle F\rangle_K$ is exact, even though residual flat one-cochains act on winding loops. Fixing this class is a global choice on the auxiliary torus. It does not set an instanton number, project onto a fixed electric flux, or compute the full sum.

Use precisely the cover $P_p D_N$ cubes, mesh $\ell_0/D_N$, period $\ell_0P_p$, tuned $\beta_{Np}$ and labels of [the word criterion](../proofs/window.md#1-regulated-question-and-units). Mesh first at fixed period, then the same selected increasing periods, then any train separations. In the liftable sector all separated point and corresponding smeared limits coincide, and the same character can be chosen, with identical local reconstruction. There is no change of witness or interchange of limits. This alone suffices for a quotient realization with this choice of finite-volume sector.

**Line test.** A $K$ irrep with central character $\xi$ on $\Gamma$ descends as a genuine Wilson representation exactly when $\xi=1$. Otherwise its loop in (1) needs, for example, a spanning surface with factor $\xi(\prod_{f\in S} B_f)^{-1}$ in consistent orientation. Changing the surface measures the closed flux. A homologically nonbounding contour need not have such a surface. Removing a magnetic line can leave a linking two-sphere supporting nonzero class. Already in $SO(3)$, rotations by $\pi$ about perpendicular axes commute and their $SU(2)$ lifts anticommute, giving a flat torus example with nontrivial obstruction. None of these facts contradicts the ball calculation. Nor do we construct renormalized continuum line or disorder operators. On a general four-manifold the obstruction is only part of the bundle data.

## 3. Stronger conditional result for the full flux sum

**Candidate theorem.** On the adapted positive regulator (1), under the following cover inputs, every common ordered accumulation of the class readings normalized by **$Z_0$** has the form
\[
  L_\alpha(F)=\int_X f_\alpha(\chi)\,\sigma_F(\chi)\,d\nu(\chi),
  \qquad 0\le f_\alpha\le1,\qquad f_0=1
  \quad(\nu\text{-a.e.}).
  \tag{2}
\]
Here $F$ ranges over finite linear combinations of separated local words including the unit, $\sigma_F$ denotes their whole-word cover phase readings and $\nu$ the cover mixture. No uniform lower bound for any particular twisted $Z_\alpha/Z_0$ is assumed. In particular the full normalized local limit is the same family of phases with probability
\[
       d\nu'=\frac{\sum_\alpha f_\alpha}{\int_X\sum_\alpha f_\alpha\,d\nu}\,d\nu,
       \qquad |\Gamma|^{-6}\le d\nu'/d\nu\le|\Gamma|^6 .
       \tag{3}
\]
Thus even a chosen support character of zero individual probability survives. When there is only one observable phase all normalized full-sum limits coincide with it. In a mixture the weights may change. Equation (2) makes no prediction for the normalized conditional state of a sector whose relative weight goes to zero.

### Cover inputs

1. Use the above untwisted cover trajectory, ordered convergence of local moments uniformly on compact separated configurations, and eventual closure of the microscopic labels under translation, ordinary conjugation and signed coordinate transformations. Reflection $\Theta_i$ includes conjugation, pullback with inversion of reversed links and the resulting tensor-index action. Use smooth separated phase readings on compact metrizable $X$, continuous in character, separating characters, with full-support probability $\nu$ and the stated mixture law.
2. Each phase has ordinary conjugation and coordinate covariance with the transported labels. After moving $F$ into the positive $i$ half-space, for $s\to\infty$ one has
\[
       \sigma_{(\Theta_i\tau_{s e_i} F)(\tau_{s e_i}F)}
                         \longrightarrow |\sigma_F|^2
                      \quad\text{uniformly on } X.                 \tag{4}
\]
The left side is a reflected heat matrix element at distance $2s$. In the covariant slab realization with one-dimensional zero-energy space it decreases to the right side by the spectral theorem, with no gap needed. Dini's theorem applies along integer shifts by continuity and compactness. Use the slab realization for arbitrary separated clusters and their finite sums, rotating the distinguished axis. This matters because the reflected pairs in one direction can have coinciding coordinates along the next cut. A theorem solely for strictly time-ordered points would require an additional extension argument.
3. On arbitrarily fine common grids $h=1/D_j$ for each finite family of slots, assume bounded local gauge-invariant substitutes $B_k(O)$, distinct from the cocycle variable in (1), with supports strictly within the centered $h$ cells. Their suprema are uniform in $N,p$ at fixed $k$, possibly diverging with $k$. In the untwisted, centered replication seminorm $z_h$ assume uniform boundedness of $z_h(O)$ and $z_h(B_k(O)-O)\to0$ on ordered tails, including literal translated and reflected copies. Use the untwisted chessboard bound by the product of roots in distinct cells. This is stronger than an estimate only on two **averaged** untwisted correlations. It will be used just to establish the sign in (2).

### Cutting a twisted torus

Let $\alpha^{(i)}$ erase all components containing axis $i$. Write the remaining flux as a static transverse cocycle repeated on every slice. The erased components can be placed on a single time seam normal to $i$ as a flat transverse one-cochain $\lambda$ of the prescribed three holonomies. These representatives exist by placing each transverse holonomy on its wrap and each transverse two-flux on the two corresponding wraps, with inversions as needed. They realize the six periods, which classify the cocycle. Choose two opposite site seams, one at the reflection plane and one at half the period. Keep all sources strictly inside the two halves. In this paragraph $i$ plays the role of time.

Put $l_\alpha(F)=Z_\alpha(F)/Z_0$. For $F,G$ in the same open half, one has
\[
 |l_\alpha((\Theta_i G)F)|^2
 \le l_{\alpha^{(i)}}((\Theta_i G)G)\,
     l_{\alpha^{(i)}}((\Theta_i F)F).
 \tag{5}
\]
Indeed condition on transverse links $x,y$ of the seam slices. Give the seam plaquettes half weight on each side. Integrating a half with insertion $F$ gives a square integrable kernel $K_F(x,y)$ in product Haar. Without the normal twist the other half gives $\overline{K_G(x,y)}$ by reflection. With the twist on its last layer the boundary argument $y$ in one kernel is replaced by $\lambda y$ or its inverse. This realizes precisely the extra central factors in the crossing plaquettes. Flatness leaves the transverse seam weights unchanged, and Haar makes this substitution unitary. The local primitives inside the open halves can be taken consistently by restriction and reflection. Cauchy–Schwarz gives (5), including the common normalization. Summing all normal twists at fixed transverse class averages a unitary action to a projection on gauge-invariant seam functions (choose wrap representatives multiplicatively). Thus the sum has the site reflection positivity test. Individual normal twists need not have it.

Taking $F=G=1$ gives $0<Z_\alpha\le Z_{\alpha^{(i)}}\le Z_0$ by iteration. Taking $G=1$, reflect $F$ into a disjoint copy, then reflect the resulting product along a second axis, then a third. For a bounded physical support all three fixed planes can be chosen outside it, with opposite seams far away. At each stage the new axis still fits a half-period. Denote the operation by $D_i F=(\Theta_i F)F$ with plane understood. Every two-index component has been erased after three distinct axes. Hence
\[
             |l_\alpha(F)|^8 \le l_0(D_3 D_2 D_1 F).
             \tag{6}
\]
The subscript numbers enumerate the chosen axes. Distinct reflected copies never collide. No bound on a bare coincident moment was used.

### Limits and the sign of the weights

For each fixed separated finite list take the planes a fixed physical distance away, rounded to sites. The right side of (6) converges on the untwisted ordered limits. To see that there are common accumulations, first use a countable set of grids, basis tokens and coefficients. At a fixed sufficiently large period extract a common mesh subsequence by boundedness and diagonalization, then extract a volume subsequence along the prescribed cover refinement. Each test needs only the eventual large periods on which its cuts fit. To extend from dense positions, apply (6) to the difference of two placements of the same word. Its expansion on the right contains only terms with one of the two placements in each reflected box. On any small compact neighborhood of separated placements the terms remain uniformly separated, and the alternating sum vanishes at coinciding placements by continuity of the **untwisted** limit. The same argument applies first at fixed period and then to the resulting rows, by the two compact-uniform convergence hypotheses. Finite covers give uniformity on compact separated sets and ordinary Riemann passage for compact separated tests. Thus a further extraction suffices. This does not assert a full mesh limit in a twisted sector at a fixed period.

For any such limit take the third reflection plane to infinity first, then the second and then the first, always after mesh and volume. Translation invariance and (4) imply
\[
                      |L_\alpha(F)|\le \|\sigma_F\|_{L^8(\nu)}.
                      \tag{7}
\]
The linear span of $\sigma_F$ is uniformly dense in $C(X)$. It is unital, separates characters, and is closed under conjugation. Its uniform closure contains squares of moduli by (4), hence products by polarization and conjugation. Use Stone–Weierstrass. It is enough to use the nested grids in input 3, since integer shifts preserve them and continuity of each character on separated configurations gives separation already there. A finite union of these grid lists fits one sufficiently fine grid, by divisibility of the denominators. This ensures the same density statement for the grid tests used in (8).

Consequently $L_\alpha$ is well-defined on these signatures and extends to a bounded functional represented by a finite measure $\mu_\alpha$ on $X$ (also with an $L^{8/7}(\nu)$ density by (7)). It is real on real functions by ordinary conjugation. For $F=G$ in (5), translate far into the half-space and use (4) on both limiting functionals. This gives
\[
            |\mu_\alpha(|\sigma_F|^2)|
                  \le \mu_{\alpha^{(i)}}(|\sigma_F|^2).
\]
Uniform approximation of square roots and iteration imply $-\nu\le\mu_\alpha\le\nu$. An argument for nonnegativity is still necessary. Ordinary positivity of the cutoff density cannot be applied directly to coincident products of renormalized fields.

Fix a grid word sum $F$ and replace its slots by input 3, giving $F_k$, extended to the quotient by the same local rule. For two sufficiently separated grid translates $x,y$,
\[
 \left|l_\alpha\big(\overline{(F_k)_x}(F_k)_y-\overline{F_x}F_y\big)\right|
 \le \epsilon_{F,k}\longrightarrow0.
 \tag{8}
\]
Indeed telescope each product one slot at a time. For a single term apply (6) at the cutoff, with planes through grid sites chosen outside both clusters, with margins, so that all eight copies use distinct centered cells. The torus is taken large for each fixed placement. The untwisted chessboard bound gives eight small difference roots and bounded roots for every other slot. Taking the eighth root and adding the finitely many terms gives (8) with a constant independent of the separation once the planes fit. The literal reflected copies of the same substitutes suffice. No approximation in the twisted law was assumed.

Take $r$ translates along the time grid spaced by $t$. The integral of the ordinary modulus squared of their $F_k$ average against the positive twisted density divided by $Z_0$ is nonnegative. Its diagonal is at most $C_{F,k}^2/r$ since $Z_\alpha/Z_0\le1$. Replace the off-diagonal terms by (8), take the mesh and period subsequences at fixed $k,r,t$, then let $t$ tend to infinity along the grid. Each off-diagonal phase reading tends uniformly to $|\sigma_F|^2$. This follows by the same heat projection as (4), using polarization for the two possibly different half-words and ordinary conjugation. Thus
\[
       0\le C_{F,k}^2/r+(1-1/r)\mu_\alpha(|\sigma_F|^2)+\epsilon_{F,k}.
\]
Send $r\to\infty$ first, then $k\to\infty$. Density gives $\mu_\alpha\ge0$. Since $\mu_0=\nu$, this proves (2) and (3). Whole-word readings determine the reweighted train moments by the same heat projection for any fixed finite train (or phase clustering with uniform slab bounds). The local phases themselves need no new reconstruction. In particular choosing the same identified character does not require a mass estimate uniform over the mixture. The argument gives no equality of the two mixtures without another input.

### Where the hypotheses enter the November source

I used the cached [4 November tree](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) at `c1bb5a5566b2bad9d593980d470439f815895317` (Apache 2.0). Paths below are relative to its Lean directory. The [15 November exposition](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf) is a separate source at `6ca21d98b4022263fd7f2a3de5b5913b8495ee02`. Correspondence of all internal statements with the elected formal objects is not certified here.

* [Geometry](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Geometry.lean#L16-L46) uses a closed unitary matrix image and nonabelian simplicity of its actual real Lie algebra. [FreeFields](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/FreeFields.lean#L25-L56) uses the normalized trace frame, free on-shell curvature jets and invariance under **every** element of that image. [WilsonLattice](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonLattice.lean#L21-L65) specifies the literal matrix weight and finite moments.
* For input 1 see YangMills/FiniteVolume.lean, Existence.lean, Phases.lean and PerturbativeMatching.lean, especially the common MatchedRun. The public LatticeFields.lean gives time reflection. For **all** signed axes see [YM/Source/Construction.lean, lines 69–114](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Source/Construction.lean#L69-L114), YM/Extraction/LatticeFamily.lean and YangMills/WilsonProof/PublishedLattice.lean lines 11–31 on the elected run. The same actual cylinders are used above.
* For input 2 see manuscript §§42–44, notably (42.7)–(42.9), Corollary 43.1 and the phase slab bounds, with zero-space uniqueness in §46. For input 3 see (23.9)–(23.12) and the proof on p. 340 of Lemma 33.1, specifically the replicated **difference** estimate before the pair estimate. The [internal source analysis, §§2–3](coarse-information.md#3-retaining-the-actual-coarse-functions-in-the-approximation) locates the masked lenses, support, arbitrary finite slot choices and simultaneous small roots for the published run. Use those witnesses. The sign proof above adapts §43 by first removing the twists in the error bound. An appeal only to the public continuum conclusion or the final pair estimate (33.1) would leave a gap.

## 4. What cannot be transferred

The quotient trajectory built into the November theorem has its own faithful matrix image, free frame, Wilson action, shooting parameters, insertions and refinements. A representation downstairs pulled back to $K$ has kernel containing $\Gamma$, so for nontrivial $\Gamma$ it cannot be the faithful cover image. Even the *projected* Wilson distributions need not agree. On a single open plaquette with $K=SU(2)$, write $u=\operatorname{Tr}_2 U/2$. Summing over the two lifts gives density proportional to $\cosh(\beta u)$ downstairs. The faithful defining $SO(3)$ weight instead gives $\exp(\beta'(4u^2-1)/3)$ up to a constant. The nonzero $-\beta^4 u^4/12$ term in $\log\cosh(\beta u)$ rules out equality for any $\beta>0$ and any $\beta'$. On a lattice with cubes the cocycle constraint also prevents independent plaquette summation. This counterexample concerns finite regularizations only.

Even direct projected links can have nonextendible flux on a bounding sphere when the interior is rough, as in the [repair counterexample](plaquette-healing.md#5-nontrivial-central-quotients). Closure of the **added** $B$ in (1) does not imply closure everywhere of nearest-lift diagnostics computed from projected links. Repair and any retained-grid decay test in this reduction operate **upstairs**. They do not transfer to the actual quotient Wilson ensemble by this argument.

To transfer the edge to an independently prescribed continuum witness, a sufficient additional theorem would identify all separated ordered vacuum word pairings, with compatible labels, adjoints, translations, physical units and cyclic coverage in the two selected vacua. Gram completion then intertwines the semigroups. Even equality to all orders in a short-distance expansion is not such a theorem. An unobserved decoupled massless field could lower the edge of an enlarged Hilbert space without changing any old readings. Averaging vacua can leave extra invariant vectors. Neither maneuver is allowed in §1.

## 5. Disconnected compact groups

The Clay text does not resolve every convention for “simple”. Under the usual connected simple Lie group convention §1 covers all global forms. Under the November Lie-algebra test a compact group $H$ with identity component $G$ and finite component group $D$ is also admitted. On a ball the component of a smooth gauge transformation is constant, and the induced action on $G$-invariant jets factors through $D\to\operatorname{Out}(\mathfrak g)$. If it is trivial, the local test is unchanged. In general the required labels form the **fixed** subspaces, which can be proper. For example complex conjugation of $SU(3)$ negates the nonzero invariant $i\operatorname{Tr}(F_{12}^3)$ in anti-Hermitian coordinates. It is forbidden after adjoining that automorphism.

**Sufficient additional hypothesis.** The connected solution has a filtered component action matching that on jets, preserving the unit, stress, adjoints and spacetime action, and an equivariant full OPE and UV identification on the chosen field spaces. A vacuum-preserving implementation suffices with those compatibilities. In fact the following restriction argument only needs the invariant labels to be closed under the listed operations, including the full OPE, with the required filtered correspondence.

Take the closed cyclic span of words of invariant labels on the original vacuum. It reduces the Poincaré representation since these labels are stable, hence inherits the cone, unique vacuum and a gap **at least** the original gap. Restrict to the invariant word domain for field operations. Locality, temperedness, positivity, Ward identities and analytic continuations restrict. Equivariance makes OPE outputs on invariant inputs invariant at each finite truncation. Finite-group averaging is an exact projection on each filtration and quotient. No nonzero label disappears merely by restriction. A compactly smeared field killing the vacuum commutes on the common local domain with fields in a spacelike separated open set, hence kills a dense set by Reeh–Schlieder and vanishes there as a closable operator with zero closure. Apply this to all compact smearings of a putative null label. In particular a nontrivial stress reading persists and ensures finite positive spectral weight. One need not identify this cyclic span with the entire fixed-vector space. A free massive real scalar restricted to even fields illustrates the need for an inequality on gaps. Its one-particle state disappears and the Wick square detects the two-particle threshold.

**Objection left open.** A bare existential assertion for each simply connected group does not exhibit equivariance of the renormalized OPE under diagram automorphisms. Even choosing a faithful sum of a representation's automorphism orbit to make the cutoff action symmetric still requires checking the fields, mixing and continuum coefficients in the same construction. Leading free-field symmetry is insufficient. For two independent massive free scalars of unequal masses the symmetric inputs $\phi_1+\phi_2$ and $:\phi_1^2:+:\phi_2^2:$ have a single-contraction term containing $(C_{m_1}(x)-C_{m_2}(x))(\phi_1-\phi_2)(0)$, with $C_m$ the massive Euclidean propagator. The leading massless kernels agree, yet an odd output remains. This control tests the inference only. It supplies no Yang–Mills counterexample. No splitting of a general disconnected extension, classification of its twisted bundles, or recovery of its line sectors is assumed.

## 6. Prior art and disposition

* [Aharony, Seiberg and Tachikawa, v5, pp. 1–2 and §1](https://arxiv.org/pdf/1305.0318v5#page=2) already state the local independence on flat space and distinguish line choices. [Gaiotto, Kapustin, Seiberg and Willett, v2, §§4 and 6 and App. B](https://arxiv.org/pdf/1412.5148v2) explain higher-form gauging, discrete choices and background fields. These are physical precedents, without a constructive vacuum convergence theorem for the trajectory here.
* [De Forcrand and Jahn, v3, §§2–4](https://arxiv.org/pdf/hep-lat/0211004v3#page=5) give the constrained $SU(2)$ identity, local cube and global twist constraints, and discuss monopoles. [Abe, Morikawa and Onoda, v2, (4.5)–(4.9)](https://arxiv.org/pdf/2304.11813v2#page=14) give lattice one-form transformations and flatness. [Abe and Morikawa, v1](https://arxiv.org/pdf/2501.11438v1) study the coupled two-form numerically. [Kanazawa, v3](https://arxiv.org/pdf/0808.3442v3) develops twist inequalities by reflection positivity. Compare the [project electric projection](bulk-comparison.md#5-gauge-projection-and-the-question-left-open) for trace costs. I claim no novelty for the regulator, seam method or local physics principle.
* [Arias-Tamargo and Rodríguez-Gómez](https://doi.org/10.1007/JHEP04(2023)093) discuss disconnected-group defects. [Chen, Duan, Jia and Lee, December 2026](https://arxiv.org/abs/2612.01496) analyze a partial-center quotient with a mixed anomaly **assuming** a gapped confining regime. Nontrivial infrared topological data are compatible with the narrow local question. [The 25 November committee statement](https://www.kitp.ucsb.edu/sites/default/files/4th-Statement-About-Quantum-YangMills-Theory_Nov-25.pdf) explains why target correspondence needs a separate audit. The Clay PDF checked locally has SHA-256 `3558403ca14c11e382f73a09e548222708540bfdf478cf96aa11c52d43e23e09`. External texts are linked only under their respective terms, with no reuse license inferred for the manuscript or scans.

**Next adversarial checks.** Try to break (5) with simultaneous spatial and temporal twists, (8) with several reflected microscopic slots, and the passage from ordered accumulations to support in (3). For disconnected groups demand the actual component action on the filtered OPE or prove closure directly. A gap and a complete physical identification for any chosen cover witness remain independent tasks.
