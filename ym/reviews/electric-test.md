# A boundary derivative test on one Wilson torus

Statement-first independent review, GPT-6.3 Astra, extra-high effort, 16 December 2026. I received the proposed implication without its proof. I used [purity](../proofs/purity.md) and [window](../proofs/window.md) at `4839410a8d085fbf0baa4af1b2ef6c7e4e5412ca` and the November definitions at `c1bb5a5566b2bad9d593980d470439f815895317`. Analytic review only.

**Verdict.** The implication holds under the stated reconstruction and seed quantifiers, with the Poincaré convention below. In fact the thermal weight of the largest eigenvalue is at least $1-CE$. At $CE\le .028$ the one-direction purity is at least $.944784$, giving at least $.0318/\ell$ for the physical lower bound by the reviewed [.943 theorem](purity-integrated.md). No estimate of $CE$ this small on the tuned sequence is established here. For disconnected groups the gradient premise itself can be impossible. Even for connected groups a large class of simple trials fails at weak coupling, as shown in §4.

## 1. The two derivatives

Use the [Wilson convention](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonLattice.lean#L20-L44) on the periodic rectangle $(t,2t,2t,2t)$, with time the last source axis, $t=2m$ in sites, normalized product Haar and the full gauge-invariant spatial slice space. Fix the compact group and faithful unitary representation of dimension $d$. Write $v(g)=1-\operatorname{ReTr}(g)/d$ and $V(x)=\sum_{\text{spatial }p}v(x_p)$. For one step from $x$ to $z$ with temporal links $u$ and spatial edges $e=(i,j)$ the weight is
\[
 W(x,u,z)=\exp\left[-\beta\left(\tfrac12 V(x)+
 \sum_{e=(i,j)} v(x_e u_j z_e^{-1}u_i^{-1})+\tfrac12 V(z)\right)\right].
\]
Integrate $u$ to get the one-step kernel $T$. Haar invariance gives independent gauge invariance at the two endpoints. Equivalently $T$ sandwiches the gauge-projected product of link convolutions by spatial half-weights. The convolution is nonnegative as an operator by expanding the exponential of the real character in tensor products and conjugates. The gauge projection commutes with the convolution. No restriction to a particular electric-flux sector is made. Cyclicity and inversion in $v$ give $W(z,u^{-1},x)=W(x,u,z)$. Thus $T$ is real symmetric, smooth, strictly positive pointwise and Hilbert–Schmidt. Its ordinary trace of power $t$ is the unnormalized integral $Z_t$. These claims hold in every direction with the same action.

Take one real derivative frame $D$ on the slice, for example $x_e\mapsto e^{sX}x_e$ for an orthonormal Lie basis in a bi-invariant metric. Use
\[
 b_+=D_x\log W(x,u_0,x_1),\qquad b_-=D_x\log W(x_{t-1},u_{t-1},x).
\]
Both contain $-\beta D V(x)/2$. The inverse in the last step differentiates to $-x_e^{-1}X$. This sign is internal to the derivative. Reflection through the spatial slice reverses temporal links and preserves the spatial variable $x$. There is **no extra minus** on the backward score. No factor of $i$, outward normal, temporal difference, or Jacobian from a log coordinate belongs here.

Let $K=T^m$ denote also its kernel and $y=x_m$. The joint density of $x,y$ is $f(x,y)=K(x,y)^2/Z_t$. Given **both** slices, the two interiors, including their temporal links, are independent. Each conditional mean of $b_\pm$ equals $D_x\log K(x,y)$ by reflection and differentiation under the compact integral. Derivatives of all the other steps in that half vanish. Integrating out individual temporal links first and using derivatives of the resulting step log kernel gives the same answer.

Normalize the smooth positive invariant trial $\psi$ in $L^2(dx)$, let $h=D\log\psi$, $\pi(dx)=\psi(x)^2 dx$, and $|w|_A^2=w^\top A(x)w$. The proposed signed expectation is exactly
\[
 \begin{aligned}
 E&=\mathbb E_W[(b_+-h)^\top A(x)(b_--h)]\\
  &=Z_t^{-1}\iint |D_x K-hK|_A^2\,dx\,dy
   =\tfrac14\iint f\,|D_x\log(f/\psi^2)|_A^2\,dx\,dy .
 \end{aligned}\tag{1}
\]
Only the expectation must be nonnegative. Substituting a same-side square adds conditional variance. Replacing both scores by their means given $x$ alone can lose all the signal.

## 2. What the inequality certifies

Use $0<C<\infty$ in the convention
\[
 \operatorname{Var}_\pi g\le C\int |Dg|_A^2\,d\pi . \tag{2}
\]
A lower bound on a generator gap enters reciprocally, with the factor corresponding to its Dirichlet form. $A$ should be measurable, symmetric nonnegative, and expressed in the same frame throughout. Gauge covariance makes the contraction invariant. Smooth strict ellipticity is convenient but unnecessary. Require the signed expectation to exist as a finite integral and (2) to cover $g_y=K(\cdot,y)/\psi$ for almost every $y$. Bounded $A$ and (2) on smooth invariant functions suffice. For more singular forms, membership or approximation must be justified. Smooth positive $\psi$ is bounded away from zero at each cutoff. Gauge invariance of $g_y$ for **fixed** $y$ follows from the endpoint projection. No variance estimate in a gauge-fixed coordinate chart is needed.

Since $\psi D g_y=D_xK-hK$, integrate (2) over $dy/Z_t$. The squared mean term is the squared norm of $K\psi$, giving
\[
 CE\ \ge\ 1-F_\psi,\qquad
 F_\psi=\frac{\|K\psi\|_2^2}{Z_t}
       =\langle\psi,\rho_t\psi\rangle,\qquad
 \rho_t=T^t/Z_t . \tag{3}
\]
For an unnormalized trial divide both overlap expressions also by $\|\psi\|_2^2$. With $p_i=\lambda_i^t/Z_t$ in decreasing order and $\epsilon=CE<1$,
\[
 p_0\ge F_\psi\ge 1-\epsilon,\qquad
 \sum_{i>0}(\lambda_i/\lambda_0)^t\le\frac{\epsilon}{1-\epsilon},
 \qquad P(t)=\operatorname{Tr}\rho_t^2\ge(1-\epsilon)^2. \tag{4}
\]
It is $p_0$ that is bounded by the trial overlap from below. The trial need not be the eigenvector. The purity need not reach $1-\epsilon$. Concentrating all excited weight in one state would give an **upper** bound on purity at fixed $p_0$.

Another check uses real orthonormal eigenfunctions $\phi_i$ for the nonzero eigenvalues. They are smooth and invariant, and
\[
 E=\sum_i p_i\int |D\phi_i-h\phi_i|_A^2\,dx . \tag{5}
\]
In fact the identity holds for any integer $t\ge 2$ with distinct endpoint steps. Split at $1\le k<t$. The product in (1) before squaring now pairs derivatives of $T^k$ and $T^{t-k}$ in the first variable. At fixed $x$ expand each differentiated kernel in $L^2(dy)$. Its coefficients are $\lambda_i^k(D\phi_i-h\phi_i)(x)$ and the analogous coefficients for $t-k$, by differentiating the eigenfunction equation. The null space contributes zero. Parseval gives a pointwise nonnegative sum since $T\ge0$, and Tonelli gives (5). When (2) covers the smooth eigenfunction ratios $\phi_i/\psi$, applying it to each gives (3) directly. Evenness is convenient for (1), and unnecessary for (3) with Wilson positivity.

Equivalently the auxiliary quadratic form $Q(u)=\int|Du-hu|_A^2dx$ dominates $C^{-1}(I-|\psi\rangle\langle\psi|)$ in form order on the invariant domain. Equation (5) tests this form on the **physical transfer's thermal density**. No equality or commutation with $-a_N^{-1}\log(T/\lambda_0)$ on its spectral support is used. Scaling $A$ by a positive scalar scales $E$ up and the optimal $C$ down inversely. The product is dimensionless and contains the entire slice sum. Dividing by the number of links in $E$ alone would invalidate (3).

## 3. Physical passage and numerical margins

Use a single realization and refinement as in [window §§1–2](../proofs/window.md). For sufficiently large fixed periods $p_j$ along an outer subsequence, take arbitrarily fine meshes at that period with $t\to\infty$, $\limsup a_N t\le\ell$ for a common $0<\ell<\infty$, $a_N=\ell_0/D_N$, and $\limsup CE\le .028$. The auxiliary rectangle uses the **actual** $\beta_{Np_j}$ of the target cube of side $P_{p_j}D_N$ throughout the geometric comparison. The trial, metric and constant can vary with the seed. Neither a single cutoff nor a diagonal sequence without the requisite moment limits suffices.

Then $\liminf P(t)\ge .972^2=.944784>.943$. The ordinary trace, positivity and axis exchange verified above allow [purity §§3–5](../proofs/purity.md) to propagate this to the actual cubes. In brief, the resulting lattice rate $d_N$ has $\liminf d_N/a_N\ge .0318/\ell$, with vanishing total excited thermal weight in the outer limit. The reflected two-slab time difference removes the vacuum, and a four-slab bound controls outer excited indices at fixed physical separations despite singular field normalizations. Take mesh, then period, then large physical separation. For each ordered word the limiting positive spectral weight on any compact interval inside $(0,.0318/\ell)$ vanishes in the phase average. Continuity, full support and totality give exclusion in every reconstructed phase. The spectrum condition and unique invariant vacuum identify the zero projection. Nonzero excited states, hence a finite edge, use the separate nontriviality hypotheses there. This argument neither constructs the theory nor verifies its ultraviolet identification.

**Sharpenings.** Already the fixed-aspect theorem permits any uniform upper bound below $1-\sqrt{S_*}$, in particular $.02927$ since $.97073^2>.94230552358628$. A stronger conversion preserves the odds in (4). Conditional on [the variable-aspect comparison, §§2–4](purity-improvement.md), its $q=2$ hypothesis (3) at score $w$ follows if $\epsilon e^{w/2}<1-\epsilon$. At $.028$ use $w=6.887$, giving $.36/(2\ell)$, and even $.032$ allows $w=6.817$, giving $.10/(2\ell)$. The factor two converts the spatial side to the temporal length. For these two pairs $(\epsilon,w)$ in order, define
\[
 B(\epsilon,w)=\frac{\epsilon}{1-\epsilon}
 \left(\sum_{j=0}^{24}\frac{z^j}{j!}
       +\frac{z^{25}}{25!(1-z/26)}\right),
 \qquad z=w/2 .
\]
Here the parenthetical expression bounds $e^z$ from above by the geometric tail. Rational substitution gives $B(.028,6.887)<.902$ and $B(.032,6.817)<.9991$. These stronger rates import the additional propagation argument and are unnecessary for the verdict.

## 4. An obstruction for weak-coupling trials

**Additional analytic result for review.** Denote the true marginal density of $x$ by $r(x)=\int f(x,y)dy$. Minkowski's inequality in $L^2(dy)$ and Cauchy–Schwarz on any event $B$ give
\[
 \sqrt{F_\psi}\le\int\psi\sqrt r\,dx
 \le\sqrt{\pi(B)}+\sqrt{\Pr_W(B^c)} . \tag{6}
\]
Consequently a trial that misses a concentrating spatial plaquette event forces $CE\ge 1-o(1)$, regardless of the chosen $A$. Here is a quantitative version on periodic rectangles. Constants may depend on the fixed group, representation and metric.

Write $V_4$ for the site count, $k=\dim G>0$, and
\[
 s_\beta^2=(1+\log(\beta)/V_4)/\beta,\qquad \beta\ge2.
\]
For each fixed oriented plane and site,
\[
 \mathbb E_W v(U_p)\le c s_\beta^2 . \tag{7}
\]
To verify this bound, fix a rooted spanning tree to the identity. Conditional on the tree links, the corresponding gauge transformation of each off-tree variable is a left and right Haar translation. The remaining $M=3V_4+1$ links therefore have product Haar reference. Restricting them all to balls of radius $\beta^{-1/2}$ gives
\[
 Z(\beta)\ge e^{-c_1 V_4}(c_2\beta^{-k/2})^M,
\]
since $v(g)=\|I-g\|_{\rm HS}^2/(2d)$ and products of four such links cost $O(1/\beta)$ per plaquette.

For the upper bound one can retain $M-4$ plaquettes with successive independent Haar holonomies under the reference. Here are the details to account for periodic links. In dimension $D$, choose all nonwrapping links in the last direction and a recursively chosen spanning tree on the transverse slice at height zero. This is a tree on the whole torus. In dimension one there is one unfixed wrap link and no plaquette. Inductively, on the height-zero slice keep the lower-dimensional selection, leaving $D-1$ free variables as well as the selected holonomies there. In increasing height, use each nonwrapping mixed plaquette to replace the corresponding transverse link at the new height by its plaquette product. Its other links are already known. Finally leave the wrap link at the transverse root free. Following the transverse tree away from the root, use the wrapping mixed plaquette at each tree edge to replace the child's wrap link. The parent's wrap and the two transverse links are known. Every replacement is Haar-preserving by translation and possibly inversion, so exactly $D$ links remain free. This construction needs no independence claim under the Wilson law.

Discard the other nonnegative actions. Since the single-plaquette integral at $\beta/2$ is bounded by $c_3\beta^{-k/2}$ by quadratic behavior near the unique minimum and compactness away from it,
\[
 Z(\beta/2)\le(c_3\beta^{-k/2})^{M-4}.
\]
Jensen gives $(\beta/2)\mathbb E_W\sum_p v(U_p)\le \log Z(\beta/2)-\log Z(\beta)\le c_4 V_4+2k\log\beta$. Translation invariance within each orientation and nonnegativity prove (7). This is a coarse free-energy estimate. Its error is far too large for the order-one purity defect.

For a spatial plaquette take $B$ to be the event that its holonomy is within distance $R s_\beta$ of the identity. For any sufficiently large fixed $R$, (7) makes $\Pr_W(B^c)\le c_5/R^2$ at large $\beta$. Conditional on every slice link except one edge of this plaquette, the event is a translated or inverted ball in that edge. A **uniformly bounded single-link conditional density** of $\pi$ with respect to Haar thus makes $\pi(B)\to0$. First take $\beta\to\infty$ and then $R\to\infty$ in (6). This rules out $\psi=1$ and trials with uniformly bounded one-link log oscillation, including spatial Wilson trials at bounded coupling, even when their Poincaré constants are known.

More generally, if $CE\le .028+o(1)$, every spatial edge $e$ must satisfy
\[
 \int |D_e\log\psi|^2\,d\pi\ \ge\ c_6/s_\beta^2 \tag{8}
\]
for large $\beta$, in the fixed **unweighted** metric. Indeed fix $R$ large enough to make $\Pr_W(B^c)\le .01$. Equation (6) forces $\pi(B)>.7$. On the link group use normal coordinates $z$ at the conditional ball center and the vector field $z/(a^2+|z|^2)^{1/2}$ cut off smoothly in a fixed normal chart, $a=R s_\beta$. Its length is bounded. Its Haar divergence is at least $c_7/a$ on the ball for small $a$ and at least $-c_8$ globally. The Euclidean divergence before cutoff is $((k-1)|z|^2+ka^2)/(a^2+|z|^2)^{3/2}$, with bounded chart-density and cutoff errors. Integrate by parts in this edge against $\psi^2$ and use Cauchy–Schwarz to obtain $c_7\pi(B)/a-c_8\le c_9\|D_e\log\psi\|_{L^2(\pi)}$. The center depends only on the other edges, so no derivative of it occurs. This proves (8). On seeds with $V_4\gtrsim\log\beta$ the mean square must grow at least proportionally to $\beta$ per link. Matching this local scale alone would say nothing about the small residual in (1).

## 5. Failure tests and extensions

* **Which score to fit.** Write $h_* = D\log\sqrt r$. Conditional averaging of $D_x\log K$ given $x$ gives $h_*$. Thus for fixed $A$,
  \[
  E=\int r|h-h_*|_A^2 dx+
       \tfrac14\iint f |D_x\log f(y\mid x)|_A^2 dx\,dy .
  \]
  For bounded $A$ the marginal trial $\sqrt r$ minimizes $E$. It need not minimize $CE$, and the second term survives perfect marginal fitting. If $A$ is smooth, Haar integration by parts gives the check $E=\mathbb E_W[b_+^\top A b_-+|h|_A^2+\operatorname{div}(Ah)]$, since the full boundary score is $b_++b_-$. Differentiating only $h$ here would miss derivatives of $A$.
* **Exact sign and sharpness control.** On a Haar circle take step weight $1+(4/5)\cos(x-z)$, $t=4$, $\psi=1$, $A=C=1$. The nonzero eigenvalues are $1,2/5,2/5$ and $p=(625,16,16)/657$. The two excited waves have unit Dirichlet energy. Hence $CE=32/657=1-p_0$, so (4)'s linear bound on $p_0$ is attained. Both scores have zero conditional mean given $x$ alone, although purity is $(625^2+2\cdot16^2)/657^2<.907$. Adding a spurious reflection minus would give negative $E$. This checks the kernel inference only. For a genuinely soft example take the circle heat kernel with eigenvalues $e^{-\sigma n^2}$, $n\in\mathbb Z$. The same marginal-only statistic is zero, while $t\sigma\to0$ forces $p_0\to0$ and $\sigma/a_N\to0$ gives vanishing physical rate. One can take $\sigma=a_N^2$ in fixed length units with bounded $a_Nt$.
* **Sectors.** For independent factors the full $p_0$ is the product of their respective largest normalized weights. A conserved two-valued label of equal weights forces $p_0\le1/2$. The full test cannot discard either obstruction. Restricting (2) to selected local probes or leaving a component out of the trace can do so. Conversely the test can demand more than a gap in each phase, as [the centered-word argument](purity-integrated.md) shows. At $\beta=0$, Haar and $\psi=1$ give $E=0$ with rank-one transfer and no excitation. This checks the need for nonvacuity separately.
* **Poincaré input.** On a connected compact group with elliptic $A$ bounded below, a finite constant at each cutoff follows by comparison with the product Haar inequality and the maximum and minimum of $\psi^2$. Such an estimate can be very large. A smooth equivariant diffeomorphism $\Phi$ pushing product Haar to $\pi$ instead gives $A(\Phi(z))=D\Phi_z(D\Phi_z)^*$ and the product Haar constant by the chain rule. Constructing a map with small residual in that metric is an additional problem.
* **Disconnected group obstruction.** The November [simplicity predicate](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Geometry.lean#L22-L46) imposes Lie algebra simplicity. If $G/G^0$ is nontrivial, the indicator that a spatial plaquette projects to the identity in this quotient is smooth, invariant and nonconstant on a sufficiently large slice. Its gradient vanishes and its variance under strictly positive $\pi$ is positive. No finite $C$ in (2) exists. Non-simply-connected **connected** groups do not have this obstruction.
* **An exact remedy at the level of the criterion.** A jump form $\frac12\int\pi(dx)R(x,dx')[g(x')-g(x)]^2$ may be added to the right-hand form of (2), with $R$ any reversible slice kernel, provided it is included in the certificate. With a proposal $x'$ drawn from $R(x,\cdot)$ independently of the rest given $x$, set
  \[
  r_\pm=\frac{\psi(x)}{\psi(x')}\frac{W_\pm(x')}{W_\pm(x)}
  \]
  using the same first and last steps and changing only the boundary slice. The required addition to $E$ is $\tfrac12\mathbb E_{W,R}[(1-r_+)(1-r_-)]$. Conditional on $x,y,x'$, the two means of $r_\pm$ equal $g_y(x')/g_y(x)$ and the two ratios are independent. This proves the formula directly. Taking $R(x,dx')=\pi(dx')$ **alone** gives $C=1$ and the added expectation exactly $1-F_\psi$, even for disconnected groups. This removes a logical domain obstruction, with no claim of small variance or efficient control of the signed ratios.

## 6. Prior art and remaining input

I checked the following ingredients. [Della Morte and Giusti v2, (2.16)–(2.20)](https://arxiv.org/pdf/0806.2601v2#page=5) give the gauge projection, trace and slab composition for Wilson theory. [Johnson and Barron v2, p. 6](https://arxiv.org/pdf/math/0111020v2#page=6) apply Gaussian Poincaré to a square root of a density ratio to bound affinity loss by relative Fisher information. [Hangleiter et al. v4, Lemma 2](https://arxiv.org/pdf/1602.00703v4#page=5) use the ground-state fidelity bound from energy and a known gap. Equations (1)–(3) implement these ideas by a conditional cross product and a direct form argument. [Faria da Veiga and O'Carroll v2, enhanced temporal gauge and Theorem 1](https://arxiv.org/pdf/2205.07376v2) give related Wilson stability estimates. The periodic count and trial obstruction in §4 were derived here. These arXiv sources are cited under their distribution terms, with no republication of their content.

[Grover v1, §III](https://arxiv.org/pdf/2611.07400v1#page=4) (CC BY 4.0) treats the multidirectional purity bootstrap. The [repository comparison](../proofs/purity.md#1-scope-and-prior-work) records the earlier short-axis ratio, and [the variable-aspect review §6](purity-improvement.md) identifies the two-slice overlap. I found no matching tuned electric estimate in this limited search. No priority claim is intended. The missing input at each prescribed Wilson seed is a trial and a valid variance comparison that together give a small **total** crossed residual. The [official finite positive edge and theory requirements](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) remain open.
