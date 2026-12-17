# Central Wilson plaquettes down to the thermal scale

**Analytic theorem, independently reviewed.** Fix a compact connected simply connected Lie group in a faithful unitary representation and the four-dimensional Wilson energy $E$ of the [box comparison](wilson-filling.md). In $B_n=[-n,n]^4\cap\mathbb Z^4$, fix **arbitrary** tangential boundary links. On all remaining links take probability Haar weighted by $\exp(-\beta E(B_n))$ and normalized. Write $M(x)$ for the largest of the six positive plaquette chords based at $x$, with chord $r(U)=\|1-U\|_{\rm HS}/\sqrt{d_{\rm rep}}$. For every integer $n\ge1$, every $\beta\ge2$ and every real $p\ge2$,
\[
       \boxed{\displaystyle\|M(0)\|_{L^p}\le C_G\left(n^{-2}+
                                              \sqrt{p/\beta}\right).}       \tag{1}
\]
All constants may depend on the representation. Lattice spacing is one. The estimate concerns the bare measure, including the specification inside an embedded cube in a larger lattice. The argument below uses no restriction at infinity. It removes the logarithmic loss in the [action-drop approach](wilson-boundary.md).

There are two issues with using action drops alone. A product neighborhood of a minimizer can cost a volume times $\log\beta$ in the log probability. Further, one deterministic error per dyadic shell can add coherently. We use a **multiplicative** comparison at all large scales, then integrate one field-dependent variation against the Gibbs density. The error estimates close by taking moments at twice the current order in interior subboxes.

## 1. Uniform comparison up to a factor of two

Let $Q$ be a lattice cube of side $m\ge2$, with vertices $0,\ldots,m$ on each axis. Write $a(Q)$ for the minimum of its action with the prescribed boundary and $Z_Q(b)$ for its normalized Haar integral with exponent $-bE(Q)$. Put $g=\dim G$ and
\[
                      h=4m(m-1)^3-(m-1)^4 .
\]
There are $4m(m-1)^3$ free links. Use the gauge transformations of the $(m-1)^4$ strictly interior vertices to fix all first-direction links from $x_1=0,\ldots,m-2$ on interior transverse lines to identity. This is a forest attached to the lower wall. Integrate its links first as gauge coordinates, using product Haar invariance of all remaining $h$ links at fixed forest links. No boundary transformation is made. For every $b\ge1$,
\[
 e^{-b a(Q)}(c b^{-g/2})^h\ \le\ Z_Q(b)\ \le\ (C b^{-g/2})^h .        \tag{2}
\]
The lower bound uses balls of radius $b^{-1/2}$ in the $h$ remaining links around a gauge-fixed minimum. The linear variation vanishes. Along simultaneous link geodesics the action has second derivative bounded by $C\sum_e |\dot U_e|^2$, using compactness and bounded incidence. The Haar volumes follow from smooth coordinates.

For the upper bound retain the following $h$ plaquettes, dropping all other nonnegative costs.

* For each remaining link of direction $j\ne1$ based at $1\le x_1\le m-1$, use the $1j$ plaquette immediately below it in the first direction.
* For the residual first-direction links at $x_1=m-1$ use the $12$ plaquette immediately below each in direction two. These are distinct from the preceding faces.

Integrate the residual first-direction links first, from $x_2=m-1$ down to $1$. The preceding first-direction link at $x_2=0$ is fixed. The first family uses no residual first-direction links. Next integrate the other free links downward in $x_1$. Each integral involves one surviving plaquette in which that link occurs once. It equals $\int e^{-b r(Y)^2/2}\,dY\le C b^{-g/2}$ by invariance, compactness and the faithful quadratic minimum. This proves (2), also for $m=2$. Compare the axial procedure in [Chatterjee, §9](https://arxiv.org/pdf/1602.01222#page=19). The exact number of remaining links for the fixed boundary is useful here.

Consequently, uniformly conditionally on the complement of the free links of $Q$, for any $v\ge0$,
\[
        \Pr\{\beta(E(Q)-2a(Q))>C m^4+v\}\le e^{-v/2}.               \tag{3}
\]
Indeed compare $Z_Q(\beta/2)$ with $Z_Q(\beta)$ using (2) and Markov's inequality. The $\beta$ powers cancel. We did not estimate the latter integral relative to its minimum with matching upper and lower powers for all boundaries.

## 2. Small action on a useful interior box

For each fixed $0<\eta<1$ there are an integer $K\ge32$ and $\rho,b_0,c>0$ so that
\[
       \Pr\{E(B_{8R})>\eta\}\le e^{-c\beta}
       \quad\text{if}\quad KR\le n,\quad R^4\le\rho\beta,\quad
                                  \beta\ge b_0,\quad R\ge1.          \tag{4}
\]
The constants here may depend on $\eta$. Require $E(Q)\le2a(Q)+\delta$ on **every** lattice cube $Q$ of side at least two in $B_{KR}$. For fixed $K$ and $\delta>0$, (3) ensures this with the stated probability by taking $\rho$ small and $b_0$ large. There are at most $C(KR+1)^5$ tests, each with $Cm^4\le\beta\delta/2$.

For clarity, the deterministic argument for this relaxed condition uses exactly the [translated filling comparison](wilson-filling.md#3-averaging-the-skeleton-and-iterating). With $S=\lfloor KR/2\rfloor$, put $S_j=2S-\lfloor S/2^j\rfloor$ up to the first $S_J=2S$. Use the box selected between consecutive radii, and bound its minimum by the cost in that comparison. This gives
\[
                 E(B_{S_j})\le\delta+C2^{3j/2} E(B_{S_{j+1}})^{3/4}
\]
with the extra factor two absorbed in $C$. For $\delta\le1$ the logarithms of one plus these energies iterate with ratio $3/4$ and additive cost $C(1+j)$. The final logarithm is $O(1+\log S)$, so $E(B_S)\le C$ uniformly. For $4u\le S$ use inner radius and width both $u+1$. The annulus is disjoint from faces of $B_u$, so
\[
          E(B_u)\le\delta+C(E(B_{4u})-E(B_u)).
\]
Thus $E(B_{8R})\le\delta+C'K^{-\sigma}$ for some $\sigma>0$, by iteration. Choose $\delta\le\eta/2$ and then $K$ sufficiently large. This proves (4). No assertion about a deterministic action drop of order $\delta$ at a rough boundary is needed.

## 3. One smooth variation at the center

Use the [covariant shifts, exterior differences and Green bound](wilson-curvature.md#2-a-covariant-elliptic-estimate) in that proof. Thus $D_i=T_i-1$ with $T_i$ the forward shift transported by $\operatorname{Ad} U_i$, $L=\sum D_i^*D_i$ on every form component, $d_U$ the forward exterior operator, $\delta_U=d_U^*$, and $F_{ij}$ the real orthogonal projection of $U_{ij}$ to the algebra. Let $\zeta$ range over an orthonormal basis of two-form values. Set $Y=\langle F(0),\zeta\rangle$. With zero exterior on $B_{4R}$ solve
\[
         LG=\zeta 1_{\{0\}},\qquad v=\varphi_R G,\qquad a=\delta_U v
\]
using the smooth scalar cutoff of [the interior proof, §3](wilson-curvature.md#3-green-functions-and-the-center). Use the variation $\dot U_e=a_e U_e$ on free links, denoted by $\mathcal A$ on functions. All other components are zero. For integer $R\ge1$ the support lies well inside the free region of $B_{KR}$. The inverse exists for every field by the killed-walk bound. It is smooth as a function of the links. We claim the following **global** bounds:
\[
 \begin{split}
      |\mathcal A Y|&\le C,\qquad
      |\operatorname{div}\mathcal A|\le C R^2,\\
      |Y-\mathcal A E|&\le C R^{-2}\sqrt{E(B_{8R})}
         + C\sum_{x\in B_{R+2}}\frac{M(x)^2}{(1+|x|_\infty)^2}.
 \end{split}                                                         \tag{5}
\]
Here $\operatorname{div}$ is relative to product Haar. The constants in (5) are independent of $\eta,K,\rho$. The estimate includes the divergence of the **field-dependent** variation.

In fact, with $w(x)=(1+|x|_\infty)^{-2}$, the matrix kernel of $L^{-1}$ is bounded in norm by $Cw(x-y)$ by the killed-walk comparison in the interior proof. Thus $|a_e|\le C w(x_e)$ at the base $x_e$, which bounds the derivative of the local observable $Y$. For a unit invariant derivative $\partial_e$ on this same link,
\[
               \partial_e G=-L^{-1}(\partial_e L)G .
\]
The derivative of $L$ has nonzero blocks only between the two endpoints of $e$, with bounded norm. Hence $|\partial_e G|$ on these endpoints is at most $C w(x_e)$. The formula for $a_e$ also uses sites displaced from $x_e$ by at most one, for which the same argument works. Derivatives of the transport in $\delta_U$ have bounded norm. Therefore $|\partial_e a_e|\le C w(x_e)$. In an invariant frame divergence sums just these diagonal derivatives since each frame field has zero Haar divergence. Summing over the support gives $C R^2$.

Finally $\mathcal A E=\langle F,d_U\delta_U v\rangle$ by the first variation. The cutoff estimate $\|Lv-\zeta 1_{\{0\}}\|_2\le C R^{-2}$ in (7) of the interior proof is independent of any small-energy restriction. The identity $d_U\delta_U+\delta_U d_U=L+\mathcal B$ leaves the two errors $\langle d_U F,d_U v\rangle$ and $\langle F,\mathcal B v\rangle$. In the first, the exact cube identity gives a quadratic bound in the chords on that cube and $|d_U v(x)|\le Cw(x)$. In the second, commutators of shifts give a chord times a translate of $v$ and $|F|\le C M$. Products of two chords cost at most half the sum of their squares. The participating face bases are in $B_{R+2}$, and bounded shifts change $w$ by bounded factors. This proves (5). In particular its last line is bounded by $CR^2$ on every configuration.

## 4. Thermal moments and the nonlinear terms

The following closing argument is uniform over the boundary. At fixed $\beta$ let
\[
        A_\beta=\sup_{p\ge2,\ n\ge1,\ {\rm boundary}}
           \frac{\|M(0)\|_p}{n^{-2}+\sqrt{p/\beta}} .
\]
This is finite before estimating it since $M\le2$. Write $b=n^{-2}+\sqrt{p/\beta}$ for one test in this supremum. For $\eta>0$ small, use the constants in (4). If $\beta<b_0$ or $\min(n/K,(\rho\beta/p)^{1/4})<1$, the quotient is already bounded by a constant depending only on $\eta$ and the representation. Otherwise take $R$ to be the largest dyadic integer no greater than this minimum. Then
\[
        R^{-2}\le C_\eta b,\qquad R^2\le\sqrt{\rho\beta/p}.
\]
On the event $\mathcal D=\{E(B_{8R})\le\eta\}$ the first remainder in (5) is at most $C_\eta b$. Its complement contributes at most
\[
                C R^2 e^{-c\beta/p} \le C_\eta\sqrt{p/\beta}
\]
to the $p$-norm of the full error. This is one reason to adjust $R$ with the moment order.

For any $x\in B_{R+2}$, condition on the exterior of the free links of the cube of radius $\lfloor n/2\rfloor$ about $x$. This cube is contained in $B_n$ since $K\ge32$. The exact Wilson conditional and the definition at order $2p$ give $\|M(x)\|_{2p}\le C A_\beta b$, with a numerical $C$. On each dyadic shell $s\le 1+|x|_\infty<2s$, intersected with $B_{R+2}$, the $p$-norm of the weighted quadratic term times $1_{\mathcal D}$ is at most
\[
           C s^{-2}\min\{\eta,s^4 A_\beta^2 b^2\}.
\]
The first bound uses the total action on $\mathcal D$ and the second the triangle inequality in $L^p$. Summing the two geometric tails on either side of $s^2 A_\beta b=\sqrt\eta$ yields
\[
                \|Y-\mathcal A E\|_p
                     \le C_\eta b + C\sqrt\eta\, A_\beta b .          \tag{6}
\]
The coefficient $C$ multiplying $\sqrt\eta$ is independent of the constants chosen in (4). No supremum over all possible spatial centers is taken **inside** an expectation.

Integrate by parts on the free compact group product, with $h(Y)=Y|Y|^{p-2}$. No event indicator is differentiated. One obtains exactly
\[
 \beta\mathbb E[h(Y)\mathcal A E]
   =\mathbb E[h(Y)\operatorname{div}\mathcal A]
       +(p-1)\mathbb E[|Y|^{p-2}\mathcal A Y] .
\]
For $p=2$ the last power is interpreted as one. Hölder's inequality applied to this identity, after adding the error in (6), gives for $x=\|Y\|_p>0$
\[
      x^2\le x\big(C_\eta b+C\sqrt\eta\,A_\beta b+C R^2/\beta\big)
                                                     + C p/\beta .
\]
Thus $x\le C'_\eta b+C'\sqrt\eta\, A_\beta b$, also for $x=0$. On $\mathcal D$ the finite set of components $Y$ controls $M(0)$ by the invertible derivative of the algebra projection at the identity, for all $\eta$ below a fixed constant. The contribution from $\mathcal D^c$ is again $O_\eta(b)$. Take the supremum to get
\[
                         A_\beta\le C''_\eta+C''\sqrt\eta\,A_\beta .
\]
Choose $\eta$ small enough for absorption and then keep it fixed. This proves (1).

## 5. Scale and sharpness

Taking $p=c\beta t^2$ in (1), with small constant $c$ and using the trivial estimate for $p<2$, gives
\[
  \Pr(M(0)>t)\le C e^{-c'\beta t^2}\quad(t\ge C_1 n^{-2}).           \tag{7}
\]
Conversely for a single face $P$ having any free link and every $0<t\le t_*$ one has
\[
        \Pr(r(U_P)>t)\ge c e^{-C\beta t^2} .                         \tag{8}
\]
This last bound only requires a positive-dimensional group and bounded plaquette incidence. Choose $A$ in the algebra with $r(e^A)=3t$, $|A|\le C t$ for small $t$. On $\{r(U_P)\le t\}$ either left multiplication of the chosen link by $e^{\pm A}$ makes the chord at least $2t$. At least one sign has action increase at most $C t^2$, by the second derivative bound along this link and cancellation of the linear terms. Sum the two image integrals, allowing multiplicity two. Thus twice the exceedance probability is at least $e^{-C\beta t^2}$ times its complement, proving (8). In particular $\|r(U_P)\|_p\ge c\min(1,\sqrt{p/\beta})$ by evaluating (8) at a small constant times this minimum. This also works with the other links fixed. The [constant-flux example](wilson-boundary.md#4-necessity-of-the-collar-scale) shows why $n^{-2}$ in the uniform upper bound is needed.

**Limits.** All integrations here are on finite link spaces. The estimates pass to the central face of any infinite-volume Gibbs state at each fixed bare $\beta$ by conditioning on arbitrarily large boxes. No state uniqueness is needed. The rate is a local fluctuation scale. This does not establish a correlation length in physical units or the corresponding arbitrary-boundary property for a retained marginal with infinitely many eliminated levels. Faithfulness and simple connectivity enter the global filling comparison. The [quotient obstruction](../reviews/wilson-quotient-ground-audit.md) prevents an unrestricted extension to central quotients with a faithful action downstairs. No formal or priority claim.

**Checks.** [Integrated adversarial review](../reviews/wilson-moments-audit.md) at the pre-review hash and a [statement-first derivation](../reviews/wilson-logfree-independent.md). The audits of the [preliminary bound](../reviews/wilson-boundary-audit.md) and [deterministic strengthening](../reviews/wilson-curvature-strength-audit.md) include further proposed thermal arguments. The proof above does not depend on those extensions. From the root, run `python3 ym/experiments/wilson_forest.py` for an [exact finite check](../experiments/wilson_forest.py) of the integration order and its negative control for sides two through eight.
