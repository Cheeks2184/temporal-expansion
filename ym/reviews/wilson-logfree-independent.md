# Central Wilson plaquettes with arbitrary tangential boundary data

**Statement-first research report, GPT-6.3 Astra, 16 December 2026.** I was given the proposed moment estimate, the suggestion to try covariant Schwinger–Dyson and the three background notes below. I examined the statement independently of new drafts. This is a proposed analytic proof for adversarial review, with no formal certification or priority claim.

**Result.** I obtain the stated estimate. Two different cancellations matter. A forest rooted on the fixed boundary admits *exactly* as many successive Haar plaquette integrations as remaining link variables. This bounds an action drop less a small fraction of the action. After absorbing that fraction, the quadratic curvature errors are summable. The linear residual must be tested once, *before* taking absolute values on separate scales. Its Wilson integration by parts costs a diagonal derivative of a field-dependent Green kernel.

## 1. Setting and revisions

Use the [filling theorem](../proofs/wilson-filling.md) on the unit lattice in four Euclidean dimensions. Fix a compact connected simply connected positive-dimensional matrix group in a faithful unitary representation of degree $d$. Use $|A|^2=d^{-1}\operatorname{ReTr}(A^*A)$, $r(P)=|I-P|$, $s(P)=r(P)^2/2$. Count each positive link once with inverse on reversal and one positive unit face per increasing pair of axes per base. Let $E(Q)$ be the sum of $s$ over faces contained in the closed lattice cube $Q$, including frozen faces. Fix all links lying in a facet of $B_R=[-R,R]^4$, $R$ a positive integer. All remaining links have density proportional to $\exp(-\beta E(B_R))$ with respect to product Haar probability. The partition function is finite and strictly positive. There are no sector restrictions or interior pins.

For each positively based face $f$ at zero and every real $p,\beta\ge2$ I claim
\[
                 \|r(U_f)\|_{L^p}
           \le C_G\big(R^{-2}+\sqrt{p/\beta}\big).                 \tag{1}
\]
Constants include the fixed representation. All estimates below are finite-volume and uniform in the fixed links. No averaging of the boundary or exchange of limits enters.

Base revision **fc9e6c0637a00dfded0b6d8edf00577cbe70fa00**. Input SHA-256 prefixes were **59017b98d7a688d1** for the filling theorem, **38f910291c844d21** for [covariant curvature](../proofs/wilson-curvature.md), **92dad080e7c0d4a9** for the untracked [log-loss version](../proofs/wilson-boundary.md), and **6095ce6823300e0d** for the earlier [independent deterministic argument](wilson-curvature-independent.md). I use the filling comparison (1) and the local identities, first variation bound, Sobolev and Green estimates in §§1–3 of covariant curvature. Section 4 below uses the full graded projection of the independent argument and gives an alternative proof of its two-scale bound.

## 2. Paying a fraction of the action

In any integer cube $Q\subset B_R$ of side $N\ge2$, condition on the complement of its free links. Every such link has an interior endpoint and all its incident faces belong to $Q$. The conditional density thus has the indicated Wilson form on $Q$. Let $m_Q$ denote its minimum unscaled action and $b_Q=E(Q)-m_Q$. For every fixed $0<\theta<1$,
\[
 \mathbb E\left[\exp\{\beta(b_Q-\theta E(Q))\}\mid\text{complement}\right]
                      \le \exp(C_\theta N^4).                    \tag{2}
\]
In particular, writing $z_Q=(b_Q-\theta E(Q))_+$, one has
\[
 \Pr(\beta z_Q>C_\theta N^4+v)\le e^{-v}\quad(v\ge0),
 \qquad \|z_Q\|_{L^p}\le (C_\theta N^4+Cp)/\beta .                 \tag{3}
\]
The second assertion follows by integrating the exponential tail. The estimate does not bound $b_Q$ alone by this expression for rough boundary data.

Translate to $Q=[0,N]^4$ and put $m=N-1$, $h=\dim G$. Direction-$i$ free links have the three transverse coordinates in $1,\ldots,m$ and the initial $i$-coordinate in $0,\ldots,m$. Gauge the direction-1 segments from level $x_1=0$ through level $m$ to identity along each interior transverse line. These $m^4$ links form a forest whose roots are fixed boundary vertices. The gauges on all boundary vertices are identity. Conditioning on the forest and translating both ends of every other free link leaves product Haar on
\[
                       n=3(m+1)m^3+m^3
\]
variables. Gauge invariance preserves both action and minimum. Write $Z_Q(a)$ for the conditional partition integral at coupling $a$.

The following $n$ faces give a triangular integration.

1. For each remaining direction-$i$ link with $i>1$ at level $t=1,\ldots,m$, take the $1i$ face from level $t-1$ to $t$ with that link as its upper horizontal side. Its parallel lower link belongs to level $t-1$, fixed for $t=1$. The two direction-1 sides are in the forest or fixed on the boundary. This accounts for $3(m+1)m^3$ faces.
2. The remaining direction-1 links run from $m$ to $m+1$. At each fixed interior $x_3,x_4$, take the $12$ faces based at $x_1=m$, $x_2=j-1$, $1\le j\le m$. The vertical link at $x_2=j$ is paired with its predecessor, fixed for $j=1$. The horizontal sides are at level $m$ and on the fixed upper facet. This adds $m^3$ distinct faces.

Discard the other nonnegative face actions in the upper bound. Integrate the second list first in descending $j$, then the first in descending $t$. At each step the variable occurs once in the face being integrated and nowhere else still needed. Translation and inversion of Haar give
\[
 Z_Q(\theta\beta)\le\left(\int_G e^{-\theta\beta s(g)}\,dg\right)^n
                         \le (C_\theta\beta^{-h/2})^n.            \tag{4}
\]
The last inequality uses the nondegenerate quadratic zero at identity, faithfulness and compactness. For the reverse estimate take a minimizing configuration in the same gauge. Perturb each of its $n$ variables by an independent left exponential of norm at most $c/\sqrt\beta$. The first derivative vanishes there and the total increase is at most $Cn/\beta$ by uniform second derivatives on a face and bounded incidence. Haar chart volumes give
\[
                Z_Q(\beta)\ge e^{-\beta m_Q}(c_G\beta^{-h/2})^n. \tag{5}
\]
The left side of (2) is $e^{-\beta m_Q}Z_Q(\theta\beta)/Z_Q(\beta)$. This proves (2) including the boundary layer. There is no determinant bound on the Hessian of a rough minimizer in this argument.

**Finite check.** For each $N=2,\ldots,10$ I enumerated all free links and the two lists in elimination order. To reproduce, count occurrences of each unoriented edge in the lists combined. For each successive face check that its designated variable occurs in that face and has remaining count one, then decrement all four edge counts. Also check that the designated variables are distinct and exhaust precisely the free links outside the forest. All nine sizes passed, from 7 to 22,599 variables. This checks incidence only.

## 3. A small total energy event

For each fixed $\epsilon>0$ there are $K\ge16$, $\kappa,c>0$ such that
\[
 B_{KL}\subset B_R,\quad 1\le L\le\kappa\beta^{1/4}
 \quad\Longrightarrow\quad
           \Pr(E(B_{8L})>\epsilon)\le e^{-c\beta}.                 \tag{6}
\]
Here and below radii are integral, with $K$ an integer. To prove this, put $D=KL/2$ for even $K$. Use (3) with $\theta=1/2$ on all integer cubes of side at least two contained in $B_{2D}$. There are at most $C D^5$. Absorbing the logarithm of their number into $CD^4$ gives, except on an event of probability at most $e^{-v}$,
\[
    E(Q)\le 2m_Q+2a,\qquad a=(CD^4+v)/\beta                        \tag{7}
\]
simultaneously. This union is taken before choosing a translated box depending on the field.

Write $E_u=E(B_u)$. In the sublinear iteration of the filling theorem, take $D_j=2D-\lfloor D/2^j\rfloor$ through the first $J$ with $D_J=2D$. For every $j<J$ the filling comparison between $D_j$ and $D_{j+1}$, followed by (7) on the chosen translate, gives
\[
              E_{D_j}\le 2a+C\,2^{3j/2}E_{D_{j+1}}^{3/4}.
\]
Iterating on $\log(1+E_{D_j}/(1+a))$ costs a summable series $C\sum_{j\ge0}(3/4)^j(1+j)$ and a bounded terminal term $O((3/4)^J\log(2D))$. Hence $E_D\le C(1+a)$. For $4u\le D$ use the linear filling bound with inner radius and width both $u+1$. Its annulus misses all faces of $B_u$, so
\[
               E_u\le 2a+C(E_{4u}-E_u).
\]
Iteration yields $E_{8L}\le C(8L/D)^\sigma(1+a)+Ca$ for some $\sigma>0$. Choose $K$ large, then $\kappa$ and $c$ small, and set $v=c\beta$. This proves (6). The estimate uses simple connectedness through the filling theorem.

## 4. Absorbing the quadratic errors

Take $L$ dyadic with $8L\le R$. Set $e_s=E(B_{8s})$, $b_s=b_{B_{8s}}$ and $z_s=(b_s-\theta e_s)_+$ for dyadic $1\le s\le L$. We will use constants $\epsilon,\theta>0$ sufficiently small, fixed independently of $L,p,\beta$. On $e_L\le\epsilon$,
\[
  W_L:=\sum_{s\le L,\ {\rm dyadic}}s^{-2} e_s
       \le C L^{-2}e_L+C\sum_{s\le L,\ {\rm dyadic}}s^{-2} z_s.    \tag{8}
\]

Here is a derivation to check the absorption. Use the operators of the curvature note. Write $D_i=T_i-1$ for the adjoint transported forward difference, $D$ for their tuple, $H=\sum D_i^*D_i$, $d_U=\sum_i\epsilon_iD_i$ with $\epsilon_i$ exterior multiplication, $\delta_U=d_U^*$, and $\mathcal D=d_U+\delta_U$ on all exterior degrees. Extend links arbitrarily outside for compactly supported tests. Put $F_{ij}=\operatorname{proj}_{\mathfrak g}(U_{ij}-I)$, based at the initial site. Norms on lattice arrays use counting measure, distinct from probability norms.

On the full graded space $\mathcal D^2=H+\mathcal K$. The entries of $\mathcal K$ are bounded by a constant times sums of nearby plaquette chords times bounded shifts, from commuting transported shifts. For tests $w$ supported on $B_{4s}$, the quadratic error in $\|\mathcal D w\|_2^2-\|Dw\|_2^2$ is at most $C\sqrt{e_s}\|w\|_4^2$. By covariant Sobolev, $\|w\|_4+\|Dw\|_2\le C\|\mathcal D w\|_2$ for small $\epsilon$. The first variation estimate (3) of the curvature note on the degree-one part, and its Bianchi bound $\|d_UF\|_{1,B_{4s}}\le C e_s$ on the degree-three pairing, give
\[
        |\langle F,\mathcal D w\rangle|
                 \le C(\sqrt{b_s}+e_s)\|\mathcal D w\|_2.          \tag{9}
\]
Indeed $\|w\|_\infty\le\|w\|_4$ here.

Restrict $F$ to $B_{4s+1}$, extend by zero, and project orthogonally onto the range of these $\mathcal D w$. The projection $z$ has $\|z\|_2\le C(\sqrt{b_s}+e_s)$ by (9). The complementary field $h_0$ has $\|h_0\|_2\le\sqrt{2e_s}$ and $\mathcal D h_0=0$ on $B_{4s}$. For $s\ge16$, apply the preceding coercivity to $h_0$ times a cutoff equal to one on $B_{3s+1}$, supported in $B_{4s}$, with first differences $O(1/s)$. Commuting $\mathcal D$ past the cutoff gives
\[
         \|h_0\|_{4,B_{3s}}+\|Dh_0\|_{2,B_{3s}}
                                  \le C s^{-1}\sqrt{e_s}.         \tag{10}
\]

To see the extra power in the local decay, take a smooth rescaled cutoff $\psi$ one on $B_{3s/2}$, zero off $B_{5s/2}$, with first and second differences bounded by $C/s$ and $C/s^2$. On $B_{4s}$ with zero Dirichlet extension,
\[
 \psi h_0= -H^{-1}(\psi\mathcal K h_0)+H^{-1}[H,\psi] h_0.
\]
The equation for $h_0$ holds on the support required since $\mathcal D h_0$ vanishes through $B_{4s}$. By (10) the first source has $\ell^{4/3}$ norm at most $C e_s/s$. The Dirichlet inverse maps $\ell^{4/3}$ to $\ell^4$ with uniform norm by pairing its equation against the solution and using covariant Sobolev. Hence this term has $\ell^2$ norm at most $C e_s$ on $B_s$. The second source is supported at distance at least $c s$ from $B_s$ and has $\ell^2$ norm at most $C s^{-2}\sqrt{e_s}$ by the product rule and (10). It has $\ell^1$ norm at most $C\sqrt{e_s}$. The scalar domination bound $|H^{-1}(x,y)|_{\rm op}\le C(1+|x-y|_\infty)^{-2}$ from the curvature note applies equally to each degree. Thus the second term on $B_s$ has supremum at most $Cs^{-2}\sqrt{e_s}$. Restrict to $B_{8t}$, $1\le t\le s/8$, add back $z$, and use chord comparability to $|F|$ at small energy. This gives
\[
                e_t\le C_0\big((t/s)^4 e_s+e_s^2+b_s\big).         \tag{11}
\]
This argument replaces the second Sobolev iteration in the earlier deterministic proof.

Choose a fixed dyadic $M\ge16$ so $C_0 M^{-2}\le1/4$, then decrease $\epsilon,\theta$ so $C_0 M^2(\epsilon+\theta)\le1/4$. Apply (11) at $s=Mt\le L$ with $b_s\le\theta e_s+z_s$, multiply by $t^{-2}$ and sum. At most half of $W_L$ returns on the right. The upper scales $t>L/M$ cost $C M^2 L^{-2}e_L$ by monotonicity. This proves (8), including when $L<M$.

Taking probability norms using (3) separately at each scale gives
\[
 \left\|1_{\{e_L\le\epsilon\}} W_L\right\|_{L^p}
       \le C\left(L^{-2}+\frac{L^2+p}{\beta}\right).              \tag{12}
\]
Indeed $\sum s^{-2}(s^4+p)\le C(L^2+p)$. There is no maximum over random centers.

## 5. One integration by parts across all scales

Fix a unit Lie algebra vector in the face component under study, giving a constant two-form source $\xi$ at zero and zero elsewhere. Let $X=\langle F,\xi\rangle$ be the real scalar reading. Use the Dirichlet inverse on $B_{4L}$ and put
\[
        g=H^{-1}\xi,\qquad v=\varphi_L g,\qquad A=\delta_U v ,
\]
where $\varphi_L$ is the smooth cutoff of the curvature note, equal to one on the half cube and zero off $B_L$. Use zero extension of $g$. All nonzero components of $A$ are at free links. The inverse exists for every configuration by the Dirichlet edge norm and is smooth as a function of links. By the killed-walk bound and the cutoff estimate (7) there,
\[
 |g(x)|\le C(1+|x|_\infty)^{-2},\qquad
                \|Hv-\xi\|_2\le C L^{-2}.                          \tag{13}
\]
Neither estimate needs small energy.

Use $A$ as the vector field varying a positive link $U_e$ by left multiplication by $\exp(t A_e)$ at the current field. Write $A Y$ for differentiation of a scalar $Y$ in this direction. The exact first variation gives $A E(B_R)=\langle F,d_U A\rangle$. I claim for **every** configuration
\[
        X=A E(B_R)+B,\qquad
                  |B|\le C\left(L^{-2}\sqrt{e_L}+W_L\right).      \tag{14}
\]
In fact, writing $\mathcal K_{22}$ for the degree-two diagonal block,
\[
 B= \langle F,\xi-Hv\rangle
          +\langle d_UF,d_Uv\rangle-\langle F,\mathcal K_{22}v\rangle .
\]
The first term is bounded by (13) and $|F_{ij}|\le r(U_{ij})$. For the others decompose $v$ by the dyadic cutoff differences in the curvature note. Each piece at scale $s$ and its transported first differences have supremum at most $C s^{-2}$. The Bianchi defect is bounded by the sum of nearby squared chords, while $\mathcal K_{22}$ costs one nearby chord and the paired $F$ supplies another. All faces at this scale lie in $B_{8s}$ including shifts, so these terms cost at most $C s^{-2} e_s$. Only the quadratic errors were estimated in separate annuli.

The diagonal divergence and the derivative of the reading satisfy
\[
             |\operatorname{div} A|\le C L^2,\qquad |A X|\le C .   \tag{15}
\]
Use a fixed orthonormal basis of the Lie algebra for each free link. For a unit basis direction $\partial_e$ acting by left multiplication at $e=(x,i)$, the derivative of $H$ on the Dirichlet domain involves only the two directed transports between $x$ and $x+\hat i$, with uniformly bounded coefficients. On any endpoint outside the domain the corresponding off-diagonal block is absent. Differentiate the inverse at fixed source,
\[
                  \partial_e g=-H^{-1}(\partial_e H)g.
\]
The source on the right uses at most the two endpoint values of $g$ and every block of $H^{-1}$ has operator norm bounded by $C$ even on the diagonal. Thus $\sup_y|\partial_e g(y)|\le C(1+|x|_\infty)^{-2}$. Differentiating the local transports in $(\delta_U v)_i(x)$ directly obeys the same bound by (13). Each constant basis field preserves Haar, so the product divergence is the sum of the derivatives of the corresponding coefficients. Only $O(L)$ radii occur, with $O((1+j)^3)$ sites at radius $j$. Summing the bounds proves the first inequality in (15). The reading depends on four links with bounded derivatives and $A$ is bounded there, proving the second. Treating $A$ as independent of the links would omit the first term in (15).

Choose $K,\kappa$ from (6) for the final $\epsilon$, decreasing $\kappa$ to at most one. Let $L$ be the largest dyadic integer at most
\[
                        \min\{R/K,\ \kappa(\beta/p)^{1/4}\}.
\]
If this is below one, (1) follows from $r\le2$ with a fixed larger constant. Otherwise $p\le\beta$ and $L^{-2}\le C(R^{-2}+\sqrt{p/\beta})$. On the good event use (12) in (14). On the complementary event, $e_s\le C s^4$ always gives $|B|\le C L^2$. By (6) this costs at most
\[
           C L^2 e^{-c\beta/p}
               \le C(\beta/p)^{1/2} e^{-c\beta/p}
               \le C\sqrt{p/\beta}
\]
in $L^p$. This is why the test radius can shrink with the requested moment. In all,
\[
                 \|B\|_{L^p}+L^2/\beta
                       \le C(R^{-2}+\sqrt{p/\beta}).               \tag{16}
\]

Integrate the divergence of $A X|X|^{p-2}\exp(-\beta E(B_R))$ in the **original** free-link variables on the compact product group. The test $x\mapsto x|x|^{p-2}$ is $C^1$ including for $p=2$. With (14) this gives
\[
 \mathbb E |X|^p
    =\mathbb E\!\left[X|X|^{p-2}
                \big(B+\beta^{-1}\operatorname{div}A\big)\right]
       +(p-1)\beta^{-1}\mathbb E[|X|^{p-2} A X].
\]
For $u=\|X\|_{L^p}>0$, Hölder and (15) imply
\[
                u^2\le (\|B\|_{L^p}+C L^2/\beta)u+Cp/\beta .
\]
This proves (1) for each component of $F$ by (16), including the trivial case $u=0$. On $e_L\le\epsilon$, the identity chart gives $r(U_f)\le C|F_f|$. Elsewhere the chord costs at most $2e^{-c\beta/p}$ in $L^p$ by (6). Summing over a fixed orthonormal basis proves (1). In particular the argument never divides by a projected curvature at a distant stationary point of the one-face action.

## 6. Attempts to break the estimate and scope

* **Coherent boundary flux.** The defining $SU(2)$ constant flux with total angle $\eta$ per coordinate plane in [the log-loss note, §4](../proofs/wilson-boundary.md#4-necessity-of-the-collar-scale) forces every absolute minimizer to have chord $2\sin(\eta/(2(2R)^2))$ in that orientation. Taking $\beta\to\infty$ first at fixed $R$ tests the indispensable $R^{-2}$ term. It respects (1).
* **Aligned errors at every scale.** The [nested commuting construction, §6](wilson-curvature-independent.md#6-sharpness-and-checks) invalidates a deterministic substitution of an $\ell^2$ norm for the sum of scaled square roots of drops. Even a bound of order $s^4/\beta$ for each drop would leave a logarithm by that route. In (14) the first variation remains signed and is integrated only once. Equation (8) concerns the squared chord errors.
* **High-action stationary holonomies and metastability.** At $-I$ in defining $SU(2)$ the projection $F$ can vanish while $r=2$. This rules out a global chord comparison in the last step. The bad-event estimate (6) compares all fillings, including discontinuous replacements, and controls this part separately. It gives no relaxation estimate.
* **Rough walls, mixed states and additional sectors.** A rough wall can make the minimum extensive in boundary area. Replacing (2) by a comparison with a zero minimum would lose uniformity. Keeping $m_Q$ in both factors of the ratio handles this. Mixing arbitrary exterior data preserves (1) by conditional expectation. Only the bare Wilson conditional density is treated. Independent decoupled variables leave its conclusion unchanged and can carry arbitrary additional low frequencies. The local fluctuation scale is also consistent with massless Gaussian lattice curls, whose finite-box covariance with zero boundary after removing gauge directions is $\beta^{-1}$ times an orthogonal projection. No spectral exclusion follows.
* **Typical size.** The lower-bound construction in [the log-loss note, §3](../proofs/wilson-boundary.md#3-lower-bound-and-several-plaquettes) now works for $C(R^{-2}+\beta^{-1/2})\le t\le t_*$, with $C$ large and $t_*$ small. Apply (1) at moment two in translated embedded cubes of radius $R-1$ to the six affected faces, then use Markov and a union bound to get probability at least $1/2$ that all six chords are at most $t$. Translating one shared central link by chord $3t$ preserves Haar, raises the action by at most $48t^2$, and forces the tested chord above $t$. Thus the tail there is at least $\tfrac12 e^{-48\beta t^2}$. Conversely (1) with $p=c\beta t^2\ge2$, $c$ small, gives an upper bound $e^{-c'\beta t^2}$ in this range and up to $t=2$.

## 7. Precedents and remaining scrutiny

S. Chatterjee's [weak-coupling free energy paper, v6, §9, especially Lemma 9.3](https://arxiv.org/pdf/1602.01222v6) treats axial gauge and product Haar for $U(N)$. His [large-$N$ lattice paper, v7, §7](https://arxiv.org/pdf/1502.07719v7) gives a Schwinger–Dyson formula for $SO(N)$. M. Skopenkov's [discrete field theory, v4, Corollary 2.3.5](https://arxiv.org/pdf/1709.04788v4) gives a projected gauge variational equation in other cochain conventions. These are method precedents. I used no external theorem for the particular boundary rank count, the fractional estimate (2), or the field-dependent test (14)–(15). All three linked records carry the [arXiv non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/). No external source files were copied.

The main points for a separate reviewer are the terminal-layer integration with both boundary facets fixed, the uniformity of (6) under the random translate, the full graded projection and commutator estimate in (11), and the diagonal inverse derivative in (15). The proof concerns dimensionless elementary plaquettes with no continuum, thermodynamic, time-reflection or vacuum limit. It supplies neither an estimate on a retained effective action nor a physical mass gap.
