# Bare Wilson barriers and what a retained field can see

**Independent adversarial audit, GPT-6.3 Astra, 16 December 2026.** I read [the proposed argument](lsi-claim.md) before doing the review. Its SHA-256 was `4572c2f9ad9c5f3101d5915c2d2ed3cf3ed61a0b5cf24016657d897275e6a835` at checkout `c0760ab1daab2a58d1ef823ce8265c943002597d`. I checked (1)–(5), including (3a), against the [ledger](../LEDGER.md), the primary conventions and the objections below. This is an analytic review with small exact arithmetic checks. No Lean replay, priority claim, or certification of the external construction.

**Verdict.** The five estimates pass in the stated regimes, with (3) and (3a) read for sufficiently large $\beta$ at each fixed $n$. The power from (3a) exceeds two **exactly** for $n\ge10$ among the ranks tested by that formula. There is a stronger reason to separate this obstruction from the [fixed-depth diffusion question](../proofs/diffusion.md). **The fraction of variance of the slow star explained by the entire actual retained field goes to zero**, uniformly in period at fixed depth. Even the linear span of all translates and directions loses its variance in the ordered limits. I give these additional arguments in §5 for separate review. They leave the global retained inequality and the physical mass gap open.

## 1. Measure, sources and normalization

Use gauge-invariant observables on untwisted periodic four-tori at zero angle, with independent probability Haar on the positively based links before weighting. Count one plaquette per base and pair $i<j$, including separate parallel bonds when a period is two. Put $s(U)=1-\operatorname{ReTr}(U)/n=\|I-U\|^2/2$ in the normalized real Hilbert–Schmidt metric. Use $SU(n)$ in the defining representation for the star and winding tests. Keep the entire gauge-projected transfer with time last, reflection conjugating readings and reversing time links. Its physical generator is $-a^{-1}\log(T/\lambda_0)$ off the vacuum. Stochastic gradients use the sum over links, with $\operatorname{Ent}(f^2)\le2\mathcal E(f)/\alpha$. There is no division by volume or $\beta$ in $\mathcal E$.

* [Eriksson, 13 December, v1](https://airr.science/papers/ARR-2026-1EK8XY3VEJ9J78K0/versions/v1/), PDF SHA-256 `a86e819be0ad334b4e3cd7141316a80608124350f7a0d881e1c25d951e0d188d`, (2)–(4), (10)–(14), Proposition 3.1, §4.3 and Lemma 5.1 already give the center geometry, the cube expression, shift and stochastic bounds on the indicated divisible sides. His $\beta_F=\beta/n$ and his metric is $n$ times ours. At identical test class our rates would be $n\lambda_1$ and $2n\rho_{\rm LSI}$ in his notation. An upper bound on the unrestricted infimum alone would fail to bound the invariant infimum from above. The explicit test is invariant. [Greensite and Olejník](https://arxiv.org/pdf/hep-lat/0209138#page=1) explain the earlier Bachas–Dashen stability argument for thin center vortices. Local stability alone gives no volume-uniform Rayleigh estimate.
* [2602.0041v2](https://www.ai.vixra.org/pdf/2602.0041v2.pdf), (1)–(2), Theorem 1.1 and §6.4, uses $-2\operatorname{tr}$, $\beta=2n/g^2$ and asserts joint uniformity for $\beta\ge\beta_0$ and all sides. The extra divisibility in Theorem 2.1 is absent from 1.1. [The December replacement, Table 1](https://airr.science/papers/ARR-2026-3TG8KQ8WTF9M4SP7/versions/v2/) retracts both claims. [2602.0089v1, §1.3](https://www.ai.vixra.org/pdf/2602.0089v1.pdf) uses $\beta=n/g_0^2$ in these units. Its fixed-coupling question survives. The respective PDF hash prefixes are `0ec6b80c06bb`, `56029be75e18`, `d336cdd9ca8a`.
* I checked the [November source](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) at the linked Git pin, in particular `YangMills/{WilsonLattice,FreeFields,LatticeFields}.lean` and `YM/{Gauge/Colors,Lattice/Scale,RG/History}.lean`. The color frame has $-\operatorname{ReTr}(E_iE_j)=n\delta_{ij}$. Since the Killing form is $2n\operatorname{ReTr}(XY)$, summing $\|[E_i,E_j]\|^2$ over $j$ gives $2n^2$ for each $i$. The running coefficient is **twice** the public one-loop coefficient, $11n^2/(12\pi^2)$. Thus $\beta_{NpN}/\log D_N$ tends to this number uniformly in $p$. Take $a=\ell_0/D_N$ and side $P_pD_N$ sites, mesh limit first at fixed $p$, then the selected period limit. $4\mid P_p$ and $D_N$ is odd. Eight-divisibility does not follow from those two facts.

## 2. Mixed marks and the pressure ratio, (1)–(2)

**Pass.** For inhomogeneous coefficients $b$, set $Z_s(b)=\int\exp(-\sum b_p s_p)$ against product Haar. The left side of (1) is exactly $Z_s(b')/Z_s(b)$ with $b_p=\beta$ and $b'_p=\beta(1-u1_F(p))$. If $Z_{\rm tr}$ uses just $\sum b_p\operatorname{ReTr}U_p/n$ in the exponent, the same ratio is
\[
 e^{u\beta|F|} Z_{\rm tr}(b')/Z_{\rm tr}(b).
\]
Omitting that scalar would lose the estimate. There is no single-plaquette normalization, subtraction of a vacuum pressure, or replacement of the periodic trace by its leading eigenvalue.

In a chosen transfer direction, the Gaussian on the real matrix space of dimension $D=2n^2$ has Fourier law $N(0,\beta I_D)$ in orthonormal coordinates. Decreasing $\beta$ multiplies its density by at most $c=(1-u)^{-D/2}$. Test against the squared Fourier transform of a measure on the matrix group. This proves the positive operator comparison even though the pointwise kernel increases. Tensor over the spatial links and restrict to the common invariant subspace. The projection commutes because each endpoint action rotates the same pair of matrices isometrically. Thus $0\le H_j\le c^{t_j}H$.

Write $B_j=M_j H_j M_{j+1}$. The two factors of $H_j^{1/2}$ are in Schatten $2q$ since $q\ge2$ and $H_j$ is Hilbert–Schmidt. Positive compact eigenvalue comparison **after** sandwiching by $M_i$ gives
\[
 \|M_iH_j^{1/2}\|_{2q}^{2q}
 \le c^{qt_j}\operatorname{Tr}[(M_i H M_i)^q]=c^{qt_j} Z_i .
\]
The adjoint has the same norm. Hölder twice gives $|\operatorname{Tr}\prod B_j|\le c^{\sum t_j}\prod Z_j^{1/q}$. This avoids ordering powers as operators or requiring different steps to commute. Each spatial slice weight occurs in two halves. In $Z_j$ the $s_j$ spatial marks are copied to *every* slice and the temporal ones are gone. The set of directions used by marks has strictly decreased if the transfer direction was used. Induction costs $c^{qs_j}$ in $Z_j/Z_s(b)$ and the outer power cancels $q$. This covers odd sides and $q=2$ with distinct forward steps. The same proof allows distinct tilts per mark.

The $u=1/2$ tail follows from $s_p=\|I-U_p\|^2/2$. Compare [Eriksson, 9 December, v2, Theorem 3.2(b)](https://airr.science/papers/ARR-2026-1KD8YWD6KE8SKTHQ/versions/v2/) (`494c999d0ed2`), which uses a single orientation on even cubes and unnormalized chord $\sqrt n\|I-U_p\|$. Its logarithmic cost and geometry are different. Neither proof permits arbitrary frozen boundaries.

## 3. The star, the four cubes and the threshold

**Pass for (3) and (3a).** Write $a_*=2\pi/n$, $b_*=\pi/(n-2)$, $r=\pi-b_*$ and $\delta=r-a_*$. The shell $B$ is nonempty since $a_*<r$. The angular sum is locally constant in $2\pi\mathbb Z$ away from the cut. At maximum angle $t$ the remaining mean $b=(2\pi-t)/(n-1)$ satisfies $t+b\le\pi$. The cosine minus its tangent at $b$ rises to zero then decreases on $[-r,t]$. Thus $\cos t+(n-1)\cos b$ bounds the sum, with derivative $\sin b-\sin t<0$ in the open range. Equality at the top forces $U=z$. If $-r$ occurs, the remaining sum exceeds $(n-1)b_*$ by $2r$ and the tangent at $b_*$ subtracts an extra $2r\sin b_*$. Both boundaries pay at least $m_n$ in unnormalized trace.

For a fixed negative deviation $x\le a_*-g$, maximize the remaining cosines on the closed angle polytope. A boundary already pays $m_n$. At an interior maximum, common sine must be positive because the remaining angle sum is positive and all angles are inside $(-\pi,\pi)$. Unequal solutions have two supplementary values. Two large ones can be split, increasing the sum to second order. With just one large one, its variation by $h$ and the others by $-h/(n-2)$ has second derivative $|\cos\theta_{\rm large}|(1-1/(n-2))>0$. Hence the remaining angles are equal. The resulting sum increases for $-r\le x\le a_*$, since its derivative is $\sin((2\pi-x)/(n-1))-\sin x$. At $x=a_*-g$ the deficit minus $d_+(g)$ is $2\sin a_*[(n-1)\sin(g/(n-1))-\sin g]\ge0$. Positive deviation uses the maximum-angle bound. Wrapping can only decrease an absolute angle difference. This proves the claimed partner cost.

The maximum sphere angle over unit vectors equals $\gamma$ by minimizing $\operatorname{Re}\langle v,Uv\rangle$. This proves the product triangle inequality, and $\gamma(U^{-1}V)\le\sqrt n\,d_G(U,V)$ follows by bounding the length of each vector path. A boundary face therefore forces $\gamma(z^{-1}U)\ge\delta-O_n(\beta^{-1})$. I freely reduced the six based paths in the source's (21) to the empty word. The central multipliers on the first and fifth cancel. Each cube has one partner, and its other four angles must supply at least $(\delta-g-O_n(\beta^{-1}))_+$. Reduce to that sum, then average in two pairs and once more. Each use of the two-angle cosine bound has pair sum at most $\pi$. Each nonstar face pays at least $1-\cos\gamma$ in trace units. This gives exactly the **lower bound** $J_n$ per cube up to $O_n(\beta^{-1})$. Simultaneous attainability is unnecessary.

For exit plane $12$ and link along $1$, each extension $\sigma e_j$, $j=3,4$, contributes a partner in $1j$, the opposite $12$ face shifted by $\sigma e_j$, a $1j$ face shifted along $2$ and two $2j$ faces at successive $1$ coordinates. The only possible repeats of extra faces are the two opposite $12$ faces for a given $j$ of period two. Counting by base and unordered plane gives $22-1_{L_3=2}-1_{L_4=2}$ distinct total marks when all periods are at least two. I also checked all $3^4$ choices from $\{2,3,4\}$. Thus (3) needs only two, and (3a) is safe for all sides at least three.

On the gradient collar use (1) at $u=1-1/\beta$ and sum over the six possible exits. Six or 22 marks cost $\beta^{3D}$ or $\beta^{11D}$, respectively, and the Lipschitz square costs $\beta^2$. The $O_n(\beta^{-1})$ loss in price costs a bounded factor. For the denominator, on the small ball event $A$ of probability at least $1/2$, opposite center shifts have equal integrated mass by complex conjugation. Convexity of the exponential and the shift identity give $\mu(zA)\ge e^{-6\beta s(z)}\mu(A)$. Independent copies with the two orders give $\operatorname{Var} f\ge\mu(A)\mu(zA)$. The common exponential cancels. Group smoothing at each finite $\beta$ and gauge averaging approximate the invariant Sobolev test. The sole dynamical conclusion is an upper bound on the gradient gap and hence on its LSI rate.

**Exact arithmetic check.** I used rational operations with $3.1415926<\pi<3.1415927$, obtained from $16\arctan(1/5)-4\arctan(1/239)$ by alternating sums through indices $9,10$ and $2,3$ starting at zero. For $\cos$ retain through degrees $10$ below and $8$ above, and for the upper $\sin$ through degree $9$. Substitution gives $m_{10}>.69913$, $m_9<.588$, $\cos(\pi/5)>.809$, $\sin(\pi/5)<.588$. The derivative of $m_n$ is positive by monotonicity of $\cos x+x\sin x$ on $[0,\pi/2]$. Also $\delta_{10}=27\pi/40>2.12$ and $\delta_n$ increases.

With $h=13/10$, the two lower bounds on $d_+(g)/g^2$ in the draft reduce, for $n=10,11$ and $n\ge12$ respectively, to $506436469/1944000000$ and $316423/1200000$ (use $\sqrt3/2>.866$). Both exceed $.26$. The sign of the odd term follows from $\sin g-(n-1)\sin(g/(n-1))\ge-g^3/6$. The coefficient $1/8-\pi^2/1536>.118$ then gives
\[
 J_n\ge\min\{.26h^2,2154503/5906250\}>.364,\qquad
 11n(m_n+4J_n)>237.05>24\pi^2 .
\]
The last comparison needs more precision than $\pi<22/7$. Conversely for $5\le n\le9$ take $g=1/2<\delta_5$ and $\delta\le40\pi/63<2$. Since $d_+(0)=d_+'(0)=0$ and $d_+''\le5/4$, $J_n\le5/32+9/32=7/16$. Hence $11n(m_n+4J_n)\le99(.588+7/4)<24\pi^2$. This locates the threshold of **this exponent**. It gives no matching lower bound on the gap at smaller ranks.

## 4. Winding tests and the transfer, (4)

**Pass.** I checked the needed second moment separately using the [strip audit, (E)](wilson-strip-audit.md#exponential-approach-to-haar-and-its-sharp-scale). Take the long axis as transfer time of length $L$. Let $T$ be the scalar transfer and $T_c$ its matrix-valued version with temporal transport $X\mapsto u_i X u_j^{-1}$ at the short edge. Both are positive semidefinite by projection onto invariants in the respective representations, using the same scalar ungauged Gaussian kernel. The map $J$ multiplying a scalar by that edge matrix is isometric in normalized real matrix norm. For $0\le j\le L$ the normalized mean real trace of a $1\times j$ rectangle is
\[
 W_j=\frac{\operatorname{Tr}(J^*T_c^j J T^{L-j})}{\operatorname{Tr}(T^L)} .
\]
The two spectral bases express this as a nonnegative sum of $s^jt^{L-j}$ times fixed weights, with $0^0=1$. Each sequence is convex even for zero eigenvalues. Thus $1-W_L\le L(1-W_1)$, with $W_0=1$. Differentiating (1) from the right at zero gives $1-W_1\le D/(2\beta)$. This recovers the full winding strip cost $D L/\beta$ in mean squared chord, with the closing transports present and any auxiliary period $q\ge2$.

Parallel transport both windings along the same route when comparing bases. Moving $A$ a full period along $B$ yields a conjugate by $B$ and costs at most $\sqrt{D L^3/\beta}$ in $L^2$. With the complex inner product $\operatorname{Tr}(X^*Y)/n$, a commuting pair gives a Gram matrix of $I,A,\ldots,A^{n-1},B$ with trace $n+1$ and rank at most $n$. Its squared Hilbert–Schmidt norm is at least $(n+1)^2/n$. Each tested trace appears at most $2n$ times off diagonal including conjugates, so the sum of squared trace moduli is at least $(n+1)/(2n^2)$. Compactness gives half this bound below some strictly positive commutator threshold. Markov and $\beta\ge C_n L^3$ give a positive expected sum. The first winding seam centers $A^j$, the second centers every $A^{-j}B$, also when $n=2$.

On the four-cube every base is $O(L)$ steps away and traces of fixed words are Lipschitz. Increasing $C_n$ preserves a positive total variance after averaging, which implies a uniform lower bound for one real component. Each link is used at most $n L$ times in any one such average. A unit derivative of a single occurrence has modulus at most one by normalized trace Cauchy–Schwarz. Summing the squared averaged derivatives costs at most $4n^2/L^2$.

For the physical transfer use the **unaveraged** family on one slice. Take $q\to\infty$ at fixed spatial side and fixed $\beta$. The Hilbert–Schmidt kernel is strictly positive pointwise and has simple leading eigenvalue. The squared eigenvalue ratios are summable, so normalized powers converge to the vacuum projection in trace norm. The finite family passes simultaneously, with a positive variance sum and mean squared one-step differences $O_n(L/\beta)$. Choose the real component after this limit. The vacuum is center invariant by simplicity and positivity. Hence $H\Omega$ is orthogonal to it and the next transfer ratio is at least $1-C_n L/\beta$. Taking the negative log gives (4) in lattice units. Winding sectors are essential to this test. The regime $\beta\gtrsim L^3$ misses the matched cubes and gives no upper bound on the local continuum mass.

## 5. Loss of the slow star at a fixed stop

**New argument for independent review.** Here $n\ge5$, $N>k$, $k$ is fixed, $\beta=\beta_{NpN}$ and $V=V_k$ is the **entire** random output from the [matched history](coarse-information.md#1-law-and-order-of-quantifiers). All estimates preceding the many-star limit are uniform in the parent period and cutoff on the stated large-$\beta$ tails, with constants allowed to depend on $n,k$ and the run. Let $K_U(v)$ be the Haar density of $V$ given the parent $U$, and $R_e U$ multiply one positive parent link by $z$. Define
\[
 B_e=\{U_p\in B\text{ on all six faces oriented along }e\},\quad
 S_e=\sum_{p\ni e}s(U_p),\quad A=6s(z),\quad w=e^{-\beta A}.
\]
Let $f_e$ be the draft's star test. Then $0\le f_e\le1_{B_e}$ and $\operatorname{Var}(f_e)\ge w/4$. Mere rarity of $B_e$ would not prevent a noiseless coarse bit from identifying it perfectly.

**One-link changes at the input.** For a finite $C_k$ independent of the number of retained links,
\[
                       K_{R_e U}(v)\le e^{C_k}K_U(v).                 \tag{A}
\]
To see this, call a level-$k$ site near if its periodic max distance in reference units to either endpoint of $e$ is at most $30(J_k+5)/D_k$, where $J_k$ is the calendar index. Call a retained link near if either endpoint is near. There are at most $h_k=16(2\lceil30(J_k+5)\rceil+3)^4$ such links, including possible wrapping. The **joint** marginal on all other links is identical at $U$ and $R_eU$. Indeed a bounded test of that marginal uses sites outside the near set. At each backward step enlarge separately around every such site and take the union. The radius obeys
\[
 r_k=0,\qquad r_{i+1}=b_i r_i+10(J_{i+1}+3)b_i,\qquad b_i=D_{i+1}/D_i.
\]
The physical radius is bounded by $30(J_k+5)/D_k$ since $b_i\ge3$ and $J_{i+1}\le J_i+1$. Hence the final union misses the changed link. This uses the locality of **integrated** tests, including the selector masses. In the November pin see [KernelLocal, back_local](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Push/GRID_APPROXIMATION/KernelLocal.lean#L116-L138), [Geometry, scales_budget](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Push/GRID_APPROXIMATION/Geometry.lean#L96-L151), and the step order in `Iterate.lean:21–36`. There is no assertion that distant observations are independent under the parent law.

Conditional on those distant outputs and the parent, the near density is a mixture of products of the [final noises](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean#L31-L73). Conditioning changes the mixing law of predictions, including shared tags. Every product of $h\le h_k$ densities lies between $Z_{\rm noise}^{-h}e^{-2\kappa\beta_{Np,k+1}h}$ and $Z_{\rm noise}^{-h}$. The same bounds apply to both mixtures, with exactly the same normalizer. This proves (A) with $C_k=4\kappa\widehat\beta_{k+1}h_k$ by the history band. Almost-everywhere density comparisons suffice.

**Changing variables at the center.** There is a fixed $\eta\in(0,1)$ such that
\[
 s(Y)-s(z)\ge\eta s(z^{-1}Y)\qquad (Y\in\overline B).
\]
Indeed $z$ is the unique minimum by §3, and for traceless skew-Hermitian $X$ the ratio at $Y=z e^X$ tends uniformly to $\cos a_*>0$ as $X\to0$, by the quadratic expansion. Use compactness off a ball. Thus on $R_e U\in B_e$,
\[
                 S_e(R_e U)-S_e(U)\ge A-(1-\eta) S_e(U).
\]
Choose $1<t\le2$ with $t(1-\eta)<1$. For $X_e(v)=\Pr(B_e\mid V=v)$, substitute $R_eU$ in the Bayes numerator. Only the six faces change. Using (A) and **the same** Bayes denominator gives
\[
 X_e(V)\le e^{C_k}w\,\mathbb E[e^{\beta(1-\eta)S_e(U)}\mid V],\qquad
 \|X_e\|_t\le e^{C_k}w\,[1-t(1-\eta)]^{-3D/t}.                    \tag{B}
\]
The last step is conditional Jensen and the **unconditional** tilt (1). For two stars with disjoint face sets one can shift both links. The action differences add, (A) costs twice, and (1) applies to twelve marks. Consequently $\|\Pr(B_e\cap B_d\mid V)\|_t\le C_{n,k}w^2$ in this case.

In particular $\mu(B_e)\asymp_n w$ (for the upper bound drop the observation and do the same substitution). Since $X_e\le1$,
\[
 \sup_{\operatorname{Var}G(V)>0}|\operatorname{Corr}(f_e,G(V))|^2
 =\frac{\operatorname{Var}\mathbb E[f_e\mid V]}{\operatorname{Var} f_e}
 \le 4\|X_e\|_t^t/w\le C_{n,k} w^{t-1}.                          \tag{C}
\]
This is a bound against all square-integrable readouts, even ones depending on the full period and changing with $N$. Independently, the local star **built anew** on $V$ depends on at most 19 links and obeys (5), even if its cutoff width shrinks with $N$.

**All translations and positive directions.** On the matched cubes let $M=4(P_pD_N)^4$ and $F=\sum_e c_e f_e$ with arbitrary real coefficients. At fixed $p$,
\[
 w=D_N^{-\xi_n+o(1)},\qquad
 \xi_n=11\left(\frac{\sin(\pi/n)}{\pi/n}\right)^2
 \ge44/\pi^2>4,\qquad Mw\to0.
\]
There are at most 18 other stars sharing a face with a given one. Each overlapping pair has at least seven distinct faces in the union, even if some orientations conflict. By (1) its intersection probability is at most $C_n\beta^{6D} e^{-7\beta s(z)}=o(w)$. For disjoint pairs (B) gives $O_{n,k}(w^2)$. The centered covariance matrix therefore has absolute off-diagonal row sum $o(w)+O_{n,k}(Mw^2)$, while its diagonal is at least $w/4$. Eventually
\[
 \operatorname{Var}F\ge(w/8)\sum_e c_e^2,\qquad
 \|\mathbb E[F^2\mid V]\|_t\le C_{n,k}w(1+Mw)\sum_e c_e^2.         \tag{D}
\]
The latter follows by expanding, bounding the conditional terms in $L^t$ by (B) for the diagonal and overlapping pairs and by its two-link version otherwise, and using $2|c_ec_d|\le c_e^2+c_d^2$. Each derivative sees at most 19 tests. Thus the entire span also satisfies the upper Rayleigh estimate (3a) up to fixed factors on this tail.

Let $H=\bigcup B_e$. Conditional Cauchy–Schwarz gives $|\mathbb E[F\mid V]|^2\le\mathbb E[F^2\mid V]\Pr(H\mid V)$. By Hölder and $\Pr(H)\le C_n Mw$ the ratio in (C) for any nonzero $F$ is bounded by $C_{n,k}(1+Mw)(Mw)^{1-1/t}$, which vanishes in the specified order. There is an entropy version too. The tilted input density $F^2/\mu(F^2)$ has relative entropy at least $\log(1/\Pr(H))$ by its support. By (D) the output density $\mathbb E[F^2\mid V]/\mu(F^2)$ has bounded $L^t$ norm, hence relative entropy at most $t/(t-1)$ times the log of that norm. This does not give a period-uniform claim about arbitrary growth of $M$ relative to the mesh.

**Limit of the conclusion.** Vanishing relative projection rules out preservation of these normalized slow directions. It gives no lower bound on the Rayleigh quotient after rescaling an arbitrarily small posterior, no intertwining of the two diffusions, and no information about all possible collective bottlenecks. The ratio argument uses $N>k$, fixed final noise and a genuine strict well. It need not survive $k\to\infty$ jointly with $N$.

## 6. Local versus global entropy, (5)

**Pass.** On a bare $h$-link block the action oscillation is at most $12\beta h$. With a genuine last step the log-density oscillation is at most $2\kappa\beta_{Np,k+1}h$ by the same product bounds as above. Integrating out any chosen subset of exterior links preserves the ratio comparison at identical remaining exterior arguments. Normalizing the block conditional cancels from its oscillation. For density $r$ relative to product Haar, the variational formula
\[
 \operatorname{Ent}_r(g)=\inf_{b>0}\int [g\log(g/b)-g+b]\,r\,d{\rm Haar}
\]
costs at most $\sup r$ in entropy and at most $1/\inf r$ in converting Haar energy. This gives exactly one oscillation factor in (5). The Ricci lower bounds are $n/4$ for $-2\operatorname{tr}$ and $n^2/2$ for the normalized metric. Tensorization starts with the full Haar class, so pinning need not preserve gauge symmetry. For $N=k$ use the bare estimate and the history band. Approximate tensorization as proposed would suffice, but (5) alone has a cost exponential in $h$.

An ordered mixture can hide a phase bit behind bounded positive conditional densities. An independent gapless sector can be invisible to every one of the tested readings. Thus these obstructions neither supply the missing global entropy control nor imply gaplessness of the reconstructed Hamiltonian. A genuine link-resampling move can also jump from the star well across the collar. The fixed-$\beta$ four-dimensional question is distinct from the [two-dimensional result of Piazza and Shen](https://arxiv.org/abs/2610.35286) and from the [strong-coupling estimate of Shen, Zhu and Zhu, Corollary 4.4](https://arxiv.org/pdf/2204.12737#page=19).

**Source boundary.** [Eriksson, residual-derivative v2, Theorem 5.2](https://airr.science/papers/ARR-2026-1M72VBGYEF9TX8KW/versions/v2/) (PDF hash prefix `8c309fcb63ef`) leaves the variance in the denominator of its single Polyakov-loop test. The two-winding argument supplies a different family in a restricted regime. AIRR versions cited here are author preprints under CC BY 4.0. The November Lean pin is Apache 2.0 with notices. Other PDFs are linked only, with no redistribution rights assumed. I did not audit every historical import in §§2–3 of the draft or the claimed external computer verifications. The posterior and span arguments above require independent challenge before ledger promotion.
