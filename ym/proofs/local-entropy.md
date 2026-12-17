# From low-energy packets to a lower bound on local state counting

**Conditional analytic reduction, [independently checked](../reviews/local-entropy-audit.md).** This route needs no simple-particle pole, mass shell, correlation inequality, spatial mixing or finite-volume trace identification. It does need access to bounded local operators. The domain formulation of locality for unbounded fields alone is not this hypothesis.

## 1. Objects and claim

Use three spatial dimensions, one time dimension and fixed physical units with light speed one. Let $\mathcal A(O)$ be an isotonic translation covariant net of von Neumann algebras on a Hilbert space, commuting at spacelike separation. It suffices to have these properties and the bounded time integrals and exponentials used below. Translations are strongly continuous, $\alpha_t(A)=e^{itH}Ae^{-itH}$ with $H\ge0$, and $\Omega$ is a unit invariant vector. Require $\ker H=\mathbb C\Omega$, a nonzero orthogonal complement with energy edge
\[
                    d=\inf\operatorname{spec}(H|_{\Omega^\perp})<\infty,
\]
and density of the linear span of strictly local $B\Omega$. The last condition may be weakened to detection by these vectors of some positive spectrum in $(0,a)$ for every $a>d$. Write $O_R=\{(t,x):|t|+|x|<R\}$ and $b>0$ for an inverse energy, unrelated to the Wilson bare coupling.

Use the following supremum of local heat matrix elements, allowing infinity,
\[
 Z_{\rm loc}(b,R)=\sup_{\substack{n<\infty,\ A_i\in\mathcal A(O_R)\\
                                      \sum_i A_i A_i^*\le1}}
                 \sum_{i=1}^n\langle A_i\Omega,e^{-bH} A_i\Omega\rangle.
                                                                         \tag{1}
\]
The order of the constraint matters. Using $\sum A_i^* A_i\le1$ would force the value one. The identity gives $Z_{\rm loc}\ge1$. On the full algebra of a finite system (1) is the ordinary vacuum-normalized partition function. Indeed $\sum|A_i\Omega\rangle\langle A_i\Omega|\le\sum A_iA_i^*\le1$, and $A_i=|i\rangle\langle\Omega|$ for an orthonormal basis attains the trace.

Let $\nu(b,R)$ be the Banach nuclear norm of the Buchholz–Wichmann map from the operator norm ball of $\mathcal A(O_R)$ to Hilbert space,
$\Theta(A)=e^{-bH}A\Omega$. Then
\[
                      Z_{\rm loc}(b,R)\le\nu(b,R).                     \tag{2}
\]
In fact $K:e_i\mapsto A_i$ from $\ell^2_n$ to the algebra is contractive by the row bound in (1). Also $V:e_i\mapsto A_i\Omega$ is contractive. The sum in (1) is $\operatorname{Tr} V^*\Theta K$. Each rank-one term in a nuclear decomposition bounds its trace contribution by the product of functional and vector norms, giving (2) by the infimum.

**Theorem.** For every $a>d$ there are $c_a,C_a,b_a>0$ such that for all $b\ge b_a$ and every $R\ge C_a b$,
\[
          \log Z_{\rm loc}(b,R)\ \ge\ c_a (R/b)^3\, b\,e^{-a b}.        \tag{3}
\]
Thus for $Z$ equal to either (1) or $\nu$, with
$p_Z(b)=\liminf_{R\to\infty}R^{-3}\log Z(b,R)$, one has
\[
                    \limsup_{b\to\infty}
                     -\frac{\log p_Z(b)}b \ \le\ d .                    \tag{4}
\]
Use $-\log\infty=-\infty$. In particular a positive exponential **upper** rate $m$ for this pressure on an unbounded subsequence implies a physical spectral gap at least $m$. Polynomial factors in $b$ do not affect the rate. The same deduction works for a joint upper bound along $R/b\to\infty$ and $b\to\infty$. No uniformity of the constants in $a$ at $d$ is asserted. There is no claim of the reverse implication for arbitrary nets.

## 2. An entropy inequality with local unitary gates

Use a finite matrix of operators $U=(U_{is})$ in $\mathcal A(O_R)$ that is unitary on the system tensored with a finite auxiliary space. Send a classical input $s$ of probability $p_s$ in its standard basis and read $i$ in that basis after applying $U$ to $\Omega\otimes|s\rangle$. Write
\[
 r_{i|s}=\|U_{is}\Omega\|^2,\qquad q_i=\sum_s p_s r_{i|s},\qquad
 \overline E=\sum_{s,i} p_s\|H^{1/2} U_{is}\Omega\|^2 .
\]
Use extended quadratic-form energies, omitting pairs of zero probability. If the average energy is infinite the bound is trivial. For Shannon entropy in nats,
\[
                \log Z_{\rm loc}(b,R)\ge
                        H(p)-H(q)-b\overline E .                      \tag{5}
\]
For each fixed output $i$ the operator row obeys $\sum_s U_{is}U_{is}^*=1$. Average its score in (1) with weights $q_i$. Spectral Jensen in each nonzero vector gives
\[
 Z_{\rm loc}\ge\sum_{s,i} q_i r_{i|s}\exp(-b E_{i|s}),\quad
 E_{i|s}=\|H^{1/2}U_{is}\Omega\|^2/r_{i|s}.
\]
Drop any zero-probability inputs. On the joint distribution $p_s r_{i|s}$ this lower bound is the expectation of $\exp(\log q_i-\log p_s-b E_{i|s})$. Jensen proves (5). The auxiliary Hamiltonian is zero, and no auxiliary dimension is charged to (1). One uses a convex average of admissible rows, rather than adding a separate copy of (1) for every output.

For a single two-by-two unitary gate $U$ with entries admitting bounded time derivatives, repeat it at $N$ translates of its entire support with strictly spacelike separation. Use independent input bits of probability $p$ for 1, and let $q$ be the one-site output probability of 1. Let $e_j$ be the one-site energy on input $j$. The product gate on the $N$ bits lies in the large algebra if all these translates fit in $O_R$. Then
\[
  \log Z_{\rm loc}(b,R)\ge N\{h(p)-h(q)-b[(1-p)e_0+p e_1]\},           \tag{6}
\]
where $h$ is binary entropy. Output marginals are unchanged by the other gates by commutation and unitarity. Subadditivity bounds total output entropy by $Nh(q)$. The outputs need not be independent. For energy, the product rule gives
\[
      U_{\rm all}^*[H,U_{\rm all}]
                       =\sum_j U_j^*[H,U_j]
\]
with identity understood on auxiliary factors. Indeed gates on other sites commute also with the time derivative, since the supports remain spacelike for small time shifts. Taking the expectation on the vacuum with the input mixture proves energy additivity. The derivative assumption guarantees the required domain invariance, by the differentiability criterion for the generator.

## 3. Producing one bit of arbitrarily low energy per successful flip

Fix $a>d$. Choose $0<\epsilon<a'<a$ and a smooth compactly supported function $f$ in $(\epsilon,a')$ with $\xi=f(H)B\Omega\ne0$ for some bounded strictly local $B$. Such a choice is possible by the detection hypothesis, including when the positive spectrum accumulates at zero. Write
\[
 f(E)=\int w(t)e^{itE}\,dt,\qquad
 F=\int w(t)\alpha_t(B)\,dt .
\]
The Schwartz kernel gives norm bounds on $F,[H,F]$ by the $L^1$ norms of $w,w'$ times $\|B\|$, using strong integrals and differentiating the translated kernels in $L^1$. Thus $F\Omega=\xi$ and $F^*\Omega=0$ by positive energy and the sign of the Fourier support. These exact identities refer to the almost local operator.

To use strictly local gates choose $\chi\in C_c^\infty(\mathbb R)$ equal to one for $|t|\le1$, supported in $[-2,2]$, $0\le\chi\le1$. For fixed $\kappa,D>0$ use the kernel
\[
             w_b(t)=w(t)\exp[-t^2/(\kappa b)]\,\chi(t/(D b)).
\]
Then $F_b=\int w_b(t)\alpha_t(B)\,dt$ belongs to a double cone of radius $r_B+2Db$ about a suitable center. Both $F_b$ and $[H,F_b]$ converge in norm to $F,[H,F]$ by $L^1$ convergence of the functions and first derivatives. We can arrange, for any specified $s>a$,
\[
                              \|F_b^*\Omega\|\le C_s e^{-s b}.         \tag{7}
\]
Before the time cutoff the transform is the convolution of $f$ with the probability kernel $\sqrt{\kappa b/(4\pi)}\,e^{-\kappa b E^2/4}$. On $E\le0$ it is bounded by $C\sqrt b\,e^{-\kappa b\epsilon^2/4}$. The discarded time tail costs at most $\|w\|_1 e^{-D^2 b/\kappa}$. Choose $\kappa$ then $D$ to make both exponents strictly larger than $s$. Only the wrong-sign spectrum needs this exponential control. No positive-energy compact support is claimed for the local smearing.

Use a Hermitian generator and unitary in the bit basis $0,1$,
\[
      G_b=\begin{pmatrix}0&F_b\\F_b^*&0\end{pmatrix},\qquad
      U_b=\exp(i\lambda G_b).
\]
Let $r_b$ be the probability of output zero on input one and $u_b$ the probability of output one on input zero. For fixed $\lambda$ the unitary and its bounded commutator converge in norm. On input zero, $(U_b-1)\Omega\otimes |0\rangle$ (with the operator acting on the whole vector) has norm at most $|\lambda|\|F_b^*\Omega\|$ by the spectral theorem for $G_b$. Hence $u_b=O(e^{-2sb})$ and $e_0(b)=O(e^{-sb})$ by the bounded commutator and zero vacuum energy.

For the limiting gate, on input one, expansion in the graph norm of $H$ gives
\[
   r_\infty=\lambda^2\|\xi\|^2+O(|\lambda|^3),\qquad
   e_1(\infty)=\lambda^2\langle\xi,H\xi\rangle+O(|\lambda|^3).
\]
Indeed the linear displacement is $i\lambda\xi\otimes|0\rangle$ and the constant term has zero energy. The product rule bounds the commutator of $G^j$ by $j\|G\|^{j-1}\|[H,G]\|$, so the graph-norm expansion follows from the exponential series. Since $\langle\xi,H\xi\rangle\le a'\|\xi\|^2$, choose one small nonzero $\lambda$ for which $a r_\infty-e_1(\infty)>0$. Therefore for large $b$, $r_b$ stays positive and $a r_b-e_1(b)\ge c>0$.

## 4. Taking the pressure limit

Set $p=e^{-ab}$ and $q=p(1-r_b)+(1-p)u_b$. Then $q<p$ eventually, and concavity gives
\[
 h(p)-h(q)\ge(p-q)\log((1-p)/p)
              \ge ab\,p r_b-o(bp).
\]
The energy cost is $b p e_1(b)+o(bp)$ by (7). The expression in braces in (6) is at least $c b p/2$ for all sufficiently large $b$. Place the gates on a spatial grid at time zero with spacing four times their double-cone radius. Inside $O_R$ at least $c'(R/b)^3$ fit for $R\ge C_a b$, by taking a cube strictly inside the spatial ball with a radius margin. This proves (3) and hence (4).

## 5. What is required to apply the result

* This is a one-sided thermodynamic statement. [Buchholz–D'Antoni–Longo, pp. 1–2](https://arxiv.org/pdf/math-ph/0603083#page=2) describe the local nuclearity map. [Buchholz–Junglas](https://www-library.desy.de/preparch/desy/postpr/1985/desy85-056.pdf) connect thermal behavior to particle masses in free scalar families. The argument here uses no particle interpretation. The preliminary literature comparison makes no priority claim.
* The use of a local unitary involves bounded operators with actual spacelike commutation, including small time translates. A dense Wightman polynomial domain and equality of form commutators do not automatically give that for spectral functions of the fields. A subnet only detecting a higher sector gives the corresponding sector inequality. A sufficient weaker assumption is a bounded local family detecting the bottom, whose bounded time smearings, adjoints and unitary gates satisfy the stated locality. A faithful translation-invariant sector with no nonvacuum states makes the construction of $\xi$ impossible.
* For a Yang–Mills application one must establish this access and an exponentially decreasing large-volume upper bound on (1) or on $\nu$ in the **same** physical phase, using the fixed time unit, and separately the theory identification. A UV estimate at small $b$, finiteness for every bounded region or a subextensive correction with uncontrolled dependence on the cutoff do not establish it.

An [independent derivation](../reviews/nuclearity-edge.md) examines the distinction between the kernel of $H$ and the joint invariants. The [source review](../reviews/bounded-net.md) explains the obstruction for raw Euclidean slabs. Its additional moment tests are separate proposals.
