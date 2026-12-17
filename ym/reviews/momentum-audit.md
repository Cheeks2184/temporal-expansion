# Audit of the timelike hole and a retained spectral test

16 December 2026, independent adversarial review. Base `961b04e4f727d2dbd4138f5434475762fcc9102e`. I examined these working copies by SHA-256.

* [Momentum hole](momentum-hole.md), lines 1–105, `c815d48dc15ae6b21c05a1c69dd55143ead9ced24efaac153f46df593fffca2f`.
* [Retained band](../proofs/retained-band.md), especially (2) and (9), `7adbb12d8c432feb2b9f7febdb27dcf2ab978da7a95a9a3a2b2c611e3f11afd5`. **I take (9) as a hypothesis.** This review does not certify its derivation.

**Verdict.** The polynomial-domain convolution proof passes. The proposed common lower bound passes, with a quantitative improvement below. A weaker test at the same point allows a continuous shell through the point, a positive error and finitely many exceptional modes. These extensions are arguments of this review for separate scrutiny. No Wilson estimate of any of these quantities is supplied.

## 1. Checks against the source and attempts to break the proof

I read the local November sources at `c1bb5a5566b2bad9d593980d470439f815895317` (Apache 2.0), with no tracked differences in the four public files below. This checks definitions, without replaying the construction. Use one witness of [ContinuumLimit](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Existence.lean#L20-L46). For the retained application keep the simply connected compact simple group, faithful representation, normalized Haar Wilson law at $\beta_{NpN}$, blocking and buffer of [retained band §1](../proofs/retained-band.md#1-inputs-and-spaces). Take the cutoff limit at each fixed selected period, then the increasing periods on that same refinement. Use the time-zero reflection with link reversal and conjugation. Only then work in a single character representation for the Minkowski argument. Time is last, the metric square is $E^2-|p|^2$ and $H=\ell_0 H_{\rm phys}$, $P=\ell_0 P_{\rm phys}$. Write $d=\inf(\sigma(H)\cap(0,\infty))$ as in the [physical problem, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6).

**Domain objection.** W1 alone states continuity in a single test on a fixed domain vector. Iterating that assertion through an unbounded operator would be unsafe. Here [FieldSystem, DomainAxioms and the adjoint identity](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L62-L119) combine with [PhaseSource.surface and tensor](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L89-L149). Every cross inner product is the value of one continuous joint Schwartz functional on the reversed, adjointed first test list joined to the second. The tensor test is unique pointwise. Its Schwartz seminorms are bounded by finite products of individual seminorms by separating the polynomial weights and derivatives. Thus all four terms in a squared norm difference converge under simultaneous approximation or translation. Smooth expanding compact cutoffs give a total set. The adjoint moves need only the form identity on the common domain, including its conjugate for the reverse move. The argument requires neither essential self-adjointness nor spectral invariance of the domain.

**Vacuum objection.** The [PVM, coordinate action and W0–W3](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L125-L277) fix the spectral representation by polarization, with [Mathlib's positive exponential](https://github.com/leanprover-community/mathlib4/blob/81a5d257c8e410db227a6665ed08f64fea08e997/Mathlib/MeasureTheory/Measure/CharacteristicFunction/Basic.lean#L124-L129). W2 fixes the vacuum and preserves the domain in both directions since inverse coordinates exist. W0 tests invariance under *every translation*, even for vectors outside that domain. The fixed space is $E(\{0\})\mathcal H$ by Fourier uniqueness, also the zero-energy space by the cone. It is exactly the vacuum line. In a mixture, complementary central projections $A,B$ can have nonzero vacuum norms with $AB_z\Omega=0$ for every $z$. This would falsify the claimed factorization if used before phase selection.

**Locality and averaging objection.** Translation labels are fixed by PhaseSource. For each fixed translation $y$, the spacelike support of the averaging density has positive distance from the closed nonspacelike set. All compact support offsets divided by $R$ tend uniformly to zero. W3 therefore allows $B_z^\sharp$ to cross both $A^\sharp$ and $A_y$ for $z=Ru$ at large $R$. The remaining pair is $B_z^\sharp B_{z+y}\Omega=U(z)B^\sharp B_y\Omega$. The bra in (1) is indeed $A_y^\sharp A\Omega$ with the inner product linear on the right. At $y=0$ this bounds $\|AB_z\Omega\|^2$ by $\|A^\sharp A\Omega\|\,\|B^\sharp B\Omega\|$ uniformly on the scaled support. Unitarity makes this a bound for **all** $y$ at that same cutoff in $R$, even though the commutations at $y$ need a later cutoff. The integrands are continuous by the domain check above.

The four-dimensional multiplier $\int\rho(u)e^{iR k\cdot u}du$ has modulus at most one and tends to $1_{\{0\}}(k)$. Integrating the squared difference against each finite diagonal measure proves strong convergence. No uniform convergence near $k=0$ is needed. Rank one gives the product of the two characteristic functions with the same sign. The preceding bound times $|h(y)|\rho(u)$ is integrable for the inverse Fourier test in (3). This justifies Fubini and dominated convergence without moving a field through a spectral filter. The conclusion concerns continuous momentum tests. **It gives no convergence on arbitrary Borel sets or lower bounds on individual spectral densities.**

**Support and phases.** Two nonzero open spectral projections can be hit by two compact word polynomials independently by totality. A nonnegative smooth test at least one on the sum of two small balls then proves additivity exactly as claimed. For the final averaged test in the reviewed file, [the compact metric character space](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L30-L56) and [full support in Reconstructed](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L133) matter. Phases.characterContinuity applies to the joint real boundary, and the adjoint labels agree. For a fixed polynomial its norm squared is continuous in the character. Its maximum times $|h(y)|$ dominates Fourier inversion. A nonnegative continuous expectation with zero average vanishes everywhere, one polynomial at a time. No uncountable intersection of full-measure sets is required.

**Threshold and nonvacuity.** The coordinate action gives the dual Lorentz transformations $\Lambda^{-T}=J\Lambda J$ with $J=\mathrm{diag}(-1,-1,-1,1)$. The cone bounds spatial momentum on bounded energy intervals. For $M>2d$ there is a **support point** with $0<E<M/2$. Its orbit supplies two opposite spatial momenta of energy $M/2$, including for a null orbit. Their sum and boosts cover mass $M$. Closedness supplies the endpoint $M=2d>0$ and, at $d=0$, the whole cone. No eigenvector at a specified momentum is required. The [selected trace test](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L177-L197) makes the centered trace independent of the unit by centering, the positive limit and multilinearity on separated points. In a one-dimensional phase each smeared field would be a translation-invariant tempered distribution, hence a multiple of integration. PhaseSource.faithful excludes this for those common labels. Some finite positive energy interval then has nonzero projection, so $d<\infty$.

## 2. Common lower bound at one point

Take one sufficiently fine $k$ and the commuting positive contraction $T=T_k$ for **one reference unit** and unitaries $U_l=U_k(a_k e_l)$ for **one spatial site**. Use their joint PVM $F$ on $[0,1]\times\mathbb T^3$ and support $\Sigma_k$. Fix $|q|<a<g_k$ and put
\[
 x=e^{-a},\quad z_l=e^{i a_k q_l},\quad h=x-e^{-g_k}>0,\quad
 A=T-xI,\qquad S(v)=\sum_l\|(U_l-z_l I)v\|^2 .
\]
All norms below are in the reflected quotient. On each finite buffered footprint, the faithful matrix entries and conjugates separate link configurations, continuous functions are dense in ordinary $L^2$, and gauge averaging is contractive by invariance. Ordinary $L^2$ dominates the reflected norm by Cauchy–Schwarz. Thus the gauge-averaged polynomials **including finite sums across footprints** are dense. Rational complex coefficients suffice by approximation. For tuples below allow complex linear combinations before orthonormalization.

One common $\eta>0$ with $\|Av\|^2+S(v)\ge\eta\|v\|^2$ for every fixed such $v$ extends by boundedness. It is equivalent to
\[
 D(t,w)=(t-x)^2+\sum_l|w_l-z_l|^2\ge\eta\quad ((t,w)\in\Sigma_k).
\]
Indeed a strict violation gives a nonzero open projection with the opposite strict form bound after shrinking the open set. The converse is spectral integration. No per-probe choice of $\eta$ is allowed. This excludes $(x,z)$ and in fact every $(x-s,z)$ for $0<s<\min(h,\sqrt\eta)$. By (9) and §1, in every covered phase
\[
 d\ \ge\ \tfrac12\sqrt{b^2-|q|^2}\ >\ \tfrac12\sqrt{a^2-|q|^2},
 \qquad b=-\log\big(x-\min(h,\sqrt\eta)\big).
 \tag{A}
\]
Take the supremum over the open interval of excluded energies. Neither inclusion at $g_k$ nor strictness at $b$ is needed. Folding cannot invalidate the implication, since other preimages can only enlarge the retained support. The physical bound is (A) divided by $\ell_0$.

## 3. A weaker finite-degree test with a positive tolerance

The key extra information is that if $d\le\sqrt{a^2-|q|^2}/2$, **all** $(x-s,z)$ with $0<s<h$ must be in $\Sigma_k$. An isolated defect cannot provide this interval.

Choose $C>0$ and define
\[
 f(s)=s^2-Cs^4,\qquad L=f\big(\min(h,1/\sqrt{2C})\big)=\sup_{0<s<h}f(s)>0.
\]
It suffices that for some integer $N\ge1$ and $0\le\epsilon<L$, every orthonormal $N$-tuple of buffered polynomial classes obeys
\[
 \frac1N\sum_{j=1}^N
 \left[\|Av_j\|^2-C\big(\|A^2v_j\|^2+S(v_j)\big)\right]\le\epsilon .
 \tag{B}
\]
For $N=1$ this uses time shifts only up to four reference units in the pairings. For $N>1$ the tuple condition allows exceptional directions with larger signal. The original lower bound implies (B) with $N=1$, $C=1/\eta$, $\epsilon=0$ by multiplying $D\ge\eta$ by $(t-x)^2\le1$.

**Proof.** By simultaneous approximation and Gram–Schmidt, (B) extends to arbitrary orthonormal tuples. The continuous symbol is
$G(t,w)=f(t-x)-C\sum_l|w_l-z_l|^2$. The projection $F(G>\epsilon)$ has rank less than $N$, since any $N$ orthonormal vectors in its range would violate (B). This also handles a space of dimension less than $N$. Hence the open set $G>\epsilon$ contains at most $N-1$ distinct support points, by disjoint neighborhoods. But it contains the open segment $(x-s,z)$ for $s\in I=\{0<s<h:f(s)>\epsilon\}$. This is a nonempty interval. All but finitely many points of this segment are missing, so (A) follows with $b=-\log(x-\sup I)>a$. Equivalently,
\[
 \sup I=\min\left(h,\sqrt{\frac{1+\sqrt{1-4C\epsilon}}{2C}}\right).
\]
A compact error with a fixed compact operator $K$, adding $+\|Kv\|^2$ on the right of the single-vector bound with $\epsilon<L$, also suffices. The mean of this error tends uniformly to zero over orthonormal tuples as $N\to\infty$, by finite-rank approximation and Bessel's inequality. Increase $\epsilon$ slightly below $L$ and use (B). The strict threshold matters. When $h\ge1/\sqrt{2C}$, $G\le L=1/(4C)$ identically, so equality at the tolerance passes even a gapless theory.

**Strict weakness at the specified point.** Use the actual folded spectrum of a free scalar with mass $m=a<g_k$ and $q=0$ as an abstract retained tuple satisfying (9). The point $(x,1)$ lies on its shell. Every neighborhood has nonzero projection of infinite rank, defeating the original bound even modulo compact errors. Yet (B) holds for $N=1$, $\epsilon=0$. Near $E=m$ only the one-particle shell occurs. Restrict the neighborhood so $|p|<\pi/a_k$. Then
\[
 (e^{-E}-e^{-m})^2\le(E-m)^2\le |p|^2
 \le \frac{\pi^2}{4a_k^2}\sum_l |e^{ia_kp_l}-1|^2 .
\]
On the rest of the spectrum $|t-x|$ is bounded below, so a finite multiple of $(t-x)^4$ controls $(t-x)^2$. This example uses no Wilson identification. It also confirms why a hole at mass just below $2m$ cannot give a universal factor larger than $1/2$.

## 4. What small spectral weight can and cannot buy

* For any open neighborhood $O$ of $(x,z)$, a mean weight bound $N^{-1}\sum_j\|F(O)v_j\|^2\le\theta<1$ on every orthonormal $N$-tuple forces rank below $N$ there, enough by the same segment argument. With $N=1$ it forces zero projection. A positive allowance on each unit vector alone is then just a reformulation of an exact hole. With $N>1$ a rank-one mode passes at $\theta=1/N$. In (B) even macroscopic weight **at the center** is allowed since $G(x,z)=0$.
* Probe-dependent tiny weights can fail at every power. Take the multiplication tuple on the whole compact joint parameter space with measure $e^{-1/D}\,dt\,dw$ (zero at $D=0$, Haar $dw$), and add the vacuum atom at $(1,1)$. The support is full. For every fixed Laurent polynomial in $w$ and polynomial in $t$, the weight of $D<r^2$ is $O_v(e^{-1/r^2})$ for small $r$. These vectors are dense and each nonzero one has positive mean $D$. Yet (9) holds for the massless free scalar. This is a countermodel to an inference from (9) alone, without claiming that this tuple is a Wilson law. A massive tensor factor observed on its own likewise misses a decoupled massless factor by loss of totality.
* There is a sharp limit to weakening a **support-only** test. For a candidate finite $d>0$, the physical support contains the origin, the full shell of mass $d$ and all future masses $\ge2d$. Indeed take a sequence of support points with energies decreasing to $d$, pass to a convergent subsequence by the cone, and boost to rest. A smaller invariant mass, including a null orbit, would contradict the edge. Additivity gives the upper continuum. The free scalar of mass $d$ realizes precisely this minimal support. Its $n$-particle spectrum consists of sums of future mass-$d$ momenta, of invariant mass at least $nd$ by the reverse triangle inequality. Opposite momenta followed by a boost attain every mass above the two-particle threshold in support. At $d=0$ the minimum is the full cone. Thus containment of the folded part below $g_k$ of that minimum is necessary and, for compatibility with (9) and the abstract local Wightman assumptions alone, sufficient. If the retained support contains the whole folded cone below $g_k$, those inputs cannot exclude zero gap. The weakening in (B) is relative to the **named point**. To allow full timelike support everywhere while still inferring a gap would require extra information beyond (9).

## Prior art and remaining obligation

[Hepp, Jost, Ruelle and Steinmann, pp. 542–544](https://doi.org/10.5169/seals-113183) use an isolated simple vacuum in the related cluster argument. [Borchers, §5.2, p. 101](https://www.esi.ac.at/preprints/esi773.pdf#page=102) explicitly attributes additivity to Wightman. I verified the attribution, without relying on a proof in the cited [1964 paper, §IV](https://www.numdam.org/item/AIHPA_1964__1_4_403_0.pdf#page=18), which discusses the difficulty of constructing local algebras from unbounded fields. [Bachmann, Dybalski and Naaijkens, §5 and Proposition 5.3](https://arxiv.org/pdf/1412.2970v2#page=26) prove the spin-system analogue by almost-local transfer and clustering, pointing to Haag's Theorem 5.4.1. The tuple argument is elementary spectral projection counting, related to [Fan's variational principle](https://doi.org/10.1073/pnas.35.11.652). No novelty claim. The unresolved step is a common estimate in the reflected norm for the matched retained law, or a stronger physical input that controls actual spectral weights on the same witnesses.
