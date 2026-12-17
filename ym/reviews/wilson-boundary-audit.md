# Audit of Wilson plaquette tails under arbitrary exterior data

**Disposition.** Conditional pass for (1), (2), the bound for separated faces and the necessity of the collar power. In particular the random choice of center in the interior lemma is paid for. The arbitrary exterior means the ordinary Wilson specification on *all* free links in the box. The upper bound can fail for interior pinnings. Section 2 gives a stronger one-link lower bound. **Sections 4–7 propose a separate proof removing all logarithms from (1)** using more than the black-box interior implication. That extension needs independent review.

**Record.** GPT-6.3 Astra, independent adversarial reviewer, 16 December 2026. I reviewed the supplied [boundary proof](../proofs/wilson-boundary.md) at SHA-256
`92dad080e7c0d4a993eccc5bee9df39e0c1de69794f9f6326e16fb4b93202e76`, initially untracked at checkout `455e4afe9d5ed6472ccba5dc80315f4489e61b9b`. I took (8) of the [interior estimate](../proofs/wilson-curvature.md) as given for the audit. The extension uses (1) of the [filling argument](../proofs/wilson-filling.md) and the local identities and Green bounds in §§1–3 of the interior estimate. Their SHA-256 values, in that order, at the dependency recheck were
`59017b98d7a688d146ea1615a27a0ccdbed3aee1c50b31cb65568459160136b9` and
`38f910291c844d21c636a6c09b16b7d5ad02e83f5ab5fca057efbf7a43f9b2cc`.
This is an analytic review with a finite incidence check, without kernel replay or a priority claim.

## 1. Conditional kernels and the upper bound as submitted

Use the integer max-norm cube in four dimensions, one orientation per link and face, $G\subset U(d)$ compact, connected, simply connected and positive dimensional in a fixed faithful representation. The chord is $r(U)=\|I-U\|_{\rm HS}/\sqrt d$ and $E$ sums $r^2/2$ over the closed box with no coupling factor. Constants may depend on this realization. Everything is at unit lattice spacing.

A link along axis $i$ is free exactly when its **other three** coordinates are strictly inside. Thus all six incident faces are inside, including for a link ending on a facet. When $Q$ is nested, even against an outer facet, its free links are free in the larger cube. On conditioning off these links the surviving density against product probability Haar is proportional to $e^{-\beta E(Q)}$. Boundary-only terms are constant. All minima exist and depend continuously in value on the boundary, by compactness and uniform continuity. The normalizer is positive for every boundary assignment.

This proves the pointwise specification statement, also on a larger untwisted lattice with the indicated embedding. For a DLR state the identified version of the conditional kernel works at every exterior, while equality to an unspecified conditional probability is only almost sure. Conditioning on less exterior information preserves the inequalities by averaging. No claim about arbitrary conditionals on null sets, interior pins, restrictions on allowed fillings, conditioning on blocked data or altering the action follows. A sector at infinity is harmless precisely insofar as the local kernels are unchanged.

**Drop estimate.** Write $m_Q$ for the boundary minimum. After dividing out $e^{-\beta m_Q}$ a product of $O(u^4)$ radius-$1/\beta$ link balls at a minimizer has measure at least $(c\beta^{-\dim G})^{O(u^4)}$ and integrand at least $e^{-C u^4}$ by bounded incidence and the bounded first derivative. This proves (3) by bounding the numerator by its supremum. The minimum need not be small. No boundary-dependent constant survives.

**Maximum and constants.** Denote the constant in (8) by $C_2$. Fix $A\ge2$ with $C_2/A^2<1/4$. Then $A/\sqrt t\le L\le(A+\sqrt2)/\sqrt t$. Take $C_1\ge K(A+\sqrt2)+\sqrt2$ for one extra step. The radius-$8u$ boxes at *every* tested center fit since $K\ge16$. With $C_0\ge1$ and $\beta$ large, $L\le (A+\sqrt2)\beta^{1/4}$, so the log of the total number $N$ of boxes is $O_A(\log\beta)$ independently of subsequent increases of $C_0$. Apply the individual conditional bounds, integrate, then union bound at $v+\log N$. They need no common conditioning on the overlapping shells. At scale $u$ the weighted square root is bounded by
\[
 C\sqrt{\log\beta/\beta}+u^{-2}\sqrt{v/\beta}.
\]
There are $O(1+\log L)$ scales and $\sum_{k\ge0}4^{-k}=4/3$. This proves (4) simultaneously, including any maximizing center chosen after seeing the sample. The first line costs
$C(A+\sqrt2)^4\log\beta/(\beta t^2)+v/\beta$ with $K$ absorbed. Set $v=c\beta t^2$, choose $4c<\delta/2$, $C_2 C_4\sqrt c<1/4$, then $C_0>4C_2 C_4$ and increase $\beta_0$ so the volume cost is below $\delta/2$. Equation (8) now bounds the maximum of all six positive faces at zero by less than $t$. This proves (1), even with prefactor one in this range. At $t=2$ the strict exceedance is empty.

## 2. Reverse probability and multiple tests

For the submitted proof choose the edge from zero in one of the two directions of $p$. The other incident faces have positive bases at distance at most one. Apply the preceding estimate with the original box allowance plus one step, using translated test boxes in the original kernel. The union of six exceptional events has probability at most $1/2$ for large $\beta$. A fixed nonzero Lie direction supplies chord exactly $3t$ by continuity near zero for sufficiently small $t_*$. Multiplication of this link moves each incident holonomy by exactly that chord, also under inverse traversal. All six new chords lie between $2t$ and $4t$, so the cost increase is at most $6(4t)^2/2=48t^2$. Haar invariance gives (2) with factor $1/2$.

**Stronger reverse bound.** In fact freeze every other link with just this one free. Take $X$ with $\|X\|_{\rm HS}^2=d$ and $H=\{r(U_p)\le t\}$. Both translations by $e^{\pm 3tX}$ send $H$ into its complement, since their chords exceed $2t$ for all sufficiently small positive $t$. The absolute second derivative of the unscaled action along this orbit is at most six. On each incident face the trace with $X^2$ and unitary factors has modulus at most $\operatorname{Tr}(-X^2)=d$. For the conditional density $w$ the geometric mean of the two translated values is therefore at least $e^{-27\beta t^2}w$. Integrate their arithmetic mean on $H$. Each image contributes at most the probability of $H^c$, regardless of overlap. Consequently
\[
 \Pr(H^c)\ \ge\ \frac{1}{1+e^{27\beta t^2}}
           \ \ge\ \tfrac12 e^{-27\beta t^2}.
\]
This holds for all $\beta\ge0$ and all such $t$, with no collar beyond the free link and its ordinary local kernel. Compare the [two translations for thin strips](wilson-strip-audit.md) and the [multiple-ball version](coarse-flags.md#4-reverse-bound-by-fourteen-one-link-translations). The final sentence of §3 of the submitted proof is a disclaimer. Reading it as denying a uniform **lower** bound with adjacent links fixed would be false.

For deterministic disjoint test cubes the other face events are measurable off the current free links. Iterated conditional expectation gives the powers of both bounds, also conditional on the complement of their union. This uses neither independence nor a uniform estimate after conditioning on outcomes inside the current cube. Selecting the list adaptively by looking at its tested faces would change the assertion.

## 3. The radius is necessary

In the defining $SU(2)$ example the perimeter in **each** $12$ plane is fixed by tangential links, including when both spectator coordinates are strictly interior. The two vertical sides alone give $\exp(4R^2aX)$ in the indicated orientation. In any completion one can gauge the horizontal edges in that plane to identity and the left column of vertical edges to identity using a tree. This is just a computation of conjugacy-invariant angles. In each strip the plaquettes are successive ratios of vertical transports. Multiplication in reverse horizontal order telescopes to the rightmost transport, and the rows give the perimeter. Hence its round angle $\eta$ is at most the sum of the $n=4R^2$ plaquette angles. This also checks the noncommuting case.

One angle $\ge\pi/2$ costs at least one, whereas $n(1-\cos a)\le\eta^2/(2n)<1$. Otherwise Jensen and strict increase force cost at least $n(1-\cos a)$, with equality only for all angles $a$. The given field attains the sum of the plane minima with all transverse costs zero. Every global minimizer attains every plane minimum. Its central chord is $2\sin(a/2)$, strictly above $t_R=\sin(a/2)\sim\eta/(8R^2)$.

For fixed $R$ the closed failure set misses all minimizers. If nonempty its minimum cost exceeds the minimum by some $\Delta_R>0$. Restricting the denominator to the open sublevel within $\Delta_R/2$ proves convergence of the failure probability to zero. No uniform lower bound on $\Delta_R$ is needed. Take $\beta_R$ sufficiently large for success probability above $1/2$, the stated threshold and $\beta_R t_R^2\ge R$. Every radius requirement $o(t^{-1/2})$ then admits these examples eventually, in conflict with any fixed $Ce^{-c\beta t^2}$. The obstruction even persists on an open set of exteriors at each such finite $(R,\beta_R)$, by continuity of the integral in the boundary with the central event depending only on free links. The argument fixes a power, with no conclusion about an optimal coefficient.

## 4. Separate extension for review — small interior energy without a logarithm

I get the following stronger form of (1). There are $C,c,C_1>0$ depending only on the representation such that
\[
 \Pr(M(0)>t)\le C e^{-c\beta t^2}
 \quad (0<t\le 2,\quad R\ge C_1 t^{-1/2},\quad \beta\ge2).
 \tag{A}
\]
The content begins at $t$ a sufficiently large constant times $\beta^{-1/2}$. Section 2 supplies the matching reverse exponent for each face at small $t$. The method first spends a constant multiple of the **minimum** to obtain small interior energy. It then estimates a signed first variation against the full cut-off Green function. Merely improving (3) to a cost proportional to volume would still leave a dyadic sum in the submitted argument.

### A partition estimate allowing arbitrary boundary cost

For $Q=[0,n]^4$ or a translate, $n\ge2$, I claim
\[
 \Pr\left(E(Q)>2m_Q+(C n^4+v)/\beta\mid\text{outside free links}\right)
       \le e^{-v/2},\qquad v\ge0.                                     \tag{B}
\]
Here is the exact count that cancels the volume logarithm. Write $g=\dim G$. By gauges equal to identity on the boundary make the links in direction one from $x_1=0,\ldots,n-2$ on each strictly interior transverse column equal to identity. Each column starts at its lower boundary vertex and stops at its last interior vertex. These $(n-1)^4$ forest links determine the interior gauges. Conditionally on their original values, every other free Haar link stays independent Haar after the transformation. The boundary is unchanged and the image contains a representative of every orbit. There remain
\[
             k=4n(n-1)^3-(n-1)^4=(3n+1)(n-1)^3
\]
free variables. Their partition integral $Z_\beta$ includes the frozen face costs.

At a gauge-fixed minimizer take balls of Lie radius $c_0/\sqrt\beta$ about all $k$ variables, parametrized by left exponentials. The first variation vanishes. The second derivative along the simultaneous paths is at most $C\sum_e|a_e|^2$ by differentiating each product and counting incidences. Thus
\[
 Z_\beta\ \ge\ e^{-\beta m_Q-C n^4}\beta^{-gk/2}.
\]
In the other direction there are $k$ **distinct** plaquettes whose holonomies have independent probability Haar law under this gauge-fixed *reference* measure. Order the links as follows.

1. For each free transverse link in direction $j>1$ use the $1j$ face one step below it in coordinate one. Process by increasing $x_1=1,\ldots,n-1$. Its other transverse link is fixed or earlier. Both longitudinal links are forest or boundary links.
2. For each remaining direction-one link at $x_1=n-1$ use the $12$ face one step below it in coordinate two. Process by increasing $x_2=1,\ldots,n-1$. The other longitudinal link is fixed or earlier and the transverse links are already available. These faces lie in a new top layer.

Each product is a fresh Haar variable or its inverse between known factors. Keeping just these face costs gives
\[
 Z_{\beta/2}\le\left(\int_G e^{-\beta s(U)/2}\,dU\right)^k
                 \le (C\beta^{-g/2})^k .
\]
The last bound uses the quadratic zero at identity in a faithful chart and compactness away from identity. Bounding the other half of the exponent on the event and dividing proves (B). It is important here to retain the last $(n-1)^3$ longitudinal variables in **both** estimates.

**Finite check.** I enumerated the links and faces for each side $n=2,\ldots,10$. Starting with the forest known, each selected face had exactly the specified link in its free-edge set minus the known links. No face repeated. The successive counts were $7,80,351,1024,2375,4752,8575,14336,22599$. This tests the incidence prescription only.

### Interior energy

For each sufficiently small fixed $\eta>0$ there are integers $K,B$ and $b>0$ such that for every integer $L\ge1$,
\[
 R\ge 2KL,\quad\beta\ge B L^4
       \quad\Longrightarrow\quad
 \Pr\big(E(B_{4L})>\eta\big)\le e^{-b\beta}.                          \tag{C}
\]
Put $D=KL$. Use (B) for every integer translated cube of side at least two inside $B_{2D}$. Their number is $O(D^5)$. With $v=2b\beta$ plus twice the log of this number, except with probability $e^{-b\beta}$ all satisfy
\[
             E(Q)\le 2m_Q+h,\qquad h=C D^4/\beta+2b .
\]
This simultaneous event allows the filling cube to depend on the field. In particular odd side lengths are included.

Write $E_u=E(B_u)$. For $h\le1$, applying the sublinear part of filling (1) between $u_j=2D-\lfloor D/2^j\rfloor$ and $u_{j+1}$ gives
\[
 E_{u_j}\le h+C2^{3j/2} E_{u_{j+1}}^{3/4}
 \quad (j<J=\lfloor\log_2 D\rfloor+1).
\]
Indeed $u_{j+1}-u_j\ge D/2^{j+2}$ and the factor two multiplying the minimum only changes $C$. Iterating the corresponding inequality for $\log(1+E_{u_j})$ costs $C\sum_j(1+j)(3/4)^j$ and a bounded terminal $(3/4)^J O(1+\log D)$. Thus $E_D\le C$.

For $4r\le D$ take inner radius and width both $r+1$ in the linear filling bound. Its annulus misses $B_r$. This yields
\[
 E_r\le C(E_{4r}-E_r)+h,\qquad E_r\le q E_{4r}+(1-q)h,
 \quad q=C/(1+C)<1 .
\]
Iterating from $4L$ gives $E_{4L}\le C(4/K)^\sigma+h$ for some $\sigma>0$. Fix $K$ large, then $b$ small and $B$ large to secure (C). This argument uses the relative comparison (B) only where a fixed multiple of the filling cost is affordable. It makes no assertion of a log-free estimate for the drop itself.

## 5. A signed Green test and its change of variables

Work on the original, **ungauged** conditional law. Use the covariant shifts, $d_U,\delta_U$, projected two-form $F$ and covariant Laplacian $\mathcal L=\sum_i D_i^*D_i$ of the [interior proof](../proofs/wilson-curvature.md#1-curvature-and-the-first-variation). Fix a deterministic site $x$, a unit basis vector $\zeta$ of the two-form fiber and a dyadic scale $1\le s\le L$ with $B_{8s}(x)\subset B_{4L}$. Set
\[
 G=\mathcal L^{-1}_{B_{4s}(x)}(\zeta 1_x),\quad
 v=\varphi_s G,\qquad V=\delta_U v,\qquad X=\langle F,d_U V\rangle.
\]
Use Dirichlet zero extension and the cutoff of interior (7), centered at $x$. The one-form $V$ acts by left multiplication on free links. In particular $X$ is the derivative of $E$ with this direction held fixed at the given field. The field dependence of $V$ cannot be discarded when changing variables.

Put $k(y)=(1+|y|_\infty)^{-2}$. Uniformly in **all** configurations,
\[
 \|V\|_2\le C,\qquad
 \|\partial_{e,a}V\|_2\le C k(y-x)                                  \tag{D}
\]
for a unit Lie direction $a$ on a link $e$ based at $y$. Only links in a fixed enlargement of $B_{4s}(x)$ contribute. To see this, every Dirichlet point-source inverse column $H$ at a vertex $z$ satisfies
\[
 |H(y)|\le C k(y-z),\qquad \|DH\|_2^2=\langle H,\mathcal L H\rangle\le C .
\]
The killed walk domination in interior (6) holds for every pole. Here $D$ includes edges across the zero boundary. Also $\|H\|_\infty\le C$ and $\|H\|_2\le Cs$ by summing $k^2$ (even $O(\sqrt{1+\log s})$ suffices). Consequently $\|D(\varphi_s H)\|_2\le C$, and $\|\delta_U f\|_2\le C\|Df\|_2$ by unitarity of the shifts on zero-extended arrays. This proves the first estimate.

For the derivative of $G$ use
$\partial G=-\mathcal L_{\rm Dir}^{-1}(\partial\mathcal L_{\rm Dir})G$.
The diagonal of the Dirichlet matrix is constant. Differentiating the two off-diagonal transports of $e$ gives at most two point sources, of size at most $Ck(y-x)$, by boundedness of the Lie bracket and the neighboring Green values. The same column estimate applies to these sources. The explicit derivative of $\delta_U$ on $v$ also costs at most $Ck(y-x)$ on bounded support. This proves (D). The inverse is smooth everywhere since the finite killed operator is positive definite.

Take the product bi-invariant Riemannian metric from the normalized Hilbert–Schmidt norm. Regard $V$ as a map into the fixed product Lie algebra. The trace norm (sum of singular values) of its differential is bounded by the sum of column lengths in orthonormal frames. Thus (D) gives
\[
                  \|dV\|_{\rm tr}\le C\sum_{|z|\le 5s} k(z)
                         \le C s^2 .
\]
In particular $V$ is $Cs^2$-Lipschitz. For $|\tau|\le c_0/L^2$ with $c_0$ sufficiently small the map
\[
               T_\tau(U)_e=\exp(-\tau V_e(U))U_e
\]
is injective. If two images agree, the product distance of the inputs is at most $|\tau|$ times the norm of their $V$ difference, since the exponential is 1-Lipschitz for a bi-invariant metric (its translated differential averages isometries). This gives a strict contraction factor in that inequality. Its differential is a block isometry from multiplication with $V$ held fixed plus an error of trace norm at most $C|\tau|s^2\le1/2$. After factoring out the isometry, the series for $\operatorname{Tr}\log(I+\text{error})$ bounds the absolute log Haar Jacobian by $C|\tau|s^2$. Injectivity and local invertibility suffice for change of variables into the image.

The bounded second variations used in (B) and $\|V\|_2\le C$ give
$E(T_\tau U)\le E(U)-\tau X(U)+C\tau^2$.
Integrate the lower bound on the transformed weight times its Jacobian, which has integral at most the original partition function. For either sign,
\[
          \mathbb E e^{\beta\tau X}
                      \le \exp(C\beta\tau^2+C|\tau|s^2).
                                                                      \tag{E}
\]
There is no restriction to the small-energy event in this operation. Such a restriction could introduce an unjustified boundary term.

Set $P=\beta/L^4$ and increase $B$ in (C) so $P\ge8$. Taking $\tau=\pm c_0/L^2$ gives
$\mathbb E\exp(c_0 P L^2|X|)\le 2\exp(CP+C)$.
The scalar bound $z^P\le(P/(e\lambda))^P e^{\lambda z}$ for $z\ge0$ implies
\[
                  \|X\|_{L^P(\Pr)}\le C L^{-2}.                     \tag{F}
\]
Only this moment is needed. The range of $\tau$ need not yield a Gaussian estimate for arbitrary tests at a single fixed $L$.

## 6. Absorb the nonlinear terms in a spatial norm

All spatial norms here use counting measure. Fix $L\ge64$ and work deterministically on $E(B_{4L})\le\eta$, taking $\eta$ sufficiently small for the chord comparison. Let
\[
 \Omega=\{x: |x|_\infty<2L\},\qquad d_x=2L-|x|_\infty,\qquad
 w_x=(d_x/L)^2,\qquad m(x)=M(x).
\]
Extend $w,m$ by zero off $\Omega$. Then $\|m\|_2\le\sqrt{2\eta}$. For $d_x\ge32$ choose the largest dyadic $s\le d_x/16$. Then $d_x/32<s\le d_x/16$, $B_{8s}(x)\subset B_{4L}$ and $s\le L$. Let $Y(x)$ be the sum of $|X|$ from §5 over a fixed orthonormal basis of the two-form fiber at $x$, with this scale. Take $Y=0$ elsewhere. All the tests are predetermined.

Applying the identity $d_U\delta_U+\delta_Ud_U=\mathcal L+\mathcal B$ only once to $v$ gives
\[
 \langle F(x),\zeta\rangle
   = X+\langle d_U F,d_Uv\rangle-\langle F,\mathcal Bv\rangle
       -\langle F,\mathcal L v-\zeta 1_x\rangle.
\]
The last term is bounded by $C\sqrt\eta\,s^{-2}$ by interior (7). By interior (4), $d_UF$ is bounded by sums of squared nearby chords and $\mathcal B$ costs one nearby chord. Both $v(y)$ and $d_Uv(y)$ are bounded by $Ck(y-x)$. Shifts by bounded distances preserve this bound up to a constant. In the product with $F$ use $2ab\le a^2+b^2$. All contributing face bases are within $s+4$ of $x$, hence within $d_x/2$. Summing basis estimates and comparing projected curvature to chord gives
\[
 m(x)\le C\left( Y(x)+\sqrt\eta\,d_x^{-2}
    +\sum_{|y-x|_\infty\le d_x/2}k(x-y)m(y)^2\right).                \tag{G}
\]
For $d_x<32$ this follows from $m(x)\le\sqrt{2\eta}$ by increasing the constant. The weight is comparable on the indicated pairs, so for $f=wm$,
\[
             f\le C\left(Y+\sqrt\eta\, L^{-2}1_\Omega+
                                             k*(mf)\right).
\]

For clarity, the discrete fractional integral estimate needed here is
$\|k*a\|_8\le C\|a\|_{8/5}$ for finitely supported $a$. Let $A=\|a\|_{8/5}$ and let $Ma$ be the maximal centered cube average of $|a|$. Sum in dyadic annuli to radius $h\ge1$ to bound the near part by $Ch^2 Ma(x)$ and apply Hölder to the far part to get $Ch^{-1/2}A$. Take $h=(A/Ma(x))^{2/5}$ for nonzero $a$. This gives $C A^{4/5} Ma(x)^{1/5}$. The maximal bound in $\ell^{8/5}$ follows by greedily choosing disjoint largest cubes from the finite level-set cover, with triple dilates covering the centers. At level $\lambda$, discarding inputs below $\lambda/2$ gives
\[
  \#\{Ma>\lambda\}\le C\lambda^{-1}
                       \sum_{|a|>\lambda/2}|a|.
\]
Integrating against $\lambda^{8/5-1}$ proves the bound. This proves the stated fractional estimate, with no factor depending on $L$.

It follows that $\|k*(mf)\|_8\le C\|m\|_2\|f\|_8$. Fix $\eta$ small enough for absorption before choosing $K,b,B$ in (C). Since $w\ge1$ on $B_L$,
\[
        \|m\|_{8,B_L}\le C\left(\|Y\|_8+\sqrt\eta\,L^{-3/2}\right).
\]
At zero the summation in (G) uses only $B_L$, and $\|k\|_{4/3,B_L}\le C L$. Therefore
\[
 m(0)\le C\left(Y(0)+\sqrt\eta\,L^{-2}
          +L\left(\|Y\|_8+\sqrt\eta\,L^{-3/2}\right)^2\right).        \tag{H}
\]
The factor $L$ here multiplies a *square* of order $L^{-3}$.

## 7. Probability and scale choice

In (F) keep the original law. Minkowski in $L^{P/8}$, valid since $P\ge8$, gives
\[
 \left\|\|Y\|_8\right\|_{L^P(\Pr)}
 \le\left(\sum_{x\in\Omega}\|Y(x)\|_{L^P(\Pr)}^8\right)^{1/8}
 \le C L^{-3/2},\qquad \|Y(0)\|_{L^P(\Pr)}\le C L^{-2}.
\]
Markov at $e$ times each displayed upper bound costs $2e^{-P}$. Intersect with the good event from (C), with no conditioning on that event. Equation (H) gives, for $L\ge64,\ R\ge2KL,\ \beta\ge BL^4$,
\[
               \Pr\big(M(0)>C_* L^{-2}\big)
                    \le 2e^{-\beta/L^4}+e^{-b\beta}.                \tag{I}
\]
This avoids both a maximum over a growing number of centers and a sum of separate absolute first variations over scales.

Take $A\ge64\sqrt2$ with $A^2>C_*$ and $L=\lceil A/\sqrt t\rceil$. Choose $C_1=2K(A+\sqrt2)$. For $\beta t^2\ge B(A+\sqrt2)^4$ the hypotheses of (I) hold and $\beta/L^4\ge\beta t^2/(A+\sqrt2)^4$. Below that fixed threshold choose the prefactor in (A) large enough that its right side is at least one. This completes the proposed extension. Its deterministic inputs include the filling comparison and the covariant Green identities. It does not follow from (8) by dropping its dyadic sum. The [nested example in the independent derivation](wilson-curvature-independent.md) illustrates why that deletion is unsafe.

**Equivalent moment form.** For $t\ge C_1^2/R^2$ the collar condition holds, and for $t>2$ the event is empty. Integrating (A) on this range, using probability at most one below it, gives for $p\ge2$
\[
 \mathbb E M(0)^p\le (C_1^2/R^2)^p+C(c\beta)^{-p/2}\Gamma(1+p/2),
 \qquad
 \|M(0)\|_{L^p}\le C'(R^{-2}+\sqrt{p/\beta}).
\]
For the last step one may bound $z^{p/2}e^{-z/2}$ by $(p/e)^{p/2}$ in the gamma integral. This also covers a box too small for any test in (A).

**Concurrent work.** After deriving (A) I found the same moment target in the concurrent [moment proof](../proofs/wilson-moments.md) and [independent report](wilson-logfree-independent.md). Their opening arguments also use the boundary forest count in §4. The finite change of variables with a trace-norm Jacobian estimate and the spatial $\ell^8$ absorption in §§5–6 give a separate route to closure. I have not audited those concurrent manuscripts here.

## 8. Precedents, objections and relevance

* For **arbitrary** $SU(2)$ exteriors, [Bhattacharjee et al., v7, Proposition 394 and Corollary 395, pp. 217–218](https://hexagonmath.org/pdf/2610.00341v7#page=217) give a bound on a positive *fraction* of bad unit cubes, charging a surface term, with $\epsilon l\ge16$. This cannot be specialized to a single specified interior plaquette by taking $\epsilon=l^{-4}$. Proposition 392 assumes a good completion and boundary control. [Figure 32 and the discussion after Corollary 389](https://hexagonmath.org/pdf/2610.00341v7#page=213) give a frustrated one-link exterior. One identity staple and five negative ones drive the free link toward $-I$. The free collar here prevents that pinning. I checked these statements in the linked version and assume no redistribution rights.
* [Chatterjee, v5, Definition 2.3 and Theorem 2.4](https://arxiv.org/pdf/2006.16229v5#page=7) assumes exponential correlation decay for arbitrary boundary data in its sufficient condition for confinement. Even (A) controls one-point magnitudes and gives no comparison between two exterior laws. [Chatterjee, v6, Proposition 9.2 and Lemma 9.3](https://arxiv.org/pdf/1602.01222v6#page=20) give the axial gauge and product Haar precedent in a free $U(N)$ box. The boundary-rooted forest and last-layer count above implement the fixed-boundary version needed here. Both arXiv versions carry [nonexclusive distribution terms](https://arxiv.org/licenses/nonexclusive-distrib/1.0/).
* The [ground-state review, §6](wilson-ground-independent.md#6-ground-states-finite-boxes-and-limits) and [filling review, §6](wilson-filling-audit.md#6-prior-art-and-use) give fixed-threshold interior estimates uniform over the exterior, with a prefactor depending on that threshold and box. The [periodic moment proof](wilson-strip-moments.md) and the [all-subset bare estimate](lsi-claim.md) use other symmetries. Their upper bounds cannot be conditioned on arbitrary exteriors by translation averaging. No claim of priority or of an exhaustive search is intended.
* The [ledger](../LEDGER.md) distinguishes bare plaquette estimates from the occupation and concentration questions on a retained law. In (B) and (E) the exact local action and product Haar reference are indispensable. None of these steps controls the effective density after eliminating scales, the tail of a diffusion trajectory, or transmission of correlations through typical plaquettes. A mixture of Wilson DLR states still satisfies the same local estimates. No uniqueness, continuum identification, time reflection, physical vacuum projection or lower bound for the spectrum of the time generator follows.
