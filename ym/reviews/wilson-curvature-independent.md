# Interior curvature from local Wilson action drops

**Independent research derivation, GPT-6.3 Astra, 16 December 2026.** I received the proposed inequality and a suggested route through covariant differences, Green functions, first variation and Bianchi errors. I worked from the statement at checkout `455e4afe9d5ed6472ccba5dc80315f4489e61b9b`, using the [Wilson normalization](../proofs/maxwell-local.md). This is an analytic argument for separate adversarial review. No formal certification or priority claim.

**Conclusion.** The proposed estimate holds. With small total action the entire quadratic energy sum can be dropped. With that sum retained, the smallness condition can be dropped. A nested commuting example rules out replacing the sum of scaled square roots of drops by its Euclidean norm, even with the quadratic energy sum retained.

## 1. Statement

Fix a closed matrix subgroup $G\subset U(n)$, in particular defining $SU(2)$. Use the real inner product $\langle X,Y\rangle=n^{-1}\operatorname{ReTr}(X^*Y)$ and its norm $|\cdot|$. Constants may depend on this subgroup and representation. The lattice spacing is one. Set $B_s=[-s,s]^4\cap\mathbb Z^4$. Use arbitrary links, inverses on reversal, ordinary untwisted plaquettes $P_{ij}(x)$ traversed in directions $i,j,-i,-j$, and
\[
 E(s)=\frac12\sum_{p\subset B_s}|I-P_p|^2,
 \qquad d(s)= E(s)-\min_{V=U\text{ on tangential boundary links}} E_V(s).
\]
Count once per face, $i<j$, with all its vertices in the cube. Tangential means lying in a boundary facet. Faces lying in a boundary facet can be omitted throughout since their cost is frozen and all local estimates have a collar. Compactness gives the minimum, $0\le d\le E$. Changing the non-tangential links cannot alter a plaquette outside the cube, since each such link has at least one strictly interior endpoint. The action has **no** factor $\beta$. For an action including $\beta>0$, divide both measured costs by $\beta$ first.

Write $e_r=E(8r)$, $b_r=d(8r)$ and sum over powers of two $1\le r\le R$. For any positive integer $R$ and any plaquette $p_0$ positively based at the origin, there are $C<\infty$, $\epsilon>0$ independent of $R$ and all boundary and exterior links such that
\[
 e_R\le\epsilon\quad\Longrightarrow\quad
 |I-P_{p_0}|\le C R^{-2}\sqrt{e_R}
                 +C\sum_r r^{-2}\sqrt{b_r}.                          \tag{1}
\]
The same bound holds for any plaquette incident to the origin by reflecting axes. For **all** energies,
\[
 |I-P_{p_0}|\le C R^{-2}\sqrt{e_R}
                 +C\sum_r r^{-2}(e_r+\sqrt{b_r}).                     \tag{2}
\]
For the proof take $R$ dyadic. Rounding down to the preceding power costs at most four in the first term. An exactly stationary field in the interior has (1) with every drop term set to zero, even without global minimality, as explained below.

Everything is deterministic on a finite cube. There is no probability law, choice of thermodynamic state, Euclidean time reflection, vacuum projection or spectral statement.

## 2. The first-order operator and its coercivity

Extend the links arbitrarily to $\mathbb Z^4$ for algebra on compactly supported tests. Cochains of all degrees take values in $\mathfrak g\otimes\Lambda^*\mathbb R^4$ at the lower vertex of the corresponding cells, with increasing exterior indices orthonormal. Use counting norms, including all components, and write
\[
 T_i v(x)=\operatorname{Ad}_{U_i(x)}v(x+\hat i),\quad
 D_i=T_i-I,\quad L=\sum_i D_i^*D_i,\quad
 d_A=\sum_i a_iD_i,\quad
 \mathcal D=d_A+d_A^*,
\]
where $a_i$ is exterior multiplication by the $i$th basis vector. The $T_i$ are orthogonal, $D_i^*=T_i^{-1}-I$, and $L$ acts separately on each exterior component. Denote $\|Dv\|_2^2=\sum_i\|D_iv\|_2^2$.

The discrete Sobolev inequality is
\[
                     \|v\|_4\le C\|Dv\|_2.                            \tag{3}
\]
Indeed $|v|$ has ordinary edge differences bounded by $|D_iv|$. For a finite scalar array $f$, telescope along each coordinate line to bound $|f(x)|$ by the line sum $g_i(x_{\hat i})$ of absolute differences, omitting coordinate $i$ from the argument. Sum $|f|^{4/3}\le\prod_i g_i^{1/3}$ and use successive Hölder inequalities to obtain $\|f\|_{4/3}\le\prod_i\|g_i\|_1^{1/4}$. At each coordinate sum there are three dependent factors of exponent $1/3$. Apply this to $f=|v|^3$ and use Cauchy–Schwarz on $|a^3-b^3|\le C(a^2+b^2)|a-b|$ for $a,b\ge0$.

The full exterior algebra gives
\[
                         \mathcal D^2=L+K.                            \tag{4}
\]
Here the equal-index terms use $a_i^2=0$, $a_ia_i^*+a_i^*a_i=I$ and normality of $D_i$. For distinct indices, pairing the two orders leaves commutators $[T_i^{\pm1},T_j^{\pm1}]$ times signed exterior operators of norm at most one. Each commutator compares two transports to the same site around one square. Its norm at $x$ is bounded by $C|I-P_p|\,|v(y)|$, using $|\operatorname{Ad}_P-I|_{\rm op}\le 2\|P-I\|_{\rm op}\le 2\sqrt n|P-I|$. The square has corner $x$ and opposite corner $y$. This includes the terms changing exterior degree by two.

Thus $|Kv(x)|\le C k(x)\sum_{|y-x|_\infty\le1}|v(y)|$, with $k(x)$ the sum of $|I-P_p|$ over squares incident to $x$. In $B_{4r+2}$, $\|k\|_2\le C\sqrt{e_r}$ by bounded incidence. For $v$ supported in $B_{4r}$,
\[
 |\langle v,Kv\rangle|\le C\sqrt{e_r}\|v\|_4^2,
 \qquad \|Kv\|_2\le C\sqrt{e_r}\|v\|_\infty.
\]
From (3)–(4), once $e_r\le\epsilon$ for sufficiently small fixed $\epsilon$,
\[
               \|Dv\|_2+\|v\|_4\le C\|\mathcal D v\|_2.               \tag{5}
\]
All norms on compact tests include differences crossing the support. No boundary condition on the original field enters (5).

## 3. Measuring the residual by the action drop

Write $\pi$ for real orthogonal projection to $\mathfrak g$ and set $F_{ij}(x)=\pi(P_{ij}(x)-I)$ for $i<j$. It is equivariant under conjugation and reverses sign under inversion. On the small-energy cube,
\[
               \tfrac12 |P-I|\le |F|\le |P-I|                         \tag{6}
\]
face by face, by the identity chart $P=\exp X$ and $P-I=X+O(|X|^2)$. This uses only a neighborhood of the identity in the fixed compact subgroup. In defining $SU(2)$ the projected part is the imaginary quaternion part and $|F|^2=|P-I|^2(1-|P-I|^2/4)$. For a finite group, small enough energy already makes every counted face flat. Thus the small-energy proof below may assume positive Lie dimension.

**Exact first variation.** Vary $U_i(x)$ to $\exp(t h_i(x))U_i(x)$ for a Lie-algebra one-form supported in $B_{4r}$. Write $P=AB^{-1}$ for the two paths $ij,ji$. Then $P'(0)=aP-Pb$ with
\[
 a=h_i+T_i h_j,\qquad b=h_j+T_j h_i,\qquad a-b=(d_Ah)_{ij}.
\]
Cyclicity of the trace and skew-adjointness give
\[
 \left.\frac{d}{dt}E_{U(t)}(8r)\right|_{0}
    =\langle F,d_A h\rangle=\langle d_A^*F,h\rangle.
\]
In particular there is no first-variation error from changing the basepoint of a face.

For $H_p$ the sum of $|h|$ on its four edges, unitarity along the whole variation yields
\[
 |P(t)-P-tP'(0)|\le C t^2 H_p^2,\qquad
 |P'(0)|\le |(d_A h)_p|+C|I-P|H_p.
\]
The first bound follows by twice differentiating the four factors. Expand the squared chordal cost about $P-I$, retaining its linear term and bounding the square of the increment by twice the two squares. Summing gives
\[
 E_{U(t)}(8r)-e_r
 \le t\langle d_A^* F,h\rangle+
 C t^2\big(\|Dh\|_2^2+\sqrt{e_r}\|h\|_4^2\big)+C t^4\|h\|_4^4.         \tag{7}
\]
Here $\sum_p |I-P|H_p^2\le C\sqrt{e_r}\|h\|_4^2$ and $|I-P|\le2$. The lower bound on this change is $-b_r$. Choose the sign against the derivative and $|t|=\sqrt{b_r}/\|Dh\|_2$. By (3) and $b_r\le e_r\le1$,
\[
             |\langle d_A^*F,h\rangle|\le C\sqrt{b_r}\|Dh\|_2.          \tag{8}
\]
The zero-norm case follows from (3), and for $b_r=0$ use both infinitesimal directions. For a stationary field the left side vanishes identically.

**Bianchi defect.** For $i<j<k$, factor the same path quotient from $ijk$ to $kji$ by the two sequences of three neighboring swaps. With all entries based at $x$, one obtains
\[
 P_{ij}(T_jP_{ik})P_{jk}=(T_iP_{jk})P_{ik}(T_kP_{ij}).
\]
Here $T_i$ on group elements uses the same conjugation and shift. Expand factors as $I+(P-I)$ after transport. Projecting the linear difference, right minus left, gives $D_i F_{jk}-D_j F_{ik}+D_k F_{ij}$. All other terms cost at most a constant times the sum of the six squared chordal distances. Consequently $\|d_A F\|_{1,B_{4r}}\le C e_r$.

Together (5), (8), the Bianchi bound and $\|v\|_\infty\le\|v\|_4$ prove for **all degrees** of test $v$ supported in $B_{4r}$,
\[
           |\langle F,\mathcal D v\rangle|
            \le C(\sqrt{b_r}+e_r)\|\mathcal D v\|_2.                   \tag{9}
\]
Only degrees one and three contribute on the left. Turning the full operator norm on the right into a bound for individual derivatives is precisely where (5) is needed.

## 4. Evaluation via annular tests

Take a unit vector $q$ in the Lie algebra and face component to be tested, as a degree-two fiber vector. Solve $Lu=\delta_0 q$ on $B_{4R}$ with zero extension off that cube. The Dirichlet operator is positive definite by the edge norm. Its inverse satisfies
\[
                    |u(x)|\le C(1+|x|_\infty)^{-2}.                    \tag{10}
\]
Indeed $L=8(I-M)$ where $M$ averages nearest-neighbor transports with killing at exit. The killed path expansion converges since a walk can exit in bounded time with a strictly positive probability from every vertex of this finite box. Each path product is an isometry. Dropping the killing and transports bounds the norm by the infinite scalar Green kernel. For completeness its Fourier multiplier is $(4\sum_i\sin^2(\xi_i/2))^{-1}$ on $[-\pi,\pi]^4$, by summing the walk with a discount and taking that discount to one by integrable domination. A smooth dyadic partition about zero at radii $\lambda\le1$ gives pieces with derivative of order $m$ bounded by $C_m\lambda^{-2-m}$ on volume $O(\lambda^4)$. Integrating three times in a coordinate maximizing $|x_i|$ bounds each coefficient by $C\lambda^2(1+\lambda|x|_\infty)^{-3}$. Sum geometrically and include the smooth periodic remainder.

Choose a smooth scalar $\chi$ equal to one on $[-1,1]^4$ and zero off $(-2,2)^4$. Write $\chi_r(x)=\chi(x/r)$, $w_1=\chi_1 u$ and $w_r=(\chi_r-\chi_{r/2})u$ for $r>1$. Then
\[
 \|w_r\|_\infty+\|Lw_r\|_2\le C r^{-2},\qquad
 L(\chi_R u)=\delta_0 q+g_R,\qquad \|g_R\|_2\le C R^{-2},              \tag{11}
\]
with $g_R$ supported in $B_{2R+1}$. Here is the cutoff check. For $s\ge16$ choose a cutoff $\eta$ one on the edges touching the transition of $\chi_s$, supported in $s/2\le|x|_\infty\le3s$ with differences $O(1/s)$. Testing $Lu=0$ there against $\eta^2u$ gives
\[
 \|D(\eta u)\|_2^2
 =\sum_{x,i}(\eta(x+\hat i)-\eta(x))^2
      \langle u(x),T_i u(x)\rangle\le C s^{-2}.
\]
The identity follows on each edge by expanding the two squares and using orthogonality, and (10) bounds the squared norm on the enlarged annulus by a constant. For $[L,\chi_s]u$ the product rule gives the scalar lattice Laplacian of $\chi_s$ times $u$ plus a sum of first cutoff differences times forward or backward covariant differences of $u$, up to signs. These terms cost $O(s^{-2})$ in $\ell^2$ by smoothness and the preceding estimate. Smaller scales are bounded directly by (10), increasing the fixed constant. This proves (11) by subtraction, including the pole at scale one.

Now $v=\mathcal D w_r$ is supported in $B_{2r+1}\subset B_{4r}$. By (4) and (11),
\[
 \|\mathcal D v\|_2\le\|L w_r\|_2+\|K w_r\|_2\le C r^{-2},
 \qquad |\langle F,K w_r\rangle|\le C e_r r^{-2}.
\]
The second inequality uses $\|F\|_{2,B_{2r+1}}\le\sqrt{2e_r}$. Applying (9) to this $v$ bounds $|\langle F,Lw_r\rangle|$ by $C r^{-2}(e_r+\sqrt{b_r})$. The use of **both** degrees of $\mathcal D w_r$ avoids assuming second-derivative regularity of the covariant Green kernel. Sum the tests, use (11) for the outer error and (6) at the origin, and take the supremum over $q$. This proves (2) when $e_R\le\epsilon$.

## 5. Absorbing the quadratic energy sum

The goal here is energy decay with **any exponent greater than two** before summing with weights $r^{-2}$. Two applications of Sobolev give exponent three.

Fix a dyadic $s\ge8$ with $e_s\le\epsilon$. Take the orthogonal projection $z$ of $F$ onto the finite-dimensional range
\[
         \{\mathcal D v:\operatorname{supp}v\subset B_{4s}\}.
\]
One may first restrict $F$ to $B_{4s+1}$ and extend by zero since the range is supported there. Write $h=F-z$ with this convention. By (9) and orthogonality,
\[
 \|z\|_2\le C(\sqrt{b_s}+e_s),\qquad
 \|h\|_2\le\sqrt{2e_s},\qquad \mathcal D h=0\quad\text{on }B_{4s}.       \tag{12}
\]
The complementary field $h$ may have several exterior degrees. This causes no constraint since (4) holds on the entire algebra. With a cutoff one on $B_{3s}$, zero outside $B_{7s/2}$ and Lipschitz $C/s$, apply (5) to the cutoff times $h$. Commuting $\mathcal D$ through the cutoff costs only differences of the cutoff times neighboring values of $h$, hence
\[
                     \|h\|_{4,B_{3s}}\le C s^{-1}\|h\|_2.               \tag{13}
\]

Next $Lh=-Kh$ on $B_{4s-1}$. Let $a(x)=|h(x)|$ and choose $0\le\eta\le1$ equal to one on $B_{2s}$, zero outside $B_{5s/2}$, with differences at most $C/s$. The edge pairing of $Lh$ against $\eta^2 a^2 h$, with neighboring lengths $a,b$ and cutoffs $A,B$, is at least
\[
 (a-b)(A^2a^3-B^2b^3)
     \ \ge\ c(Aa^2-Bb^2)^2-C(A-B)^2(a^4+b^4).                         \tag{14}
\]
The first comparison uses Cauchy–Schwarz after transport. For the second split into the average $(A^2+B^2)/2$ times $(a-b)(a^3-b^3)$ and the difference $(A^2-B^2)/2$ times $(a-b)(a^3+b^3)$. Use $(a-b)(a^3-b^3)\ge 3(a^2-b^2)^2/4$ and $|a-b|(a^3+b^3)\le |a^2-b^2|(a^2+b^2)$, then Young's inequality. Finally $|Aa^2-Bb^2|\le A|a^2-b^2|+|A-B|b^2$.

By the finite range estimate for $K$,
\[
 |\langle Kh,\eta^2 a^2 h\rangle|
 \le C\sqrt{e_s}\|\eta a^2\|_4^2
            +C s^{-2}\sum_{B_{3s}}a^4.                                \tag{15}
\]
Indeed each summand is bounded by $Ck(x)\eta(x)^2 a(x)^3 a(y)$ with $y$ at most one step in sup norm away. Use $a(x)^3a(y)\le (3a(x)^4+a(y)^4)/4$ and $\eta(x)^2\le 2\eta(y)^2+C/s^2$ on the shifted fourth power. Apply Hölder with $\|k\|_2\le C\sqrt{e_s}$ to the weighted terms and $\|k\|_\infty\le C$ to the remainder. All these sites are in $B_{3s}$.

Sum (14), use scalar (3) for $\eta a^2$, and absorb the first term of (15) by choosing $\epsilon$ smaller if necessary. Thus
\[
 \|h\|_{8,B_{2s}}^4\le \|\eta a^2\|_4^2
       \le C s^{-2}\|h\|_{4,B_{3s}}^4,
 \quad\text{so}\quad
 \|h\|_{8,B_{2s}}\le C s^{-3/2}\sqrt{e_s}.                             \tag{16}
\]
For $1\le t\le s/4$, all faces of $B_{8t}$ have bases in $B_{2s}$. Combining (6), (12), (16) and Hölder on $O(t^4)$ sites gives
\[
              e_t\le C_0\big[(t/s)^3 e_s + e_s^2 + b_s\big].           \tag{17}
\]
The constants in (17) can be fixed before the final decrease of $\epsilon$.

Choose a fixed dyadic $M\ge8$ so that $C_0/M\le1/4$, then decrease $\epsilon$ so $C_0 M^2\epsilon\le1/4$. For each $t\le R/M$ apply (17) at $s=Mt$, multiply by $t^{-2}$, and sum. The first two terms together are at most half the full weighted energy sum. The top scales $t>R/M$ cost $C M^2 R^{-2} e_R$ by monotonicity. Absorption gives
\[
            \sum_r r^{-2} e_r
            \le C R^{-2} e_R + C\sum_r r^{-2} b_r.                    \tag{18}
\]
This also covers $R<M$ by the top-scale bound. Since $b_r\le e_r\le\epsilon\le1$, substituting into (2) proves (1).

More precisely, (1) holds with $\sqrt{b_r}$ replaced by the dual norm
\[
 j_r=\sup\{|\langle F,d_A v\rangle|:\ v\text{ a one-form supported in }B_{4r},\ \|Dv\|_2\le1\}.
\]
Use $j_r$ in (9) and $j_r^2$ in (17)–(18). Cauchy–Schwarz gives $j_r\le C\sqrt{e_r}$, enough for the last substitution. For stationarity $j_r=0$. In particular a minimizer fixing the tangential boundary of the outer cube satisfies the sharp $C R^{-2}\sqrt{e_R}$ bound at sufficiently small action.

Finally suppose $e_R>\epsilon$. If $e_1>\epsilon$, boundedness $|I-P|\le2$ gives (2). Otherwise take the last dyadic $s<R$ with $e_s\le\epsilon$. Use (1) there and charge $s^{-2}\sqrt{e_s}$ to $4\epsilon^{-1/2}(2s)^{-2}e_{2s}$. This proves (2) for every field.

## 6. Sharpness and checks

**Algebra check.** In a separate exact-arithmetic check, 32 rational unit-quaternion cubes passed both the three-swap identity and the sign of the trace derivative computed by differentiating each of the four factors separately. To reproduce the sampling, use Python `random.Random(143917)`, label axes by bits $1,2,4$, and traverse valid positive edges in increasing order of vertex mask then bit. Per edge draw three integers $v$ independently with `randint(-4,4)` and take $(1-|v|^2,2v)/(1+|v|^2)$. After each cube draw the four imaginary variation triples with `randint(-3,3)` in traversal order of the origin $12$ face, assigning them to the positive links before inversion. This checks conventions only.

**Constant commuting flux.** Fix a unit $X\in\mathfrak{su}(2)$ and set $U_2(x)=\exp(\tau x_1 X)$, $U_i=I$ otherwise. The $12$ faces all have the same holonomy $\exp(\tau X)$, the rest are flat. Equation (8)'s left side is exactly zero on interior tests. For $0<|\tau|\ll R^{-2}$ the central distance is comparable to $|\tau|$ and $\sqrt{e_R}\asymp R^2|\tau|$. This attains the stationary scaling. A single perturbed link, with identity elsewhere, instead produces a central face of order $|\tau|$ while every $e_r$ is $O(\tau^2)$. A drop or residual term is necessary.

**Nested fluxes.** Even for $SU(2)$ one cannot replace $\sum_r r^{-2}\sqrt{b_r}$ by its $\ell^p$ version for any fixed $p>1$, including $p=\infty$, with uniform constants. This remains false with the full $\sum_r r^{-2}e_r$ term. Use $R=2^N$ and the cutoff of §4. Define real edge arrays
\[
 A^{(j)}_2(x)=x_1\chi(x/2^j),\qquad A^{(j)}_i=0\ (i\ne2),
 \qquad A=\sum_{j=0}^{N} A^{(j)},\qquad U_i(x)=\exp(\tau A_i(x)X).
\]
Write $d_0$ here for the ordinary edge-to-face curl. Each $d_0 A^{(j)}$ is uniformly bounded, supported on $O(2^{4j})$ faces, and equals the constant $12$ unit flux on faces contained in $B_{2^j}$. Thus $\|d_0 A\|_2\le C R^2$ and the $12$ curl at the origin equals $N+1$.

For any fixed cube $B=B_{8r}$, let $\Pi_B$ project onto ordinary curls of Lie-algebra edge arrays zero on tangential boundary links. The small-amplitude limit at fixed $N$ is
\[
 \lim_{\tau\downarrow0}\tau^{-2} b_r
      =\tfrac12\|\Pi_B((d_0 A)X)\|_{2,B}^2.                            \tag{19}
\]
This includes minimization over **all** $SU(2)$ replacements. To check it, exponentiate any linear competitor with the prescribed boundary to get the upper bound on the scaled minimum. In the reverse direction any minimizer has action $O_N(\tau^2)$ and hence all plaquettes $O_N(\tau)$ from identity. Take a tree on the connected boundary graph and extend to a spanning tree of the cube. By gauges equal to identity at boundary vertices, set the added tree links to identity. Boundary tree links are already $I+O_N(\tau)$. Each remaining chord forms a tree cycle whose holonomy is $I+O_N(\tau)$ by a finite square filling in the box, for instance by commuting neighboring coordinate steps and cancelling backtracks. Hence all links in this gauge are $I+O_N(\tau)$. Their logarithms divided by $\tau$ have a convergent subsequence along any sequence realizing the lower limit, with the required boundary data. The scaled energy converges along it to half the squared ordinary curl norm. Subtracting the resulting quadratic minimum gives (19).

A constant two-form pairs to zero with the allowed curls by telescoping, since all remaining edge terms lie in boundary facets. All scales with $2^j\ge8r$ therefore project to zero. The others have summed curl norm at most $C\sum_{2^j<8r}2^{2j}\le C r^2$. The scaled drops $r^{-2}\sqrt{b_r}/\tau$ thus have limits bounded uniformly in $N,r$. Divide the proposed $\ell^p$ improvement by $\tau$ and first take $\tau\downarrow0$ at fixed $N$. Every energy-sum term vanishes, the outer term is bounded, and the center tends to $N+1$. The remaining bound would give $N+1\le C(1+(N+1)^{1/p})$ for all $N$, a contradiction. This order of limits requires no uniform chart for minimizers as $N$ grows.

## 7. Prior art and scope

* [M. Skopenkov, arXiv:1709.04788v4, §2.3, especially Corollary 2.3.5](https://arxiv.org/pdf/1709.04788v4) gives a projected lattice Yang–Mills variational equation in a different cochain convention. Section 3 above derives the anchored trace derivative and its quantitative dual estimate directly.
* [L. Eriksson, AIRR v1, 15 December 2026, Theorems 1–2](https://airr.science/papers/ARR-2026-4QEE10FPWA86Q904/versions/v1/) reports a three-cell Bianchi defect and a periodic one-form Weitzenböck calculation for a blocked problem. I checked the version's theorem summaries, canonical SHA-256 prefix `b03e80237d868a98`, CC BY 4.0. I did not replay the formal artifacts. The proof above includes the needed two-path factorization and full graded commutator estimate.
* T. Bałaban's [covariant Green function paper](https://doi.org/10.1007/BF01214744) (1983) and [background-field variational problem](https://doi.org/10.1007/BF01229381) (1985) are relevant precedents. I used the bibliographic abstracts for scope. The latter imposes fixed averages on regular configurations. Neither result is an input here.
* [P. Smith and K. Uhlenbeck, arXiv:1811.03135v3, §§3–4](https://arxiv.org/pdf/1811.03135v3) provide continuum context for curvature estimates by Weitzenböck and scalar inequalities. Our lattice argument uses a small number of Sobolev steps on a projected homogeneous field, with the action defect controlled separately.

I did not locate the stated dyadic action-drop estimate in these sources. No external source files were copied. The proof gives no distributional estimate for the drops under a Wilson law, no identification of a continuum observable, and no physical mass gap. The nested-flux example specifically obstructs removing a logarithm by a deterministic square-sum substitution alone.
