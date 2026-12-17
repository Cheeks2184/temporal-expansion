# Which spectral edge does local energy nuclearity detect?

**Independent review, 16 December 2026.** I received the statement before seeing a proposed proof. The two arguments below are original analytic work for review. Neither has had a second audit or Lean replay.

**Verdict.** Both proposed inequalities hold if the vacuum spans the kernel of the physical Hamiltonian. They also hold whenever the strictly positive spectrum comes arbitrarily close to the stated edge. If “unique invariant vacuum” means only uniqueness under **joint spacetime translations**, both claims are false with just $H\ge0$. Section 3 gives a strictly local example with $d=0$ and decay exponent $\sqrt3$. The forward cone in the November reconstruction removes that exception. A globally cyclic net of bounded local algebras commuting at spacelike separation on the same physical space is a separate missing input there.

## 1. Statement with the positive spectral edge

Use $c=\hbar=1$, fixed length units, $O_R=\{(t,x):|t|+|x|<R\}$ and $U(t,0)=e^{itH}$. Take an isotone net of unital von Neumann algebras with spacelike commutativity, strongly continuous unitary translations implementing covariance, $H\ge0$, and a normalized translation-invariant $\Omega$ cyclic for the global algebra. Write
\[
 \Theta(A)=e^{-bH}A\Omega,\qquad
 \nu(b,R)=\|\Theta:\mathcal A(O_R)\longrightarrow\mathcal H\|_{\rm nuc},
 \qquad p(b)=\liminf_{R\to\infty} R^{-3}\log\nu(b,R).
\]
Use the operator norm on the domain and the infimum of sums of products of functional and vector norms in Banach nuclear decompositions, with value $+\infty$ allowed. The identity gives $\nu\ge1$. Let
\[
 d=\inf\sigma(H|_{\Omega^\perp}),\qquad
 d_+=\inf\big(\sigma(H)\cap(0,\infty)\big).
\]
For every $a>d_+$ there are positive constants $b_0,C_a,c_a$ such that
\[
 \log\nu(b,R)\ \ge\ c_a(R/b)^3 b\, e^{-ab}
 \quad (b\ge b_0,\ R\ge C_a b). \tag{1}
\]
Hence $p(b)\ge c_a b^{-2}e^{-ab}$ and $\limsup_{b\to\infty} -b^{-1}\log p(b)\le d_+$ when $d_+<\infty$. The volume limit is taken first. Logs use the fixed units and the extended-real convention. Neither uniqueness nor clustering enters this statement. If $\ker H=\mathbb C\Omega$, then $d=d_+$, including the gapless case. No isolated particle is needed. It suffices that some bounded local source hits each interval $(0,a)$ in question. Global cyclicity ensures this by isotony and the density of the union acting on $\Omega$.

## 2. Proof of (1)

### 2.1. An energy and counting inequality

Let three contractions $K_0,K_1,K_2$ in one cell have norm-differentiable time orbits, with
\[
 \sum_{i=0}^2 K_i^*K_i=1,\qquad K_0^*K_1=0,\qquad
 \|K_1\|\le \sqrt q,\qquad 0<q<1.
\]
Put $p_i=\|K_i\Omega\|^2$, $\mathcal E=\sum_i\langle K_i\Omega,H K_i\Omega\rangle$. Suppose $N$ spatial translates fit in $O_R$ with strictly positive spacelike margins between cells. Then for every $z>0$,
\[
 \log\nu(b,R)\ \ge\
 N\big[p_1\log(1/q)+p_2\log z-b\mathcal E-\log(1+z)\big]. \tag{2}
\]

Indeed for a word $w\in\{0,1,2\}^N$ put $K_w=\prod_j K_{w_j}^{(j)}$, $v_w=K_w\Omega$, and write $n_i(w)$ for its symbol counts. The squared norms of the vectors sum to one, and the marginal probabilities at every site are $p_i$. Moreover
\[
 \sum_w\langle v_w,Hv_w\rangle=N\mathcal E.
\]
Expand $[H,K_w]$ by the product rule. A differentiated factor commutes with the other cells and their adjoints by the margins, so summing each undifferentiated site gives the identity. This uses no independence of the vacuum restrictions.

Fix the set $J$ of sites carrying symbol 2. Within this class the contractions $A_w=q^{-n_1(w)/2}K_w$ have mutually orthogonal ranges, since two distinct words differ by 0 versus 1 somewhere. Thus $\|\sum_w c_w A_w\|\le\|c\|_2$, and the vectors $A_w\Omega$ are orthogonal of norm at most one. With inner products linear in the second entry,
\[
 S_J\xi=\sum_{w:\{j:w_j=2\}=J}\langle A_w\Omega,\xi\rangle A_w
\]
is a contraction into the local algebra. Set $S=\sum_J z^{|J|} S_J$, so $\|S\|\le(1+z)^N$. The finite-rank test gives
\[
 (1+z)^N\nu(b,R)\ \ge\ \operatorname{Tr}(\Theta S)
 =\sum_w z^{n_2(w)}q^{-n_1(w)}\langle v_w,e^{-bH}v_w\rangle .
\]
The trace inequality follows termwise from any nuclear decomposition. Apply Jensen to the exponential under the joint probability measure on words and energies given by $\langle v_w,P_H(dE)v_w\rangle$. This proves (2). Using the same rescaled words on both sides of the trace pairing gives the full $\log(1/q)$ coefficient.

### 2.2. A local approximate creator

Fix $0<u<v<a$ with nonzero spectral projection in $(u,v)$. Choose a local contraction $A$ with $P_H((u,v))A\Omega\ne0$ by cyclicity, in a fixed double cone translated to the origin if needed. Choose a smooth multiplier $m$ supported inside $(u,v)$ with $m(H)A\Omega\ne0$. Write $m(E)=\int f(t)e^{itE}\,dt$ and rescale so $\|f\|_1\le1$. For any prescribed $M>2a$, choose fixed $\kappa,L$ sufficiently large in that order. Use a smooth cutoff $\eta$ between zero and one, equal to one on $[-1,1]$ and supported in $[-2,2]$. Define
\[
 B=B_b=\int f(t)e^{-t^2/(2\kappa b)}\eta(t/(Lb))\,
              U(t,0) A U(t,0)^*\,dt .
\]
This strong integral is a contraction in a double cone of radius at most $D b$ for large $b$. Weak closure suffices. Translating the scalar kernel gives norm differentiability and a uniform bound on $[H,B]$, even for an initially non-norm-continuous orbit. The kernels converge to $f$ in $W^{1,1}$, so $B\Omega\to m(H)A\Omega$ in the graph norm of $H$. Also
\[
 \|B^*\Omega\|=O(e^{-Mb}).
\]
Indeed before truncation the multiplier is a convolution of $m$ with a normalized Gaussian of variance $1/(\kappa b)$. Its supremum on the negative half-line including zero is bounded by $\|m\|_\infty e^{-\kappa b u^2/2}$. The removed tail has $L^1$ norm at most $e^{-L^2b/(2\kappa)}$. The adjoint tests the reflected multiplier on the positive spectrum.

### 2.3. Orthogonal readings with a rare third outcome

Write $D_B=(BB^*)^{1/2}$. Choose a smooth even $0\le\chi\le1$ vanishing for $|s|\le2$ and equal to one for $|s|\ge3$. For a sufficiently small **fixed** $\epsilon>0$, take
\[
 X=\chi(D_B/\epsilon) B .
\]
Then for some $r>0$ and all large $b$,
\[
 a\|X\Omega\|^2-\langle X\Omega,HX\Omega\rangle\ge r. \tag{3}
\]
Here discontinuous spectral truncation would be risky. To see the uniform estimate, form $T=\left(\begin{smallmatrix}0&B\\B^*&0\end{smallmatrix}\right)$ and $h(s)=s(1-\chi(s))$. The upper right entry of $\epsilon h(T/\epsilon)$ is $B-X$. Its norm is $O(\epsilon)$ and its commutator with the diagonal copy of $H$ is uniformly bounded, by Fourier inversion and the Duhamel bound with constant $\int |t\widehat h(t)|\,dt$ up to Fourier conventions. Thus the energy expectations change by $O(\epsilon)$ by moving $H$ to the bounded-graph-norm vector in each cross term. Before truncation the limiting surplus is at least $(a-v)\|m(H)A\Omega\|^2>0$.

Choose a smooth even angle $\gamma$, zero on $[-1,1]$ and $\pi/2$ for $|s|\ge2$. Put $F=\cos\gamma(D_B/\epsilon)$, $G=\sin\gamma(D_B/\epsilon)$. These are diagonal blocks of smooth functions of $T$, so their time derivatives are bounded uniformly in $b$ at fixed $\epsilon$. Also $FX=0$, $F^2+G^2=1$, and
\[
 \|(F-1)\Omega\|+\|G\Omega\|\le C_\epsilon\|D_B\Omega\|
 = C_\epsilon\|B^*\Omega\|.
\]
Take $q=e^{-ab}$, $Y=(1-qX^*X)^{1/2}$ and
\[
 K_0=FY,\qquad K_1=\sqrt q\,X,\qquad K_2=GY.
\]
These satisfy all hypotheses of (2). The convergent square-root series gives $\|Y-1\|+\|[H,Y]\|=O(q)$. It follows that $p_1=q\|X\Omega\|^2$, $p_2=O(q^2)$ and
\[
 \mathcal E=q\langle X\Omega,HX\Omega\rangle+O(q^2).
\]
For the last assertion, $(F-1)\Omega$ and $G\Omega$ each have energy form $O(e^{-Mb})$ by their small norms and uniform graph bounds. The two corrections containing $Y-1$ have graph norms $O(q)$. Apply the triangle inequality for $H^{1/2}$ and use $H\Omega=0$. This is why a third symbol is useful. It permits exact normalization of the local operation and exact orthogonality of the first two readings.

With $z=q^2$, (2) and (3) give $\log\nu\ge N[bqr-O(bq^2+q^2)]$. A cubic grid of spacing $4Db$ inside a ball of radius $R-Db$ gives $N\ge c(R/b)^3$ for $R\ge C_a b$, proving (1). All error bounds precede multiplication by $N$. They remain valid at arbitrarily large volume.

## 3. Counterexample if invariance means joint invariance only

The point is to hide a *single continuous static phase* in local measurements of a massive field. Adjoining the entire diffuse phase algebra locally would make the nuclear norm infinite. Instead the phase acts by locally implementable shifts. Its contribution to the **log** nuclear norm will be $O(R^2\log(2+R))$.

### 3.1. A translated family of generalized free fields

Use independent real Klein–Gordon species in three space dimensions, indexed by integers $j\ge2$, $n\ge j^2$, with
\[
 m_{jn}=\sqrt{(n/j)^2-1},\qquad m_*=\min m_{jn}=\sqrt3.
\]
The count through mass $M$ is $O((1+M)^3)$ by summing $j\sqrt{1+M^2}$ for $j\le\sqrt{1+M^2}$. Use bosonic Fock space $\mathcal F$ over the direct sum of spatial $L^2$ spaces, one-particle Hamiltonian $\omega=\bigoplus\omega_m$ with $\omega_m=(m^2-\Delta)^{1/2}$ and $H_0=d\Gamma(\omega)$. For real smooth compactly supported spacetime tests set
\[
 h_m(f)=\int e^{it\omega_m}(2\omega_m)^{-1/2}f(t,\cdot)\,dt,
 \qquad h(f)=\bigoplus_{j,n}h_{m_{jn}}(f).
\]
The sum exists by repeated time integration by parts and the mass count. Write $W(\xi)=\exp i(a^*(\xi)+a(\xi))$, so $\operatorname{Ad}W(k)$ multiplies $W(\xi)$ by $\exp(-2i\,\mathrm{Im}\langle k,\xi\rangle)$. Let $\mathcal M_R$ be the von Neumann algebra generated by $W(h(f))$ for tests in $O_R$. Only the **sum** field is used as generator.

On $L^2(S^1,d\theta/(2\pi);\mathcal F)$ take the constant vacuum $\Omega(\theta)=\Omega_0$ and generate local algebras instead by
\[
 \widetilde W(f)(\theta)=
 \exp\!\left(i\int f(t,x)\cos(x_1+\theta)\,dt\,d^3x\right) W(h(f)).
\]
Use ordinary Fock translations together with $\psi(\theta)\mapsto\psi(\theta+y_1)$ for a spatial displacement $y$. This implements $f(t,x)\mapsto f(t-s,x-y)$ and is strongly continuous. The extra phases commute, and finite propagation for each Klein–Gordon commutator gives strict locality. Take the closed cyclic subspace generated by the global algebra on $\Omega$. It reduces both translations and all the local algebras, so their restrictions are von Neumann algebras giving a globally cyclic net.

The time generator is the restriction of $1\otimes H_0$. Its kernel upstairs consists of functions of $\theta$ times the Fock vacuum. Only constants are invariant under all translations. Yet the projection of $\widetilde W(f)\Omega$ onto zero energy is the displayed phase times $e^{-\|h(f)\|^2/2}\Omega_0$, nonconstant for suitable $f$. The projection belongs to the cyclic subspace, hence $d=0$. Multiplication by this nonconstant phase commutes with all generators, and its compression still sends $\Omega$ outside $\mathbb C\Omega$. Thus the restricted global representation is reducible. Also $d_+=m_*$, since the one-particle component of $\widetilde W(f)\Omega$ hits every energy interval just above $m_*$ by choosing a test nonvanishing on the corresponding mass shell. There is no forward-cone spectrum for the total translations.

### 3.2. Local implementation with a subextensive logarithmic cost

For $R\ge1$ choose $j=\lceil 2(R+1)\rceil$ and $N=j^2$. There exists an even periodic function
\[
 P_N(u)=\sum_{n\ge N} c_n\cos(nu),\qquad P_N(u)=1\quad(|u|\le1),
 \qquad \sum_{n\ge N}(1+n)^2 |c_n|\le e^{C N\log(2N)} . \tag{4}
\]
Here is a construction on the circle of period $2\pi$. Let $G_N$ be the density relative to normalized Haar measure of the sum of $K=4N+8$ independent uniforms on $[-1/(2K),1/(2K)]$, translated by $\pi$. It is even, supported away from $[-1,1]$, has mean one and Fourier coefficients bounded by $\min(1,2K/|n|)^K$ for $n\ne0$. Use
\[
 P_N=1-\prod_{\ell=1}^{N-1}(1+\ell^{-2}\partial_u^2)G_N.
\]
The mean cancels and modes $1,\ldots,N-1$ vanish. The multiplier has size at most $(1+n^2)^{N-1}$. Splitting the weighted sum at $2K$ proves (4) by a power tail, also justifying the derivatives on the interval.

Let $\rho_R$ be a real smooth spatial cutoff equal to one on the ball of radius $R$, supported in the ball of radius $R+1$, with bounded first derivatives. In the chosen tower $j$ set
\[
 g_{jn,\theta}(x)=c_n\rho_R(x)\cos(x_1+\theta),\qquad
 k_{jn,\theta}=i(\omega_{m_{jn}}/2)^{1/2}g_{jn,\theta}
\]
and set other components to zero. Then $k_\theta$ and its first two $\theta$ derivatives have norms bounded by
\[
 L_R=\exp(C R^2\log(2+R)).
\]
Indeed $\|\omega_m^{1/2}g\|\le C(1+m)\|g\|_{H^1}$ here, and (4) absorbs the spatial volume factor. For $(t,x)\in O_R$, finite propagation gives
\[
 \cos(t\omega_{m_{jn}})g_{jn,\theta}(x)
 =c_n\cos(nt/j)\cos(x_1+\theta).
\]
Consequently $-2\,\mathrm{Im}\langle k_\theta,h(f)\rangle=\int f(t,x)\cos(x_1+\theta)\,dt\,d^3x$ on that region by (4). The full local algebra before cyclic restriction is precisely the image of $\mathcal M_R$ under the normal isometric map $A\mapsto(\operatorname{Ad}W(k_\theta)A)_\theta$, by decomposable unitary conjugation of the constant algebra. Cyclic restriction is a normal representation, so any kernel is a central summand and the restricted algebra has a contractive linear lift to $\mathcal M_R$ by inversion on the complementary summand. It suffices to upper bound the nuclear norm of
\[
 A\longmapsto \big(e^{-bH_0}\operatorname{Ad}W(k_\theta)(A)\Omega_0\big)_\theta ,
 \qquad A\in\mathcal M_R . \tag{5}
\]

### 3.3. A nuclear bound including the phase variable

Pointwise nuclearity alone would not control (5). The following expansion handles both the Fock coordinates and the Fourier modes in $\theta$.

For each species let $L_\pm$ be the real closures in spatial $L^2$ of $\omega_m^{\pm1/2}g$ with $g$ real smooth supported in the radius-$R$ ball. The real and imaginary parts of $h_m(f)$ belong to $L_-$ and $L_+$ respectively, using finite propagation of $\cos(t\omega_m)$ and $\sin(t\omega_m)/\omega_m$. On the real direct sums of these spaces separately take singular systems of $e^{-b\omega}$. Combine them by multiplying input and output vectors of the imaginary system by $i$. Denote the resulting triples by $(u_l,v_l,t_l)$. For $\xi=h(f)$,
\[
 e^{-b\omega}\xi=\sum_l t_l s_l(\xi)v_l,\qquad
 s_l(\xi)=\mathrm{Re}\langle u_l,\xi\rangle .
\]
The $u_l$ are real orthonormal in the realification, and the $v_l$ form two families each complex orthonormal. Uniformly for large $b$,
\[
 \max_l t_l\le e^{-b m_*},\qquad
 \sum_l t_l\le C(1+R)^3 e^{-b m_*}. \tag{6}
\]
For clarity, for $\alpha=\pm1/2$ the restriction in one species agrees on the generating vectors with
$e^{-b\omega_m}\omega_m^\alpha \lambda_R \omega_m^{-\alpha}$, where $\lambda_R$ is a sum of $O((1+R)^3)$ translates from a smooth compactly supported partition of unity equal in sum to one on the ball. Each summand at $b=1$ has uniformly bounded trace norm. After undoing translation its momentum kernel is proportional to
\[
 e^{-\omega_m(p)}\omega_m(p)^\alpha
 \widehat\lambda(p-p')\omega_m(p')^{-\alpha}.
\]
Applying $(1-\Delta_p+|p|^2)^2$ leaves a uniformly square-integrable kernel by exponential decay in $\omega_m(p)$, rapid decay in $p-p'$ and $m\ge\sqrt3$. The inverse squared oscillator is Hilbert–Schmidt in dimension three by its spectrum with multiplicities $O((1+n)^2)$. The product estimate proves the trace bound and extends the initially defined operator. The remaining damping costs at most $e^{-(b-1)m}$ per species. The polynomial mass count proves (6).

For finite multiindices $\alpha$ of size $r$ consider the normal coefficient functional on Weyls
\[
 \phi_\alpha(W(\xi))=e^{-\|\xi\|^2/2}\prod_l(i s_l(\xi))^{\alpha_l}.
\]
It is the derivative $\partial_x^\alpha$ at zero of the vacuum expectation of $\operatorname{Ad} W(\sum x_l i u_l/2)(A)$. For $\phi_{\alpha,\theta}=\phi_\alpha\circ\operatorname{Ad}W(k_\theta)$ one has
\[
 \sup_\theta\big(\|\phi_{\alpha,\theta}\|
      +\|\partial_\theta^2\phi_{\alpha,\theta}\|\big)
 \le C(1+L_R)^2 C_0^r\sqrt{\alpha!}. \tag{7}
\]
To check the constants, at a fixed base $\theta$ absorb $\operatorname{Ad}W(k_\theta)$ into $A$, preserving its norm. The conjugations compose additively. For the second derivative use either two extra derivatives in the unit direction of $k'_\theta$ or one in that of $k''_\theta$, with factors $\|k'_\theta\|^2$ and $\|k''_\theta\|$ respectively, omitting zero directions. The displaced vacuum expectation for real parameters is a coherent vector matrix element. Its entire continuation in these finitely many parameters is bounded by
$\|A\|\exp(C(\sum |x_l|^2+|y|^2))$ with $y$ the extra parameter. Indeed the real-linear parameter map to the displacement has uniformly bounded norm by real orthonormality, as does its complex extension up to a fixed factor. Use $W(w)\Omega_0=e^{-\|w\|^2/2}\bigoplus_{n\ge0}(iw)^{\otimes n}/\sqrt{n!}$, continuing the real quadratic prefactor and the bra and ket separately. This also gives norm derivatives as normal functionals. Cauchy's estimate with radii $\sqrt{\alpha_l}$ on active coordinates and one on $y$ gives (7), using $\alpha!/\prod_l\alpha_l^{\alpha_l/2}\le\sqrt{\alpha!}$.

The vector coefficient accompanying $\phi_{\alpha,\theta}$ in (5) is
\[
 V_\alpha=\frac{t^\alpha}{\alpha!}\prod_l a^*(v_l)^{\alpha_l}\Omega_0,\qquad
 \|V_\alpha\|\le \frac{(\sqrt2)^r t^\alpha}{\sqrt{\alpha!}} .
\]
Indeed the synthesis operator of the two output families has norm at most $\sqrt2$, and its $r$-fold symmetric power acts on the corresponding occupation vector. The expansion follows on Weyls by the coherent vector formula, including the scalar phase. Taking Fourier coefficients of the functionals in $\theta$ gives normal functionals of norms at most the right side of (7) times $C/(1+k^2)$ for Fourier index $k$, by two integrations by parts. Pair them with the vectors $e^{ik\theta}V_\alpha$. This nuclear series agrees with (5) on the Weyl span and hence on the generated algebra by normality, testing against arbitrary output vectors. In particular its norm sum is bounded by
\[
 C(1+L_R)^2\prod_l(1-\sqrt2 C_0 t_l)^{-1}
 \le C(1+L_R)^2
       \exp\big(C(1+R)^3 e^{-b m_*}\big)
\]
for all sufficiently large $b$, by (6). No uniform differentiability of the Weyl operators in operator norm has been assumed.

Thus $p(b)\le C e^{-b m_*}$, because $R^{-3}\log(1+L_R)\to0$. Combining with (1) for $d_+=m_*$ gives
\[
 \lim_{b\to\infty}-b^{-1}\log p(b)=\sqrt3 > d=0 .
\]
In particular the proposed uniform-in-$R$ estimate fails for every $0<a<\sqrt3$. This example uses a reducible representation with global phase information. It addresses the stated joint-invariance assumptions, without an additional purity, irreducibility or forward-cone requirement.

## 4. November reconstruction and scope of a gap test

I checked the public declarations at revision **c1bb5a5566b2bad9d593980d470439f815895317** of the 4 November submission. This is an interface audit conditional on the reported construction. Fix one compact simple group, faithful realization, matched Wilson run, physical length unit, period refinement and character as in the [window argument](../proofs/window.md). Use the continuum theory after the fixed-period cutoff limit and subsequent period limit, with the physical time coordinate last. The parameter $b$ damps physical energy and is unrelated to the bare Wilson coupling. No lattice trace, stochastic generator or reflection of a coding operation is used in (1).

* [PhaseSource and Phases](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L89-L149) supply the Wightman axioms for each character. [TranslationAction and the joint measure](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L123-L159) together with [W0 and W2](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L226-L277) give the required strongly continuous translations and invariant vacuum. The spectrum lies in the closed forward cone. On that cone zero energy implies zero momentum, so $\ker H=\mathbb C\Omega$ by joint uniqueness. The [nonvacuity argument](../proofs/window.md#2-why-the-point-words-see-the-physical-space) uses common independent labels and phasewise faithfulness to obtain a nonzero excited space and finite edge. These are phasewise statements. An unselected mixture can have additional invariant vectors.
* [FieldSystem, W1 and the locality predicate](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L62-L119) give a common dense domain spanned by smeared words and commutation **on that domain**. Their adjoints there give closability. The proof above needs bounded local algebras, including adjoints, smooth functions of operator matrices, and strict commutativity of these bounded operations between cells. Commuting on a dense invariant domain alone does not justify commuting spectral calculus. [Borchers and Yngvason](https://lqp2.org/node/810) discuss extra positivity under generalized energy bounds, and [Yngvason, §4](https://www.numdam.org/item/AIHPA_1996__64_4_395_0.pdf#page=10) treats passage from unbounded to bounded locality. I found no corresponding strong-locality theorem or bounded-net reconstruction in the public hypotheses. The [bounded Wilson approximants](pressure-audit.md) control particular Euclidean readings. Passing those pairings to a continuum limit does not by itself supply the real-time operator-norm unit balls required here.
* One sufficient bridge is a covariant spacelike-commuting net with closed affiliated extensions of the compactly smeared fields agreeing on the word domain. The projection onto the global bounded-algebra cyclic subspace commutes with all these affiliated extensions on their domains by polar decomposition and spectral truncation. Induction then includes every compactly smeared word. Such words are total by Schwartz approximation using the joint tempered boundary on the adjoint-joined words. A weaker bridge could prove directly that the bounded net sees every $(0,a)$ with $a>d$, as required in §2.2. A decoupled soft factor invisible to a proposed subnet is an immediate obstruction to ignoring this coverage issue.

On the same phase and with either bridge, an **upper** bound $p(b)\le\exp(-\mu b+o(b))$ along even one unbounded sequence would give $d\ge\mu$. The lower estimate also works against upper bounds at finite radii with $R/b\to\infty$ on that sequence, after division by $R^3$. No such Yang–Mills estimate is supplied here. Neither equality of the exponent in general nor finiteness of $\nu$ follows from a gap. For example a countable tensor product of equal-mass free scalar species has positive gap, yet centered Weyls in distinct species give orthogonal damped vectors of fixed nonzero norm at fixed $b,R$, violating compactness.

## 5. Prior art checked

* [Buchholz–Wichmann, 1986](https://doi.org/10.1007/BF01454978) motivate a local partition count, derive statistical independence under nuclearity assumptions and estimate free fields. Their original nuclear-set formulation and the Banach map in §1 must be distinguished. [Buchholz–Junglas, 1986](https://www-library.desy.de/preparch/desy/postpr/1985/desy85-056.pdf) relate free species sums to locally normal thermal states of finite energy density. The heuristic finite-box comparison does not license an identity of $p(b)$ with a Gibbs pressure.
* [Buchholz–Porrmann, §2](https://www.numdam.org/item/AIHPA_1990__52_3_237_0.pdf) and [Fewster, Proposition 3.1, (20)–(23)](https://arxiv.org/pdf/1601.06936#page=8) use mutually orthogonal **damped** vectors for fixed-region free-species lower tests. In (2) the orthogonality concerns ranges before damping, within each fixed set of exceptional readings. This permits a trace test with a single heat factor and an extensive estimate at arbitrarily large $N$.
* [Dybalski, sharpened nuclearity, §§2–4 and Appendix B](https://arxiv.org/pdf/0706.4049) treats energy additivity over separated regions under extra phase-space conditions and develops free-field multiindex expansions related to §3.3. [Coincidence arrangements, §§1–3](https://arxiv.org/pdf/0905.2050) concerns simultaneous separated detectors at bounded total energy. Here the number of cells is unbounded at fixed $b$ and only the ensemble mean energy per cell is controlled. The spacelike coding in (2) requires neither a split inclusion nor a postulated detector bound.
* [Buchholz, Doplicher, Longo and Roberts, generalized free-field examples](https://www-library.desy.de/preparch/desy/scan/1992/desy92-057.kek.pdf#page=16) give important precedents for locally implementable shifts of massive generalized free fields and broken symmetry. Section 3 uses a discrete tower, a phase translated in space, and a Fourier estimate on the **mixed** nuclear map to control its volume exponent. The static phase invalidates the step from joint uniqueness to time uniqueness without the cone.

I did not locate (1) or the precise static-phase counterexample in these sources. This is a scoped literature check, without a priority claim.
