# Audit of the strengthened Wilson interior estimate

**Verdict.** I found no blocking error in either estimate, the stationary specialization at small energy, or the defining $SU(2)$ counterexample to every fixed $\ell^p$ replacement with $p>1$. The proof really needs the full graded operator in its projection argument. The dyadic sharpness is deterministic. In §§4–7 I propose a separate thermal argument that keeps the signed first variation together and reaches the fluctuation scale without a logarithmic loss. That extension needs independent review.

**Record.** GPT-6.3 Astra, 16 December 2026. I saw the completed [independent derivation](wilson-curvature-independent.md), SHA-256 `6095ce6823300e0da0a30ddc9673ed625adb7e4498cb38b81801179016a42c03`, initially at checkout `455e4afe9d5ed6472ccba5dc80315f4489e61b9b`. Numbers in parentheses through §3 refer to that file. This is an analytic review. No Lean replay or claim of priority.

## 1. Boundary, variation and Green evaluation

I used a fixed closed subgroup of $U(n)$ with $|X|^2=\operatorname{ReTr}(X^*X)/n$, unit mesh, all positively oriented faces once, cost $|I-P|^2/2$ without $\beta$, and counting norms on the full graded real algebra. Constants can depend on the realization. Write $e_s=E(B_{8s})$, $b_s$ for its maximum decrease with tangential links fixed, and $j_s$ for the dual norm in the derivation after (18).

* **Inward edges and corners.** A free $i$-link has all three transverse coordinates strictly interior. Its six incident faces are in the box, even for a link starting on a facet. Reflection of an axis can change the base and orientation of a plaquette, preserving its chord by conjugation and inversion. Omitting frozen boundary faces leaves drops unchanged and preserves monotonicity of the remaining energies under inclusion. With that convention the fixed boundary in (19) still supplies the missing small face bounds. I use the inclusive convention below.
* **Sign and projection.** For a left increment write $a=h_i+T_i h_j$ and $b=h_j+T_j h_i$. The derivative of the price is $-\operatorname{ReTr}(P(a-b))/n=\langle\pi(P-I),a-b\rangle$. Indeed $a-b=D_i h_j-D_j h_i$ and the Lie algebra consists of skew-adjoint matrices. Real orthogonal projection commutes with the anchored conjugations and negates under inversion of $P$. The product remainder is bounded along the whole exponential path by $Ct^2 H_p^2$. Squaring gives the stated quartic term, while $|P-I|^2 H_p^2\le2|P-I|H_p^2$. Thus (7)–(8) require no uniform bound on the increment separate from its gradient norm. The two paths through $jik,jki$ and through $ikj,kij$ give the stated three-swap identity in their written order. Projecting right minus left gives $+d_A F$. The remainder has two or more chord factors.
* **All degrees.** With $a_i$ exterior multiplication, the equal directions in $\mathcal D^2$ sum to $L$ by normality. The mixed part includes $a_i a_j^*[T_i,T_j^{-1}]$ for $i\ne j$ and the two degree-changing squares. Each shifted commutator uses one incident plaquette and the input at its opposite corner. Hence pairing with $v$ costs $C\|k\|_2\|v\|_4^2$ by Hölder and finitely many translates. For the global Sobolev step, directional telescoping applied to $|v|^3$ gives $\|v\|_4^3\le C\|v\|_4^2\|Dv\|_2$ by the four-factor line inequality. This includes the edges exiting the support. These facts give (5) for a sum of degrees even if terms of one output degree cancel. Using that estimate on the full test controls its one-form gradient and its three-form supremum separately in (9).
* **Collars.** On $B_{4s+2}$ the incident squares stay in $B_{4s+3}$, strictly inside $B_{8s}$ even at $s=1$. Testing on $B_{4s}$ uses only free links. A truncated $F$ on $B_{4s+1}$ includes complete face fibers with all vertices inside $B_{8s}$. For $w_s$ the supports of $\mathcal D w_s$ and $\mathcal D^2 w_s$ fit in $B_{2s+1}$ and $B_{2s+2}$. The $K$ displacement is at most one in max norm. Exterior extensions introduce no boundary summand.
* **Pole and annulus.** For the killed inverse the discounted scalar Fourier kernel is dominated, for discount near one, by a constant times the integrable inverse square frequency. The dyadic coefficient estimate with three integrations sums to $C(1+|x|_\infty)^{-2}$. The annular cutoff test has no pole. Its edge identity has the sign in (11), since the difference between $|D(\eta u)|^2$ and the edge pairing with $\eta^2u$ is $(\Delta\eta)^2\langle u,T_i u\rangle$, here with a first difference. On an annulus of volume $O(s^4)$ the $\ell^2$ norm of $u$ is $O(1)$, giving $O(s^{-1})$ for the needed first differences in $\ell^2$. This proves the $O(s^{-2})$ commutator bound. The innermost piece retains the pole once. The estimates work also when the outermost scale is one.

## 2. Attempt to break the nonlinear absorption

The main potential error was treating the complement of a projected two-form as an ordinary harmonic two-form. The derivation avoids it. Restrict the **domain** of $\mathcal D$ to tests supported in $B_{4s}$, keep the whole output in $B_{4s+1}$ and take the orthogonal projection in that output space. For $h=F-z$, orthogonality is exactly $\mathcal D h=0$ on $B_{4s}$ by self-adjointness on the ambient lattice. Thus $Lh=-Kh$ on $B_{4s-1}$, even with degree zero and four components. The norm of $z$ is controlled by the supremum of (9) over unit outputs. Projecting onto only the degree-two part or cutting the output back to $B_{4s}$ would need another proof.

For $s\ge8$ the cutoff for (13) is supported within $B_{7s/2}$, and (5) applies to its product with $h$. Its commutator costs $Cs^{-1}\|h\|_2$ using the global zero extension. The second test is supported in $B_{5s/2}\subset B_{4s-1}$ with all shifted sites in $B_{3s}$. On a transported edge the cross terms in the second test have nonpositive coefficients, so parallel vectors give the lower bound at fixed lengths. Put $X=|a^2-b^2|$, $Y=a^2+b^2$ and $M=(A^2+B^2)/2$. The split in (14) gives at least
\[
 \tfrac34 M X^2-\sqrt M |A-B|XY
 \ \ge\ \tfrac12 M X^2-(A-B)^2Y^2 .
\]
Also $(Aa^2-Bb^2)^2\le4MX^2+2(A-B)^2 b^4$. This proves (14), for example with $c=1/16,C=4$. For the shifted term of (15), first apply the fourth-power Young inequality, then shift the **squared cutoff** using $\eta(x)^2\le2\eta(y)^2+C/s^2$. Hölder bounds the shifted weighted term by $C\sqrt{e_s}\|\eta |h|^2\|_4^2$ and boundedness of $k$ pays the unweighted remainder. There is no inverse cutoff, including on its zero set.

After scalar Sobolev and absorption, $\|h\|_{8,B_{2s}}\le Cs^{-1/2}\|h\|_{4,B_{3s}}\le Cs^{-3/2}\sqrt{e_s}$. Restriction of its squared norm to $O(t^4)$ sites costs $O(t^3)$ by Hölder. At $t=s/4$ all bases still fit. Projection and chord comparison now give (17), also with $j_s^2$ in place of $b_s$. Multiplication by $t^{-2}$ at $s=Mt$ yields coefficients $C_0/M$ and $C_0 M^2\epsilon$ on $s^{-2}e_s$. Choosing $M$ first makes absorption legitimate. The top range costs $O(M^2 R^{-2}e_R)$ even if $R<M$. This verifies (18) and, importantly for §6 below,
\[
 \sum_{s\le R}s^{-2}e_s
 \le C R^{-2}e_R+C\sum_{s\le R}s^{-2}j_s^2
 \qquad(e_R\le\epsilon).                                             \tag{A}
\]
All such sums are dyadic. Since $j_s\le C\sqrt{e_s}$ and $b_s\le e_s$, the last substitutions for (1) work in both versions.

**Large-energy objection.** A central $-I$ in defining $SU(2)$ has zero projected curvature. For example a single $-I$ link with all others identity gives a stationary configuration with six nonzero costs. This defeats an unconditional stationary estimate with only the outer term as $R\to\infty$. It does not defeat (2). For dyadic $R$, either $e_1>\epsilon$ pays the bounded chord or the first bad dyadic radius $2s$ pays $s^{-2}\sqrt{e_s}\le4\epsilon^{-1/2}(2s)^{-2}e_{2s}$. Round a general $R$ down **before** this dichotomy, using monotonicity and the factor four. A finite subgroup needs only the small-chart flatness observation and this argument.

## 3. Nonabelian competitors and dyadic sharpness

The constant-flux field has $\asymp R^4$ nonflat faces at curvature comparable to $|\tau|$, and the covariant codifferential vanishes on interior links. It tests the power of the outer term. A small perturbation of one interior link instead has bounded total energy $O(\tau^2)$ and a chord of order $|\tau|$, testing the need for a residual.

For the nested field, the difference of $x_1\chi(x/2^j)$ is bounded uniformly even on the last crossing edge because $|x_1|=O(2^j)$ there. Its curl has $\ell^2$ norm $O(2^{2j})$, while each contribution to the origin's $12$ curl is exactly one. The possible loophole in (19) was a highly oscillating noncommuting minimizer with a smaller energy than the linear comparison. I obtain the same limit as follows.

Fix $N$ and the subbox first. Choose a tree on the connected boundary graph. Its extension to a tree of the box has, after deletion of the boundary tree edges, precisely one boundary root per component. Thus gauges identical on the entire boundary can trivialize every added edge. Boundary tree products differ from identity by $O_N(\tau)$ and all minimizer faces do too by the competitor bound. Sorting a chord loop by commuting distinct coordinate steps stays in the Cartesian box, including for negative steps. The resulting one-dimensional excursions cancel. Each swap costs one conjugated plaquette, and the number is finite at fixed $N$. Thus every link in that gauge admits a logarithm $O_N(\tau)$. Compactness after scaling yields the quadratic lower bound, with the prescribed linear boundary values. Exponentiating a linear competitor gives the reverse bound. Subtraction gives half the squared norm of the orthogonal projection onto the curls of **all** zero-tangential Lie-algebra variations. No restriction to torus-valued competitors is legitimate or needed.

For a constant two-form, each free edge cancels between its two incident faces in the specified plane. Consequently the scales $2^j\ge8r$ have zero projection, and the other curl norms sum to $O(r^2)$. At fixed $N$, dividing by $\tau$ kills the quadratic terms and bounds each normalized drop contribution by a common constant in the limit. The center tends to $N+1$ while the outer term stays bounded. Sending $N$ to infinity defeats every $p>1$, including the supremum. This uses neither uniform control of minimizer charts in $N$ nor an interchange of limits.

## 4. Proposed thermal consequence for arbitrary exterior data

**New argument for separate review.** Assume the [filling inequality (1)](../proofs/wilson-filling.md) (SHA-256 `59017b98d7a688d146ea1615a27a0ccdbed3aee1c50b31cb65568459160136b9`, [audit](wilson-filling-audit.md)) for a fixed positive-dimensional compact connected simply connected matrix group. Use its faithful unitary realization and the normalization in §1. In $B_H$, $H\ge1$ integral, fix arbitrary tangential links and give all remaining links the Wilson density $Z^{-1}e^{-\beta E}$ relative to product probability Haar. There are no other pins, constraints on sectors, or blocked interactions. For every integer $p\ge1$, $\beta\ge2$, I obtain
\[
 \big\||I-P_{12}(0)|\big\|_{L^{2p}(\mu)}
      \le C\left(H^{-2}+\sqrt{p/\beta}\right).                       \tag{B}
\]
The same applies to any fixed incident plaquette or their maximum. Consequently
\[
 \Pr\{|I-P_{12}(0)|>t\}\le C e^{-c\beta t^2}
       \quad(0<t\le2,\ H\ge C_1 t^{-1/2}).                            \tag{C}
\]
This removes the logarithmic threshold from the upper bound in the [boundary note](../proofs/wilson-boundary.md) as read at SHA-256 `92dad080e7c0d4a993eccc5bee9df39e0c1de69794f9f6326e16fb4b93202e76`. For $\beta t^2$ bounded the tail bound can be vacuous. The core ideas are a comparison with **twice** a constrained minimum to enter the small-energy regime, (A) for the nonlinear errors, and an integration by parts on **one signed test** for the linear term. No independence across radii is needed.

### Entering the small-energy regime

For any subcube $Q$ of side $n\ge2$ in lattice steps, let $m_Q$ minimize the inclusive action with its tangential boundary fixed. I claim uniformly conditional on the complement of the free links of $Q$ that
\[
 \Pr\{E(Q)>2m_Q+v\}\le \exp(C n^4-\beta v/2),\qquad v\ge0.            \tag{D}
\]
Every varying term is internal to $Q$, so one can compute with its partition function alone. Translate $Q$ to $[0,n]^4$. Call coordinate four time for this calculation. Gauge the incoming time edge at each strictly interior vertex to identity, recursively from the bottom slice. The gauge is identity at the boundary. For fixed tree links, all other variables undergo Haar translations, and the tree integrations then contribute one. With $h=\dim G$ the remaining count of group variables is
\[
 N=3n(n-1)^3+(n-1)^3 .
\]
The last summand consists of the time edges into the top slice. Around a gauged minimum vary each of the $N$ links in an exponential ball of radius $c/\sqrt\beta$. The first variation vanishes, and the second derivative bound along these paths is $C\sum_e|a_e|^2$ by bounded face incidence. Hence $Z_Q(\beta)\ge e^{-\beta m_Q-CN}\beta^{-hN/2}$.

For the upper bound on $Z_Q(\beta/2)$ select exactly $N$ faces. For times $t=0,\ldots,n-2$ use the temporal square ending at each free spatial link at $t+1$. These solve for all free spatial links in increasing time order given the preceding slice. At $t=n-1$ use squares in the $(1,4)$ plane at $x_1=0,\ldots,n-2$ and $x_2,x_3$ strictly interior. Along each such line they solve for the last temporal links in order from the pinned $x_1=0$ side. At each step precisely one new variable enters via multiplication and possibly inversion. The selected holonomies thus have product Haar as their reference measure, by integrating in reverse order. This step includes the last temporal links even for $n=2$. Discard the other nonnegative costs. Each remaining integral is bounded by $C\beta^{-h/2}$ from an identity chart and compactness off it. On the event in (D), use half the exponent for this upper bound and the rest for $e^{-\beta m_Q-\beta v/2}$. The powers of $\beta$ and the entire exponential of the minimum cancel. A comparison at $m_Q+v$ would leave an uncontrolled term by this method.

Fix the threshold $\epsilon$ in (A). There are fixed $K\ge16$ and $\kappa,c>0$ such that for any dyadic $R$ with $KR\le H$ and $R^4\le\kappa\beta$,
\[
                         \Pr(e_R>\epsilon)\le C e^{-c\beta}.           \tag{E}
\]
Indeed impose $E(Q)\le2m_Q+\delta$ for every side $\ge2$ subcube of $B_{KR}$. For the translated box of the filling inequality between $B_u$ and $B_{u+w}$ this gives
\[
 E(B_u)\le \delta+C\min\{J,J^{3/4}\},\qquad
 J=(u/w)^2\big(E(B_{u+w})-E(B_{u-1})\big),
\]
because the annular action is at most the difference displayed. Write $K=2k$ with $k$ integral. For $S=kR$, iterate the sublinear inequality from $u_i=2S-\lfloor S/2^i\rfloor$ out to $2S$, with $w_i=u_{i+1}-u_i\ge S/2^{i+2}$. Then $z_i=\log(1+E(B_{u_i}))$ satisfies $z_i\le C(1+i)+\tfrac34 z_{i+1}$ for $\delta\le1$. The last $z_i=O(1+\log S)$ is multiplied by $(3/4)^{\lfloor\log_2 S\rfloor+1}$, so $E(B_S)\le C$. Taking $u=r+1,w=u$ in the linear inequality gives
\[
 E(B_r)\le q E(B_{4r})+(1-q)\delta,\qquad 4r\le S,\quad q<1 .
\]
Choose $k$ large and $\delta$ small for $E(B_{8R})\le\epsilon$. Last choose $\kappa$ small so $C(2KR)^4\le\beta\delta/4$ in (D). Union over at most $C(KR)^5$ cubes, absorbing the polynomial into the exponential with enlarged prefactor. The choice of translate may depend on the configuration. Only (E) uses simple connectivity in the thermal argument.

## 5. The quadratic cost of the random first variation

In the following calculations $L^p(\mu)$ denotes the probability norm, and $\ell^q$ the counting norm including fiber components. Use the free positive links based in $B_{4s}$ for $s\le R$, in a fixed orthonormal Lie basis. Write $\partial_i$ for each generator of left increments, $a_i=\partial_i E$, and $\partial_v=\sum_i v_i\partial_i$. Here $i$ includes link and color indices. All these links are interior to $B_{8s}$. By §1, $a$ is the restricted $d_A^*F$. For every smooth vector field in these coordinates, Haar invariance gives
\[
          \beta\,\mathbb E\langle a,v\rangle
                          =\mathbb E\operatorname{div}v,\qquad
          \operatorname{div}v=\sum_i\partial_i v_i .                  \tag{F}
\]
No derivative commutations are used. The matrix of derivatives of $a$ has operator norm $\le C$ by bounded entries and bounded row and column incidences. In particular $v=a\|a\|_2^{2p-2}$ gives
\[
 \big\|\|a\|_2\big\|_{L^{2p}(\mu)}\le C\sqrt{(s^4+p)/\beta}             \tag{G}
\]
by bounding the divergence by $C(s^4+p)\|a\|_2^{2p-2}$ and applying Hölder.

Let $G_s$ be the inverse of the compression of $L=D^*D$ to one-forms supported on $B_{4s}$, retaining differences crossing its boundary. Put $b=G_s a$ and $Y=j_s^2=\langle a,b\rangle=\|Db\|_2^2$. This is the finite-dimensional dual norm from (A). The inverse is smooth everywhere by strict positivity, even for large action. Sobolev gives
\[
 \|b\|_4\le C\sqrt Y,\qquad \|b\|_2\le Cs\sqrt Y,\qquad
 \|G_s e_i\|_\infty\le C
\]
for a unit coordinate vector $e_i$. For the last bound use $\|D G_s e_i\|_2^2=\langle e_i,G_s e_i\rangle\le C\|D G_s e_i\|_2$. Thus $\operatorname{Tr}G_s\le Cs^4$. In this paragraph $L$ in derivatives denotes its compression.

Differentiating $Lb=a$ gives
\[
 |\operatorname{div} b|
 \le C\operatorname{Tr} G_s+
      \sum_i |\langle G_s e_i,(\partial_i L)b\rangle|
 \le C(s^4+s^3\sqrt Y).
\]
In fact $\partial_i L$ has entries bounded by a constant only at the endpoints of that link, and zero elsewhere. The second sum costs $C\|b\|_1\le Cs^3\sqrt Y$. Also
\[
 |\partial_b Y|
 =|2\langle\partial_b a,b\rangle-\langle b,(\partial_b L)b\rangle|
 \le C(s^2Y+Y^{3/2}).
\]
The last term uses $2\|Db\|_2\|(\partial_b D)b\|_2$, where $\partial_b D$ differentiates only the operator. Each entry of its action is a bracket of a link increment with a transported neighbor, so $\|(\partial_b D)b\|_2\le C\|b\|_4^2$. Applying (F) to $bY^{p-1}$ gives
\[
 \beta\,\mathbb E Y^p\le C(s^4+p s^2)\mathbb E Y^{p-1}
                      +C(s^3+p)\mathbb E Y^{p-1/2}.
\]
The differentiated power is absent at $p=1$. By Hölder and the quadratic inequality, whenever $s^4\le\beta$ and $1\le p\le\beta$,
\[
 \|j_s^2\|_{L^p(\mu)}
 \le C\left(\frac{s^4+p s^2}{\beta}
             +\frac{(s^3+p)^2}{\beta^2}\right)
 \le C p s^4/\beta.                                                   \tag{H}
\]
The fact that the inverse depends on the field is essential in both differentiations.

## 6. One signed test for the linear term

Fix a unit coordinate $q$ of the central two-form fiber. Use the Dirichlet two-form solution $u$ and outer cutoff $\chi_R$ of the reviewed proof, and set
\[
      w=\chi_R u,\qquad v=d_A^* w,\qquad f_q=\langle a,v\rangle
\]
with $a$ on $B_{4R}$. For every field, $v$ is supported in $B_{2R+1}$. On $e_R\le\epsilon$ I obtain
\[
 |\langle F(0),q\rangle|
       \le |f_q|+C R^{-2}+C\sum_{s\le R}s^{-2}j_s^2.                 \tag{I}
\]
Indeed $Lw=\delta_0 q+g_R$. Expand $L=\mathcal D^2-K$ and pair with $F$. The degree-preserving part of $\mathcal D^2$ contributes exactly $f_q+\langle d_A F,d_A w\rangle$. Keep $f_q$ intact. Split only the Bianchi term and $\langle F,K w\rangle$ into the dyadic pieces $w_s$. Each costs $Cs^{-2}e_s$ by the $\ell^1$ defect, $\|d_A w_s\|_\infty\le C\|w_s\|_\infty$, and the commutator estimate. Pairing $g_R$ costs $C R^{-2}\sqrt{e_R}$. Apply (A). In particular no deterministic square sum of the *linear* errors has been taken.

The following global bounds allow the use of (F) without differentiating a good-event indicator.
\[
          \|v\|_2\le C,\qquad |\operatorname{div}v|\le CR^2,
                 \qquad \|\partial_v v\|_2\le C .                     \tag{J}
\]
The source equation and Sobolev imply $\|Du\|_2^2=\langle u(0),q\rangle\le C\|Du\|_2$. For any $z$ with this Dirichlet support, $\|z\|_2\le CR\|Dz\|_2$, so $\|D(\chi_R z)\|_2\le C\|Dz\|_2$. The adjoint differences satisfy the same global counting-norm bounds as the forward ones by unitarity. This proves the first bound.

For an increment array $\xi$, let a dot denote differentiation along it with coefficients held fixed at the evaluation point. The source and the Dirichlet subspace are fixed. For every Dirichlet test $z$,
\[
 \langle D\dot u,Dz\rangle
       =-\langle\dot D u,Dz\rangle-\langle Du,\dot D z\rangle .
\]
Since $\|\dot D z\|_2\le C\|\xi\|_2\|z\|_\infty\le C\|\xi\|_2\|Dz\|_2$, testing on $\dot u$ gives $\|D\dot u\|_2\le C\|\xi\|_2$. Differentiating $v$ adds $(\dot d_A^*)w$, bounded by $C\|\xi\|_2\|w\|_\infty$ by the same local bracket estimate, now at the reversed shift. Thus $\|\partial_\xi v\|_2\le C\|\xi\|_2$, proving the last bound in (J).

For the trace use the finer version with $\xi=e_i$ supported on one link $x\to y$. Then $\dot D z$ is supported on that link and bounded there by $C|z(y)|$. In the differentiated equation this gives
\[
 \|D\partial_i u\|_2\le C(|u(y)|+|(Du)_{xy}|),\qquad
 \|\partial_i v\|_2\le C(|u(x)|+|u(y)|+|(Du)_{xy}|).
\]
The explicit derivative of the backward transport uses $w(x)$. The sum of these bounds over indices is $O(R^2)$, by the pointwise decay of $u$ and Cauchy–Schwarz for $Du$ over $O(R^4)$ links. Bounding just the operator norm times the number of indices would lose this power.

By (J), $|\partial_v f_q|\le C(1+\|a\|_2)$. Take $v f_q^{2p-1}$ in (F). For $X=\|f_q\|_{L^{2p}(\mu)}$, Hölder, (G) and (J) give
\[
 \beta X^{2p}\le CR^2 X^{2p-1}
       +Cp\big(1+\sqrt{(R^4+p)/\beta}\big)X^{2p-2}.
\]
Consequently for $R^4\le\beta$ and $p\le\beta$,
\[
            \|f_q\|_{L^{2p}(\mu)}
                 \le C(R^2/\beta+\sqrt{p/\beta})
                 \le C\sqrt{p/\beta}.                               \tag{K}
\]
All integrations are over the full compact product law with the specified boundary. In particular no conditional centering of $f_q$ was assumed.

## 7. Closing the estimate and checks

Choose $0<\rho\le1$ with $\rho^4\le\kappa$, and $R$ the largest dyadic at most $\min\{H/K,\rho(\beta/p)^{1/4}\}$. If this is below one, or $2p>\beta$, boundedness of the chord proves (B) directly with enlarged constants. Otherwise $R^{-2}\le C(H^{-2}+\sqrt{p/\beta})$. Apply (H) at **order $2p$** and sum the geometric series to get
\[
 \left\|\sum_{s\le R}s^{-2}j_s^2\right\|_{L^{2p}(\mu)}
       \le C pR^2/\beta\le C\sqrt{p/\beta}.
\]
On the good event use (I), (K) and small-chart comparison in a fixed finite basis. On its complement the $L^{2p}$ contribution of the chord is at most $C\exp(-c\beta/(2p))\le C'\sqrt{p/\beta}$ by (E). This gives (B). For (C) take $C_1$ large and $p=\lfloor c'\beta t^2\rfloor$ with $c'$ sufficiently small, so that the right side of (B) is at most $t/2$ whenever $p\ge1$. Apply Markov and enlarge the prefactor for smaller $\beta t^2$. One can also use (B) after disintegration on mutually disjoint embedded collars for a product upper bound on simultaneous exceedances.

**Matching lower tail.** The link translation from [§3 of the boundary note](../proofs/wilson-boundary.md#3-lower-bound-and-several-plaquettes) then works down to arbitrarily small $t$. For $0<t\le t_*$ take $u=\max\{t,A/\sqrt\beta\}$ with $A$ sufficiently large and $\beta\ge\beta_0$ so $u\le t_*$. Choose $t_*$ small enough to realize every chord $3u$ on a fixed nontrivial one-parameter subgroup. With an enlarged radius constant in (C), all six faces at a chosen link of the central face have chords at most $u$ simultaneously with probability at least $1/2$. Translate this link on the left by the chosen element. This Haar-preserving bijection changes each of the six holonomies by chord exactly $3u$, so their new chords lie in $[2u,4u]$. The action increase is at most $48u^2$. Integrating the image gives
\[
    \Pr\{|I-P_{12}(0)|>t\}\ge \tfrac12 e^{-48\beta u^2}
                             \ge c e^{-48\beta t^2}.
\]
In particular for $H\ge C\beta^{1/4}$ the expectation of the central action is bounded above and below by positive constants times $1/\beta$, by (B) with $p=1$ and this lower bound at $t=\beta^{-1/2}$.

**Obstructions and scope.** The constant commuting minimizer in [the boundary note, §4](../proofs/wilson-boundary.md#4-necessity-of-the-collar-scale) explains the deterministic $H^{-2}$ term. Arbitrary internal pins can force a large plaquette, as in [the frozen square](lsi-claim.md#3-frozen-boundary-obstruction). The proof of (E) uses the simply connected filling theorem, with no corresponding assertion for a nontrivial central quotient. Periodicity is unnecessary provided the whole pinned cube embeds without identifications. At fixed mesh the estimate passes through mixtures of exterior laws, and cannot distinguish their phases. Independent gapless degrees of freedom could be added without affecting any bound here. There is no time reflection, transfer normalization, vacuum subtraction, retained-field conditional comparison, or identification of a continuum field in this argument. It supplies no physical mass gap.

**Reproducible finite checks.** I tested (14) at $c=1/16,C=4$ on all $13^4$ integer quadruples from $0$ through $12$ inclusive. I also enumerated the selected squares in (D) for sides 2 through 10. The counts were $7,80,351,1024,2375,4752,8575,14336,22599$, with exactly one new variable per face. These checks concern algebra and indexing only. A single Python process suffices to repeat them.

```python
from itertools import product

for a,b,A,B in product(range(13),repeat=4):
    assert 16*(a-b)*(A*A*a**3-B*B*b**3) >= (A*a*a-B*b*b)**2-64*(A-B)**2*(a**4+b**4)

def plus(x,i):
    return tuple(y+(j==i) for j,y in enumerate(x))

for n in range(2,11):
    free = {(i,x) for i in range(4) for x in product(range(n+1),repeat=4)
            if x[i]<n and all(0<x[j]<n for j in range(4) if j!=i)
            and (i!=3 or x[3]==n-1)}
    seen = set()
    def attach(x,i,target):
        face = {(i,x),(3,plus(x,i)),(i,plus(x,3)),(3,x)}
        assert (face & free)-seen == {target}
        seen.add(target)
    for t in range(n-1):
        for i in range(3):
            for y in product(*(range(n) if j==i else range(1,n) for j in range(3))):
                x = y+(t,)
                attach(x,i,(i,plus(x,3)))
    for j,k in product(range(1,n),repeat=2):
        for l in range(n-1):
            x = (l,j,k,n-1)
            attach(x,0,(3,plus(x,0)))
    assert seen == free and len(seen)==(3*n+1)*(n-1)**3
    print(n,len(seen))
```

**Prior art checked.** [Skopenkov, arXiv:1709.04788v4, Corollary 2.3.5](https://arxiv.org/pdf/1709.04788v4#page=22) uses a projected lattice equation with different placements of the Lie variables. [Smith and Uhlenbeck, arXiv:1811.03135v3](https://arxiv.org/pdf/1811.03135v3) treat small-energy continuum curvature using Weitzenböck and scalar estimates. [Faria da Veiga and O'Carroll, arXiv:2205.07376v2, proof of Theorem 1](https://arxiv.org/pdf/2205.07376v2#page=33) use selected plaquettes and successive Haar integration for free and periodic stability. In (D) the additional top-layer integration matches the full number of remaining variables with tangentially pinned boundaries. The three records link the [arXiv nonexclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/). No source files were copied. The [periodic tilt bound](lsi-claim.md#4-an-unconditional-estimate-and-a-slow-local-test-on-the-actual-parent) in this project already reaches the fluctuation scale on periodic samples. Its transfer symmetry is unavailable under arbitrary boundary pins. I have not independently checked every attribution in the reviewed file. None of these literature comparisons is a premise of (A)–(K).
