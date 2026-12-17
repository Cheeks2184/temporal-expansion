# An exponential overlap obstruction on a whole Wilson slice

**Analytic theorem, [independently reviewed](../reviews/extensive-audit.md).** Use the periodic four-dimensional Wilson measure $\mu$, normalized Haar, oriented links, cost $\|1-U_f\|^2/2$ and matrix inner product of [the local comparison](maxwell-local.md). Fix the faithful finite-dimensional unitary representation of a positive-dimensional compact Lie group. Let $W$ be the raw link distribution on one spatial slice, with $V_3=L_1L_2L_3$ sites and time period $L_t$. For a positive almost everywhere trial density $Q$ with respect to product Haar, suppose every one-link conditional given all other spatial links depends only on links within radius $R$ in sites. Use periodic graph distance of initial sites of positively oriented links. No lower bound on the density, symmetry, regular variation of the couplings or gauge invariance of the trial is needed.

There exist $c,\eta>0$, depending only on the fixed representation, such that for all sufficiently large $\beta$, if an integer $M$ satisfies
\[
 \log\beta\le M\le\min_j L_j,\qquad
 M^{12}(\log\beta)^3\le\beta,\qquad (R+1)^4\le\eta M,                  \tag{1}
\]
with the minimum over all four axes, then
\[
       \mathcal A(W,Q)=\int\sqrt{dW\,dQ}
               \le \exp[-c\,V_3/(R+1)^3].                            \tag{2}
\]
The exponent is extensive at fixed range. No parity or divisibility is required. The proof pays for this strength by imposing a more restrictive relation of $R$ to $\beta$ than [the one-patch test](trial.md). It does not require a uniform error bound on the log likelihood of a time slice, nor independence across patches of the gauge field. An [independent information argument](../reviews/extensive-information.md) considers a wider range with a weaker remainder.

The proof uses a rare-event test in one layer, repeats that same event on many time slices, and compares the resulting event with a product Gaussian on a **sparse subset** of spacetime. It is important to compare probabilities multiplicatively. An additive error for the comparison of each individual patch would not suffice when $V_3$ is arbitrarily large.

## 1. Repeating an event at unequal time intervals

Let $T$ be the positive semidefinite transfer on the full raw-slice Hilbert space, including the gauge projection in its kernel, and $Z=\operatorname{Tr}T^{L_t}$. Its kernel is positive. For an event $E$ on one slice let $P$ be multiplication by its indicator. This projection need not preserve gauge-invariant functions. Fix an integer $d\le L_t/2$, write $L_t=md+r$ with $0\le r<d$, and put $p=L_t/d$. Then
\[
             W(E)^p\le\mu\{E\text{ at }0,d,\ldots,(m-1)d\}.            \tag{3}
\]
In fact $W(E)=Z^{-1}\operatorname{Tr}(T^{d/2}PT^{d/2}T^{L_t-d})$.
Schatten Hölder with exponents $p$ and $p/(p-1)$ gives
$W(E)^p\le Z^{-1}\operatorname{Tr}(P T^d P)^p$, using equality of the nonzero spectra of the two compressions. Let $A=P T^d P$ on the range of $P$. For every unit eigenvector $v$ with eigenvalue $\lambda>0$, scalar Jensen on its spectral measure gives
\[
          \langle v,T^{d+r}v\rangle
            \ge\langle v,T^d v\rangle^{1+r/d}=\lambda^{1+r/d}.
\]
Multiply by $\lambda^{m-1}$ and sum. The resulting upper bound on $\operatorname{Tr} A^p$ is $\operatorname{Tr}(A^{m-1} P T^{d+r} P)$, precisely the cyclic integral in (3) times $Z$. Compact Hilbert–Schmidt transfer and $m\ge2$ justify the traces. This also explains why divisibility by the desired sampling stride is unnecessary.

## 2. A product-Gaussian test robust to erased patches

Set $L=\max\{L_0,\lceil R+1\rceil\}$, where $L_0$ comes from the [planar-curl calculation](../reviews/mesoscopic-markov.md). Fix a sufficiently large constant $D$ and take $k=D L$ rounded up. By decreasing $\eta$ in (1) we ensure $k^4\le M$. Constants in estimates below are independent of $D$ once it exceeds the fixed packing minimum. Partition all four periodic axes into intervals of $M$ to $2M$ vertices, giving open boxes $B$. In the three spatial directions pack a product grid of disjoint $k$-cubes, with gaps and margins at least $10k$ in each parent interval. There are $n\asymp V_3/k^3$ such cubes. Use identical spatial positions at every time.

Read each patch as raw tree bonds and the scaled logs of the tree-fixed chords, flagging chart failures. Use an ordered coordinate tree with direction 3 last. Denote by $\Gamma$ the single-patch law of independent tree Haar and the spatial Gaussian cycle readings. For **every** subset $A$ of the $n$ patches, the projected trial satisfies
\[
       \mathcal A(Q_A,\Gamma^{\otimes |A|})
                   \le \exp[-c_0 |A|(k/L)^3].                          \tag{4}
\]
For this use [the audited conditional Gaussian bound](../reviews/mesoscopic-audit.md#checks-on-the-single-trial-argument). The separated sets $X,Y$ in all retained patches together have conditional independence under the trial given the other retained links. Each interior one-link conditional survives this marginalization by the tower property. Positivity allows one to change the $X$ coordinates successively in the density ratio with two choices of $Y$. This gives the conditional product property across the **two unions**, even if within a union the trial correlates every patch. The Gaussian conditional precision is a direct sum across patches. The squared Frobenius lower bound for its whitened cross matrix adds over them, so the determinant argument gives (4). Raw tree variables are retained in the conditioning and failures contribute zero to affinity.

For each $|A|\ge n/2$ choose an event $E_A$ where the projected trial density dominates the product Gaussian density, using their sum as dominating measure. Then $Q_A(E_A^c)$ and $\Gamma^{\otimes |A|}(E_A)$ are bounded by the right side of (4), since the sum of these two errors is the integral of the lesser density. On the full slice let $E$ require $E_A$ for **all** such $A$. Thus
\[
                Q(E^c)\le 2^n e^{-c_0 n(k/L)^3/2}.                   \tag{5}
\]
If we see only one set of at least half the patches, $E$ still implies its own test. This permits a mask chosen from the Wilson configuration. No independence of that mask and the readings is assumed.

## 3. A simultaneous comparison on good boxes

Use stride $d=16k$ in (3). Discard positions within $6k$ of either end of a parent time interval, leaving $m'\asymp L_t/k$ time positions. Indeed each boundary removes only a bounded number and $k/M\to0$. At each retained position take the corresponding spatial cubes as the first time slices of $k^4$ open patches. They have disjoint collars of width $2k$ inside their parents. There are $n m'\asymp V/k^4$ patches in total, $V=L_t V_3$. Each parent contains at most $C v_B/k^4$ of them. We need the following comparison, uniform in the binary mask of good boxes.

Call $B$ good when $\beta S_B\le K v_B\log\beta$ for a sufficiently large fixed $K$, with $S_B$ the sum of its internal face costs. Let $v_-$ be the sum of the bad boxes' vertex counts. For a specified mask and any event $F$ depending only on the readouts from the good patches,
\[
  \mu(\text{mask},F)
   \le \exp[C V/M-c_1 v_-\log\beta]\,G_{\rm box}(F).                   \tag{6}
\]
Here $G_{\rm box}$ is obtained by taking **independent** standard Gaussian exact curvatures in the good parent boxes, restricting them to the indicated patches, reading the spatial cycles, applying independent constant Haar conjugations on the patches and adjoining independent spatial tree Haar variables. No independence within a parent is asserted.

First integrate out the cut links. By (4) and (6) in [the normalization proof](maxwell-scale.md#2-a-lower-bound-with-the-exact-number-of-cut-links), the remaining Wilson density against internal Haar is bounded above by
\[
               e^{C V/M}\prod_B J_B^{-1}e^{-\beta S_B}.              \tag{7}
\]
In fact the number of unmatched interface links is $O(V/M^4)$, hence their residual logarithm is $O(V/M)$. On bad boxes bound the integral by $\exp[-K v_B\log\beta]/J_B$. Since $J_B\ge e^{-C_G v_B\log\beta}$, choosing $K>C_G+1$ suffices. We now give the pointwise change on good boxes, where the previous **mean** estimates would not by themselves prove (6).

Use the ordered coordinate tree of $B$ with time first and direction 3 last. Each global chord has a filling by at most $C M$ squares with bounded multiplicities, by the strip construction. Put $\delta=\sqrt{\log\beta/\beta}$, suppressing fixed factors depending on $K$. On the good set
\[
 \Big(\sum_{f\subset B}\|1-U_f\|^2\Big)^{1/2}\le C M^2\delta,\qquad
 \max_e |a_e|\le C M^{5/2}\delta=:b_0                               \tag{8}
\]
for the unscaled gauge-fixed logs, by Cauchy–Schwarz along each strip. All are in the chart. Enlarge each patch to the box of side $5k$ with that patch in the middle, and put an ordered tree on the enlargement, rooted at the lower corner of the inner patch. The paths move coordinates in order towards the target in either sign. They restrict to the desired tree on the patch and contain every global tree edge of the enlargement, since it avoids the lower plane in the last coordinate. Its local tree-fixed logs $a'$ also obey (8) by the shorter strips. Let $b'$ be the **linear** fixing of $a$ on this local tree. Set $h=a'-b'$. This vanishes on the local tree. The group conjugator on any face has distance at most $C k b_0$ from one. The first-order product expansion gives
\[
       \|d_1 h\|_\infty\le C(b_0^2+k b_0 M^2\delta)
                         \le C M^5\delta^2,\qquad
       \|h\|_\infty\le C k M^5\delta^2 .                               \tag{9}
\]
The first bound uses $d_1b'=d_1 a$, the fact that conjugation changes $U_f-I$ by at most $C k b_0\|U_f-I\|$ and $k\le M^{1/4}$. For the second apply the linear strip filling to $h$.

Use an edge-midpoint cutoff $\chi$ equal to one on the inner patch, zero at distance less than one from the outer boundary and Lipschitz with constant $C/k$. Replace $a$ by $\widetilde a=a+\chi h$ inside these disjoint enlargements and leave it unchanged elsewhere. The global tree stays zero. The linear readings in each inner patch are exactly $a'$. Subtracting a common face-center value of $\chi$ in the curl estimate gives
\[
      \max_f\|(d_1\widetilde a)_f-(U_f-I)\|\le C M^5\delta^2,            \tag{10}
\]
in the global frame. The collar factor $1/k$ cancels the extra $k$ in (9). The average of $\|1-U_f\|$ over the parent is bounded by $C\delta$ from its defining action bound. Therefore
\[
  \left|\tfrac\beta2\|d_1\widetilde a\|_2^2-\beta S_B\right|
    \le C v_B\beta (M^5\delta^3+M^{10}\delta^4)\le C v_B/M.             \tag{11}
\]
The last inequality is precisely where the higher power of $M$ in (1) enters.

Keep the local tree variables fixed and vary each other chord separately. Its derivative is the convex combination with weights $1-\chi_e,\chi_e$ of identity and the derivative of log after left and right group translations. The translations are fixed and of size $O(k b_0)$ in this step. Throughout the product of balls in (8) the chord derivative differs from identity by at most $C k b_0=o(1)$, by smoothness in the chart. Integrating the difference from identity on a line segment gives injectivity for each fixed choice of tree variables. All other diagonal blocks are identities, so the triangular change is injective and its absolute log Jacobian is at most $C v_B k b_0\le C v_B/M$. The original chart Haar correction satisfies this bound as well. Thus (7) on a good box pushes forward under $\sqrt\beta\,d_1\widetilde a$ with density at most $e^{C v_B/M}$ relative to standard exact curvature.

Finally the actual joint law restricted to a mask is gauge invariant because every face cost is. Average the test over independent Haar vertex changes on the disjoint spatial patches. At fixed configuration these changes produce independent Haar tree links and an independent Haar conjugation on all chords of each patch, by recursion from its root. Relative to the global frame the original orientations at the patch roots are absorbed in these conjugations. Extending the positive integral from the image of the good sets to the full Gaussian spaces gives (6). This step is valid for arbitrary trial tests, including gauge-breaking ones. We do not drop unobserved relative frames by asserting they have no effect.

## 4. Removing interpatch correlations at bounded cost per patch

For the same good patches write $\Gamma_{\rm prod}$ for independent copies of $\Gamma$. We claim, with some $\theta>0$ fixed,
\[
             G_{\rm box}(F)\le
                   \exp[C(V/M+nm')]\ \Gamma_{\rm prod}(F)^\theta .     \tag{12}
\]
Work first on the direct sum of exact four-dimensional patch spaces before spatial projection, random rotations and Haar attachment. Write $\Sigma$ for the joint covariance using the parent projections and $\Sigma_0$ for the block diagonal covariance using the infinite projection $P$ separately on every patch. Both are bounded above by identity and below by $cI$. Indeed [the bounded right inverses](maxwell-local.md#3-a-dimension-independent-restriction-estimate) can all be used at once since the extension collars are disjoint.

Replace in each parent its projection by the compression of the infinite projection, keeping all correlations within that parent and independence between parents. By [the boundary trace calculation](maxwell-local.md#4-entropy-per-patch-and-the-infinite-comparison) the difference after restriction is a positive contraction of trace at most $C V/M$, so its squared Hilbert–Schmidt norm is at most $C V/M$. To remove the remaining off-diagonal blocks use the fixed lattice bound
\[
                     |P(f,g)|\le C(1+|x_f-x_g|)^{-4}
\]
in basepoint coordinates on $\mathbb Z^4$. Indeed the Fourier symbol off zero is exterior multiplication by $\xi=(e^{ip_i}-1)_i$ followed in the composition by its adjoint on the right, divided by $|\xi|^2$. Derivatives of order $j$ cost $C_j |p|^{-j}$ near zero. Split with smooth dyadic cutoffs on annuli of radius $s\le1$. Their Fourier coefficients are bounded by $C s^4(1+s|x|)^{-5}$ by five integrations by parts in a largest coordinate of $x$ and the direct volume bound. Summation and the smooth remainder give the estimate.

For each face the squared kernel to all other patches in that parent sums to at most $C k^{-4}$ by the separation. There are at most $C k^4$ faces per patch. Consequently
\[
                     \|\Sigma-\Sigma_0\|_{\rm HS}^2
                               \le C(V/M+nm').                         \tag{13}
\]
This estimate would generally fail at order one per patch for touching cubes.

Let $g,g_0$ be the two centered Gaussian densities. The eigenvalues $\lambda$ of $\Sigma_0^{-1/2}\Sigma\Sigma_0^{-1/2}$ lie in a fixed compact interval in $(0,\infty)$. For sufficiently small fixed $\epsilon>0$ the log moment of $(g/g_0)^{1+\epsilon}$ under $g_0$ is the sum of
\[
 -\tfrac\epsilon2\log\lambda
             -\tfrac12\log(1+\epsilon-\epsilon\lambda).
\]
Each summand vanishes to second order at one and is bounded by $C(\lambda-1)^2$ on that interval. Use (13), Hölder and $\theta=\epsilon/(1+\epsilon)$. The estimate passes through the same randomized observation on both sides, since one can include the independent randomizers before applying Hölder. The independent Gaussian readings are invariant under independent constant conjugations. This proves (12).

## 5. Counting masks and passing back to one time

Let $F_*$ require $E$ at the $m$ times in (3). There are at most $2^{C V/M^4}$ parent masks. If $v_-\ge c_2 V$ for a sufficiently small fixed $c_2>0$, (6) alone bounds $\mu(\text{mask},F_*)$ by $\exp[C V/M-c_3 V\log\beta]$, taking the trivial event there. Otherwise the number of erased patches is at most $C v_-/k^4\le nm'/4$, by the packing bound. At least half the retained time positions therefore have at least $n/2$ good spatial patches. In each such layer choose $A$ to be its good patches. Then $F_*$ implies their $E_A$ tests. Apply (6) and (12) to just that conjunction, which reads only good patches. Its product probability is bounded by $\exp[-c_4 nm'(k/L)^3]$ by (4)–(5) and independence **only under the comparison product**. Thus, after summing masks,
\[
 \mu(F_*)\le e^{-c_5 V\log\beta}
   +\exp[C V/M+C nm'-c_6 nm'(k/L)^3] .
\]
Since $V/M\le C nm'$ whenever $k^4\le M$, first choose $D$ large enough that $(k/L)^3$ absorbs the two positive terms and the $2^n$ in (5), then choose $\eta$ small enough to enforce $k^4\le M$. Equations (3) and (5), with $m'\asymp m\asymp L_t/k$, give
\[
                W(E)+Q(E^c)\le \exp[-c_7 V_3/L^3].
\]
All absolute factors can be absorbed for large $\beta$ since $V_3/L^3\to\infty$. Cauchy–Schwarz on the event and its complement proves (2). In particular the argument does not divide the cost of one bad box by the volume of the torus while assuming that no such box occurs.

## 6. Consequences for trials and hidden variables

Let $N=V_3/(R+1)^3$. If $Q$ is a mixture of $J$ admissible trial densities, subadditivity of square root yields $\mathcal A(W,Q)\le\sqrt J e^{-cN}$. For any standard Borel hidden label $H$, let $U$ have admissible conditional density $q_h$ given $H=h$, with mixture $q$ and $w$ the Wilson slice density. Then
\[
                   I(H;U)\ge (cN-1)
                       [\mathcal A(W,Q)-e^{-cN/2}]_+^2 .               \tag{14}
\]
Indeed write the affinity as $\mathbb E_{H,U}\sqrt{w(U)/q(U)}$. On $q_h/q\le e^{cN}$ the contribution is at most $e^{cN/2}\int\mathcal A(W,Q_h)d\pi(h)\le e^{-cN/2}$. The rest costs at most the square root of its trial probability. The divergence of the joint law from $\pi\otimes Q$ is at least $cN-1$ times this probability, since $r\log r-r+1\ge(cN-1)r$ on $r>e^{cN}$ and is everywhere nonnegative. The bound concerns joint information under the trial. A single continuous label can carry unbounded information.

By [the kernel inequality](trial.md#2-an-obstruction-for-the-actual-wilson-law), normalized trial amplitudes whose squared density satisfies the positivity and conditional locality hypotheses above have exponentially small thermal overlap, independently of their phases. For odd as well as even $t=L_t\ge2$, the normalized transfer kernel has Gram vectors $Z^{-1/2}T^{(t-2)/2}T(\cdot,x)$ with squared norm $w(x)$, so its absolute value at $(x,y)$ is at most $\sqrt{w(x)w(y)}$. For the exact positive top eigenfunction $\phi_0$ with thermal weight $p_0$, $\mathcal A(W,|\phi_0|^2dx)\ge\sqrt{p_0}$. Thus **if** the high-purity test succeeds, any such local-mixture description of its top state incurs the extensive information cost. This is not a contradiction. The true wavefunction can be nonlocal and still come from a local transfer. The bound gives no estimate of $p_0$ without a trial approximation. A low-energy effective action for coarse variables need not approximate all microscopic links in affinity.

**Verification.** The [audit](../reviews/extensive-audit.md) records the pre-clarification hash. Run `python3 ym/experiments/replication.py` for [60,480 integer comparisons](../experiments/replication.py) of (3), including 21,840 nondivisible cases, plus an ill-conditioned example with noncommuting compressions and a counterexample without spectral positivity. These finite checks do not certify the theorem.
