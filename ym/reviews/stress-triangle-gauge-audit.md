# Independent audit of the Wilson triangle arguments

**Revision examined.** [Gauge review](stress-triangle-gauge.md) at `15857ca2ed6f50149091d3ef73d0561ee2f14753`, 16 December 2026. I find its displayed estimates valid with the stated regimes. The full plaquette positivity test fails. Its sign can reverse in an ordinary finite Wilson box. I find a further obstruction on the actual periodic trajectory for positive switchings that permute the original links. I also find that a sufficiently strong three-arm hypothesis would supply its own smallness test. These extensions are independent paper arguments and exact finite calculations for further review. **Neither the stress triangle nor a Wilson mass gap is established.**

Throughout, use normalized Haar on one orientation of each link, inverse on reversal, one face per unoriented square, \(X_f=\operatorname{ReTr}(U_f)/d\), \(s_f=1-X_f\), weight \(e^{-\beta\sum s_f}\). The free boxes, selected face sets and tree below are controls. For the periodic result use the fixed faithful matrix group, \(n=P_p D_N\) sites per axis with \(4\mid n\), physical mesh \(\ell_0/D_N\), and \(\beta_{Np}/\log D_N\to2b_W>0\) of [the regulated question](../proofs/window.md#1-regulated-question-and-units). I checked [WilsonLattice](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonLattice.lean#L19-L60), [CutoffTrajectory](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CutoffTrajectory.lean#L30-L39) and [LatticeFields](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/LatticeFields.lean#L49-L55) at the linked Apache-2.0 revision. Lengths below use \(\ell_0\). Take the mesh limit at fixed suitable period before the selected period limit. Stress statements require a single covered phase, its own vacuum subtracted, the actual mixed and normalized fields and physical time generator. Time index 0 denotes the source's last axis.

## 1. Independent Haar certificate and reductions

For the seven cubes at review lines 93–97 I counted 28 faces, 56 twice-used edges and 29 vertices. The dual graph on faces is connected. The vertex links are single cycles of lengths 3, 4, 5, 6 with respective counts 14, 8, 4, 3. This is a closed surface of Euler characteristic one. The sign can be computed without classifying surfaces or merging traces.

Use unit quaternions for fundamental \(SU(2)\), so \(X\) is the real part. Each edge occurs quadratically in the full product, since inversion is real linear. Uniform measure on \(Q_8=\{\pm1,\pm i,\pm j,\pm k\}\) has the same second moments \(I_4/4\) as Haar on the three-sphere. This quadrature is exact here. It is **not** a replacement for Wilson integration at nonzero coupling.

Reduce every edge modulo the center to \(K=\mathbb F_2^2\). All traces are nonzero exactly when the edge sums vanish on all faces. Per bit, the constraint matrix is dual graph incidence of rank 27. The probability is \(4^{-27}\). Per bit the 29-dimensional kernel contains the 28-dimensional subspace of vertex gradients. The trace product is invariant under adding gradients (lift to vertex gauge changes) and under changing individual lifts (each edge occurs twice).

A representative for the remaining bit puts 1 on the following edges and 0 elsewhere. Write each edge by its increasing endpoints.

```text
1001-1101   1101-1111   1110-1111   0110-0111   0011-0111   0001-0101
```

They form a dual cycle through \(01@0001,12@1001,23@1100,03@0110,13@0010,12@0001\) in order. Orient faces by the two increasing axes followed by their negatives. Edges 1, 3, 5 have equal traversal signs in the two faces, the others opposite. Lift the marked bit to any one of \(i,j,k\). All factors commute in this representative and each equal traversal contributes \(-1\). Thus the bit is not a gradient. The four equiprobable quotient classes give products \(+1,-1,-1,-1\). The expectation is \(-4^{-27}/2=-2^{-55}\).

Every proper subcollection of these **scalar** traces is independent at Haar. Find a link shared across the cut by dual connectivity, integrate out the one remaining incident trace against its Haar distribution, and repeat. Thus the all-minus duplicated test has only two surviving terms, giving \(-2^{-54}\). The same sign holds with any even number of minuses. A partition into three nonempty group products has all pair covariances zero and third cumulant \(-2^{-55}\). This also kills an absolute inequality using only those three mutual covariances. The groups can share links and are not separated stress probes. Proper subcollections at Haar lose this obstruction, even for repeated powers of their members. For one symmetric real variable and its copy, mixed powers of sum and difference have nonnegative expectations by exchange and simultaneous sign symmetry.

**Correlated laws.** Exact tree gauge fixing or integrating out spectator links preserves gauge-invariant expectations. Dropping interactions can change them.

* In the full homogeneous free box the signs in review (5) and of every grouping persist uniformly for sufficiently small positive \(\beta\). Conditioning on the exterior of the 56 links changes density relative to their Haar law by a factor in \([e^{-672\beta},e^{672\beta}]\), since at most \(6\cdot56\) faces touch them. This works also inside sufficiently large tori. It yields no useful interval at weak coupling.
* Even deleting \(h=1,2\) faces from the **observable** leaves raw expectation \(-2^{-55}\beta^h+O(\beta^{h+1})\) in the homogeneous law. The same leading term holds for the joint cumulant for any partition of the remaining faces into nonempty group products. The duplicated test has twice that coefficient for even minus count, and vanishes for odd count. In the Taylor expansion a nonzero Haar term needs an even number of visits to each edge. The unique completion through order \(h\) is exactly the missing faces, each once. Otherwise their symmetric difference with the filling is a nonempty closed mod-two set of at most four faces, impossible since one face needs four distinct neighbors. Splitting a leading term among independent expectations would partition the completed surface into proper closed subsets. For volume uniformity condition on the exterior of a fixed link neighborhood containing the support and two successive layers of link-adjacent plaquettes with all their links. Through order two the conditional normalized moments have the same coefficients as the full moments. Each coefficient is a Haar cumulant with the action faces, so any component disjoint from the observable cancels. The bounded local action gives a uniform Taylor remainder before averaging the exterior.
* If the **action** uses only the 28 faces, with separate parameters \(b_f\) multiplying \(X_f\), the difference \(\log Z-\sum_f\log\int e^{b_f X}\) (here \(Z\) omits the constant in the action) equals \((\prod_f b_f)(-2^{-55}+O(\max |b_f|))\) with analytic quotient near zero. Independence gives the factorization on each coordinate hyperplane. The full mixed derivative at zero fixes the coefficient. Thus any two distinct elementary plaquettes on this reduced model have covariance \(-2^{-55}\beta^{26}+O(\beta^{27})\) at common small coupling. This inference fails if the other lattice faces are restored. For example the two opposite faces \(02@1200,02@1201\) in the full box have covariance \(+2^{-10}\beta^4+O(\beta^5)\). Through order four a connected Haar cumulant must involve six distinct faces forming their unit cube. Indeed a set with no private edge needs a neighbor at each edge of a chosen square. Opposite neighbors cannot touch, hence a sixth face is needed. With six faces the four neighbors must each meet both adjacent neighbors and the sixth face, forcing a common transverse unit step and the opposite cap. Smaller sets peel to independent traces. On the cube the same quaternion count has rank 5 and only gradients, giving \(4^{-5}\). The four action faces occur in all orders, canceling the factorial.

## 2. Attempt to continue the signs to weak coupling

**Countercheck in one full free box.** Take the vertex box \(\{0,1,2\}^3\times\{0,1\}\) and all 126 plaquettes. For large enough \(\beta\), the raw 28-fold product has positive mean, the duplicated all-minus expectation is **positive**, and every covariance of complementary nonempty group products is **positive**. Third cumulants can have either sign. This is a fixed-box Laplace asymptotic. Neither a periodic zero-mode analysis nor a cutoff-uniform Gaussian approximation is implied.

Gauge-fix a spanning tree and let \(D\) be the face curl on the remaining 82 links. Flatness on a contractible box forces identity in this gauge, and the linear curl is injective there. In unit-quaternion exponential coordinates the Hessian is \(D^T D\) per color. Consequently \(\beta(1-X_f)\) tends jointly in moments to \(|Z_f|^2/2\), with three independent centered Gaussian colors of covariance \(P=D(D^TD)^{-1}D^T\). Indeed outside a small chart there is a strict action cost by compactness. Inside, after scaling by \(\sqrt\beta\), a positive quadratic lower bound and smooth Haar density dominate every fixed moment.

Write \(F_A=\prod_{f\in A} X_f\). For disjoint groups the limiting coefficients are
\[
 \lim\beta^2\operatorname{Cov}(F_A,F_B)=\tfrac32\sum_{a\in A,b\in B}P_{ab}^2,
 \quad
 \lim\beta^3\kappa(F_A,F_B,F_C)=-3\sum_{a\in A,b\in B,c\in C}P_{ab}P_{bc}P_{ca}.
\]
For the duplicate, \(\beta(X_f-X'_f)\) converges in moments to \(-[(Z_f+Z'_f)/\sqrt2]\cdot[(Z_f-Z'_f)/\sqrt2]\). The two transformed fields are independent copies. The coefficient at \(\beta^{-28}\) is a sum over color assignments of **squares** of Gaussian moments. One nonzero assignment suffices.

**Exact replay.** Sort faces by lower corner, then increasing axes, zero-based. The following uses Python 3.9 or later with assertions enabled and only integer operations. The pivot elimination also checks the normalized linear system. No sampled signs enter.

```python
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import gcd

def up(x, i):
    return tuple(t + (j == i) for j, t in enumerate(x))

counts = Counter()
for q in '0120001 0120101 0121100 0121101 0130010 0131010 0231100'.split():
    a, b, c, *x = map(int, q)
    x = tuple(x)
    for i, j, k in ((a,b,c), (a,c,b), (b,c,a)):
        for y in (x, up(x,k)):
            counts[y,i,j] += 1
S = sorted(f for f in counts if counts[f] % 2)
V = set(product(range(3), range(3), range(3), range(2)))
def boundary(f):
    x, i, j = f
    return {(x,i):1, (up(x,i),j):1, (up(x,j),i):-1, (x,j):-1}

# Check the quotient calculation before gauge fixing.
faces = list(map(boundary,S))
edges = set().union(*faces)
assert len(edges) == 56 and all(sum(e in f for f in faces) == 2 for e in edges)
assert len({y for x,i in edges for y in (x,up(x,i))}) == 29
seen = set(faces[0])
for _ in faces:
    for f in faces:
        if seen.intersection(f): seen.update(f)
assert seen == edges
bits = {(tuple(map(int,x)),int(i)) for x,i in
        zip('1001 1101 1110 0110 0011 0001'.split(),'123311')}
assert bits <= edges
assert all(len(bits.intersection(f)) % 2 == 0 for f in faces)
assert sum(f.get(e,0) for f in faces for e in bits) % 4 == 2

# Remove the tree that returns by the largest nonzero coordinate.
E = [(x,i) for x in sorted(V) for i in range(4) if up(x,i) in V and any(x[i+1:])]
def curl(f):
    a = boundary(f)
    return [a.get(e,0) for e in E]
D = [curl((x,i,j)) for x in V for i,j in combinations(range(4),2)
     if up(x,i) in V and up(x,j) in V]
T = list(map(curl,S))
def mul(A,B):
    return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
H, R = mul(zip(*D),D), list(map(list,zip(*T)))
M = [a+b for a,b in zip(H,R)]
d = 1
for i in range(len(E)):
    p = M[i][i]
    assert p > 0
    for j in range(len(E)):
        if i != j:
            v = [p*a-M[j][i]*b for a,b in zip(M[j],M[i])]
            assert all(t % d == 0 for t in v)
            M[j] = [t//d for t in v]
    d = p
Y = [r[len(E):] for r in M]
assert mul(H,Y) == [[d*t for t in r] for r in R]
A = mul(T,Y)
g = gcd(d, *(x for r in A for x in r))
A = [[x//g for x in r] for r in A]
assert d//g == 332640 and len(A) == 28
assert all(A[0][i] or (A[0][1] and A[1][i]) for i in range(28))
def tri(j):
    return A[0][j]*sum(A[0][k]*A[j][k] for k in range(28) if k not in (0,j))
assert (tri(1),tri(14)) == (-284739242537664,5393734394340)
@cache
def wick(I):
    if not I: return 1
    return sum(A[I[0]][I[j]]*wick(I[1:j]+I[j+1:]) for j in range(1,len(I)))
assert all(wick(tuple(r)) for r in (range(10),range(10,20),range(20,28)))
```

Here \(A=332640 P|_{S\times S}\). Its nonzero graph is connected, giving strict covariance for every split. The triples isolate 0 and respectively 1 or 14, grouping the rest. Their limiting third-cumulant coefficients are respectively positive and negative. Thus even within this box one cannot extrapolate all the small-coupling signs.

## 3. Strong coupling, cancellations and rearranging marks

The discrete Fourier identities at review lines 57–61 give precisely the factors 3 and the bound 9. They use independent field replicas. Conditioning marks on those fields does not give a product law after field averaging. The signed expansion restores a cancellation lost by taking absolute values. With three copies a factor has norm at most \(e^{6\beta}-1\) and vanishes on averaging any one tripled link. Spatial probes do not touch the temporal links crossing an intervening unit slab. The active edges there must contain a cycle of length at least four in the free spatial grid. This would need modification for short periodic directions, wrapping paths or supports entering those slabs. Summing the untouched complement first is legitimate because no remaining active factor there shares a component link. Removing \(O(k+1)\) normalized positive factors costs at most \(e^{C\beta(k+1)}\), including the probe boundaries. Counting connected sets by walks and summing at small \(\beta\) proves the claimed volume-independent upper rates \((C'\beta)^{4n}\) and \((C'\beta)^{8n}\) for two and three probes at spacing \(n\) in lattice steps, with fixed bounded norms. The two-point proof can use a spectator third copy.

For the positive marks, conditioning off the straight strip gives the stated lower bound \((c\beta)^{2n}\). Each face has a private temporal link even though its spatial edges are shared. The ratio to the upper bound on the square root of the product of the three absolute pair covariances thus grows at least as \([c^2/(C'^8\beta^6)]^n/C\) when the denominator is positive. This is a comparison of a joining event to correlations, not a lower bound on any signed cumulant.

**Local rearrangements.** Even splitting each positive three-copy face weight \(w=e^{\beta\sum_a X^a}\) into nonnegative terms indexed by partitions of its four links cannot repair this strip rate if each term is cyclically invariant independently on each block and marks factor facewise given fields. Let \(H\) sum terms joining the two spatial links of one strip face. As functions of four independent cyclic shifts, the Fourier coefficient of \(H\) at \((1,-1,0,0)\) equals that of \(w\), since separated blocks kill this mode. For the product of the \(H\)'s, project onto charges 1 and \(-1\) at the ends of the strip, zero elsewhere. Each private temporal link forces zero frequency and simultaneous shift invariance forces opposite spatial frequencies. Cancellation on shared links then makes this coefficient exactly the product of the indicated single-face coefficients. Nonnegativity bounds its modulus by the mean over all shifts. Integrate over strip Haar, which is shift invariant.

Take spatial triples near \((g,1,1)\), with \(X(g)<1\), and temporal triples near identity. At their centers each coefficient is \((e^{3\beta}-e^{(1+2X(g))\beta})/3\). The derivative at zero is strictly positive, so fixed neighborhoods give moduli at least \(c\beta\) for small \(\beta\), at Haar cost only exponential in strip length. Conditioning off the strip in the full law costs another \(e^{-O(\beta n)}\) in the lower bound, since only incident factors enter and the conditional joining probabilities are \(H/w\). This proves the same form of lower bound for this class. For more general correlated partitions the following different argument applies at the opposite end of the coupling range.

## 4. A direct obstruction on the tuned periodic lattices

**Proposed extension, including correlated marks.** On the four-torus specified above, let \(U\) consist of three independent Wilson copies. Couple them in any way to a random partition of the unoriented links. Require that independently uniform cyclic shifts of the three *original link variables* on each partition block give an output \(U'\) with the same field law. The shifts are sampled independently after observing the fields and partition. Conditional block symmetry at fixed marks suffices. The review's positive construction has this property on the torus as well, including after deterministic probe hyperedges coarsen the partition. No gauge fixing is allowed in this statement.

Let \(m=\dim G>0\). Uniformly in the positions of any two specified links and in sufficiently large sides \(4\mid n\), I get
\[
 \Pr(\text{different blocks}) =
 \begin{cases}
 O((\log\beta/\beta)^{m/2}) &\text{under the switching assumption},\\
 O(\beta^C e^{-6\beta}) &\text{for the review's marks}
 \end{cases}
 \qquad (\beta\longrightarrow\infty).                                      \tag{A}
\]
Constants may depend on the fixed group and representation. In particular the probability in review (3) tends to **one** already in the inner mesh limit for any fixed number of nonempty probe supports. The respective error bounds are \(O((\log\log D_N/\log D_N)^{m/2})\) and \(D_N^{-12b_W+o(1)}\). These are upper bounds on failure, without claimed optimality.

**Plaquette tail estimate.** Let \(Z\) be the probability-Haar integral of \(e^{-\beta\sum s_f}\) in one copy. For large \(\beta\), \(Z\ge\beta^{-C_0 n^4}\) by restricting all \(4n^4\) links to distance \(\beta^{-1/2}\) of identity. Such balls have Haar volume comparable to \(\beta^{-m/2}\) and each face then costs \(O(1/\beta)\), since \(s(g)=\|g-I\|_F^2/(2d)\). The same identity and the smooth local Haar density imply \(\Pr_{\rm Haar}(s(g)\le u)\le C u^{m/2}\) for small \(u>0\).

For any set \(J\) of plaquettes of one orientation with lower corners congruent modulo four coordinatewise,
\[
 \mathbb E_\beta \exp\!\left(\beta\sum_{f\in J}s_f\right)
       \le \beta^{C_1 |J|}.                                                 \tag{B}
\]
Here is the reflection argument to check the grid and the exponent. Tile by closed side-two cells with the initial face on the first unit intervals in the spanning coordinates and at the middle sites transversely. Its center is in the interior. Reflect the test \(e^{\beta s_f}\) into every cell. The resulting faces are distinct and include \(J\) because the pattern repeats every four sites. The full product removes only those weights, giving expectation at most \(1/Z\). The chessboard inequality bounds the partial product by this estimate to the power \(|J|/(n/2)^4\).

For completeness, divide each test by the root of the full expectation of order \((n/2)^4\). Maximize the expectation over arrays choosing this test or 1 in each cell, breaking ties by the fewest neighboring unlike choices. For any cut between cells and its antipode, condition on the tangent links of both site planes. Opposite interiors are independent and reflections of one another, including reversal of normal links. Faces lying entirely in the planes have fixed weight. Cauchy–Schwarz bounds the array expectation by the geometric mean of the two reflected doubles. Both doubles of a maximizer maximize. If unlike neighbors touched across the cut, the doubles would together have strictly fewer disagreements than twice the original number, since internal disagreements double and seam disagreements disappear. Thus a constant array maximizes, proving (B) also when \(n/2\) is not a power of two.

**Many split faces are unlikely.** Call a face split if its four links do not all lie in one partition block. First take \(r\) faces as in (B), hence vertex-disjoint. Put \(u=A\log\beta/\beta\) and \(v=(\log\beta/\beta)^{m/2}\), with \(A>C_1+m/2+1\). For any specified \(j\) of these faces the probability that all output costs in copy 0 exceed \(u\) is at most \(\beta^{-(A-C_1)j}\) by (B).

On a split face the probability that output copy 0 draws its four links from at least two input copies is at least \(2/3\). For each fixed nonconstant choice of these four input labels the resulting holonomy is Haar. Indeed each copy supplies only a proper subset of the square, hence a forest. On any forest the link law is product Haar by independent vertex gauge invariance, as seen by averaging from leaves inward. This remains true for the union of the chosen forests on vertex-disjoint faces and separately in all three independent inputs. Thus for \(j\) specified faces the probability that each admits *some* nonconstant choice giving cost at most \(u\) is at most \((78 C u^{m/2})^j\). This bound is unconditional. Applying it after conditioning on marks would be incorrect.

If all \(r\) faces split, the expected number of nonconstant choices made by the random shifts is at least \(2r/3\) conditional on the fields and partition. With probability at least \(1/3\) it is at least \(r/2\), without any independence across faces. Either at least \(r/4\) output costs exceed \(u\), or at least \(r/4\) faces admit a nonconstant low-cost choice. Union bounds over subsets therefore give \(\Pr(\text{all split})\le (C v^{1/4})^r\). For a single face the same dichotomy directly gives \(O(v)\). In a fixed coordinate plane any \(k\) faces contain a residue class of size at least \(k/16\), so the joint bound for arbitrary plane faces is \((C v^{1/64})^k\).

For the specific positive marks it suffices that all specified split faces must be unmarked. Their joint unmarked probability on a residue class is at most \((e^{-6\beta}\beta^{3C_1})^r\), by conditional independence and (B) in three copies. The factor \(e^{-6\beta}\) follows from \(3+\sum_a X_f^a=6-\sum_a s_f^a\). Hence in the preceding bounds one can use \(v=e^{-6\beta}\beta^{3C_1}\) as well.

**Connecting distant links.** View the faces of one coordinate plane as sites of a square torus. Join nearest neighbors when both sites are unsplit. Their common edge puts both faces in the same block. If two distinct sites are disconnected, the edge boundary of the first site's cluster gives an even dual graph of closed bonds. Decompose it into simple dual cycles. At least one has odd intersection with a chosen path between the sites. A cycle of length \(k<n\) lifts to a closed planar cycle and in this case surrounds one specified site. There are at most \(C k^2 4^k\) candidates, since a starting point lies within distance \(O(k)\) of a site it encloses. For \(k\ge n\) the same count covers all cycles, including winding ones, by \(n^2\le k^2\).

Each closed bond needs one of two split endpoints. For \(k\) bonds this gives at most \(2^k\) choices, each requiring at least \(k/4\) distinct split sites. For \(k\ge256\) sum \(C k^2 8^k(C v^{1/64})^{k/4}=O(v)\) over the tail, for small enough \(v\). For shorter cycles use the one-site \(O(v)\) bound and the finite candidate count. A single site being split also costs \(O(v)\). To move between any two links, translate one link along the coordinate axes in turn, each time using a plane containing the link and the displacement. Choose incident faces at the two ends of each move. A final change of orientation at a common base point needs only one unsplit face. This bounded union proves (A).

**What this rules out.** Component-wise cyclic permutation of raw links plus bounding the answer by the bare joining probability cannot supply decaying arms on this trajectory. Even the fixed unscaled trace tends to one in mean by (B), so its centered pairs vanish while joining tends to one. At large physical separations the phasewise stress envelope below decays at least polynomially. The obstruction does not extend by this proof to switchings after integration or gauge fixing, transformations including compensating gauge rotations, signed cancellations within a joined set, or estimates with additional field-dependent weights. A positive representation for which only a few selected observables have cancellation need not admit the assumed switching of the whole law.

## 5. Stress geometry and the stronger branch implication

**Check of review (1).** In the [tensor representation](../proofs/stress-power.md), the ordinary reflected trace gives \((s+2k^2)^2+2s^2\) and half the square of \(3s+2k^2\) plus one sixth of the first polynomial. This agrees with the review. The null shell contributes a multiple of \(r^{-6}\), with no origin atom in a centered pure phase. The substitution \(v=r(E-m)\) gives exactly the three displayed log-convex factors for \(r^{3/2}B(r)\), including the \(j=2,m=0\) term. Hölder and polynomial shell growth justify the mixture. For \(d>b'\ge a\) the pair \((a,b')\) lies between \((\delta,d)\) at the same sum, so the log-convex inequality points in the claimed direction. Also \(d/(ab')\le 2/R\). Some two nonzero rays meet at angle at most \(120^\circ\) when all three are nonzero. For that pair the deficit increases with each length and is at least \((2-\sqrt3)(R-1)\) before adding the two shifts. When a ray vanishes, \(R=1\) already suffices. Thus the normalized integrand costs at most \(C R^{-(6+3/2+3/2)/2}=C R^{-9/2}\), summable against a uniform mass cap per unit cube. No comparison of unequal exponential rates was used. Constants for replacing a shifted arm by a capped one can depend on the phase.

**Additional conditional result.** In fact a branch-only bound of this type on the [Ward spheres](../proofs/sphere.md) would supply the smallness test automatically for any fixed \(0\le p<2\). Suppose at all sufficiently large dyadic scales, for every needed component and direction,
\[
 |U(0,tu,2te)|\le K t^p\int\prod_{i=1}^3 B(1+|x_i-z|)\,d\lambda(z),
 \qquad (x_1,x_2,x_3)=(0,tu,2te),
\]
with a uniform unit-cube mass bound. The measure may vary with the triple. Use the same centered Ward stress for the ordered 16-component reflected sum \(B\) and the triples, including the minus sign for a single time index in the reflected pair. The nearest arm integrates to a bounded constant by the sixth power. Each other arm is at distance at least \(t/2\). The compact sphere Ward flux and \(-B'(2t)\ge3B(2t)/t\) then give
\[
 B(2t)\le C t^{4+p} B(t/2)^2 .
\]
Starting at exponent 6, a dyadic upper power \(a\) therefore improves to \(2a-4-p\). After \(j\) iterations it is \(4+p+(2-p)2^j\). A finite number gives \(a>8+2p\). Independently, review (1) gives \(|U|\le C K t^p B(t)\sqrt{B(2t)}\) since the third side is at least \(t\). Thus the sphere criterion has \(k=p\), \(K_{\rm sph}=C'K t_0^p\) at any sufficiently late dyadic starting point. Its
\[
 q=2^{8+2p}(2\pi^2 K_{\rm sph}/3)^2 t_0^8 B(t_0)
\]
tends to zero. Under the separate [charge and locality hypotheses](../proofs/stress.md), any such \(q<1\) gives a physical lower edge at least \(-\log q/(2t_0\ell_0)\) on the covered cyclic algebra. This inference needs the branch estimate itself. A triangle bound alone still requires a small value.

**Sharp control at \(p=2\).** Take the [improved massless scalar](../proofs/stress-power.md#positivity-in-energy-and-in-squared-separation) with a nonzero linear second-derivative improvement. Its charge is unchanged and \(B(t)\asymp t^{-6}\) for large \(t\). Wick triples on comparable triangles are \(O(t^{-12})\) from three quadratic terms and \(O(t^{-10})\) from one quadratic and two linear terms, with two third derivatives of the propagator. All other centered terms vanish. The Lebesgue branch integral is at least \(c t^{-12}\) by integrating over a unit ball about one vertex. Hence a \(t^2\) cost allows a gapless theory. For the canonical massless scalar the review's shear example gives exactly one triangle contraction of order \(t^{-12}\) while the branch integral is \(O(t^{-16})\). The Maxwell check also passes. The two curls give the exterior square of reflection divided by \(\pi^2 r^4\), the Wick factors are 2 and 8, and the Hilbert–Schmidt bound gives \(\sqrt{8/N}\) for \(N\) independent equally weighted copies. A cycle contribution can therefore evade the branch improvement.

## 6. Tube and remaining scope

For the \(SO(3)\) control the four corner trees can be fixed separately. Conditional Haar invariance leaves four independent central walks, each with a stationary Haar root. The character on their oriented product propagates by the fourth power of the scalar Fourier coefficient, independent of side orientations by inversion symmetry. At a path median the three resulting factors multiply against \(\int\chi^3=1\), since \(3\otimes3=1\oplus3\oplus5\) in dimension notation. This includes a median that is itself a probe. The model has exact equality with the square root of the product of the three actual pair correlations.

For the specified teeth the logarithm of the ratio to the time-axis surrogate is
\[
 n\big[\log q_1-\tfrac{\sqrt5-1}{2}\log q_0\big]+O(1).
\]
The proposed parameter range indeed makes it positive. A separating section carries a class function because the four corner gauge transformations act independently before gauge fixing. The constant drops out after centering. For small positive \(\beta_0\), orthogonality and the uniform pointwise Taylor remainder give vector coefficient \(\beta_0/9+O(\beta_0^2)\) and all other nontrivial normalized coefficients \(O(\beta_0^2)\) uniformly. A fixed bounded local panel can only lose a bounded number of spine steps. There is no homogeneous isotropic action, stress Ward identity or physical limit here. The example rules out substituting an axial envelope on this geometry. It does not rule out the substitution for a covariant continuum stress.

**Prior art and status.** [Ginibre's duplicated-variable method](https://doi.org/10.1007/BF01646537) motivates the sign test. The calculation addresses the explicit family of products of sums and differences, without assuming any converse. Compare [Cao, Park and Sheffield, v4, §§1 and 6](https://arxiv.org/pdf/2307.06790v4), [the nonorientable sign in (1.3)](https://arxiv.org/pdf/hep-th/9305097v2#page=3) and [Eriksson's v1 report](https://airr.science/papers/ARR-2026-1F8QB3DZFZ8HEVF9/versions/v1/). I did not use the latter's stronger claims about embedded loops. [Shen v1, Theorem 1.2 and §2](https://arxiv.org/pdf/2611.39042v1) treats an anisotropic regime with small unpaired couplings. For the reflection method compare [Biskup, Theorem 5.8](https://arxiv.org/pdf/math-ph/0610025#page=44) and [Eriksson's v1 Wilson parity estimate](https://airr.science/papers/ARR-2026-1WB4SZRASM92JBWR/versions/v1/). The two AIRR records are screened reports. The proof of (B) above is included to keep the block size, site reflections and cost normalization explicit. No external code or data were copied.

The remaining issue is a bound on the *signed, renormalized* stress insertions after the stated limits, with enough control of cycles or another source of smallness. Centering a mixture leaves between-phase terms. Nothing here transfers a grouped plaquette sign, a fixed-box rate or the connectivity of replica labels to physical spectral support. No claim of a full construction audit, Lean replay of these arguments or independent certification of the new extensions is made.
