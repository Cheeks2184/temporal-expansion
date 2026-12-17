# Independent audit of local state counting and the physical spectral edge

**Assignment and revision.** GPT-6.3 Astra, extra-high effort, 16 December 2026. I was shown the [argument](../proofs/local-entropy.md) and asked to try to falsify (1)–(7), including the physical interpretation, and check prior art. I verified SHA-256 `6f78aa8f614267ef4daa9364c0ad809b9e78548daaa941716cd3bb649f60a726` in the shared checkout at `7ccf703d5401cf05a717c9b1aeb5292a98829f82`. The proof was untracked. This is an analytic review, with no formal replay.

**Verdict.** The conditional theorem passes. An exponential upper rate $m$ implies $d\ge m$ with no loss in the exponent. I found no loss from the entangled vacuum, the gate dimensions or the high energies of the compact time cutoff. Two minor clarifications would help. Specify the three spatial dimensions in §1 and state the form-domain convention for (5) below. The bounded local access and the low-temperature upper estimate for Yang–Mills both remain open.

## 1. Attacks on the sector and the kernel

Write $P$ for the spectral measure of $H$. Given $a>d$, $P((0,a))\ne0$. Otherwise $H$ restricted to $\Omega^\perp$ has spectrum in $[a,\infty)$ since $P(\{0\})$ has rank one. By density some single $B\Omega$ has a nonzero projection there. Exhaust $(0,a)$ by compact subintervals, choose one of positive vector measure and take $f$ equal to one there with support in $(\epsilon,a')\Subset (0,a)$. This also covers $d=0$, singular continuous weight and arbitrarily faint tails. A real or complex $f$ works. No constants have to survive $a\downarrow d$.

* **Two phases.** On $\mathbb C^2$ use the same diagonal algebra in every cone, trivial translations and $\Omega=(1,1)/\sqrt2$. The vacuum is cyclic, $d=0$ on $\Omega^\perp$, yet (1) equals one by commutativity. This defeats deleting the kernel condition while retaining that definition of $d$. For a nontrivial version double any massive net by direct sum with equal vacuum weights. The row score is unchanged, since it is the average of the two scores and using the same row in both components reproduces any original score. There is an extra ground vector but no new positive spectrum. A formulation allowing degeneracy can instead use $(\ker H)^\perp$, assume nonempty positive spectrum and require detection there. It cannot deduce vacuum uniqueness.
* **Invisible soft sector.** On $\mathbb C\Omega\oplus L^2(0,1)$ use $H=0\oplus M_E$, zero spatial momentum and scalar local algebras. Both indices equal one while the positive edge is zero. Tensoring this system onto a visible net with the algebra acting only on the first factor leaves both indices unchanged, since adjoining a fixed unit vector to the range of the nuclear map has a contractive left inverse. This defeats dropping detection even with a unique ground vector. Conversely any visible gapless continuum supplies a packet for each $a>0$, precluding every positive exponential upper rate.

## 2. Rows, entropy and translated gates

The map $L\colon\mathcal H^n\to\mathcal H$ given by $L(v_i)=\sum_i A_i v_i$ satisfies $LL^*\le1$. Therefore $\|Kz\|=\sup_{\|v\|=1}\|L((z_i v)_i)\|\le\|z\|_2$, and $Vz=(Kz)\Omega$ is contractive. A summand $\varphi(\cdot)y$ of $\Theta$ contributes $\varphi(KV^*y)$ to the finite-dimensional trace. This proves (2) for the Banach nuclear norm, allowing infinity. With the reversed constraint, $e^{-bH}\le1$ bounds the sum by one. For instance the row $|j\rangle\langle\Omega|$ in dimension two has column sum $2|\Omega\rangle\langle\Omega|$ and scores $1+e^{-bE}$ for levels $0,E$.

Unitarity gives both the row identity at fixed output and the normalization $\sum_i r_{i|s}=1$ at fixed input. Define energies as extended quadratic forms, omit zero-weight pairs and regard (5) as trivial for infinite average energy. Otherwise average row scores with $q_i$, discard terms with $p_s=0$, and apply spectral Jensen followed by scalar Jensen with probabilities $p_s r_{i|s}$. On this support $q_i>0$ and the log weight has mean $H(p)-H(q)$. There is no factor counting outputs. Swapping a two-level system initially in its ground state with a bit of probability $p=(1+e^{bE})^{-1}$ attains equality in the finite full-algebra test.

For the product, if $Q_j$ measures bit $j$, then $U_{\rm all}^*Q_j U_{\rm all}=U_j^*Q_jU_j$. All other gates cancel. The output law can be correlated, which only decreases its entropy relative to the sum of marginal entropies. Likewise $[U_k,[H,U_j]]=0$ for $k\ne j$ follows by differentiating commutation in a **neighborhood** of zero time shift. In the product rule, the later gates thus cancel in each conjugated term $U_j^*[H,U_j]$. Translation invariance makes the expectations identical for identical inputs. The argument uses no tensor decomposition of the vacuum across regions.

Equal-time commutation alone would fail. For two spins let $H=1-|\Phi^+\rangle\langle\Phi^+|$ with $\Phi^+=(|00\rangle+|11\rangle)/\sqrt2$. The two single-spin Pauli $X$ gates commute and each costs one on this ground state. Their product costs zero. These gates violate commutation under small relative time shifts, so they do not contradict (6).

## 3. Generator domains, frequency and cost

For $F_g=\int g(t)\alpha_t(B)\,dt$ the strong integral has norm at most $\|g\|_1\|B\|$. The translated kernel is $g(t-h)$, so for $g\in W^{1,1}$ the norm derivative is $-F_{g'}=i[H,F_g]$. Indeed differentiate $e^{ihH}F_g v=\alpha_h(F_g)e^{ihH}v$ for $v\in D(H)$ to prove domain preservation. This also works for adjoints, matrix products and their norm differentiable exponential series with $H$ acting trivially on bits. Compact smearings lie in the containing von Neumann algebra by strong closure. The cutoff factors converge pointwise to one with uniformly vanishing first derivatives, giving $w_b\to w$ in $W^{1,1}$. In particular the commutator norms of $U_b$ are bounded uniformly at fixed $\lambda$.

With $f_b(E)=\int w_b(t)e^{itE}dt$ the adjoint vector is $\overline{f_b}(-H)B^*\Omega$. Its relevant arguments include zero and are nonpositive. The Gaussian convolution and the removed tail give a uniform bound by
\[
 \|B\|\left(\|f\|_1\sqrt{\kappa b/(4\pi)}e^{-\kappa b\epsilon^2/4}
                +\|w\|_1 e^{-D^2 b/\kappa}\right).
\]
Choose $\kappa>4s/\epsilon^2$, then $D>\sqrt{\kappa s}$ with $s>a$. The strict margins absorb $\sqrt b$. Compact time support alone would not justify this leakage rate.

Small norm alone does not control energy. Write $v=\Omega\otimes |0\rangle$, $\delta=(U_b-1)v$. Then $\|\delta\|\le|\lambda|\|F_b^*\Omega\|$ and
\[
 e_0(b)=\langle\delta,[H,U_b]v\rangle=O(e^{-sb}),\qquad
 u_b\le \|\delta\|^2.
\]
This costs only one exponential in the energy estimate and suffices. On input one the limiting displacement is $i\lambda\xi\otimes|0\rangle+O_{D(H)}(\lambda^2)$ by the product rule. Hence $ar_\infty-e_1(\infty)\ge(a-a')\lambda^2\|\xi\|^2-O(|\lambda|^3)>0$ for one fixed small nonzero $\lambda$. Convergence with commutators preserves a positive margin. Only $o(1)$ convergence is needed on this input because its cost carries $p$.

## 4. Limits, scope and possible use

At $p=e^{-ab}$ one has $p-q=p r_b-O(e^{-2sb})$ and $h'(p)=ab+O(p)$. The tangent bound at $p$ has the claimed direction, so (6) pays at least a positive constant times $bp$ per site. Recenter the original cone by translation. With radius $\rho=r_B+2Db$, grid spacing $4\rho$ gives a positive spacelike margin and the cube $[-R/4,R/4]^3$ admits at least $(R/(16\rho))^3$ grid centers for $R\ge 4\rho$. Thus for each $a>d$, eventually
\[
 R^{-3}\log Z(b,R)\ge c_a b^{-2}e^{-ab}\quad(R\ge C_a b).
\]
Taking the spatial liminf first preserves this, as does any joint sequence with $R/b\to\infty$. An upper bound $e^{-mb+o(b)}$ on the corresponding quantity along even one unbounded sequence contradicts any $d<a<m$. Finiteness of the edge comes from nonvacuity. This is a local index per spatial volume, with no identification with thermal pressure. A fixed aspect ratio may miss the required $C_a$.

**Reverse check.** Take countably many independent copies of a gapped net satisfying the assumptions in their vacuum tensor product. The gap persists by decomposing into finite excited subsets. For fixed $a>d$, all sufficiently large $b$ and $R\ge C_a b$, a finite row with score greater than one exists in each copy by (3). Tensoring rows in the same cone multiplies scores and preserves the row bound, making even (1) infinite. A gap alone cannot imply the required upper estimate.

**Yang–Mills.** Work in a single reconstructed phase with its physical time unit. The [existing correspondence](../proofs/window.md) uses the forward cone to turn zero energy into translation invariance and obtains cyclicity for field words. To pass from words to bounded operators, a sufficient extra input is affiliation of closed extensions of each compact smear with the corresponding local von Neumann algebra. The projection onto the closed span of local $B\Omega$ commutes with the net by isotony and adjoints. It then reduces every affiliated operator, so induction puts every common-domain word on the vacuum in this span. This would prove detection. Even affiliation of the compact energy-density smears alone would give a conditional alternative. Apply the packet proof to any detected band below $m$ to exclude it given the upper rate $m$. Bounded spectral truncations of the absolute value, followed by the polar part, approximate each affiliated smear on $\Omega$. The [stress implication](../proofs/stress.md), with its full Ward and completion hypotheses, would then give $d\ge m/2$. Neither affiliation nor the upper bound is established by this audit. The [official target, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) also requires the theory identification for every compact simple group.

## Prior art checked

* [Buchholz–D’Antoni–Longo, v2, p. 2](https://arxiv.org/pdf/math-ph/0603083v2#page=2) give the local energy nuclearity map. [Buchholz–Junglas, pp. 51–53](https://www-library.desy.de/preparch/desy/postpr/1985/desy85-056.pdf#page=2) discuss the partition-function analogy and treat free scalar species with a positive mass floor.
* [Buchholz–Porrmann, §2, pp. 243–245](https://www.numdam.org/article/AIHPA_1990__52_3_237_0.pdf#page=8) use orthogonal damped Weyl excitations across species. [Fewster, equations (20)–(22)](https://arxiv.org/pdf/1601.06936#page=8) spells out the resulting nuclear norm test. [Fewster–Ojima–Porrmann, v3, §3](https://arxiv.org/pdf/math-ph/0412027v3#page=12) discuss lower bounds, entropy and operator partitions.
* [Reeb–Wolf, Theorem 3, (21)–(23)](https://arxiv.org/pdf/1306.4352#page=9) relate erasure and energy with a thermal reservoir. Equation (5) here uses a vacuum and a supremum over local rows. [Yngvason, Theorems 4–6](https://www.lqp2.org/sites/default/files/slides/1-4-Yngvason_0.pdf#page=18) explains additional positivity and commutant conditions in the passage from fields to local algebras.

I did not find the specific volume lower bound at every $a>d$ in these sources. This limited comparison establishes no priority.
