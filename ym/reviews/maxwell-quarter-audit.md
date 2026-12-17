# Audit of the quarter-power Wilson comparison

**Independent analytic review, GPT-6.3 Astra, 16 December 2026.** I checked [the scale report](maxwell-scale.md), SHA-256 `7223db4e3c7c71bacf8adb6c64c368fd9faf3d8fb6bc8922a12546a824dab483`, at checkout `aa4573ba280e598dab1d5838d7aaaec297a0971c`. Its supporting [local proof](../proofs/maxwell-local.md) has SHA-256 `631a088d593afda5a78a807c87f83c268cec9af53ac0feb9a4b8af9277c6ab8e`. The first file was uncommitted. I audited §§1–2 and §§4–6, including the estimates needed from the local proof. This is a mathematical check without numerical or formal certification.

**Verdict.** I find no blocking error in (A), including odd periods, $M^4=\beta$ when integral, and any one prescribed patch tree. The endpoint uses a mean error estimate in the partition integral and cancellation of a cubic term after changing the Gaussian tree. A **separate proposed strengthening** in Part II removes the logarithm for $\log\beta\le M\le\beta^{1/4}$. It needs independent review. The suggested cubic-in-length fourth moment alone leaves a mixed term too large. Averaging that term along the last axial coordinate suffices.

Use a fixed compact matrix Lie group $G\subset U(d)$ of positive dimension $h$, a faithful representation, product probability Haar on positive links, inverse on reversal, and the full periodic law with density proportional to $\exp(-\beta\sum_f s_f)$. Each unoriented face appears once, $s_f=\|1-U_f\|^2/2$ in the normalized real Hilbert–Schmidt metric. Set $t=\beta^{-1/2}$, $L=\sqrt{\log\beta}$, $u_f=t^{-1}\|1-U_f\|$ and use scaled logs throughout. All lengths count lattice sites. Take rectangular sides $N_j\ge M$, $2\le k\le M/4$ and $M\le\beta^{1/4}$. The output is the vector of chord logs in one rooted gauge on an embedded open $k$-cube, in a fixed small invariant chart with failures marked. The target reads linear cycles of the restriction of infinite exact Gaussian curvature, with independent orthonormal colors. Constants may depend on the representation and chart, uniformly in the prescribed tree. The tree and location are fixed independently of the sample.

## I. Checks on the submitted estimate

I recover the supremum-over-events bound
\[
 d_{\rm TV}\le \min\{1,C\sqrt{k^4L^2/M}\}.                                      \tag{1}
\]
For the nontrivial case impose $k^4L^2\le M$. In particular $N_j\ge\log\beta$. There is no uniform one-face assertion here for arbitrary fixed tiny periods at arbitrarily large $\beta$.

### Reflections, strips and the good event

At a site seam the tangential links are shared variables. The weights entirely on it occur once. At a bond seam all normal links cut by it are integrated before pairing the halves. The tangential kernel before gauge averaging is positive by the real tensor series of $\exp(\beta(X,Y))$ for each link, including the scalar factor $e^{-\beta}$. A simultaneous endpoint gauge change acts orthogonally on the feature space. Averaging one argument over the seam gauges therefore inserts a self-adjoint projection. Products of such kernels are positive. With the shared variables held fixed, the remaining factors on the two sides are reflected copies. This proves the needed reflection inequalities also for vector tests, using real and imaginary parts separately. No gauge invariance of a half-path is necessary.

For an odd period $2m+1$, a site seam opposite a bond seam leaves $m$ full normal steps in each half. In the transverse doubling starting at a bond seam there are $m$ private layers and one shared site layer. At most $m$ private layers are requested. For an even period $2m$ one can use all $m$ steps between site seams or all $m$ layers between bond seams. In particular a face spanning the reflection axis is doubled around an end **site**, never across a forbidden cut link. Directions treated earlier can already fill their periods. The next reflection still has the stated support. Thus the number of distinct copies exceeds $V/16$, $V=\prod N_j$, and the half-action insertion is bounded by $Z(\beta/2)/Z(\beta)$ after taking the corresponding power.

The lower ball bound costs $3V+1$ powers of $t^h$ after one tree fixing. For the upper bound, retaining only mixed faces along the open chain in one direction of period $N$ yields $3V(1-1/N)$ powers by leaf integration. The log ratio divided by $V$ is bounded by $C(1+L^2/N+L^2/V)$. Faithfulness isolates the identity minimum even for disconnected groups. Consequently $\mathbb E e^{u_f^2/4}\le C$ and the good event $E_B=\{\max_{f\subset B}u_f\le C_0L\}$ has complement probability at most $\beta^{-10}$ for large fixed $C_0$ in each open box of sides in $[M,2M]$. No union over the torus is needed.

For the strip take the three-side path $P$ and short seam link $S$ between the same endpoints. Writing $\theta$ for geometric reflection, the squared distance between $P$ and $\theta P$ has the doubled loop law. The reflected inner product of $P-S$ with itself is nonnegative, so its expected doubled squared distance is at most twice the original one. This gives the second moment in (I) directly. At $2r=N$ the doubled word can wind and return, with a shared far short side. One may simply restrict to $2r<N$ since the required lengths are $<N$. Binary subdivision uses bi-invariance, telescoping and the $L^2$ triangle inequality. Reflection precedes all conditioning. In an ordered axial tree, commuting the extra step of an edge through each later coordinate run costs one such strip. This works on either side of an interior root by cancelling inverse steps. The bounds (J) and (K) follow, with a factor at most two on nonnegative expectations after conditioning.

### Opening cost and entropy signs

The lower bound for $Z$ uses one tree per box. Transformed cut variables are independent Haar conditional on the original tree variables. This includes wraps from a box to itself. Every internal edge of a crossing face is a boundary edge. Under the scaled unit-ball restrictions its action contribution in that face is bounded after multiplication by $\beta$. In the ordered tree each chord has a signed strip filling of squared norm $O(M)$, hence variance $O(M)$ per color. Pinning boundary chords to zero reduces covariance, and the pinned curl covariance is a projection. The two Gaussian cutoffs together have probability at least $1/2$ per box by a union bound. On adding independent symmetric bounded boundary coordinates, the expected interior–boundary cross term is zero and boundary quadratic energy is $O(v_B/M)$, where $v_B=|B|$.

For $r$ pinned chords the determinant factor relative to $J_B$ is $(\det H_B/\det H_{II})^{h/2}$, times a fixed ball-to-Gaussian volume factor to the power $r$. Here $H_{II}$ is the free principal minor. Minimization gives the Schur spectrum in $[cM^{-8},C]$ by (3) of the local proof. This costs $O(r(1+\log M))$ in negative log. The pointwise error $tML^3$ need not fit (D). Jensen with the truncated pinned Gaussian and boundary balls works because the mean absolute errors per site are at most
\[
 C(tM+t^2M^2+t\sqrt M).
\]
Indeed the scaled four-link product error is $O(t\max|a|^2)$, the scaled curl has bounded second moment and the scaled chords have fourth moments $O(M^2)$. Cutoffs cost a constant factor in those moments. This gives (D) after the $O(VL^2/M)$ cut Haar cost.

For $p_B=\mu(E_B)$ the disjoint entropy split contributes $-H_2(p_B)$ and $p_B$ times the good conditional cost, plus a nonnegative bad conditional cost. Upon mapping $a\mapsto b$ the density in the **old** variables equals the new density composed with the map times $|\det Db|$. The signs in (G) are thus $+\log|\det Db|$, $-\sum\log(j(ta_e)/j_0)$ and $-\log J_B$. In the sum one pays at most $\sum_B (1-p_B)|\log J_B|$ for replacing $p_B\log J_B$ by $\log J_B$. The bound $|\log J_B|\le Cv_BL^2$ suffices. The linear change of tree is unimodular because both cycle transformations are integral inverses. Using a different tree to lower bound $Z$ causes no change of $J_B$.

### Collar, locality and extraction

Away from the bottom plane of the last coordinate, all global tree links inside a collar are last-direction links. The local tree contains every one of them. A collar of side $5k$ accommodates the cutoff with zero values on its outer boundary edges, so no face outside the collar has a changed edge. The $6k$ product grid permits $\gtrsim v_B/k^4$ copies since $k/M\to0$. With local transports $e^{tz_x}$ and local chord logs $c_e$, put $\Delta_e=c_e-a_e-z_x+z_y$ for $e=(x,y)$. On global tree edges $z_x=z_y$ and $a_e=c_e=0$. On $D_i$ the curl of $b=a+\chi\Delta$ is exactly $dc$. This last equality would in general fail for a direct linear reading of $da$.

For a free local tree edge oriented away from the root, $b_e=(1-\chi_e)a_e+\chi_e(z_y-z_x)$ and $z_y=t^{-1}\log(e^{tz_x}e^{ta_e})$. Its diagonal derivative holds $z_x$ fixed. For a local chord both transports are held fixed. The order by increasing tree depth, then chords, gives triangular blocks. On the larger product of balls $|a_e|<C'ML$ the whole path length in unscaled norm is $O(tkML)=o(1)$. Thus every diagonal derivative is within $Ct(|a_e|+|z_x|+|z_y|)=o(1)$ of the identity, also for the local chord formula on that larger domain. Straight segments in the current ball and induction prove injectivity without convexity of the good event. The expected absolute log determinant costs $O(v_Btk\sqrt M)$. Fixed global tree edges carry no variables.

The identity $e^{tz_y}=e^{tz_x}e^{ta_e}e^{-tc_e}$ gives (M) with the indicated minus sign on $c_e$ in the product. The nonlinear remainder vanishes at $a_e=c_e=0$ for every small $tz_x$. In particular the useful bound
\[
 |\Delta_e|/k\le Ct\big(|a_e|^2+|c_e|^2+|z_x/k|^2\big)                         \tag{2}
\]
follows by Young's inequality. The second moments of these three scaled variables are $O(M)$ and their squared maxima are $O(M^2 L^2)$. The face-center subtraction in (L) leaves $O(|\Delta_e|/k)$ on each edge. The convex combination of the two linear curls has norm at most $u_f+Ct\sum_{e\subset f}(|a_e|^2+|c_e|^2)$ because the group face has the same norm in each gauge. No common frame is required in this transition. With the resulting nonnegative excess $R_f$, the lower bound in (G) loses at most
\[
 \mathbb E_{\eta_B}(u_fR_f+R_f^2/2)\le C(tML+t^2 M^3L^2)\le C L^2/M,
 \qquad \eta_B=\mu_B(\cdot\mid E_B).
\]
Only this side of the action inequality is needed. Here $t\le M^{-2}$ and $k\le M^{1/4}$ also absorb the Jacobian and Haar costs.

The local proof's restriction argument applies to $db$ on the exact space. The minimum-norm primitive has norm at most $Ck\|f\|_2$ by the sine gap on the edge factor of the product Laplacian. Folding and cutting off over width $k$ then extends $f$ at bounded norm, giving the common lower covariance bound. Whitening disjoint restrictions costs a bounded factor in the sum of squared maps. Conditional Jensen on the Gaussian-smoothed relative scores and entropy dissipation give the same factor in the entropy sum. The positive covariance difference has total trace per color
\[
 1+\tfrac12\sum_j v_B/n_j-\tfrac12\sum_{j<l}v_B/(n_jn_l)
\]
for box sides $n_j$, by rank three at nonzero momentum and six equivalent orientations. This controls the sum of Gaussian comparison entropies. Averaging their **sum with** the restriction entropies selects a single patch. Random simultaneous conjugation preserves the individual patch law here because both laws are invariant, so averaging a test over the group gives equal orbit averages. This reasoning would not justify separate random rotations in a multi-patch vector. Remove the good event before translating to the desired patch.

### Arbitrary tree and the cubic cancellation

The common root is essential for the stated Jacobian proof. One may first reroot the ordered law by the orbit argument. With a fixed common root, gauge fixing again to the original tree inverts the group map exactly. Both fixings push product Haar to product chord Haar. On the successful chart the curvature-to-curvature Jacobian is therefore $\prod j(tA_e)/\prod j(tV_e)$ on the respective chord sets, since the two linear curl determinants have equal absolute value. The scalar $t^h$ factors cancel. Here $F$ is the compressed infinite Gaussian, $A,B$ its ordered and prescribed linear primitives, $V$ the new group logs, $\Psi=dV$, and $K$ the bounded inverse covariance on the exact subspace. Using the full ambient inverse would be invalid.

For each prescribed chord the linear current after cancelling the shared path is simple, of length at most $k^4$. Pair it with the minimum-norm primitive to obtain a standard deviation at most $Ck^3$. The ordered strip bound gives $C\sqrt k$ instead. The symmetric event (O) thus follows with failure probability $\le\beta^{-10}$. For the **nonlinear** path expansion one can retain the entire rooted word of length $O(k^4)$ including the return. Its sum of scaled input norms is at most $R=Ck^{9/2}L$. In a submultiplicative matrix norm the degree-$j$ absolute sum is bounded by $(CtR)^j/j!$. Thus $|V_e-B_e|\le CtR^2$. The bounds $tR=o(1)$ and $tk^6L=o(1)$ give $|V_e|\le Ck^3L$ and keep the input and output in small charts. Injectivity and the Jacobian formula hold on a neighborhood of the event.

For a fixed oriented face start the product at $x$. The gauged word is $T_x U_f T_x^{-1}$. Writing $Z_x$ for the path sum and $P_2$ for the quadratic part of the scaled log product after factoring out $t$, I get
\[
 \Psi_f=F_f+tQ_f+D_f,\qquad
 Q_f=P_2(A|_f)+[Z_x,F_f]-P_2(B|_f).
\]
The signs follow from expanding the conjugation on the input side and subtracting the output log correction. The leading error from the replacement of $V$ by $B$ in the quadratic term is bounded by $Ct^2 k^3 L R^2$. The adjoint remainder against $F$, the mixed product and the cubic link remainders are bounded by $Ct^2(R^2L+RkL^2+k^9L^3)$. Hence $|Q_f|\le Ck^6 L^2$ and $|D_f|\le Ct^2 k^{12}L^3$. To avoid a domain convention one can extend $K$ by zero on the orthogonal complement, or differentiate the exact output at $t=0$ to see $Q$ is exact.

In the KL divergence of the **pushed** conditional Gaussian the Jacobian now has a minus sign. The normalizer contributes $-\log\Gamma(E)$. The only first-order quadratic-energy contribution is $t\langle F,KQ(F)\rangle$, odd under $F\mapsto-F$ even after conditioning on (O). No such symmetry of the Wilson sample is needed. The remaining energy is bounded above in mean by $Ck^4t^2k^{12}L^4$ using the bounded operator norm of $K$ and $tk^6L=o(1)$. The log Jacobian adds at most $Ck^4tk^3L$. Both fit $Ck^4L^2/M$ because $k^4L^2\le M$ and $t^2M^4\le1$. Taking the absolute value of the odd term before integration would not give this endpoint. Pinsker and removal of the Gaussian cutoff finish the tree comparison. The deterministic map on failed axial inputs need only agree on the successful region. Output failures remain marked. For the actual law the extra failure probability is bounded by $\mu(E_B^c)$ for the selected box. This proves (1).

## II. Proposed removal of the logarithm

Here is a separate derivation for review. I obtain
\[
 \boxed{\quad \log\beta\le M\le\beta^{1/4}
 \quad\Longrightarrow\quad d_{\rm TV}\le \min\{1,C\sqrt{k^4/M}\}.\quad}        \tag{3}
\]
Assume $k^4\le M$. Keep the same large chart cutoffs $C_0 L$ on $u_f$ and the symmetric Gaussian event (O). Their only roles now are to make the changes of coordinates legitimate and to control failure probabilities. I use two moment suggestions from the assignment, the boundary method of the [integrated review](maxwell-integrated.md) (SHA-256 `867b242ead9d201bf730f0ad5a2b4ccdee0c2076d7d76f82f8d57af5f46cfe85`) and the Gaussian Green estimate in the [companion proof](../proofs/maxwell-scale.md) (SHA-256 `fecdae7ce0664f64802d6fbadea0e118a62fe9e064efa378015f359c4bd7c2d0`). I detail the changes because substituting $M=\beta^{1/4}$ in the latter proof's absolute estimates would fail.

### Two moment bounds

**Dyadic fourth moment.** In the real matrix Hilbert space put $X=P-S$, $Y=\theta X$, $a=|X|$, $b=|Y|$, $q=(X,Y)$. Pointwise,
\[
 |X-Y|^4+8abq\le4(a^4+b^4).
\]
Indeed the left side is $a^4+b^4+2a^2b^2+4q^2-4(a-b)^2q$. Using $|q|\le ab$ leaves slack at least $(a-b)^2(3a^2+2ab+3b^2)$. Reflection positivity applied to $|X|X$ gives $\mathbb E abq\ge0$. Thus doubling multiplies the fourth moment by at most eight. The one-face start is $O(t^4)$ and the sum of $r_i^{3/4}$ over distinct binary parts of $r$ is $O(r^{3/4})$. Therefore
\[
 \mathbb E\|1-U_{1\times r}\|^4\le Ct^4 r^3,\qquad 1\le r<N.                  \tag{4}
\]
After conditioning, axial strip products and path sums give
\[
 \mathbb E_{\eta_B}|a_e|^4\le CM^3,\qquad
 \mathbb E_{\eta_B}|c_e|^4\le Ck^3,\qquad
 \mathbb E_{\eta_B}|z_x/k|^4\le CM^3.                                       \tag{5}
\]
These use Lipschitz logs in the chart and Minkowski for the $O(k)$-edge path. In particular (2) now implies $\mathbb E_{\eta_B}R_f^2\le Ct^2M^3\le C/M$. Cauchy–Schwarz alone on $u_fR_f$ would still cost $O(tM^{3/2})$.

**Simultaneous parallel faces.** For any subset $F_0$ of the $V$ translates of one face orientation, let $Z_{F_0}$ halve its couplings. I get
\[
 \mathbb E_\mu \exp\big(\tfrac14\sum_{f\in F_0}u_f^2\big)
 =Z_{F_0}/Z\le (Z_{\rm parallel}/Z)^{|F_0|/V}\le C^{|F_0|}.                   \tag{6}
\]
For one axis of period $n$ split the marked set by its $n$ layers. If the axis spans the face, each layer specifies modified temporal couplings in one step. The corresponding transfer $Q_i$ is positive by the same kernel and gauge projection argument as for a bond seam, with the two spatial half-weights. Different bonds may have different nonnegative couplings. If the axis is transverse, the modification is a positive slice multiplier $g_i$ and we take $Q_i=T^{1/2}g_i T^{1/2}$ for the original positive transfer $T$. In either case the partition integral is $\operatorname{Tr}\prod_i Q_i$ in cyclic order. The bounded kernels are Hilbert–Schmidt. In the slice case $T^{1/2}$ is Schatten four and each $g_i$ is bounded at fixed cutoff, so $Q_i$ is Hilbert–Schmidt too. Cyclic traces and Schatten Hölder for $n\ge2$ give
\[
 Z_{F_0}\le\prod_{i=1}^n(\operatorname{Tr} Q_i^n)^{1/n}.
\]
Each factor before its power corresponds to copying the layer through this axis. Iteration over all axes averages log partition functions over one selected base point per branch, each of weight $1/V$. The final marking is either the whole parallel class or empty. This proves (6) by $Z_{\rm parallel}\le Z(\beta/2)$ and the partition ratio in Part I. There is no assumption of independence, commutativity of transfers, positive association, or even periods.

### The mixed term by column averaging

In the global ordered gauge every link in direction 4 is one. For a fixed horizontal edge location and orientation $h_0$, write $a(h_0,r)$ for its log at height $r$. On $E_B$, adjacent copies satisfy
\[
 |a(h_0,r+1)-a(h_0,r)|\le C u_{(h_0,4),r}.                                 \tag{7}
\]
In fact the vertical face is the relative product of the two horizontal matrices up to inversion or conjugation, and the unscaled log map is Lipschitz. No linear Stokes approximation enters (7).

Fix **any** vertical column $f_r$ of parallel faces by holding their first three base coordinates and orientation fixed. The horizontal edge location $h_0$ can be unrelated to this column. For any subset of its allowed heights and any legal heights $s_r$ with $|s_r-r|\le C_*k+2$ for a fixed $C_*$, I claim
\[
 \sum_{r\ {\rm selected}}\mathbb E_{\eta_B}
              [u_{f_r}|a(h_0,s_r)|^2]\le CM^2.                              \tag{8}
\]
Partition the full face column into intervals $I$ of lengths $m\asymp\sqrt M$ by merging any short last piece. Let $I^+$ include every possible $s_r$ for $r\in I$, clipped to the box. Its length is $O(\sqrt M)$ since $k\le M^{1/4}$. For $A_I=\max_{s\in I^+}|a(h_0,s)|$, (7), Minkowski and the one-face moments imply
\[
 \mathbb E_{\eta_B} A_I^2\le C(M+|I^+|^2)\le CM,\qquad
 \mathbb E_{\eta_B} A_I^4\le C(M^3+|I^+|^4)\le CM^3.
\]
Use one starting edge and (J), (5) for these estimates. By (6), $S_I=\sum_{r\in I}u_{f_r}$ satisfies $\Pr_{\eta_B}(S_I>v)\le 2 C^m\exp(-v^2/(4m))$ since $S_I^2\le m\sum u_{f_r}^2$. Hence $\mathbb E_{\eta_B}[S_I^2\,1_{S_I>C_1m}]\le C m^2e^{-cm}$ for large fixed $C_1$. Splitting at $C_1m$ and using Cauchy–Schwarz only on the tail gives
\[
 \mathbb E_{\eta_B}(S_I A_I^2)
 \le C m M+C m e^{-cm/2}M^{3/2}\le C mM.
\]
Summing the intervals proves (8). This argument is uniform even for $k$ bounded, when a single collar may be too short to use a concentration estimate inside it.

For clarity, use a product grid of collars with identical horizontal placements at each occupied vertical level. The $a_e$ terms in $R_f$ use (8) with $s_r=r$ or $r+1$, or vanish for vertical edges. For the $c_e$ terms use $\mathbb E_{\eta_B} u_f |c_e|^2\le C k^{3/2}\le CM$ by (5). The remaining $z_x$ in (2) satisfies
\[
 |z_x/k|^2\le \frac Ck\sum_{h_0\in\mathcal P(x)} |a(h_0,r_Q)|^2.
\]
Here $r_Q$ is the height of the collar's root. The path first makes at most $Ck$ horizontal steps at this height, then traverses identity vertical links. For each fixed face column and incident endpoint offset, the list $\mathcal P(x)$ of horizontal locations is the **same across the stack** whenever the collar term occurs, by the product grid and identical local root offsets. An incident endpoint can shift the height by one. Always $|r_Q-r|\le 5k+1$. Consequently (8) applies to each list entry on the selected heights with $s_r=r_Q$. Its $O(k)$ repetitions are absorbed by $1/k$. This accounts also for edges in the transition layer. There are $O(M^3)$ face columns, so
\[
 \sum_{f\subset B}\mathbb E_{\eta_B}u_fR_f
 \le CtM^5\le C v_B/M.                                                       \tag{9}
\]
Together with (5), this removes both logarithms in the collar energy estimate. The original mean Jacobian and Haar bounds already fit $Cv_B/M$.

### Boundary entropy at the larger endpoint

For the lower bound on $Z$ only, use a diameter-$O(M)$ tree of the cubical boundary, an **ordered axial tree of the strict interior** and one bridge. Pin the nontree boundary edges in scaled unit balls. The scalar Schur form dominates the Gram form of the curls of boundary faces alone. A closed boundary cochain is a gradient on this subdivided three-sphere and the tree kills that gradient. The boundary Gram matrix is integral and positive definite, so the determinant ratio is at least one. This avoids the factor $\log M$ per pin. Using just the global axial tree for this argument risks a disconnected boundary restriction.

For the free centered Gaussian with boundary pins set to zero, curls have bounded variance. Every strictly interior chord has variance at most $CM$ by its strip filling, since the tree path between interior endpoints stays inside. Every other free chord has variance at most $CM^2$. Indeed its simple cycle $j$ has $\|j\|_1\le CM$. Before pinning, its variance is $j^*\Delta_1^{-1}j$ since $d_1\Delta_1^{-1}j$ is the minimum-norm filling of this divergence-free current on the open box. The product sine and cosine basis gives squared eigenfunction suprema $O(M^{-4})$ and eigenvalues $\ge c|n|^2/M^2$ with $0<|n|\le CM$. Thus every inverse diagonal is at most $CM^{-2}\sum_{m\le CM}m=O(1)$ by shells, and the same absolute bound holds on all entries by positivity. Pinning can only decrease covariance.

The Gaussian probability of keeping all unscaled logs in a fixed small ball is at least $1-CM^4e^{-c\beta/M^2}\ge1/2$. Add the symmetric bounded boundary variables as before. On strictly interior faces the expected absolute Taylor error per face is $O(tM+t^2 M^2)=O(1/M)$. Faces meeting the boundary cost $O(tM^2+t^2M^4)=O(1)$ **each**, but there are only $O(v_B/M)$ of them. This count is important. Applying the weaker variance to every face would lose the endpoint. Mean log Haar cost per chord is at most $CtM$. The preceding Jensen and Schur estimates, together with the restricted transformed cut balls, now give
\[
 \log Z\ge\sum_B\log J_B-\tfrac h2 q\log\beta-CV/M,                           \tag{10}
\]
where $q$ counts all cut links.

For $b$ boxes there are $4b$ positive interfaces, including self-wraps. On each, choose a spanning tree of the transverse grid indexing its parallel cut links. Keep only the crossing squares joining cut variables along that tree, whose other edges are internal. Leaves integrate out at cost at most $Ct^h$ per tree edge. The disjoint forests give the following uniform bound for the cut integral $H$ with internal variables fixed,
\[
 \log H\le-\tfrac h2(q-4b)\log\beta+Cq .
\]
The joint internal density is $H e^{-\beta\sum_B S_B}/Z$. Thus the sum of marginal entropy-plus-action costs is at most $-\log Z+\mathbb E\log H$. The plus sign cancels the $q\log\beta$ contribution in (10) up to $2hb\log\beta=O(V/M)$ since $b=O(V/M^4)$ and $M\ge\log\beta$. The binary entropy and $p_B\log J_B$ replacement errors fit this budget. Use (9) **of this audit** and (5) for the conditioned marginal loss in (G) of the scale report. The selected box has divergence $O(v_B/M)$, and the restriction and trace argument gives the ordered patch bound in (3).

### Arbitrary tree without logarithms

Keep the symmetric Gaussian event (O), now with $k^4\le M$. The chart conditions still hold because $tk^6L\le \beta^{-1/8}L=o(1)$ and $tkML\le\beta^{-3/16}L=o(1)$. For every fixed finite $p\ge1$ use conditional $L^p$ norms on that event. For **each** face or edge,
\[
 \|F_f\|_p\le C_p,\qquad \|A_e\|_p\le C_p\sqrt k,\qquad
 \|B_e\|_p\le C_p k^3 .
\]
For a given word replace the deterministic $R$ in the expansion by the actual sum of norms of its ordered inputs, of $L^p$ norm at most $C_p k^{9/2}$ by Minkowski. Uniform smallness of $tR$ on the event still justifies the Taylor bounds. Thus $\|V_e-B_e\|_p\le C_pt k^9$ and $\|V_e\|_p\le C_p k^3$. Applying Hölder to the same face expansion, using only finitely many such words per face, gives
\[
 \|Q_f\|_2\le C k^6,\qquad \|D_f\|_2\le Ct^2 k^{12}.
\]
For example the replacement in $tP_2(V)$ costs $Ct\|V-B\|_4(\|V\|_4+\|B\|_4)$ on the four edges of a single face. Summing squared component norms and applying Cauchy–Schwarz with $\|K\|\le C$ after the odd cancellation gives
\[
 D(\Psi_*\Gamma(\cdot\mid E)\Vert\Gamma)
 \le C\beta^{-10}+C k^4(t^2 k^{12}+tk^3)\le C k^4/M .
\]
Here the mean absolute log Jacobian uses the first moments of $V_e,A_e$. No $L^p$ bound on a maximum over all words is asserted. Pinsker, deconditioning and the same fixed-root transfer prove (3).

## Scope, cross-checks and prior art

* The [mesoscopic trial argument](mesoscopic-markov.md), SHA-256 `8b8f4e433d92b5cb7e69cfc7771a9b2560a99da8f940a55f919939536a7da818`, needs only an ordered four-dimensional tree with time first and the distinguished spatial direction last. Its time-zero subtree is connected. The total variation input from (1) therefore suffices on its own for the regime $(1+R)^4\log\beta=o(M)$, conditional on the separate trial argument and its positivity and locality assumptions. Under (3) one would use $T=M^{1/4}$ there, giving $(1+R)^4=o(M)$ and, when $M=\lfloor\beta^{1/4}\rfloor$ fits, $1+R=o(\beta^{1/16})$. This is a marginal comparison. No conditioning on a rare Wilson event with a uniform TV constant, independent colors in separate root frames, or global slice approximation follows.
* After deriving (4)–(9), I saw the concurrent [strip report](wilson-strip-moments.md), statement checked at SHA-256 `0f5e0e7154b256fa6870a5fe6fd0e9af3be759b199c6d4b27161c66cd8286c41`. Its proposed stronger $O(t^4r^2)$ upper bound would bypass the column argument entirely. It changes (5) to $O(M^2),O(k^2),O(M^2)$ respectively, so $\|R_f\|_2\le CtM$ and ordinary Cauchy–Schwarz suffices. The present derivation of (3) uses neither that sharper statement nor its lower bound.
* **Conditional simplification.** With that stronger fourth moment one could even use the [companion proof's §3](../proofs/maxwell-scale.md#3-reading-many-local-trees-in-a-single-global-chart) without collars. In scaled variables let $b'$ be the linear local tree fixing of $a$ and $c$ the local group log. The conjugator is within $O(tk\sqrt M)$ of one in $L^4$. Its action on the scaled face deviation costs $O(tk\sqrt M)$ in $L^2$ by the one-face fourth moment. Both product errors together cost $O(tM)$ in $L^2$. Therefore $\|(d(c-b'))_f\|_2\le CtM$ on internal faces because $k\le\sqrt M$. The linear strip filling gives $\|(c-b')_e\|_2\le CktM$. Applying this last estimate only to the $O(1/k)$ fraction of faces touching a changed patch edge from outside, the mean quadratic-action error per site is $O(tM+kt^2M^2)=O(1/M)$. The original scaled linear curl has bounded $L^2$ by the same product estimate. The change retains the local tree variables, so its chord Jacobian is still a ratio of chart Haar densities. This shortcut needs the sharper strip input to be verified separately.
* [Chatterjee, arXiv:1602.01222v6, §9 and Lemma 9.3](https://arxiv.org/pdf/1602.01222v6#page=19) gives the $U(N)$ axial Haar precedent. [Faria da Veiga and O'Carroll, arXiv:2205.07376v2, Theorem 4](https://arxiv.org/pdf/2205.07376v2#page=31) treats sources for scaled traced plaquette fields on even cubes. Its conclusion is distinct from (6), whose insertions halve the action on an arbitrary parallel set. [Barthe, Cordero-Erausquin, Ledoux and Maurey, arXiv:0907.2858v1, §6, Proposition 23](https://arxiv.org/pdf/0907.2858v1#page=20) gives the entropy duality underlying the Gaussian restriction method. These versions carry [arXiv nonexclusive distribution terms](https://arxiv.org/licenses/nonexclusive-distrib/1.0/). No external text or code incorporated. This scoped check makes no priority claim.
* The calculation includes all periodic sectors at finite volume and fixed coupling before taking $\beta\to\infty$. There is no vacuum projection or spectral estimate. The argument neither removes periodic constant modes on macroscopic patches nor excludes a soft sector invisible to these observables. With logarithmic running the tested lengths shrink to zero in physical units. No conclusion on the positive physical mass gap follows.
