# Information between Wilson slabs and a pressure test for the physical gap

**Independent research review, 16 December 2026.** I received the conjecture before seeing a proof, on the shared tree at `b2d500e085478ba664ccc747089cd4f99f795f35`. These are analytic arguments for separate scrutiny. I have not checked the entire continuum construction or formalized the arguments.

**Verdict.** The trace controls the information between complete time halves. The proposed extensive lower bound for *full-exterior* residuals does **not** follow from this, even with a strictly positive reversible transfer, spatial translation symmetry, disjoint single-site probes and a complete infinite past. Section 2 gives a counterexample to that general implication. I have neither proved nor disproved the extra assertion specific to the four-dimensional Wilson plaquette action. A direct replacement works on the actual Wilson law with a universal constant, by revealing the past probes in order. It suffices for the pressure-to-gap application under a qualitative tail hypothesis. Two improvements are important.

* The argument works **directly on the periodic parent cube**, so no identification with a Perron cylinder after changing the order of limits is needed.
* One may instead test a vanishing right derivative at zero of a two-copy overlap pressure on a single slab. There is no required modulus, no conditioning on infinitely many exterior links, and no need to know the limiting pressure away from zero. A finite list of spatial cells and a binary channel give the comparison at each regulator.

Neither the assumed exponential thermal pressure upper bound nor the additional observability condition is established here for the tuned theory.

## 1. Normalization and the single information budget

Use the [Wilson conventions](../proofs/window.md#1-regulated-question-and-units) for each admitted compact simple group in its fixed faithful unitary embedding of dimension \(d\), with probability Haar, one oriented representative per plaquette and price \(\beta(1-\operatorname{ReTr}U/d)\). The transverse torus is spatial. Use the full gauge-invariant transfer space, including all allowed flux sectors. Split the spatial weights equally, integrate the temporal threads, and write \(A=T/\lambda_0\), where \(\psi>0\) is the unit Perron vector. Keep the eigenvalue one in
\[
             X(k)=\log\operatorname{Tr} A^k,\qquad k\ge2.
\]
The kernel on Haar slice space is symmetric, continuous and strictly positive. The operator is positive semidefinite by the character expansion or the Gaussian kernel representation followed by commuting gauge projection. Its Hilbert–Schmidt powers have the ordinary cyclic integral as trace after restoring \(\lambda_0^k\). See the [seam audit](thermal-wilson-audit.md#1-the-trace-and-the-seam) and [purity argument](../proofs/purity.md#1-scope-and-prior-work). No quotient-volume factor occurs. Throughout, time reflection reverses time links and conjugates complex probes. Logs are natural.

On the vacuum cylinder let \(P=\psi^{-1}A\psi\) act on \(L^2(\pi)\), \(d\pi=\psi^2\,dU\). Write \(B\) for the past through slice 0 and \(D\) for the future starting at slice \(q\ge1\), retaining the threads internal to each half. Conditional on the slices, threads on different steps can be sampled independently. For \(u(B)\) real let \(u^*(D)\) be the corresponding reflected test. With \(v_u=E[u\mid U_0]\),
\[
 C_u(q)=E[u u^*]=\langle v_u,P^q v_u\rangle_\pi.
\]
In Haar normalization the two vectors are \(\psi v_u\). The density of \((B,D)\) against its product marginals is \(k_q(U_0,U_q)\), the kernel of \(P^q\) relative to \(\pi\). Its squared integral is \(\operatorname{Tr} A^{2q}\) by unitary conjugacy. Thus
\[
 I(B;D)=I(U_0;U_q)=E_{\rm joint}\log k_q
                \le \log E_{\rm joint} k_q=X(2q).                    \tag{1}
\]
This is the usual order-one versus order-two Rényi comparison. It uses the product of the actual marginals. All these spaces are standard Borel, including the countable path spaces.

## 2. The full-exterior objection

Write \(B=(W,B_1,\ldots,B_N)\) where \(W\) includes all unselected past coordinates. Assign shared boundary links once. Let \(g_i=f_i-E[f_i\mid W,B_{-i}]\), \(|f_i|\le1\). Conditioning on \(W,B_{-i}\), the covariance of \(f_i\) with \(g_i^*(D)\) has averaged value \(C_{g_i}(q)\). Conditional Pinsker and Jensen give
\[
             C_{g_i}(q)^2\le8 I(B_i;D\mid W,B_{-i}).
\]
Indeed the bounded product has absolute value at most two, and the \(L^1\) distance between probabilities is at most \(\sqrt{2D_{\rm KL}}\). The right sides cannot simply be added and charged to (1). For finite alphabets their sum before multiplying by eight is
\[
 I(B_{1:N};D\mid W)+
 {\rm DTC}(B_{1:N}\mid W,D)-{\rm DTC}(B_{1:N}\mid W),                \tag{2}
\]
by subtracting entropies. Here \({\rm DTC}(B\mid W)=H(B\mid W)-\sum_i H(B_i\mid W,B_{-i})\). The correction can be positive and extensive. Do not subtract infinite entropies on path space. Alternatively, \(g_i\) has zero mean given earlier reveals, but may not be measurable when cell \(i\) is revealed.

**Counterexample for the general transfer claim.** Use an odd number \(N\) of spins on a periodic lattice, \(S=\sum_j x_j\), \(h=\operatorname{sign}S\), and \(\pi\) the equal mixture of the uniform law on \(|S|=1\) and the uniform law on all configurations. Set
\[
     P(x,dy)=[1+\rho h(x)h(y)]\,\pi(dy),\qquad \rho=1/2 .
\]
This is strictly positive, permutation invariant, reversible and positive semidefinite with nonzero eigenvalues \(1,\rho\). Its symmetric transfer on uniform counting probability is obtained by multiplying the bracket by the two square roots of the stationary density. Take \(q=1\), \(f_i=x_i(0)\), and omit the entire past column of spin \(i\) from the conditioning. On \(S_{-i}(0)=0\) one has \(h=x_i\). The two current completions have equal stationary weight, and even given the preceding *whole* state the conditional mean of \(x_i(0)\) on this exterior is \(\rho h(x(-1))\). Averaging over the unobserved history keeps its magnitude at most \(\rho\). Off the tie, \(h\) is determined by the exterior. Therefore
\[
 E[g_i h]\ge(1-\rho^2)\Pr(S_{-i}=0)\ge(1-\rho^2)(N+1)/(4N),
 \qquad C_{g_i}(1)=\rho(E[g_i h])^2 .
\]
Every cell has a fixed positive signal, while \(X(2)=\log(1+\rho^2)\). If strict operator positivity is wanted replace \(P\) by \((1-2^{-N})P+2^{-N}1_{\rm op}\). The former branch still supplies its weight times the variance lower bound by further conditioning on the branch and preceding state. The \(2^N-2\) extra eigenvalues add at most \(2^{-N}\) to the sum of squared eigenvalues.

**Scope and reopening.** The spin law has a nonlocal slice interaction. It is not a counterexample for the Wilson action. One sufficient Wilson-specific input would be conditional independence of the selected columns given \(W\), with \(f_i\) measured in \((W,B_i)\). Then the ordered proof below gives exactly the proposed constant \(1/8\). More generally a uniform bound of the sum of conditional informations in (2) by \(K I(B;D)\) suffices with \(1/(8K)\). Locality of the plaquette density does not directly give either input. Integrating the future in the Perron cylinder leaves a terminal factor \(\psi(U_0)\) in addition to the local half-weights. Conditioning instead on *all* of \(U_0\) makes any resulting past innovation orthogonal to every future test. Even a conditionally independent repaint strictly inside the past has this problem.

**Why specify support.** If the probe may wind around the torus while only the omitted columns are disjoint, there is a genuine lower-dimensional Wilson example. In two dimensions on a spatial circle of \(N\) links take fundamental \(SU(2)\), and \(f=\tfrac12\operatorname{Tr}\) of the whole spatial holonomy. Flipping the center on one cut at every time preserves the law, fixes the exterior of that column and reverses \(f\). All \(N\) translates of \(g=f\) coincide. Gauge-invariant slice functions are class functions of the holonomy with Haar law. The spatial weights are absent and the characters of highest weight \(n\ge0\) have normalized eigenvalues \(b_n^N\), \(b_n=I_{n+1}(\beta)/I_1(\beta)\), where \(I_j\) are the Fourier coefficients of \(e^{\beta\cos\theta}\). Indeed link convolution acts by the character integral divided by \(n+1\), and the class integral is proportional to \(I_n-I_{n+2}=2(n+1)I_{n+1}/\beta\) by integration by parts. The \(I_j\) are log concave in integer \(j\). They are the convolution of \(a_j=(\beta/2)^j/j!\) for \(j\ge0\) (zero otherwise) with its reversal. Each Toeplitz matrix has nonnegative order-two minors by decreasing ratios, preserved by multiplication by the two-row Cauchy–Binet formula and passage from finite sums. Thus \(b_n\le b_1^n\). Choose \(\beta\) with \(b_1^N=1/2\) by continuity from the Haar to the identity limit. Now \(X(2)\le\log(4/3)\) and \(C_f(1)=1/8\). This control uses both a different dimension and a winding observable. It does not answer the four-dimensional cell-local conjecture.

## 3. Exact ordered replacement

Choose any sequence of observations \(Z_i\) of the past, with optional independent randomization, and any initially revealed data \(W\) from the past. Set \(\mathcal F_i=\sigma(W,Z_1,\ldots,Z_i)\). Let \(f_i\in[-1,1]\) be \(\mathcal F_i\)-measurable, \(p_i=E[f_i\mid\mathcal F_{i-1}]\), \(r_i=f_i-p_i\). For arbitrary future tests \(|b_i|\le B_0\), conditional Pinsker applied to \(f_i b_i\) gives
\[
 \sum_i |E[r_i b_i]|^2
 \le 2B_0^2\sum_i I(Z_i;D\mid\mathcal F_{i-1})
 \le 2B_0^2 I(B;D).                                                  \tag{3}
\]
The last step uses the chain rule and data processing. Future randomization is independent as well. The predictor must use the marginal law on the past. In particular, with \(b_i=r_i^*\) and \(B_0=2\),
\[
 X(2q)\ge \tfrac18\sum_i C_{r_i}(q)^2
             \ge \tfrac N8\left(N^{-1}\sum_i C_{r_i}(q)\right)^2.     \tag{4}
\]
The \(r_i\) need not be translates. A finite sequence of *scalar* \(Z_i=f_i\) and trivial \(W\) suffice. For disjoint cells containing the translated supports, \(\|p_i\|_2\le\|E[f_i\mid\text{past outside cell }i]\|_2\), by nested projections. This observation transfers the intended qualitative small-tail hypothesis to (4) without the conjecture. For finite tables one may quantize first, or use the exact one-bit construction in §6.

## 4. An information budget on the periodic Wilson law itself

This step avoids a phase or limit-order assumption. Work with the original time period \(M\) in sites. Take two observed slabs of \(h\) steps each, including their end slices and internal threads. Let their complementary gaps have lengths \(q,q'\) with \(q'\in\{q,q+1\}\), \(2h+q+q'=M\), \(h\ge q\ge1\). For a prescribed \(q\) these choices are possible once \(M\ge4q+1\). Use the reflection across the middle of the first gap. Then the actual slab law obeys
\[
 I(B;D)\le X(2q)+X(2q')+X(2h)-2X(M)\le 3X(2q).                     \tag{5}
\]

**Proof.** All kernels in this paragraph are relative to Haar. Write \(K_j=A^j\) for their kernels, and define
\[
 \rho_j(x)=\left(\int K_j(x,y)^2\,dy\right)^{1/2},\qquad
 L_j(x,y)=\frac{K_j(x,y)^2}{\rho_j(x)\rho_j(y)} .
\]
Thus \(\|\rho_j\|_2^2=e^{X(2j)}\) and \(\|L_j\|_{2\to2}\le1\). In fact \(L_j\rho_j=\rho_j\), and division by \(\rho_j\) conjugates \(L_j\) to a Markov operator reversible for the finite measure \(\rho_j^2 dx\). The square in \(L_j\) is pointwise. No lower bound on a kernel uniform in the regulator is used.

Orient the two slab paths oppositely, labelling their \(q\)-ends \(x,y\) and their \(q'\)-ends \(x',y'\). The product of their unnormalized internal path measures (each step divided by \(\lambda_0\)) has endpoint densities \(K_h(x,x')K_h(y,y')\). The true joint law \(J\) has the extra factor \(K_q(x,y)K_{q'}(x',y')e^{-X(M)}\). Use a product reference \(Q\) instead, multiplying each internal path by the two corresponding \(\rho\)'s and dividing each by
\[
             a=\langle\rho_q,A^h\rho_{q'}\rangle
                   \le e^{[X(2q)+X(2q')]/2}.
\]
The elementary product-reference identity and Jensen give
\[
 \begin{aligned}
 I(B;D)&\le D_{\rm KL}(J\Vert Q)\le\log\int(dJ/dQ)^2\,dQ,\\
 \int(dJ/dQ)^2\,dQ
   &=a^2 e^{-2X(M)}\operatorname{Tr}(A^h L_q A^h L_{q'})
     \le a^2 e^{-2X(M)}\|A^h\|_{\rm HS}^2 .
 \end{aligned}
\]
The last step uses Hilbert–Schmidt Cauchy–Schwarz and both contractions. This proves (5). Unobserved threads in the gaps have already been integrated. A direct supremum bound on \(K_q\) would generally lose the time doubling.

Consequently (3) holds with information budget \(3X(2q)\) on the parent torus. In (4) replace the left side by \(3X(2q)\) and each correlation by its periodic reflected value. The observation list may depend on the regulator. For the following interpolation take the *same* list, with fixed bounded physical time support in the first slab, for every tested separation. Its marginal and its predictors then do not depend on \(q\).

## 5. From the budget to the energy edge

Fix a physical reference unit before taking any limits, with \(\hbar=c=1\). Let \(a\) now denote lattice spacing, \(L\) the physical spatial period and \(V=L^3\). For a separation \(s>0\) use \(q_s\) steps with \(a q_s\to s\). Write \(\mathcal L^+\) for the iterated upper limit in the order of the actual witnesses. For the [November hierarchy](../proofs/window.md) this means mesh first at each prescribed period, then the selected periods. Use the actual \(\beta_{Np}\) of each parent throughout, also in the auxiliary \(2q_s\)-trace at its same transverse size. A different order, such as volume first at each cutoff, is allowed for the conditional argument **only if** the correlation and identification hypotheses hold on that order too. No uniform finite-volume exponential estimate is needed.

Suppose on an unbounded sequence \(s\) that
\[
      \mathcal L^+\left[V^{-1}X(2q_s)\right]
                               \le \exp[-2ms+o(s)],\qquad m>0 .       \tag{6}
\]
Equivalently the rate is \(m\) per unit of the *whole thermal time* \(2s\) in this bound. Stating a rate \(m\) instead per unit \(s\) would give only \(m/2\) below. A factor polynomial in time, including the conversion from pressure per spacetime volume, does not affect the conclusion. A lower limit suffices if one actually restricts to common witnessing subsequences for the other inputs or applies the argument along a subsequence realizing the bound at each fixed endpoint with a common limiting target.

Take the \(f_i\) to be translates of a real bounded, phase-centered probe. A backward time difference of a slab word, divided by a fixed cap, is convenient. It centers in every time-invariant phase. At each fixed choice of spacing, support and accuracy, suppose \(N/V\) is bounded below by a positive constant on the eventual tails. A regular grid of fixed physical spacing does this. Define \(\overline C_r(q)=N^{-1}\sum_i E[r_i r_i^*]\). Equations (4)–(6) give
\[
             \mathcal L^+\overline C_r(q_s)\le K e^{-ms+o(s)} .
\]
Here \(K\) may cost arbitrarily much as spacing or accuracy changes. Crucially it is fixed before \(s\to\infty\).

**Chord argument.** For any fixed observed slab width \(w\ge1\) in steps enclosing the probe, the periodic pairing for a real bounded observable \(u\) is
\[
  C_u(k)=e^{-X(M)}
    \sum_{\alpha,\delta}|U_{\alpha\delta}|^2
                   z_\delta^k z_\alpha^{M-2w-k},\qquad 0\le k\le M-2w ,
                                                                        \tag{7}
\]
where \(z_\alpha\) are the eigenvalues of \(A\), and \(U\) is its \(w\)-step insertion kernel with the same half-weights. It is Hilbert–Schmidt by domination by \(\|u\|_\infty K_w\). Formula (7) follows by reversing the inserted slab to take its adjoint. Coincident end slices at \(k=0\) give the ordinary joined-path pairing, with \(0^0=1\). Use strict margins for the physical insertions. On the cylinder use the spectral expansion of \(P^k\) instead. Thus \(\overline C_r\) is nonnegative and log convex by Hölder, including zero cases and the average over \(i\). Independent observation noises on the two slabs can be integrated first. Since \(\overline C_r(0)\le4\), for \(0<t<s\),
\[
       \overline C_r(q_t)\le
       4^{1-q_t/q_s}\overline C_r(q_s)^{q_t/q_s}.
\]
Take the ordered limits at fixed \(t,s\), then \(s\to\infty\) in (6). This gives \(\mathcal L^+\overline C_r(q_t)\le4 e^{-mt}\), independent of the density constant. On a nested time grid use exact multiples to avoid rounding. The same reasoning applies for fixed \(t\) and rounded endpoints with \(q_t/q_s\to t/s\).

**Transferring the bound.** Put \(D_N=N^{-1}\sum_i E[p_i^2]\), where \(N\) here counts cells. The positive reflected form, its triangle inequality on direct sums and ordinary Cauchy–Schwarz give
\[
     C_f(q_t)^{1/2}\le\overline C_r(q_t)^{1/2}
              +\overline C_p(q_t)^{1/2}\le\overline C_r(q_t)^{1/2}
              +D_N^{1/2}.                                             \tag{8}
\]
It suffices that \(\mathcal L^+ D_N\) can be made arbitrarily small by changing the grid, after the chord argument. Full spatial exterior \(L^2\) predictability tending to zero for the time difference is sufficient. Only earlier **scalar readings** matter here. Even vanishing of the averaged reflected predictor norm at each fixed positive \(t\) suffices in place of the \(L^2\) condition. No concentration rate or limit for the individual \(r_i\) is necessary.

For bounded substitutes of increasing cap, first fix a substitute and a grid, take the ordered limits, send the long chord endpoint to infinity, and then improve the grid or predictor accuracy. This yields a bound \(K_f e^{-mt}\) for the unnormalized substitute, where \(K_f\) may depend on its cap. To remove that dependence, apply a **second chord to the substitute itself**, with its own \(C_f(0)\) on the short end. After the same ordered limits send the second endpoint to infinity. The resulting upper bound is \((\mathcal L^+ C_f(0))e^{-mt}\). Only then send approximation error to zero at the fixed short and target separations. For complex probes apply the real argument to real and imaginary parts and add, since the reflected form on real readings is symmetric. The [bounded approximation audit](pressure-audit.md#obtaining-bounded-probes-on-the-published-run) explains the distinct, strictly separated word comparisons needed at those placements on the *periodic* run. Its estimates do not supply the predictor hypothesis. On a cylinder the corresponding convergence would be a separate input.

For clarity, the required limiting physical correlation of a word difference at backward shift \(b>0\) is
\[
 \int d\nu(\chi)\int e^{-tE}(1-e^{-bE})^2\,d\mu_{\chi,W}(E).
\]
A bound with rate \(m\) excludes each compact subinterval of \((0,m)\) by positivity. Continuity in phase of the integral against a continuous bump in \(e^{-\tau E}\) follows by uniform polynomial approximation using the separated heat moments including time zero. Full phase support then excludes the interval in every phase. The [ordered point-word lemma](../proofs/window.md#2-why-the-point-words-see-the-physical-space) gives the physical gap \(d\ge m\) under its coverage and reconstruction hypotheses, with nonempty excitation spectrum a separate obligation. If only the energy density is covered, the [stress argument](../proofs/stress.md) gives \(d\ge m/2\) under its additional charge and analytic hypotheses. A decoupled soft factor can be missed by an arbitrary subnet. The time difference removes a static phase label without imposing a unique thermodynamic limit.

## 6. A finite binary observation and a two-copy alternative

This gives a qualitative substitute for the exterior hypothesis at a **fixed** positive cell density. Take independent replicas \(B,\widetilde B\) of the past slab marginal. Define
\[
 \Phi_N(z)=N^{-1}\log E\exp\!\left(z\sum_{i=1}^N
                         f_i(B)f_i(\widetilde B)\right),\qquad z>0 .
\]
The copies are independent before tilting, and the \(f_i\) are the bounded time differences used in §5. A sufficient condition at each fixed approximation is
\[
               \liminf_{z\downarrow0}
                      \frac{\mathcal L^+\Phi_N(z)}z=0.                 \tag{9}
\]
For zero means, \(\Phi_N(0)=\Phi_N'(0)=0\) at every finite regulator. That statement by itself says nothing about (9). No second derivative estimate is required. In particular it suffices for every \(\epsilon>0\) that the event \(N^{-1}\sum_i f_i\widetilde f_i>\epsilon\) has probability at most \(e^{-c_\epsilon N}\) eventually, with any \(c_\epsilon>0\). Split the exponential moment over that event and its complement and take \(0<z<c_\epsilon\).

**Proof.** At fixed \(0<\gamma<1\), reveal signs \(Z_i\) independently conditional on \(B\), with means \(\gamma f_i(B)\). Generate a separate reflected set with independent coins on \(D\). Let \(a_i=E[f_i\mid Z_{<i}]\), \(R_i=Z_i-\gamma a_i\), and \(\widehat a_i(B)=E[a_i\mid B]\), integrating the observation coins. The product of the two residual readings, after integrating the coins, has reflected pairing
\[
                C_{R_i}(q)=\gamma^2 C_{f_i-\widehat a_i}(q).
\]
Apply (3) to the bounded input \(Z_i\) and output \(R_i^*\). The factor \(\gamma^{-2}\) on the averaged pairing of \(f_i-\widehat a_i\) disappears in the long chord for each fixed \(\gamma\), since \(|f_i-\widehat a_i|\le2\). These integrated functions use the same time slab for every separation.

Let \(Q_0\) be the uniform law of independent signs and \(Q\) the marginal law of all \(Z_i\). The chain rule and binary Pinsker give
\[
 \frac{\gamma^2}2\sum_i E[\widehat a_i^2]
 \le\frac{\gamma^2}2\sum_i E[a_i^2]\le D_{\rm KL}(Q\Vert Q_0)
 \le\log E_{Q_0}(dQ/dQ_0)^2
 =\log E\prod_i(1+\gamma^2 f_i\widetilde f_i)
 \le N\Phi_N(\gamma^2).                                              \tag{10}
\]
The equality follows by squaring \(E_B\prod_i(1+\gamma Z_i f_i(B))\) with an independent copy and integrating the fair signs. Thus (8) for the integrated predictors has error at most \(\sqrt{2\Phi_N(\gamma^2)/\gamma^2}\). Take the ordered limits and long chord first, then let \(\gamma\downarrow0\) along (9). This proves the full rate in §5. The weaker condition \( \liminf_{\gamma\downarrow0}\mathcal L^+[D_{\rm KL}(Q\Vert Q_0)/(N\gamma^2)]=0\) already suffices. Grids can also vary with \(\gamma\), provided the density is positive for each fixed choice. Every entry in (10) refers to finitely many bounded readings at finite cutoff. In the periodic case the two copies can be sampled as two complete independent parent tori.

There is another one-sided, finite-cell version of (8). For any choices of reveal order and earlier predictors, put \(J_N(t)=N^{-1}\sum_i E[p_i(B) f_i^*(D)]\) at separation \(q_t\). Then
\[
               C_f(q_t)\le\sqrt{C_f(q_t)\overline C_r(q_t)}+J_N(t).
\]
Consequently it suffices to make the positive part of \(J_N(t)\) arbitrarily small at each fixed \(t\), or even to absorb it as a fraction \(\theta<1\) of \(C_f(q_t)\) with subexponential cost \((1-\theta)^{-2}\) in \(t\). Use the actual conditional means when invoking (3). This test need not control the full norm of any exterior variable.

## 7. Why a local limiting tail alone is unsafe

Consider cubes of side \(L\) sites, a divisor \(k\to\infty\) with \(k/L\to0\), and repeat a random \(k^3\)-cell torus periodically throughout each cube. On each distinct cell put \(J\to\infty\) independent fair signs with reversible one-step correlations \(e^{-2^{-j}}\), \(1\le j\le J\). Use the product Markov transition on the distinct cells. On this slice space the kernel is strictly positive, symmetric and positive definite, and the process is invariant under spatial translations. Choose \(Jk^3=o(L^3)\). For every integer \(q\ge1\),
\[
      0\le L^{-3} X(2q)\le L^{-3} k^3 J\log2\longrightarrow0 .
\]
Yet the bounded single-cell observable \(\sum_j2^{-j}x_j\) has limiting correlation \(\sum_{j\ge1}4^{-j} e^{-2^{-j}q}\), with positive spectral weights accumulating at zero. Differences retain all those weights. Every fixed spatial window converges to independent copies of the limiting single-cell process. Its limiting spatial tail is trivial. In the finite arrays the omitted cell is perfectly readable at distance \(k\).

The example can have full spin support. Give the repeated configurations mass \(1-\epsilon_L\) with their old stationary distribution, and their complement mass \(\epsilon_L\) uniformly. Relative to this stationary measure take transition density \(1+\mathbf1_{\rm rep}(x)\mathbf1_{\rm rep}(y)(K(x,y)-1)\), where \(K\) was the old product transition density. The row integrals remain one. Nonconstant old eigenvalues are multiplied by \(1-\epsilon_L\) and other modes are null. The same pressure bound holds and the finite-window limit is unchanged when \(\epsilon_L\to0\). For a continuous-time scaling replace each one-step exponent by \(a2^{-j}\), take \(\epsilon_L=o(a)\), and sample at \(q\sim s/a\). This is an abstract information counterexample, without isotropic Wilson geometry or a relativistic continuum claim. It explains the location of \(\mathcal L^+\) inside (9) and the importance of a regulator-level prediction test even when every finite list converges.

## 8. Prior art and open checks

* [Van Erven and Harremoës, Rényi Divergence and Kullback–Leibler Divergence, Theorems 3 and 31](https://arxiv.org/pdf/1206.2459) give order monotonicity and Pinsker with the full variation norm. [Austin, Multi-variate correlation and mixtures of product measures, §§3–4 and §6](https://arxiv.org/pdf/1809.10272v4) treats chain rules and (conditional) dual total correlation for general observations. The information inequalities themselves are classical. The two-copy calculation is the elementary second moment of a channel likelihood. No claim of priority is made for these applications.
* The [four-slice argument](pressure-route.md) uses conditional mixing of a bridge and an additional estimate against freezing. The present input (6) concerns the vacuum-normalized ordinary thermal trace, not a Hessian with local sources. The [local entropy argument](../proofs/local-entropy.md) counts local quantum operations and has different accessibility assumptions. The [microscopic thermal estimate](purity-uv-audit.md) does not give (6) in physical units.
* In descending order of relevance, check the two-gap estimate (5) with the physical torus, the binary comparison (10) and the two long chords independently. For a dynamical application one must still prove (6) and one of the stated observability estimates for the same dense family and witnesses, or find a route that dispenses with them. Reverse implication from a physical gap to (6), a quantitative Wilson factorization in (2), and independent identification of pure Yang–Mills in every required group are outside this result.
