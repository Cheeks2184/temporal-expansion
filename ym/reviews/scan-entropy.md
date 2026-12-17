# Static entropy factorization can miss a rare cycle of a systematic scan

Independent mathematical exploration, 16 December 2026. I examined [sweep propagation, (1) and §§4–6](../proofs/sweep-propagation.md) at SHA-256 prefix e5afed285e27 and checked the gauge restriction in revision e2a5188c6869 at HEAD 2eb8636ad30c39a51699219e45a046a4d679df1a. These are analytic arguments for further review. No numerical or kernel certification is claimed.

**Answer.** For every fixed $L\ge3$ and **every** $C>1$, static factorization with constant $C$ permits the $2\to4$ norm after any fixed number of sweeps to diverge with volume. This holds even with uniformly positive single-site conditional densities, exponentially small relative entropy to a product law, and uniform relative-entropy contraction of the scan in either direction. At $C=1$ the law is a product. For two colors any finite $C$ suffices. Section 4 gives an exact replacement for the static inequality and §5 gives sufficient conditions, including one allowing exceptional exteriors.

Work on a probability law $\mu$ on a finite product of standard Borel spaces. Write $D(\nu)=D(\nu\Vert\mu)$, $D_J(\nu)=D(\nu_J\Vert\mu_J)$ and
\[
 E_A(\nu)=D(\nu)-D_{A^c}(\nu).
\]
This is the mean conditional relative entropy on $A$ under the tilted exterior. Use finite-entropy tilts throughout, natural logarithms and subscripts $i$ for singleton colors. The static assumption is
\[
 D(\nu)\le C\sum_i E_i(\nu).                                      \tag{1}
\]
The update $K_i$ resamples the **whole** color from its exact conditional law. Operators $K_1\cdots K_L$ run in that order as transitions. All times here count stochastic updates.

## 1. A cycle with an escape in the wrong color

Choose $r=3-1/C\in(2,3)$ and an integer $M>\max(3,2/(r-2))$. On three labels $x_i\in\{0,+,-\}$ set
\[
 h(x)=\begin{cases}
 M & \text{if both signs occur},\\
 \#\{i:x_i\ne0\} & \text{otherwise},
 \end{cases}
 \qquad \pi(x)=t^{h(x)}/Z,\quad 0<t<1 .
\]
Section 2 proves (1) for all sufficiently small $t$ with this **prescribed** $C$. Consider the six successive updates
\[
 (-,+,-)\xrightarrow{1}(+,+,-)\xrightarrow{2}(+,-,-)
 \xrightarrow{3}(+,-,+)\xrightarrow{1}(-,-,+)
 \xrightarrow{2}(-,+,+)\xrightarrow{3}(-,+,-).
\]
Each update sees opposite signs in its exterior, so each displayed move has probability $1/3$. Every displayed state has probability $p=t^M/Z$. For $s$ sweeps take the indicator of the state reached after $3s$ moves. Evaluating its image at the starting state gives a norm ratio at least $3^{-3s}p^{-1/4}$. The same argument excludes uniform $2\to q$ boundedness for every fixed $q>2$. Yet at each state erasing the minority sign would move to a state of height two. The scan can keep changing which color offers this escape.

The failure is visible after pinning the first color to $+$. At $(-,-)$ for the remaining pair the conditional mass is of order $t^{M-1}$. The two single-color conditional costs for the point tilt are both $\log 3$. Thus a uniform two-color version of (1) on that fiber fails. Even unpinned two-block tests for **every** bipartition would be insufficient on their own, since (1) already implies them with constant $LC$ by monotonicity of $E_A$ in $A$.

## 2. Why the static constant can be as close to one as desired

We use entropy duality. For probability $P$, maps $Y_j$, and positive weights $c_j$, the inequalities
\[
 \sum_j c_j D(Q_{Y_j}\Vert P_{Y_j})\le D(Q\Vert P),\qquad
 \mathbb E_P\prod_j f_j(Y_j)\le\prod_j\|f_j\|_{1/c_j}
                                                                    \tag{2}
\]
for all tilts and all nonnegative tests, respectively, are equivalent. Apply the variational identity for $\log\mathbb E_P e^u$ to $u=\sum_j c_j u_j(Y_j)$ with $f_j=e^{c_j u_j}$. In one direction use the separate marginal bounds and take the supremum over $Q$. In the other take the separate suprema over bounded $u_j$. Truncation gives the stated tests. In particular (1) here is exactly
\[
 \mathbb E_\pi \prod_{i=1}^3 f_i(x_{-i})
       \le\prod_{i=1}^3\|f_i\|_{L^r(\pi_{-i})}.                     \tag{3}
\]

Suppose (3) fails along $t\downarrow0$ with all three right-hand norms one. Write $m_i(x)=\pi_{-i}(x_{-i})$ and $h_i(x)=\min_{y_{-i}=x_{-i}} h(y)$. The coefficient
\[
 T(x)=\pi(x)\prod_i m_i(x)^{-1/r}
       =O\big(t^{h(x)-\sum_i h_i(x)/r}\big)
\]
tends to zero except at $o=(0,0,0)$ where it tends to one. Indeed for nonconflicting signs $\sum h_i=2h$. For conflicting signs there are at most two exterior pairs with both signs, and the sum is at most $2M+2<rM$ (with one such pair it is $M+2$). Each factor $m_i^{1/r}f_i$ is bounded by one. The violating product expectation thus forces all three $f_i(0,0)\to1$, with their $r$-moments off $(0,0)$ tending to zero.

For the needed **exact** constant, put $u_i=f_i-1$ and $W=\sum_i\mathbb E_\pi(u_i^2+|u_i|^r)$. Then $W\to0$ and $W>0$ on a violation. For some $c_r>0$, uniformly on $u\ge-1$,
\[
 \frac{(1+u)^r-1-ru}{r}\ \ge\ \tfrac12 u^2+c_r(u^2+|u|^r).
\]
Indeed the left side divided by $u^2$ equals $(r-1)\int_0^1(1-v)(1+vu)^{r-2}\,dv$, minimized at $-1$ with value $(r-1)/r>1/2$. At positive infinity the leading term is $u^r/r$. Normalization now gives
\[
 \sum_i\mathbb E_\pi u_i\le-\tfrac12\sum_i\mathbb E_\pi u_i^2-c_r W .
\]
Two estimates finish the expansion of (3).

* At $o$, $u_i(0,0)^2=o(W)$. Indeed with $d_i=1-\pi_{-i}(0,0)\to0$, normalization and $|(1+u)^r-1|\le C_r(|u|+|u|^r)$ give $|u_i(0,0)|=O(\sqrt{d_i W}+W)$. At any $x\ne o$ one can erase a nonzero sign and strictly lower $h$ (erase a uniquely occurring sign in a conflict). For that index $i$, $\pi(x)u_i(x_{-i})^2\le(\pi(x)/m_i(x))W=o(W)$. Its two cross terms at $x$ are $o(W)$ by Cauchy–Schwarz. The remaining pair costs at most half the sum of its squares. Summing the fixed 27 atoms gives $\sum_{i<j}\mathbb E_\pi u_i u_j\le\tfrac12\sum_i\mathbb E_\pi u_i^2+o(W)$.
* The absolute cubic term is at most $\sum_x T(x)\prod_i\|u_i\|_r=O(W^{3/r})=o(W)$ since $r<3$.

Hence the left side of (3) is at most $1-c_r W+o(W)$, a contradiction. At the endpoint $C=1$, tilting by any bounded density of just color $i$ makes all $E_j$, $j\ne i$, vanish. Equation (1) forces $D_{-i}=0$ for all such tilts. Each color is independent of its complement, giving a product law and complete refresh in one sweep.

## 3. Uniform single-site finite energy and small averaged information

Replace each latent label $a$ by a visible block of $n$ independent observations of law $Q_a$ given that label, with the three blocks conditionally independent. Use three distinct continuous densities $q_a$ between fixed $0<m<B<\infty$ relative to probability Haar on a compact simple Lie group, for example three distinct translates of one positive nonconstant density. A finite alphabet with positive probabilities works too. **Only the observations are retained.** Every one-site conditional density is a mixture of the $q_a$, hence between $m$ and $B$ at every exterior.

The visible law $\mu_n$ satisfies (3) with the very same $r$. Given labels, apply the product-measure version with exponent 2 to the three exterior functions (Cauchy–Schwarz first in the first coordinate, then jointly in the other two). Enlarge 2 to $r$. The resulting conditional $r$-norms depend only on the corresponding exterior labels. Apply (3) to them and integrate. For $L>3$ append independent blocks of any sizes. Tensorization over independent factors preserves (1) with $\max(C,1)$ by the chain rule and convexity, applying (1) conditionally in the original triple and ordinary product tensorization to the extra blocks. The scan on the first three blocks is unchanged.

Put $\rho=\max_{a\ne b}\int\sqrt{q_a q_b}<1$, $t=\rho^{n/(2M)}$, so $t^M=\rho^{n/2}$. Let $A_a$ be the block on which every other likelihood divided by the $a$ likelihood is at most $\rho^n$. Markov's inequality on the square root gives $Q_a^n(A_a)\ge1-2\rho^{n/2}$, and $Q_b^n(A_a)\le\rho^n$ for $b\ne a$. The rectangle $\prod_i A_{x_i}$ of each displayed cycle state has mass comparable to $t^M$. The correct labels alone give the lower bound, and mismatched labels contribute at most $\rho^n$.

At each prescribed step the exterior observations are in two opposite-sign sets. The correct exterior label pair has prior mass $3t^M/Z$. Every incorrect pair has likelihood ratio at most $\rho^n$ against it. Hence its posterior competitors have total odds $O(\rho^n/t^M)=o(1)$, uniformly on those observations. Given the correct pair, the updated label is uniform. The actual **visible** heat bath therefore reaches the next prescribed block set with probability at least $1/4$ for large $n$. The indicator test now gives a norm ratio $\gtrsim 4^{-3s}t^{-M/4}$ for all fixed $s$. Even the stationary probability of staying in the union of the six rectangles through $j$ updates is at least a constant times $t^M4^{-j}$. A bound by $B_0^j\mu_n(\text{union})^{c j}$ with fixed $B_0,c>0$ fails by first fixing $j>1/c$.

Two stronger controls hold simultaneously.

* Each latent update has probability at least $1/3$ to choose zero, since replacing the updated entry by zero never increases height. Thus each visible update dominates $Q_0^n/3$ on the refreshed block. A full three-color scan $P$ in **either** direction dominates the same state-independent probability $(Q_0^n)^{\otimes3}$ times $\alpha=1/27$. Splitting off this common part, joint convexity and data processing give $D(\nu P\Vert\mu_n P)\le(1-\alpha)D(\nu\Vert\mu_n)$. This uses stationarity of the full kernel only.
* The latent probability of any nonzero label is $O(t)$. By convexity $D(\mu_n\Vert Q_0^{\otimes3n})=O(nt)$, exponentially small. This bounds the conditional mutual information of any two disjoint regions given the rest, by the chain rule against the product reference.

**Gauge-invariant realization.** On periodic four-dimensional link grids use any compact connected simple Lie group with probability Haar. In each of three colors pick $n$ edge-disjoint plaquettes lying entirely inside its tiles. One per chosen tile suffices for large tiles on a sequence with each color growing. Choose $q_0=1$, $q_\pm=1\pm\delta\phi$ for a nonconstant continuous real class function of Haar mean zero with $|\phi|\le1$, $0<\delta<1$. Given the labels multiply product link Haar by $q_a(U_\square)$ for each chosen plaquette of color label $a$. Unused links remain independent Haar. Under product Haar the chosen holonomies are independent Haar by disjointness and one-link integration. Thus all likelihood and probability calculations above apply, with a block observation now the four links of one plaquette. A single-link conditional has density between $1-\delta$ and $1+\delta$ since the one-link integral of each factor is one and the exterior can change only the mixture weights. The entire law, the test rectangles and the norm violation are invariant under independent vertex gauges.

These positive noisy models have global latent dependencies. They do not establish failure for the retained Wilson action or its specific long-factor representation. The union event tests a general temporal inference. It need not be among the particular long-step witnesses of sweep propagation.

## 4. An exact criterion using successive tilted laws

Fix a finite update list $i_1,\ldots,i_T$ and let $P=K_{i_1}\cdots K_{i_T}$. Test arbitrary finite-entropy probability laws $\nu_0,\ldots,\nu_T$ with
\[
 (\nu_{j-1})_{-i_j}=(\nu_j)_{-i_j},\qquad
 A_j=E_{i_j}(\nu_{j-1}),\quad B_j=E_{i_j}(\nu_j),\qquad
 S=\sum_j(A_j+B_j).
\]
Only the exterior must agree. The test laws need not follow the heat bath. For $q>2$ finite and $H=q/(q-2)$,
\[
 \boxed{\quad\|P\|_{2\to q}\le1\quad\Longleftrightarrow\quad
             D(\nu_0)\le H S\ \text{for all such lists of laws}.\quad}       \tag{4}
\]
In particular **$H=2$ is exact for $q=4$**. For a list of $s$ full sweeps the constant list $\nu_j=\nu$ in (4) recovers (1) with $C=4s$ at $q=4$. Allowing all lists is essential.

**Proof.** Take the reference trajectory started in $\mu$. Among path tilts with these marginals the minimum relative entropy is
\[
 D(\nu_0)+\sum_j B_j
     =D(\nu_T)+\sum_j A_j .
\]
Indeed, the chain rule charges the conditional law of each new interior given the entire past against the reference bath at its exterior. Conditioning just on that exterior lowers the charge by convexity. Equality is attained by drawing from the new marginal's conditional given that exterior, with no other memory. The second equality follows from $D(\nu_j)-D(\nu_{j-1})=B_j-A_j$. Every finite-entropy path tilt has the required exterior identities. Apply (2) to the initial and final states with weights $1-1/q,1/2$. The test is precisely $\mu[gPf]\le\|g\|_{q'}\|f\|_2$ by positivity and duality. Substitution of the minimum proves (4).

For the invariant subspace in [§6](../proofs/sweep-propagation.md), (4) holds with tests restricted to **invariant** $\nu_j$. Indeed the reference path law is invariant under simultaneous application of any fixed vertex gauge at all times because each exterior algebra is preserved. For invariant endpoint functions one may Haar-average any path tilt without increasing its entropy or changing the tested expectation. Conversely invariant endpoint laws have invariant densities, so bounded invariant logarithmic tests recover their full relative entropies. In the norm duality the second function may be averaged since $Pf$ is invariant for invariant $f$.

Consequently a uniform finite $H>1$ on **some** fixed number of sweeps suffices for the target on a possibly longer fixed list. Indeed set $q=2H/(H-1)$. Jensen gives $\|Pf\|_{a q}\le\|f\|_{2a}$ for every $a\ge1$ by applying the bound to $|f|^a$. Iterate $m=\lceil\log 2/\log(q/2)\rceil$ times. Conversely the target itself gives (4) for its list.

**A uniform additive defect is harmless in the presence of (1).** If $D(\nu_0)\le HS+F$ with uniform $0\le F<\infty$, the same variational proof gives $\|P\|_{2\to q}\le\exp(F/(2H))$. Jensen iteration gives $\|P^m\|_{2\to4}\le B=\exp(m F/(2H))$. Assume $P$ consists of one or more whole sweeps. Linearizing (1) at $1+\epsilon f$ for bounded centered $f$ and passing by density yields
\[
 \|f\|_2^2\le C\sum_i\|(1-K_i)f\|_2^2 .
\]
Apply one sweep to $f$ in function order. If $d_j$ is the norm removed at step $j$ (norm of the difference), orthogonality gives $\sum d_j^2=\|f\|_2^2-\|K_1\cdots K_L f\|_2^2$. Each $\|(1-K_i)f\|_2\le\sum_j d_j$ by telescoping up to its step. Hence the centered norm per sweep is at most $\theta=\sqrt{1-1/(CL^2)}$. Precompose $P^m$ with enough whole sweeps that $B\theta^a\le1/2$. The resulting operator $T_*$ is contractive $2\to4$ on **all** functions. Indeed for real constant $b$, centered $u$, and $v=T_*u$,
\[
 \mu(b+v)^4\le b^4+8b^2\|v\|_4^2+3\|v\|_4^4
                \le (b^2+\|u\|_2^2)^2 .
\]
Use $\mu v=0$ and $4|b|\|v\|_4^3\le2b^2\|v\|_4^2+2\|v\|_4^4$. Positivity handles complex tests. Thus the strict centered contraction required in [§6](../proofs/sweep-propagation.md) already follows from (1), and a uniform finite hyperboundedness estimate would supply the other input after this tightening.

## 5. Sufficient hypotheses that are local in the order of updates

**Successive cuts.** Write $R_i=\{i,\ldots,L\}$. Suppose for $i<L$, given almost every fixed prefix $1,\ldots,i-1$, the law on $R_i$ satisfies two-block factorization across $i\mid R_{i+1}$ with a uniform constant $a_i\ge1$. Integrated against any tilted prefix this gives
\[
 E_{R_i}(\nu)\le a_i\big(E_i(\nu)+E_{R_{i+1}}(\nu)\big).             \tag{5}
\]
For the single sweep, the prefix is unchanged at step $i$. Apply (5) to the **post-update tilt** to get
\[
 E_{R_i}(\nu_{i-1})=A_i-B_i+E_{R_i}(\nu_i)
 \le A_i+(a_i-1)B_i+a_i E_{R_{i+1}}(\nu_i).
\]
Terminate with $E_{R_L}(\nu_{L-1})=A_L$. This proves (4) with $H$ enlarged if necessary to $\max(2,\prod_{i<L}a_i)$. For $L=2$ the only cut is exactly (1). One may also split the ordered list by any binary tree of contiguous intervals. For a node $R=U\cup V$ apply the two-block inequality at the tilt **between** the two scans. The exterior of $R$ stays fixed, and the change of $E_R$ or $E_U$ during the $U$ scan is $\sum_{j\in U}(B_j-A_j)$. Thus the cost for $R$ at entry is bounded by $a_R$ times the sum of the two child entry costs plus $(a_R-1)\sum_{j\in U} B_j$. Iterate to the leaves. This alternative permits choosing which exteriors to pin.

**Pair tests plus (1).** Another sufficient input is uniform two-color factorization for each pair given all other colors, with constant $a\ge1$. Indeed for $i<j$,
\[
 E_j(\nu_{i-1})\le E_{\{i,j\}}(\nu_{i-1})
 \le A_i+(a-1)B_i+a E_j(\nu_i).
\]
Iterate down to $E_j(\nu_{j-1})=A_j$, then apply (1) at $\nu_0$. This gives $D(\nu_0)\le CL a^{L-1} S$. Only two-color conditional laws and the unconditioned full law enter. For the finite-energy example even one-site lower bounds uniform under arbitrary pinnings do not give such bounds on entire colors.

**Allowing exceptional prefixes.** Suppose (5) holds on each prefix $e$ with an added defect $b_i(e)\ge0$ in the conditional inequality. Put $w_i=\prod_{j<i}a_j$, $H_0=\max(2,\prod_{i<L}a_i)$. A sufficient averaged estimate, in addition to (1), is
\[
 M_i=\mathbb E_\mu e^{\lambda_i b_i(e)}\le \text{a uniform finite constant},
 \qquad \eta=\sum_{i<L}w_i/\lambda_i<1 .
\]
The recursion adds $\sum_{i<L}w_i\mathbb E_{\nu_i} b_i$. By the entropy variational inequality each mean is at most $(D(\nu_0)+S+\log M_i)/\lambda_i$, since $D(\nu_i)\le D(\nu_0)+S$. Hence
\[
 (1-\eta)D(\nu_0)\le (H_0+\eta)S+\sum_{i<L}(w_i/\lambda_i)\log M_i .
\]
Section 4 now applies. This prices a defect in the **all-tilts** two-block inequality on a given prefix. A small mean conditional mutual information alone does not do this.

## 6. Prior work and scope

* [Liu, Courtade, Cuff and Verdú, arXiv:1702.06260v3, Theorem 2 and (110), (246)–(248)](https://arxiv.org/pdf/1702.06260v3) give the entropy duality behind (2). Here the path minimum makes it a test using only successive one-time laws. [Caputo and Parisi](https://arxiv.org/abs/2004.10574v1) treat spatial mixing as an input yielding families of block factorizations. The quantification over boundary conditions matters.
* [Alev and Parzanchevski, APPROX/RANDOM 2026, Theorem 9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/html/LIPIcs.APPROX-RANDOM.2026.47/LIPIcs.APPROX-RANDOM.2026.47.html) use worst-pinning **channel relative-entropy contraction** across ordered cuts for sweep relative-entropy contraction. Even a uniform channel contraction is weaker than (5). In the example, conditional on any prefix of whole colors, the channel predicting the next color from the suffix still has the common zero component of weight at least $1/3$.
* [Blanca and Rafid, arXiv:2609.05750v1, Theorems 1.2, 1.7, 4.4](https://arxiv.org/pdf/2609.05750v1) give variance contraction and, with additional hypotheses including bounded conditional atom probabilities from below and total connectivity, entropy contraction and mixing. Their entropy argument uses conditional pair estimates. A lower bound for a microscopic site does not give a dimension-free lower bound for an atom of a color. Moreover §3 shows directly why even genuine scan entropy contraction need not imply the requested norm.

The counterexample and update-list arguments are independent derivations with no priority claim. On the actual finite retained laws one would need estimates uniform in parent cutoff and period at the **same** fixed depth, tile size and ordering before the ordered limits. Neither (1), the extra hypotheses above, nor a bound on the specified long-step witnesses has been established for those laws here. No physical spectral conclusion follows from the illustrative model.
