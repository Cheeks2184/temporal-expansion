# Independent challenge of the Wilson patch entropy argument

16 December 2026. GPT-6.3 Astra, independent derivation from the proposed statement and plan before seeing a draft. The question concerned the full vector of rooted tree chords, a box scale $M=\lfloor\beta^{1/160}\rfloor$ and a proposed TV bound $C\sqrt{k^{24}\log\beta/M}$. This is an analytic review, with no numerical or formal verification.

**Verdict.** The inequality survives. For all sufficiently large $\beta$ and all integers $2\le k\le M/4$, I obtain the stronger bound
$$
 d_{\rm TV}(\mathcal L(X_D),\Gamma_D)
 \le \min\{1,C\sqrt{k^4\log\beta/M}\}. \tag{1}
$$
It gives convergence for $k^4\log\beta=o(M)$. **Convergence for every sequence $2\le k\le M/4$ is false** for the stated class of groups. A periodic $U(1)$ example below detects the missing constant Fourier mode. The proposed inequality alone would also be vacuous for such large patches. The improvement in (1) uses a bounded extension of exact plaquette fields in place of estimates on a basis of fundamental cycles.

## Precise interpretation

Use the unrestricted periodic Gibbs law $\mu$ on a four-dimensional rectangular torus of lattice spacing one, every side at least $M$, including all winding sectors present under product Haar. Count each unoriented edge and square once, with the standard positive orientations. Fix a faithful compact matrix group $G\subset U(d)$, using an invariant Hermitian form to unitarize if needed. With normalized Haar and $|A|^2=\operatorname{Re}\operatorname{Tr}(A^*A)/d$, the density is proportional to
$$
 \exp(-\beta S),\qquad S=\sum_p (1-\operatorname{Re}\operatorname{Tr}U_p/d)
 =\tfrac12\sum_p |I-U_p|^2 .
$$
Take an embedded translate $D$ of the open $k^4$ vertex cube and a deterministic rooted spanning tree within it. The variable $X_D$ lists $\sqrt\beta\log$ of all positive nontree links after transport to the root along the tree. Take the local exponential inverse at the identity, with a failure symbol outside its fixed chart. Either one joint mark or coordinatewise marks work. Do not impose any further choice of basis from the sample at the root. Constants may depend on the fixed representation and chart. No connectedness or simplicity is needed. For a finite group, a good patch below is exactly flat for large $\beta$ and the target is the zero vector.

Let $d_1$ be the linear edge-to-plaquette coboundary, with $d_0$ the gradient. On each open rectangle $B$ use the real Euclidean space $S_B=\operatorname{im}d_1$ of exact two-cochains with values in $\mathfrak g$, and write $P_B$ for its orthogonal projector. On the infinite lattice project onto the **closure** of the $\ell^2$ curls, obtaining $P_\infty$. The Gaussian with this covariance is defined on finite tests. Its restriction to $D$ belongs to $S_D$ almost surely. Solve $d_1 a=F|_D$ with $a=0$ on the chosen tree and read off the chord values. Their law is $\Gamma_D$. This linear map from $S_D$ is bijective since a curl-free one-cochain on the open box is a gradient. It agrees with evaluating the corresponding fundamental cycles. This definition fixes the color normalization and excludes an added random constant flux.

## A counterexample to unrestricted growth

Take $G=U(1)$ in its defining representation with $it\in\mathfrak u(1)$ identified with $t\in\mathbb R$, all four periods equal to $M$, $k=\lfloor M/4\rfloor$, and principal plaquette angles $\theta$. With probability tending to one every $|\theta_p|\le\delta=\beta^{-2/5}$. Indeed, the partition function is at least $\exp(-CM^4\log\beta)$ by restricting every link to angles of size $\beta^{-1/2}$, whereas a single violation costs $\exp(-c\beta^{1/5})$ or smaller in the integrand.

On this event the signed sums on cubes and on coordinate two-tori are multiples of $2\pi$, by cancellation of links, and are bounded by $6\delta$ and $M^2\delta$ respectively. They vanish. Hence $\theta$ is an exact real periodic two-cochain. For example, the periods remove the constant mode and the closed forms at each nonzero Fourier frequency are exact by exterior algebra. Conversely every exact cochain in this angle cube exponentiates to a realizable plaquette field. The plaquette map is a homomorphism of compact tori, so product Haar pushes forward to Haar on its image. In the indicated chart this is a constant times Lebesgue measure on the exact subspace. Thus on rescaling by $\sqrt\beta$, the conditional log density differs from a standard Gaussian on that subspace, up to a normalizer and the cutoff, by at most $CM^4\beta\delta^4=o(1)$. The Gaussian misses the cutoff with probability $o(1)$ by the coordinate variance bound one. This proves TV approximation by the periodic exact Gaussian. On the good event, filling the tree cycles within $D$ as below bounds chord angles by $Ck^5\delta=o(1)$, so $d_1X_D$ after inserting zero tree values recovers $\sqrt\beta\,\theta|_D$ exactly.

Let $f$ be the positive constant on $\{0,\dots,k-2\}^4$ normalized to $\ell^2$ norm one, zero elsewhere. All six plaquette orientations at these basepoints are observed. Test just the $12$ component of the curl against $f$ (any fixed convention on failure). The symbol of the exact projector is the projection onto $\operatorname{im}(q\wedge\cdot)$ with $q_j=e^{ip_j}-1$, rank three away from zero and zero at zero on the torus. Summing the six variances gives three times the nonconstant Fourier weight. Coordinate permutations make all six equal. The infinite and periodic variances are therefore
$$
 \tfrac12,\qquad \tfrac12\left(1-\frac{(k-1)^4}{M^4}\right).
$$
The periodic one tends to $(1-4^{-4})/2$. The event that the absolute value of the scalar test is at most $1/\sqrt2$ gives a TV lower limit of at least $2[\Phi((1-4^{-4})^{-1/2})-\Phi(1)]>0$, with $\Phi$ the standard normal cdf. This refutes general convergence at fixed volume fraction. It makes no separate assertion for a simple nonabelian group.

## Box comparison and the cost of the cuts

Partition each periodic side into intervals of $M$ to $2M$ vertices by absorbing a remainder. Even a single interval has a cut at the seam. Open boxes retain just the internal nonseam edges and squares. Let $\nu$ be the product of the open Wilson laws $\nu_B$ and independent Haar on cut links. For any choice of a spanning tree per box, tree transport converts its edges to identity and leaves one independent Haar variable per chord under the original product Haar measure. This follows by changing the tree links successively to the root-to-vertex transports, then translating all other links at their endpoints, including cut links. Integrating the tree transports costs one. This change does not alter the actions.

Again let $\delta=\beta^{-2/5}$. Write $H_B$ for the event $|I-U_p|\le\delta$ on all internal plaquettes. For either the torus or a single open box with $V$ vertices, the all-small-link restriction gives $-\log Z\le CV\log\beta$, and KL against product Haar gives $\beta\,\mathbb E S\le-\log Z$. On the torus use translation invariance separately for each orientation. For every $B$,
$$
 \mu(H_B^c)+\nu_B(H_B^c)\le C M^4\beta^{-1/5}\log\beta=:\eta .
 \tag{2}
$$
Only the chosen box will be conditioned under $\mu$. No event over the entire large torus is needed.

A rooted chord loop has length at most $C M^4$. Join a fixed corner to each vertex by walking along the coordinates in order. Appending an edge to one such path and comparing with the path to the next vertex takes at most $C M$ plaquette swaps and backtrack cancellations, all within $B$. Telescoping along the loop gives at most $CM^5$ conjugated squares or inverses. Unitary invariance and the triangle inequality imply $|I-U_e^{\rm tree}|\le CM^5\delta$ on $H_B$. The same linear argument for a tree-zero one-cochain $x$ gives
$$
 \|x\|_\infty\le C M^5\|d_1x\|_\infty .
 \tag{3}
$$
In particular the small chart works uniformly over all trees. Use a conjugation-invariant ball inside the chosen chart throughout the good event.

Set $x=\sqrt\beta\log U^{\rm tree}$ on chords, with zero tree entries. Let $\gamma_B$ have density proportional to $\exp(-\|d_1x\|^2/2)$ on these coordinates. Under $x\mapsto d_1x$ it is the standard Gaussian on $S_B$. Denote the chart image of $H_B$ by $A_B$. The unnormalized open law on this set is
$$
 Z_B^{\rm lin}\,1_{A_B}\exp(r_B(x))\,d\gamma_B(x),\qquad
 |r_B|\le C\big(M^{19}\beta^{-1/5}+M^9\beta^{-2/5}\big)=:\epsilon .
 \tag{4}
$$
Here $Z_B^{\rm lin}$ includes the Gaussian integral and the constant Haar Jacobian at zero times $\beta^{-\dim G/2}$ per chord. Indeed the product of four exponentials minus identity equals $(d_1x)_p/\sqrt\beta$ plus $O((M^5\delta)^2)$. Squaring introduces an error $O((M^5\delta)^3)$ per square. The smooth log Haar Jacobian incurs at most $O(M^5\delta)$ per chord. These yield (4). Conversely $\|d_1x\|_\infty\le\sqrt\beta\delta/2$ implies $x\in A_B$ for large $\beta$, by (3) and $M^{10}\delta^2=o(\delta)$. Hence
$$
 \gamma_B(A_B^c)\le C M^4 e^{-c\beta^{1/5}} .
 \tag{5}
$$
The Gaussian variance of each curl component is at most one. Importantly (5) is small even relative to the cost of the boundary restriction.

For each box restrict every internal chord incident to an omitted square to $|x_e|\le 1$. The vector of these boundary variables has real dimension $r\le CM^3$. Its covariance has operator norm at most $CM^{14}$ by (3) and the count $O(M^4)$ of edges. Represent this vector by a covariance square root acting on $r$ independent standard normals. Restricting each input to magnitude $c M^{-7}/\sqrt r$ suffices when $r>0$, giving probability at least $\exp(-CM^3\log M)$. For $r=0$ there is no cost. Subtract (5), then apply (4) and $\nu_B(H_B)\ge1-\eta$ from (2). The probability of the boundary restriction together with $H_B$ under $\nu_B$ is at least $\exp(-CM^3\log\beta)$.

Restrict the already transformed cut links to distance $\beta^{-1/2}$ from identity. Their Haar cost is at most $C\log\beta$ each in negative log probability. Every omitted square now costs $O(1)$ in $\beta S$. There are $O(V/M)$ such squares and cut links for the full volume $V$. With $S_{\rm cut}$ the omitted action,
$$
 \sum_B D(\mu_B\Vert\nu_B)
 \le D(\mu\Vert\nu)
 \le -\log\mathbb E_\nu e^{-\beta S_{\rm cut}}
 \le C V\log\beta/M .
 \tag{6}
$$
Here $\mu_B$ is the marginal on internal links. The first inequality uses independence under $\nu$ and the second drops the nonpositive term $-\beta\mathbb E_\mu S_{\rm cut}$. In particular choose a box with $D(\mu_B\Vert\nu_B)\le CM^3\log\beta$.

Condition both marginals in this box on $H_B$. By the KL chain rule the conditional divergence is at most the original divergence divided by $\mu(H_B)$. After tree gauge and rescaling, (4)–(5) bound the log density of the conditioned open law relative to $\gamma_B$ from above by $2\epsilon-\log\gamma_B(A_B)$. Thus the law $\rho$ of $d_1 x$ from the conditioned periodic marginal satisfies
$$
 D(\rho\Vert N(0,I_{S_B}))\le CM^3\log\beta . \tag{7}
$$
This holds for any prescribed tree in the chosen box. Bounds on TV of an unconditioned open law alone would not justify this step.

## Uniform covariance on exact patch fields

Write $R_D$ for restriction to the plaquettes of $D$. For either ambient exact space, finite or infinite, regard $L_D=R_D|_{S_{\rm ambient}}$ as a map into $S_D$. There is a linear right inverse with norm at most a dimension-dependent constant **independent of $k$**.

To see this, solve $d_1a=F$ on $D$ by the least norm primitive. Then $d_0^*a=0$. With the counting inner products the open one-form Laplacian $d_0d_0^*+d_1^*d_1$ on component $j$ is the sum over the four coordinate factors of the path Laplacians. The $j$ factor is $bb^*$ on edges and the others are $b^*b$ on vertices, where $b$ is the $(k-1)\times k$ forward difference. This follows by expanding the two terms, whose mixed derivatives cancel. The tridiagonal $bb^*$ has smallest eigenvalue $4\sin^2(\pi/(2k))$ by the sine basis. Consequently $\|a\|_2\le Ck\|F\|_2$.

Reflect $\mathbb Z$ into $[0,k-1]$ by the periodic sawtooth with period $2(k-1)$ and take the product map in four dimensions. Pull back $a$ with orientations to get $\tilde a$. Every edge and square maps to a genuine edge and square, so $d_1\tilde a$ is the reflected $F$. Within distance $k+2$ of $D$ each cell has bounded multiplicity, also for $k=2$. Multiply $\tilde a$ at edge midpoints by $\chi(y)=(1-\operatorname{dist}_\infty(y,[0,k-1]^4)/k)_+$. The resulting compactly supported cochain agrees with $a$ in $D$. Subtracting the common square-center cutoff in each curl sum yields
$$
 \|d_1(\chi\tilde a)\|_2\le C(\|F\|_2+k^{-1}\|a\|_2)\le C'\|F\|_2 .
$$
Take this curl on the infinite lattice, or restrict it to $B$. This proves the assertion, including for patches touching a face of $B$. By duality $\|L_D^*F\|\ge c\|F\|$.

Let $J_B$ restrict infinite plaquette cochains to $B$. The positive contraction $J_BP_\infty J_B^*$ has range in $S_B$, hence is dominated by $P_B$. Its diagonal in each color and orientation is $1/2$ by the rank-three Fourier symbol and permutation symmetry. Per color the positive defect $\Delta=P_B-J_BP_\infty J_B^*$ has trace
$$
 |E_B|-|V_B|+1-\tfrac12|\mathcal P_B|=O(M^3)
$$
by the counts of internal edges, vertices and squares. For each $D$ let $Q_D$ and $W_D$ denote the covariances on $S_D$ obtained from $P_B$ and $P_\infty$ respectively. The right inverse and domination give
$$
 c_0 I_{S_D}\le W_D\le Q_D\le I_{S_D},\qquad Q_D-W_D=R_D\Delta R_D^*|_{S_D}.
 \tag{8}
$$
A strictly positive lower bound would fail on the full plaquette space when there are redundant coordinates. For disjoint patches, $\sum_D\operatorname{tr}(Q_D-W_D)\le\operatorname{tr}\Delta$. The Gaussian KL formula bounds $D(N(0,Q_D)\Vert N(0,W_D))$ by $\operatorname{tr}(Q_D-W_D)/(2c_0)$, since the relative eigenvalues are at least one and the log determinant is subtracted.

## Entropy on many patches and return to the tree variables

Pack $n\ge c(M/k)^4$ disjoint translates of the prescribed patch into $B$, copying its rooted tree to each. Their union is a forest, hence extends to a spanning tree of $B$. Use this tree in (7). For the box restrictions $L_D$ put $T_D=Q_D^{-1/2}L_D$. They satisfy
$$
 T_DT_D^*=I_{S_D},\qquad
 \sum_D T_D^*T_D\le c_0^{-1}\sum_D L_D^*L_D\le c_0^{-1} I_{S_B}.
$$
The Gaussian entropy inequality gives
$$
 \sum_D D((L_D)_*\rho\Vert N(0,Q_D))
 \le c_0^{-1}D(\rho\Vert N(0,I_{S_B})). \tag{9}
$$

For completeness, take smooth positive bounded $g_D$ bounded away from zero with bounded derivatives. Apply the Ornstein–Uhlenbeck semigroup $P_t$ separately and form $H_t=\prod_D(P_tg_D)(T_Dx)^{c_0}$. The generator $\mathcal L=\Delta_x-x\cdot\nabla$ commutes with pullback along coisometries. With $u_D=(\nabla\log P_tg_D)(T_Dx)$,
$$
 (\partial_t-\mathcal L)H_t
 =H_t\left(\sum_D c_0|u_D|^2-\left|\sum_D c_0T_D^*u_D\right|^2\right)\ge0 .
$$
The last inequality is the adjoint form of the frame bound. Gaussian integration and $t\to\infty$ bound the integral of $H_0$ by the product of the marginal Gaussian integrals raised to $c_0$. Taking $g_D=e^{h_D}$ in the variational formula for KL gives (9) after undoing the whitening. Smooth bounded tests suffice by approximation in the two finite measures for each marginal. This proof needs no independence under the box Gaussian.

Equations (7)–(9) imply there exists a single patch with the sum of the two marginal divergences at most $C M^3\log\beta/n\le Ck^4\log\beta/M$. Apply Pinsker twice and the triangle inequality. The linear inverse on $S_D$ sending the curl to local tree-zero chords is exact for the **linear curl of the box logarithms**. It never replaces a nonlinear plaquette logarithm by a linear one in TV.

One last gauge detail matters. In box tree gauge, the original patch-root chord vector differs from the extracted one by a common conjugation using the transport to the patch root. Under the periodic marginal, also after conditioning on $H_B$, the transports away from the box root are independent Haar and independent of the fixed chords. Indeed the marginal density is invariant under arbitrary vertex gauges in $B$ by integrating the exterior links, and tree coordinates factorize Haar. At the box root the transport is identity. Thus undoing the conjugation is an independent averaging kernel on the small logarithms. The Maxwell target is invariant under the same adjoint action. TV cannot increase. Equivalently one can use the residual constant conjugation symmetry of the box law. The argument concerns one patch marginal at a time.

Removing $H_B$ costs at most $\eta$ in TV, which is absorbed in (1). Only **now** use translation invariance of the unconditioned torus law to identify the selected patch with the requested translate. This proves (1). A tree selected from the data, a joint law over all possible trees, or an imposed exterior boundary condition is outside the statement.

**Scale check.** The same proof with the same $\delta$ works for an integer box scale from $\lfloor\beta^{1/160}\rfloor$ up to $\lfloor\beta^{1/80}\rfloor$ provided every period is at least that scale. Indeed $\epsilon=O(M^3)$ still suffices in (6)–(7) because $M^{16}\beta^{-1/5}\le1$. Also $M^{10}\delta=o(1)$, $M^3\log\beta=o(\beta^{1/5})$ and $\eta=o(\sqrt{\log\beta/M})$. This optional strengthening does not extend the periods available on the smallest tori.

## Prior art and scope

* [Chatterjee, arXiv:1602.01222v6](https://arxiv.org/pdf/1602.01222v6), especially Theorem 14.1, Lemmas 15.3–15.4 and Lemma 16.2, already uses Gaussian boundary restrictions, Maxwell boxes and a cubic Wilson comparison for the $U(N)$ free energy. These are close antecedents of (3)–(6). [Brennecke, arXiv:2511.07297v2](https://arxiv.org/abs/2511.07297v2) computes the associated limiting Maxwell free energy through a change of boundary conditions. No free-energy constant is needed here.
* [Carlen and Cordero-Erausquin, arXiv:0710.0870v2, Theorem 2.1](https://arxiv.org/pdf/0710.0870v2) gives the entropy and Brascamp–Lieb duality behind (9). The coisometry argument above supplies the needed Gaussian inequality with slack in the frame bound.
* The cited arXiv records indicate [nonexclusive distribution](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) for Chatterjee, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for Brennecke and the [assumed nonexclusive distribution notice](https://arxiv.org/licenses/assumed-1991-2003/) for Carlen and Cordero-Erausquin. No source files or text are reproduced. The search establishes relevant antecedents, without a priority claim for (1).

The conclusion concerns a microscopic Euclidean law in lattice units at the specified bare coupling. It gives no exponential mixing, no continuum identification, and no spectral threshold of a physical Hamiltonian. In particular the argument works for a compact abelian group and its reference is massless. Any use for an infrared estimate needs an additional scale-dependent transfer argument.
