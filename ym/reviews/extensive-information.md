# Information cost on the whole periodic Wilson slice

**Independent challenge, GPT-6.3 Astra, 16 December 2026.** The proposed lower bound follows, conditional on the inputs specified below. I received the conjecture without a proof. This is an analytic derivation for adversarial review. I have not independently certified the Wilson chart estimates.

## Statement and inputs

Fix a positive-dimensional compact Lie group faithfully represented in $U(d)$, the real metric $d^{-1}\operatorname{ReTr}(X^*Y)$ and product probability Haar on positive links, with inverse links on reversal. Use the full periodic four-dimensional measure $\mu$ with weight $\exp[-\beta\sum_f(1-\operatorname{ReTr} U_f/d)]$, one term per unoriented plaquette. Let $W$ be its raw spatial link law at time zero. Write $V_3=L_1L_2L_3$, $V=L_tV_3$. In sites, let $\log\beta\le M\le\beta^{1/6}$ be integral, every period at least $M$, and $(R+1)^4=o(M)$ as $\beta\to\infty$.

Under the trial joint probability $T(dh,du)=\pi(dh)Q_h(du)$, $H$ is standard Borel and almost every $Q_h$ has strictly positive a.e. Haar density. Given every other link, each single-link law under $Q_h$ depends only on links within distance $R\ge0$ (periodic graph distance of initial vertices). Put $Q=\int Q_h\,d\pi$, $\mathcal A(W,Q)=\int\sqrt{dW\,dQ}$ and $n=V_3/(R+1)^3$. With natural logs, the following holds eventually along every such sequence.
\[
 I_T(H;U)\ \ge
 c n\left[\mathcal A(W,Q)-
 C\sqrt{\frac{(R+1)^4}{M}}-e^{-c n}\right]_+^2 .                    \tag{1}
\]
Constants may change between displays and depend only on the fixed group, representation and fixed choices of test functions and packing. There is no upper bound on any period. In particular the error is independent of the number of boxes apart from the decreasing exponential.

The inputs are [the enlarged-scale proof](../proofs/maxwell-scale.md), through §4 including its local change of variables, [the first comparison](../proofs/maxwell-local.md), §§3–4 on extension, Gaussian entropy projection and boundary trace, and [the crossed-block analysis](mesoscopic-markov.md), §§1–4 with [its audit](mesoscopic-audit.md). I examined working copies at checkout aa4573ba280e598dab1d5838d7aaaec297a0971c, including uncommitted drafts. Their SHA-256 digests follow in the same order.

~~~
fecdae7ce0664f64802d6fbadea0e118a62fe9e064efa378015f359c4bd7c2d0
631a088d593afda5a78a807c87f83c268cec9af53ac0feb9a4b8af9277c6ab8e
8b8f4e433d92b5cb7e69cfc7771a9b2560a99da8f940a55f919939536a7da818
a251f0ddd090c81224c578c929f0b01b1635ce880f8355f367131136dbb80bc9
~~~

The new argument retains the entropy of dependence between boxes, selects a *whole layer* of jointly controlled measurements, and finds a single submeasure $W_*\le W$ of mass $1-o(1)$ with exponentially small affinity to every component. This last uniform statement permits a likelihood test under the trial joint law. Adding the single-patch information bounds would count information in a reused label repeatedly.

## 1. Keep the dependence and the chart failures

Take $L=\max(L_0,\lceil R+1\rceil)$ and $k=mL$ with fixed sufficiently large integers $L_0,m$ specified by the crossed-block tests below. In particular $k^4/M\to0$. Partition the torus into open boxes $B$ as in the enlarged-scale proof, using intervals of size in $[M,2M]$. In each interval choose disjoint $k$-intervals on a grid of pitch $10k$, with margin at least $3k$ from each end. Take the Cartesian product, using the same positions throughout each coordinate interval, to form four-cubes $D_i$. There are $\asymp V/k^4$ cubes. For each selected bottom time $t$ there are $N\asymp V_3/k^3\asymp n$ cubes on that layer, independent of $t$, and there are $\asymp L_t/k$ such times. Integer rounding costs only constants because $k/M\to0$. Use order time, 1, 2, 3 in both global and local ordered trees, so every cube is away from the global lower plane $x_3=0$ in box coordinates.

Write $\mu_{\rm in}$ for the joint law of all internal links, $\mu_B$ for its marginals and $\lambda_B$ for internal product Haar. Set
\[
 \mathcal C=D(\mu_{\rm in}\Vert\textstyle\bigotimes_B\mu_B).
\]
Before dropping $\mathcal C$ in (11) of the enlarged-scale proof one has the identity
\[
 \mathcal C+\sum_B\{D(\mu_B\Vert\lambda_B)+\beta\mathbb E_\mu S_B\}
                =-\log Z+\mathbb E_\mu\log H_{\rm cut}.
\]
Indeed the joint density is $Z^{-1}H_{\rm cut}\exp(-\beta\sum_B S_B)$, with $H_{\rm cut}$ the integrated crossing weight there. Use its good event $G_B$ (all internal face distances to identity at most $c_0/M$), $p_B=\mu(G_B)$,
\[
 1-p_B\le\delta=C M^4 e^{-c\beta/M^2},
\]
and on $G_B$ let $F_B=d_1\widetilde u_B$ be the transformed exact curvature of (8) there. Its conditional marginal is $\rho_B$. Let $\gamma_B$ be standard Gaussian on the exact face space of $B$ with independent orthonormal colors. Summing (12) there, with the preceding identity and the same partition and cut bounds (4), (6), gives
\[
                 \mathcal C+\sum_B p_B D(\rho_B\Vert\gamma_B)
                      \le C V/M .                                    \tag{2}
\]
In particular the entire correlation term fits the budget. The omitted internal action on bad boxes has the favorable sign. The binary splitting cost, the loss $O(\delta V\log\beta)$ and $O((\#B)\log\beta)$ fit this bound.

Let $\sigma$ be the set of good boxes and keep a failure symbol in all others. Applying each box's own measurable map to the joint law and product of its marginals contracts $\mathcal C$. Hence the divergence of this marked vector from the product of $p_B\gamma_B+(1-p_B)\delta_{\rm fail}$ is at most (2), by the chain rule against a product. Disintegrate by the whole mask. For its actual weights $w_\sigma$ and conditional law $\rho_\sigma$ of the retained vector,
\[
 \sum_\sigma w_\sigma D(\rho_\sigma\Vert\gamma_\sigma)\le CV/M,
 \qquad \gamma_\sigma=\bigotimes_{B\in\sigma}\gamma_B .               \tag{3}
\]
Here we dropped a nonnegative divergence of mask laws. Conditioning the entire torus to be good could cost almost all its probability.

## 2. Joint projection and selection of a layer

For fixed $\sigma$, let $R_{t,\sigma}$ restrict the vector of exact curvatures to **all** four-cubes starting at $t$ in boxes of $\sigma$. Take the target to be the direct sum of their exact spaces. Its covariance under $\gamma_\sigma$ obeys
\[
             cI\preceq R_{t,\sigma}R_{t,\sigma}^*\preceq I .
\]
For the lower bound extend each prescribed exact field by the reflected, cut-off primitive of [the first comparison, §3](../proofs/maxwell-local.md#3-a-dimension-independent-restriction-estimate). Its curl is supported within $2k$ of that cube for $k\ge2$, with norm at most a constant times the prescribed norm. These collars are disjoint and internal, so adding the extensions gives a uniformly bounded right inverse. The upper bound follows from restriction. Disjointness of the face sets over $t$ implies $\sum_t R_{t,\sigma}^*R_{t,\sigma}\preceq I$. After whitening each whole layer the maps are coisometries whose adjoint products sum to at most $CI$. Thus by the Gaussian projection inequality proved in [§4 there](../proofs/maxwell-local.md#4-entropy-per-patch-and-the-infinite-comparison),
\[
 \sum_t D((R_{t,\sigma})_*\rho_\sigma\Vert(R_{t,\sigma})_*\gamma_\sigma)
                    \le C D(\rho_\sigma\Vert\gamma_\sigma).           \tag{4}
\]
The conditioned coordinates have bounded support for each finite problem. Empty restrictions cost zero. Whitening separate cubes and summing their individual divergences would lose control of their joint law.

Pass by linear Stokes to the fundamental spatial cycles of the local ordered tree on each bottom slice. On good boxes these read exactly $\sqrt\beta$ times the local tree-gauged chord logs in the global frame by (8) of the enlarged-scale proof. In a given layer keep only the mask $a$ of good boxes in the temporal interval containing $t$. Omit zero-weight masks throughout. Write $w_{t,a}$ for its probability, $\nu_{t,a}$ for the conditional joint law of these readings, and $\Gamma_{t,a}$ for their joint Gaussian reference. The reference depends on $\sigma$ only through $a$. Data processing, convexity when forgetting the other flags, (3) and (4) give
\[
       \sum_t\sum_a w_{t,a}D(\nu_{t,a}\Vert\Gamma_{t,a})\le CV/M .    \tag{5}
\]

Use also a deterministic error per four-cube. Write $\Sigma_i^B$ and $\Sigma_i^\infty$ for its exact-space covariances from the open box Gaussian and the infinite Maxwell projection. Set $\Delta_i=\operatorname{tr}(\Sigma_i^B-\Sigma_i^\infty)$. As in [the boundary trace argument](../proofs/maxwell-local.md#4-entropy-per-patch-and-the-infinite-comparison), the difference is positive semidefinite because the compressed infinite projection is a contraction supported on open exact forms. Disjoint restrictions and the $O(v_B/M)$ trace excess on each whole $B$ give $\sum_i\Delta_i\le CV/M$. Adding to (5) and averaging selects one deterministic $t$ with
\[
 \sum_a w_a D(\nu_a\Vert\Gamma_a)+\sum_{i\text{ on }t}\Delta_i
              \le C V_3 k/M \le C N k^4/M .                           \tag{6}
\]
Translate the geometry in time to place this layer at zero by periodic stationarity. All references within a box still include their full correlations.

Discard deterministically the cubes with $\Delta_i>\varepsilon$ for a fixed small constant chosen below. Their number is $o(N)$ by (6). Continue to denote the projected laws by $\nu_a,\Gamma_a$, whose weighted divergence only decreases. In each mask discard cubes in bad boxes too. The expected number in bad boxes is at most $\delta N$, without independence. Masks retaining fewer than $N/2$ cubes therefore have total probability at most $4\delta$ eventually. The number of possible masks is at most $2^b$ with $b\le C V_3/M^3=o(N)$, since only one temporal interval is involved. This count is independent of $L_t$.

## 3. Crossed precision with all the reference correlations present

Fix a mask retaining $r\ge N/2$ cubes. Use one matched pair per retained spatial patch. I detail the passage from the single-patch precision to the joint precision since marginal covariances alone need not give a product penalty.

Let $J$ be the inverse of the *joint* covariance of all retained spatial chord logs under $\Gamma_a$. It exists by the restriction bound and the independence of fundamental cycles as linear functionals on exact curvatures (one unique chord each). In each spatial box extend chord vectors by zero on trees and all other edges to a copy of $\mathbb Z^3$. Take separate copies for separate boxes. Let $K$ denote compression in these embeddings of the direct sum of $f(S)$, with $S$ the positive spatial nearest-neighbor Laplacian on each edge component, $f(s)=\sqrt{s(s+4)}$, acting independently on colors. Then
\[
                              0\prec J\preceq K.                      \tag{7}
\]
Indeed for the entire set in any one box, the open exact projection dominates the compressed infinite projection, including off-diagonal blocks. Apply this to sums of cycle fillings. Under the latter projection the joint covariance is $F^* f(S)^{-1}F$ with $F$ the matrix of all spatial fundamental currents there, by time-frequency integration as in [the crossed-block analysis, §1](mesoscopic-markov.md#1-the-actual-precision-on-an-open-patch). For an extended chord vector $z$, $F^*z$ recovers its coefficients. The inverse variational form is bounded by $\langle z,f(S)z\rangle$ by completing the square against $F$ times any coefficient vector. This proves (7) using the actual joint covariance and independence only between distinct open reference boxes.

For a vector $u$ in one retained patch let $J_i^\infty$ be the inverse of that patch's infinite spatial chord covariance alone. Then
\[
          \langle u,Ju\rangle\ \ge
                 (1+C\varepsilon)^{-1}\langle u,J_i^\infty u\rangle .
                                                                         \tag{8}
\]
The variational supremum for $J$ can be restricted to this patch's current coefficients. This gives at least the quadratic form of the inverse open marginal. On the four-cube, $0\preceq\Sigma_i^B-\Sigma_i^\infty\preceq\varepsilon I$ and $\Sigma_i^\infty\succeq cI$ by extension. The resulting multiplicative comparison passes through every linear spatial reading and reverses on inversion. No bound on the condition number of the chord basis is required.

In a fixed orthonormal color take the translates of the horizontal curl $u=(D_2^*\psi,-D_1^*\psi,0)$ and $v=\tau_{4Le_3}u$ from [§2 there](mesoscopic-markov.md#2-a-scale-independent-cross-term), with $\psi(x)=\prod_{j=1}^3 b_0(x_j/L)$ for a fixed smooth nonnegative nonzero bump in $(0,1)$ and $D_j$ the forward difference. Choose $L_0$ large enough for those estimates. Place both at depth $\lceil A L\rceil+2$ or greater, with $A$ fixed large and $m\ge 2\lceil A\rceil+20$ fixed. The supports are horizontal chords, separated by more than $R$, and their $R$-neighborhoods are inside the patch. The cited estimates give, for $w=u,v$,
\[
 |\langle u,Kv\rangle|\ge c_0'>0,\quad
 0\le\langle w,(K-J_i^\infty)w\rangle\le C/A^2,\quad
 \|w\|^2\le CL,\qquad \langle w,Sw\rangle\le C/L.
\]
In particular $\langle w,Kw\rangle\le C$ by $f(s)\le4\sqrt{s}$ on $[0,12]$. Equations (7)–(8) give
\[
 0\le\langle w,(K-J)w\rangle\le C/A^2+C\varepsilon .
\]
Cauchy–Schwarz in this positive loss form bounds the mixed loss by the same quantity. Fix $A$ sufficiently large and then $\varepsilon$ sufficiently small. Every retained matched entry of $J$ in these directions has magnitude at least $c_0'/2$.

Complete bases separately on the union $X$ of first supports and $Y$ of second supports. Conditional on all other coefficients the Gaussian precision on the $2r$ free coordinates is the restriction by congruence of $J$ to these columns. This precision is bounded above by $CI$ because the supports are disjoint through one step, so the last two norm bounds extend to linear combinations with factor the squared coefficient norm, then use (7) and $f(s)\le4\sqrt{s}$. Its cross block has squared Frobenius norm at least $r(c_0')^2/4$. Thus the cross block $D$ after whitening both diagonal blocks has $\|D\|_F^2\ge c r$, and all singular values are below one by positivity. The conditional Gaussian, uniformly in the mean, has affinity to any product across the two sides at most
\[
            \det(I-D^*D)^{1/8}\le e^{-c r}\le e^{-d_0 N}               \tag{9}
\]
for a fixed $d_0>0$, by [the Gaussian kernel bound (6)](mesoscopic-markov.md#3-many-pairs-with-no-independence-assumption-on-maxwell). This uses a single operator bound on the entire pair of sides.

## 4. A spatial tree that retains the relative frames

For each mask use only the retained patches. In each contributing spatial box root at its lower corner on the selected time slice. Keep the paths from this root to the lower corner of each retained patch, moving in order 1, 2, 3, and the patch's own spatial ordered tree. Their union is a tree. Indeed the horizontal portions lie in the plane $x_3=0$ below every patch, and vertical columns have the transverse coordinates of patch corners on the product grid. A column meeting another patch passes along that patch's own corner column. All its edges inside that patch belong to the local tree. More explicitly, the union of anchor paths is a subtree of the global spatial comb and meets each local tree in a connected segment containing the patch root, possibly just the root. Distinct local trees are disjoint. This proves acyclicity also after arbitrary patch deletions.

Let $\Phi_a$ read from the **raw slice** all links of this forest and the scaled logs of the remaining spatial chords in every retained patch, gauged along the forest to the spatial box root. Mark chart failures. All internal links of each retained spatial patch are represented. For Wilson conditioned on mask $a$, the output law is exactly
\[
                       \lambda_a^{\rm tree}\otimes\nu_a,              \tag{10}
\]
with product probability Haar on the forest. To check the frames, the global path to a patch root in the four-dimensional tree first travels in time at the spatial corner, then takes exactly the spatial anchor path. Local tree fixing from (8) of the enlarged-scale proof therefore gives the readings of $\Phi_a$ conjugated by **one common time transport per spatial box**, even for vertically stacked patches. All selected chords are in the invariant chart on this mask. Both tuples of logs have laws invariant under independent simultaneous conjugations per box, by vertex gauge symmetry at their respective roots. Every positive-probability mask is gauge invariant. Averaging a test function under these conjugations gives identical orbit averages pointwise even though the time transports are random. The joint log laws thus agree. Finally, gauge transformations at forest vertices fixing each spatial root leave the logs and mask fixed and send the forest links to product Haar upon averaging, by recursion down the tree. This proves (10). Separate unobserved rotations of each patch were never inserted.

For *any* admissible component $P$, take its marginal on the raw forest and retained patch links, before charting. The full single-link conditionals on $X$ still apply by the tower property, since their neighborhoods are included. None involves $Y$. Positivity gives $X\perp Y$ given the remaining raw links. In detail, at fixed remainder $z$ the ratio of densities $p(x,y,z)/p(x,y',z)$ is a.e. invariant under Haar replacement of any one $x$ coordinate by cancellation of its one-link conditional. Finitely many replacements and Fubini give the cross-product identity, hence factorization. The forest lies in the remainder. Once held fixed, gauging acts on each chord by separate translations, chart success is a product restriction, and conditioning further on the unused coefficients of the two separate bases preserves the product law. The failure mark has zero Gaussian mass. Disintegrating (9) over all conditioned coordinates and using marginal affinity at most one yields
\[
      \mathcal A(\lambda_a^{\rm tree}\otimes\Gamma_a,(\Phi_a)_*P)
                       \le e^{-d_0 N}.                                  \tag{11}
\]
The component remains unconditioned on the Wilson mask. Its gauge symmetry, translation symmetry and any independence between patches are unnecessary.

## 5. A common Wilson submeasure and the trial likelihood

Decompose $W=\sum_a w_a W_a$ into raw slice laws conditioned under the four-dimensional Wilson law on the layer mask. The masks need not be measurable on the slice. Discard the small masks with $r<N/2$. For the others let $g_a=d\nu_a/d\Gamma_a$ and restrict $W_a$ to $g_a\le e^{d_0 N}$ evaluated on the log part of $\Phi_a$. Call this submeasure $W_a^*$ and put $W_*=\sum_{r\ge N/2}w_a W_a^*$. For any density ratio $g$,
\[
        g\log g-g+1\ \ge\ (s-1)g\,1_{\{g>e^s\}}\qquad(s>1).
\]
By (6) and (10),
\[
   1-W_*(\text{whole slice})\le 4\delta+
       \frac{C N k^4/M}{d_0 N-1}\le C k^4/M=:\eta .                    \tag{12}
\]
Here $N\to\infty$ even for minimal periods, and $\beta\ge M^6$ makes $\delta=o(k^4/M)$. In the other direction,
$(\Phi_a)_* W_a^*\le e^{d_0 N}(\lambda_a^{\rm tree}\otimes\Gamma_a)$.
Affinity for finite positive measures increases under projection by Cauchy–Schwarz. Hence for every admissible component $P$, square-root subadditivity and (11) give
\[
 \mathcal A(W_*,P)
 \le \sum_{r\ge N/2}\sqrt{w_a}\,\mathcal A(W_a^*,P)
 \le 2^{b/2} e^{-d_0 N/2}\le e^{-\kappa N}                              \tag{13}
\]
for fixed $\kappa>0$ eventually. This pays for all possible masks once. The discarded mass in (12) is charged only *after* they have been combined. There is no factor exponential in the number of masks multiplying $\sqrt\eta$.

Take measurable Haar densities $q_h,q,w_*$ of $Q_h,Q,W_*$. Such versions for the conditional densities follow by taking the joint Radon–Nikodym derivative against $\pi$ times Haar and disintegrating. On the product law $\pi\otimes Q$ the trial joint likelihood is $\ell(h,u)=q_h(u)/q(u)$ almost everywhere. Write $E=\{\ell>e^s\}$, $s>1$. Then
\[
 \begin{aligned}
 \mathcal A(W,Q)
 &\le\sqrt{\eta}+\mathbb E_T\sqrt{w_*(U)/q(U)}\\
 &\le\sqrt{\eta}+\sqrt{T(E)}
               + e^{s/2}\int \mathcal A(W_*,Q_h)\,\pi(dh)\\
 &\le\sqrt{\eta}+\sqrt{T(E)}+ e^{s/2-\kappa N}.
 \end{aligned}                                                       \tag{14}
\]
Indeed on $E$ use Cauchy–Schwarz and $\int w_*\le1$. On $E^c$ use $q_h/\sqrt q\le e^{s/2}\sqrt{q_h}$. This handles continuous labels and arbitrary reuse of a common code. By the same entropy integrand inequality, $I_T(H;U)=D(T\Vert\pi\otimes Q)\ge(s-1)T(E)$, trivially also for infinite information. Set $s=\kappa N$ and use $N\asymp n$, $k\asymp R+1$ and (12) in (14) to get (1).

## Checks, prior art and limits

* A constant label has zero information and forces vanishing affinity. For a discrete label, $I_T(H;U)$ is at most its Shannon entropy, so even a globally reused finite codebook must have exponentially many entries in $n$ for fixed positive affinity. One real label may encode such a codebook. Parameter dimension alone places no such constraint on information. Strict positivity at each finite cutoff alone does not mean affinity stays bounded below.
* The class is nonempty even at affinity arbitrarily close to one for each fixed cutoff. Average the continuous slice density over fine product cells, giving a mixture of product Haar restrictions. Adding a small uniform Haar fraction to every factor restores strict positivity with arbitrarily small additional total-variation cost in finite dimension. The small mixture weight test also explains a square in (1). A trial using a good approximation with probability $p$ and a fixed product component otherwise has affinity at least $\sqrt p$ times that of the approximation, while the information is at most the binary entropy of $p$ plus $p$ times the good branch's information by the chain rule. This does not establish sharpness of the constants or of the range exponent.
* A law formed by duplicating the same latent data across regions could pass many marginal tests at little additional information. Here the cost of this dependence on the Wilson side is retained in (2), and the reference correlations survive in (7)–(9). Applying the argument to a target known only through single-patch TV convergence would leave (2) unjustified. Hard zeros can invalidate the one-link cancellation, as in [the separated-bit control](mesoscopic-markov.md#endpoints-objections-and-scope). Coherent sums of amplitudes can have interference terms outside this mixture setting.
* [Carlen and Cordero-Erausquin, v2](https://arxiv.org/pdf/0710.0870v2) give the entropy subadditivity and Brascamp–Lieb background. [Graczyk, Lapidoth and Wigger, §§1–2](https://www.isiweb.ee.ethz.ch/papers/docu/rgra-alap-mwig-2022-2.pdf) discuss conditional common information. [Yu and Tan, v3, Theorem 3 and Lemma 1](https://arxiv.org/pdf/1709.02168v3) treat the strong converse for memoryless synthesis. These are context. The local Wilson, exact-form and Gaussian kernel inputs are identified above. The layer selection with marked boxes, correlated precision comparison, spatial forest alignment and two changes of likelihood are derived here. No claim of priority, numerical certificate, Lean replay or external code import.
* This is a weak-coupling obstruction to approximating the raw periodic spatial marginal. There is no sector restriction, reflection reconstruction, vacuum projection or comparison to the physical time generator. The massless reference itself produces the crossed penalty. Hidden soft sectors and phase mixtures are not excluded. On logarithmic running the tested separations shrink in physical units. Neither a correlation length at fixed physical distance nor a Yang–Mills spectral gap follows.
