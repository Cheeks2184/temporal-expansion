# Arbitrary boundaries and the centered microscopic Maxwell law

**Independent statement-first research, GPT-6.3 Astra, 16 December 2026.** I worked from the question, the specified Wilson moments and filling inputs and the earlier Maxwell reports. I did not consult a concurrent proof of the centered assertion. This is an original analytic argument for review. It uses the proposed moment estimate as an input. There is no kernel verification or independent certification of this report.

**Verdict.** For a fixed compact simply connected simple group in a fixed faithful unitary representation, I obtain the centered common-tree limit in joint total variation whenever $n/\beta^{1/4}\to\infty$, with **no rate condition on that divergence**. The uniform assertion fails for every fixed limiting ratio in $(0,\infty)$, already for a fixed plaquette. The counterexample gives existence of deterministic boundary values by conditioning. It does not claim that the mean color at the center of an explicitly prescribed box is nonzero.

The key intermediate statement is that the action saved by minimizing a box of side comparable to $\beta^{1/4}$ has the full thermal leading term, even with its boundary held fixed, provided the minimum has bounded size. Consequently, minimizing a fixed number of adjacent boxes separately gives an approximate joint minimizer. The [classical filling estimate](../proofs/wilson-filling.md) then forces small interior **minimum** action. A flux estimate and a localized Green test convert this information into a statement at one specified point. There is no translation invariance assumption.

## 1. Conventions and inputs

All lengths are in lattice steps on $\mathbb Z^4$. Use the normalized real Hilbert–Schmidt metric of the representation, $g=\dim G$, $r(U)=|U-I|$ and $s(U)=r(U)^2/2$. Count each unoriented link and each elementary square once, with positive directions, inverse on reversal and the $ij$ loop going first in direction $i$ for $i<j$. Write $E(Q)=\sum_{p\subset Q}s(U_p)$, including boundary faces. In a closed box only tangential boundary links are prescribed. The other links have product probability Haar tilted by $e^{-\beta E(Q)}$ and normalized. No sector restriction is made. Denote the fixed-boundary minimum by $a(Q)$ and the available decrease by $D(Q)=E(Q)-a(Q)$. Subbox conditionals have exactly this specification. A free edge in a box has all incident faces in it.

Put $b_*=\beta^{1/4}$. For the positive assertion $B_n=[-n,n]^4$ and $n/b_*\to\infty$. Uniformly for $x$ at distance $O(b_*)$ from the center and every fixed $p\ge2$, the [moments proof, (1)](../proofs/wilson-moments.md) gives
\[
 \|r(U_{ij}(x))\|_p\le C_p/\sqrt\beta .                                      \tag{1}
\]
We use $p=2,4$. For a radius comparable to $b_*$ the same bound holds in a fixed interior fraction with a ratio-dependent constant.

Use $d$ for forward exterior differences, $\delta=d^*$, $L=d\delta+\delta d$ for the scalar positive lattice Laplacian on forms. The target curvature is centered Gaussian with covariance $P$, the orthogonal projector onto $\overline{d C_c^1}$ in real $\ell^2$ two-forms including orthonormal colors. This specifies finite tests. The output on a fixed deterministic rooted tree in a central patch is the vector of $\sqrt\beta\log$ of distinct non-tree links in this gauge. Use one common frame, a fixed local inverse exponential and any measurable convention on failure. The target reads the fundamental cycles by linear Stokes against that Gaussian. Tree entries may be inserted as deterministic zeros.

## 2. The conditional action decrease at the quarter-power scale

Here $Q$ has side $m$ in edges with $c b_*\le m\le C b_*$ for fixed $0<c<C$. I claim
\[
 \mathbb E_\beta D(Q)=\frac{3g}{2\beta}m^4+o(1)                           \tag{2}
\]
uniformly for deterministic boundaries with $a(Q)\le\log\beta$. It holds also in expectation for random boundary data from the specification whenever $\mathbb E E(Q)^2=O(1)$. For that extension, discard $a(Q)>\log\beta$ using $0\le D\le E$, Cauchy–Schwarz and Markov. The second moment condition follows from (1) for interior boxes. The proof of (2) itself uses no interior moment estimate.

### A small cell at fixed boundary

Let $k=\lceil(\log\beta)^2\rceil$, $t\in[1/2,2]$ and $b=t\beta$. Tile a corner of $Q$ by $N=\lfloor m/k\rfloor^4$ closed cells of side $k$ on the grid of pitch $k$. First consider just one such cell. Use coordinates $0,\ldots,k$ along each axis. Gauge its strictly interior vertices, keeping boundary gauges fixed, to set the direction-one edges at $x_1=0,\ldots,k-2$ on interior transverse lines to identity. Conditional on the original forest links, all other free links undergo Haar translations at the two endpoints. The action in this gauge is independent of the forest coordinates. There remain
\[
 h=4k(k-1)^3-(k-1)^4=3k^4+O(k^3)
\]
independent Haar integrations. Let $H_k$ be the **scalar** Gram matrix of the linear curl on these $h$ coordinates, extending the variables by zero on the forest and the boundary. Then
\[
 c_0 k^{-8} I\preceq H_k\preceq C_0 I.
\]
Indeed every transverse edge off the boundary is recovered by summing $1j$ curls up from the lower wall. Every residual first-direction edge at $x_1=k-1$ is then recovered along direction two from $x_2=0$ using $12$ curls and the recovered transverse edges. Thus $\|u\|_\infty\le C k^2\|du\|_\infty$, and $\|u\|_2\le Ck^4\|du\|_2$. The upper bound uses bounded incidence.

Write $j_0$ for the Haar density at zero in orthonormal exponential coordinates. Define
\[
 J_k(b)=j_0^h(2\pi/b)^{gh/2}(\det H_k)^{-g/2},
 \qquad |\log J_k(b)|\le C k^4\log\beta.
\]
For the cell integral $Z_{\rm cell}$, with all its face costs included, and its minimum $a_{\rm cell}$, one has
\[
 \log Z_{\rm cell}(b)=-b a_{\rm cell}+\log J_k(b)+o(k^4)
            \qquad(a_{\rm cell}\le k^{-32}).                           \tag{3}
\]
The error is uniform in these boundaries and $t$. Dropping any fixed tangential face costs from both the action and the minimum leaves the identity unchanged.

Here are details to justify the uniform Laplace estimate. Apply a fixed change of gauge to put a minimizing configuration into coordinate-ordered tree gauge from a corner, taking direction one **last**. This simultaneously transforms the boundary data and preserves the integral. The chosen forest is already identity at this minimum. Every link there is within $C k\,k^{-16}$ of identity by commuting a step through at most three later runs, using at most $3k$ squares. Every forest-fixed configuration of action at most $2k^{-32}$ has each remaining link within $C k^2 k^{-16}$ of identity. Indeed the same two recoveries as for $H_k$ work by multiplying group elements and using the chord triangle inequality, starting with the transformed boundary links. For a transverse edge based at $x_1\le k-1$ the steps up to it use only fixed first-direction edges. In the last plane the recurrence for a residual first-direction link uses its predecessor in direction two, the two transverse edges and one plaquette. This explains why no large pure-gauge family is missed near the minimum.

Use coordinates $U_e=\exp(u_e)U^0_e$ on the remaining links about that minimum. The first derivative vanishes. On the straight coordinate segments to the indicated configurations the Hessian differs from $H_k\otimes I_g$ by at most $Ck^{-14}$ in operator norm, by smoothness of each four-link cost and bounded incidence. At the all-identity field the quadratic term is exactly $\|du\|_2^2/2$. Hence the excess lies between $1\pm C k^{-6}$ times that form, and the log Jacobian differs from $h\log j_0$ by $O(h k^{-14})$. The upper bound follows by integrating the enlarged Gaussian over all coordinates. Outside the indicated energy range the integral after removal of $e^{-b a_{\rm cell}}$ is at most $e^{-b k^{-32}}$, negligible against $J_k(b)$. For the lower bound integrate over $\max |u_e|\le k^{-16}$, where the same Hessian and Jacobian bounds hold directly. The Gaussian missed mass tends to zero by the inverse bound $C k^8/b$ on coordinate variances and a union bound. This proves (3). For arbitrary cells the crude bounds
\[
 -C k^4\log\beta\le\log Z_{\rm cell}(b)+b a_{\rm cell}\le 0
\]
suffice, by restricting to small balls of radius $\beta^{-2}$ about a minimum and using bounded first derivatives.

### Gluing the integrals and taking secants

Hold fixed all links outside the free sets of these cells. Denote the free ones among these held links by $\sigma$ and the restricted minimum of the whole box by $A(\sigma)$. Every face affected by a cell interior belongs to that cell alone. Keep faces tangential to a cell in the fixed cost, counted only once. Thus $A$ is the fixed cost plus the sum of cell minima with those faces omitted. The conditional **unnormalized** integral factors accordingly. The full cell minima, with all faces restored, sum to at most a fixed multiple of $A(\sigma)$ by bounded overlap, since all cells can simultaneously be minimized. If $A(\sigma)\le(\log\beta)^2$, at most $C k^{32}(\log\beta)^2$ cells fail (3). Their total crude logarithmic error is polynomial in $\log\beta$, hence $o(\beta)$. Thus this integral is
\[
             \exp\{-b A(\sigma)+N\log J_k(b)+o(\beta)\}.
\]
For larger $A$ it is at most $\exp[-b(\log\beta)^2]$, negligible since $a(Q)\le\log\beta$ and $N|\log J_k(b)|=O(\beta\log\beta)$. For the matching lower bound constrain the $\sigma$ links to radius $\beta^{-2}$ of their values at a global minimum. There are $O(m^4/k+k m^3)$ such links, so the negative log Haar cost is $o(\beta)$. Evaluating with the old remaining links gives $A(\sigma)\le a(Q)+O(m^4\beta^{-2})$. Therefore
\[
 \log Z_Q(t\beta)=-t\beta a(Q)+N\log J_k(t\beta)+o(\beta).              \tag{4}
\]
In particular no estimate of the limiting determinant constant is needed.

Use convexity of $\log Z_Q$ in the coupling with **the same** cells, boundary and side for all secants. For $t>1$ one gets
\[
 \mathbb E_\beta D(Q)\ge \frac{Ngh}{2\beta}\frac{\log t}{t-1}+o(1)
\]
and for $t<1$ one gets the reverse bound. Now $Nh=3m^4+o(\beta)$. First take $\beta\to\infty$ at fixed $t$, then approach one on both sides. This proves (2). The use of the exact minimum in (4) matters. A factor-two bound on the minimum would not give (2).

## 3. Vanishing minimum on every fixed multiple of the quarter-power scale

Let $Q_0=B_r(y)$ with $r/b_*$ in a compact subset of $(0,\infty)$, $|y|_\infty=O(b_*)$. I obtain
\[
                              \mathbb E a(Q_0)\longrightarrow0 .        \tag{5}
\]
Take a fixed odd integer $J\ge5$ and tile $Q=B_{Jr}(y)$ by $J^4$ copies $Q_i$ of $Q_0$ including the central one. This fits for all sufficiently large $\beta$ at each fixed $J$. For each sample choose a minimizing filling on the free links of each $Q_i$ and denote the assembled field by $V$. The tangential links on shared faces have not changed. The exact identity
\[
 D_V(Q)=D_U(Q)-\sum_i D_U(Q_i)\ge0
\]
holds because no face can be changed by two fillings, and the outer minimum is unchanged. Its expectation tends to zero by (1)–(2) and additivity of the fourth power of the side under this tiling. Only minimum values enter the identity and the following bound, so no measurable choice of optimizers is required.

Apply [the filling theorem, (3)](../proofs/wilson-filling.md) to $V$ with outer radius $2\lfloor Jr/2\rfloor$, using monotonicity of the available decrease under inclusion. It gives
\[
 a_U(Q_0)=E_V(Q_0)\le C J^{-\sigma}(1+D_V(Q))+C D_V(Q).
\]
First take the limit superior at fixed $J$, then let $J$ increase. This proves (5), uniformly by the same argument for any sequence of positions and boundaries in the specified range. In particular the proof needs no simultaneous control of the errors as $J$ grows. The action itself still has a nonzero thermal term.

## 4. Flux and a Green test at the actual center

The local integration-by-parts equations on finite exact tests admit an independent constant flux, as in the [prior fixed-set report](maxwell-local.md#what-the-local-equations-leave-open). The following argument extends the test to a point source and estimates the cutoff error using (5).

Fix $0<\epsilon<1$ and an integer $K\ge1$. Put
\[
             R=K\lfloor\epsilon b_*/K\rfloor.
\]
Use ordered coordinate paths from the origin on $B_{2R}$, with negative runs where needed, independently of the sample. Write $T_x$ for their products and use the rooted field $\widehat U_e=T_xU_eT_y^{-1}$ for $e=(x,y)$. Define
\[
 A_e=\widehat U_e-I,\qquad F_{ij}(x)=\pi(\widehat U_{ij}(x)-I),
\]
where $\pi$ is real orthogonal projection to the algebra. Commuting one step through the later coordinate runs and applying (1) gives
\[
 \|A_e\|_p\le C_p R/\sqrt\beta,\qquad
 \|F_{ij}(x)\|_p\le C_p/\sqrt\beta                                       \tag{6}
\]
for $p=2,4$. For each fixed edge the first bound improves to $O_e(1/\sqrt\beta)$. The constants in (6) are independent of $\epsilon,K$ for sufficiently large $\beta$.

### Smooth macroscopic averages in a common frame

Let $b_R$ be any deterministic two-form supported in $B_{3R/4}$ with
\[
             \|b_R\|_\infty\le C R^{-4},\qquad
             \|\nabla b_R\|_\infty\le C R^{-5}.
\]
Here and below bounds on the gradient refer to ordinary first differences. Then
\[
 \limsup_{\beta\to\infty}\mathbb E\left|\sqrt\beta\langle F,b_R\rangle\right|
                  \le C'(K^{-1}+\epsilon^2).                           \tag{7}
\]
To see this, split $B_R$ into $K^4$ closed cubes $Q_i$ of side $l=2R/K$. Replace $b_R$ by one constant per orientation per cube. The first-difference bound and (6) cost $O(1/K)$ after scaling. Summing over all faces in each closed cube duplicates only $O_K(R^3)$ faces, costing $o(1)$ at fixed $K$.

For one orientation in one cube, split the faces into $(l+1)^2$ parallel planar squares of side $l$. Let $H$ be the ordered product about the perimeter of one such square in the rooted gauge. In $L^1$,
\[
 \left\|\sum_{p\text{ in square}} F_p-\pi(H-I)\right\|_1
                         \le C l^2 R^2/\beta .                          \tag{8}
\]
Indeed for each positively oriented edge set the signed linear variable to $\pi A_e$, so reversal changes its sign since the algebra is skew-Hermitian. On any loop of unitary factors, the difference of the product from identity minus the sum of the deviations is bounded by a representation-dependent constant times the sum of pairwise products of chord sizes. This follows by telescoping and holds with no smallness restriction. Use (6) on each unit face, cancel the interior signed edge sums, and use the same bound on the perimeter of length $4l$.

Each perimeter uses only tangential links of $Q_i$. Its chord is bounded by the sum of the elementary chords in the same plane of **any** filling, by the product of conjugated elementary loops. Using one minimizing filling, summing over the planes and applying Cauchy–Schwarz gives at most $C l^2\sqrt{a(Q_i)}$. The contribution after multiplication by $\sqrt\beta R^{-4}$ and summation tends to zero for fixed $\epsilon,K$ by (5), since $\sqrt\beta/R^2$ stays bounded at fixed $\epsilon$. The errors in (8) total at most
\[
 C\sqrt\beta R^{-4} K^4 l^4 R^2/\beta\le C R^2/\sqrt\beta .
\]
This proves (7). In particular taking absolute values of all elementary curvatures before canceling the internal edges would lose the result.

### The integration-by-parts identity

For a fixed finitely supported real color two-form $w$, let $G$ be the scalar lattice Green kernel on $\mathbb Z^4$ and set
\[
 v=\chi(\cdot/R)(G*w),\qquad a=\delta v,\qquad b_R=Lv-w
\]
with a smooth cutoff $\chi$ identically one on the quarter cube and zero outside the half cube. Then $b_R$ satisfies (7)'s hypotheses, and
\[
              \|a\|_{\ell^1}+\|dv\|_{\ell^1}\le C_w R .                \tag{9}
\]
Indeed ordinary differences of order $j=0,1,2,3$ of $G$ are bounded by $C_j(1+|x|)^{-2-j}$. In the [Fourier argument for (6) of the interior proof](../proofs/wilson-curvature.md#3-green-functions-and-the-center), each difference gives an extra factor of the dyadic frequency $h$ and six integrations by parts give $C h^{2+j}(1+h|x|)^{-6}$ on that annulus. Summation gives the assertion. Apply the product rule in the cutoff annulus and $LG=1_{\{0\}}$ inside. On any fixed set for sufficiently large $R$, $da=d\delta(G*w)=Pw$, by the Fourier symbol of the exact projector, with the single zero frequency immaterial.

On the original product of free links use the smooth vector field
\[
        X U_e=(\operatorname{Ad}_{T_x^{-1}}a_e)U_e,\qquad e=(x,y),
\]
zero off the support of $a$. All participating links lie strictly in the free region. Its Haar divergence has absolute value at most $C_w R$, since each path is simple and each diagonal derivative of its coefficient costs at most $C|a_e|$. At a given configuration one can transport the variation by the fixed values of the gauges at that configuration. The first variation is then $XE=\langle F,d_{\widehat U}a\rangle$ with forward shifts by $\operatorname{Ad}\widehat U_i$. This is also obtained by differentiating the four factors of each plaquette. The [unit cube identity](../proofs/wilson-curvature.md#2-a-covariant-elliptic-estimate) gives $|d_{\widehat U} F|$ bounded by a constant times the sum of squared chords on the cube. Replacing a transported shift by an ordinary one costs at most $C |A_e|$ times the shifted norm. Consequently
\[
 \begin{split}
 \mathbb E|\sqrt\beta(XE-\langle F,da\rangle)|&\le C_w R^2/\sqrt\beta,\\
 \mathbb E|\sqrt\beta\langle dF,dv\rangle|&\le C_w (1+R)R/\sqrt\beta.
 \end{split}
\]
These follow by (6), (9) and Cauchy–Schwarz, with no derivative of the random frame in the action formula. Since $da=Lv-\delta dv$, (7) proves
\[
 \limsup_{\beta\to\infty}\mathbb E\left|
          \sqrt\beta XE-\langle\sqrt\beta F,w\rangle\right|
                           \le C_w(K^{-1}+\epsilon^2).                 \tag{10}
\]

For a fixed finite test $z$ put $f=\exp(i\langle\sqrt\beta F,z\rangle)$. On its fixed paths the coefficients $a_e$ stabilize. Evaluate the derivative at the rooted configuration by a fixed gauge transformation at the sample, using equivariance of the variation and invariance of the rooted observable under gauges fixing the root. At identity the derivatives on a conjugating path cancel, so $XF\to da=Pw$ on this set in $L^1$ by continuity, boundedness and (6). This evaluation includes the derivative of the frame in the observable. Haar integration by parts gives
\[
 \mathbb E[(Xf+f\,\operatorname{div} X)/\sqrt\beta]
                   =\mathbb E[f\sqrt\beta XE] .
\]
The divergence term vanishes by (9). The laws on fixed sets are tight and first moments uniformly integrable by (1). Pass along a subsequential limit $Y$, then let $K\to\infty$ and $\epsilon\downarrow0$ in (10). The ordered paths to fixed points are independent of these parameters. Thus
\[
 \mathbb E[\langle Y,w\rangle e^{i\langle Y,z\rangle}]
                 = i\langle Pw,z\rangle\,\mathbb E e^{i\langle Y,z\rangle}.
\]
Taking $z=t w$ and integrating the scalar characteristic-function ODE yields the centered Gaussian with covariance $P$. This holds for **all** finite $w$, including a single face. It excludes the constant harmonic component at one designated location without identifying an average over translates with its law.

## 5. From curvature to the requested total variation

For clarity, the last step follows the [earlier joint TV argument](maxwell-local.md#chords-and-joint-total-variation). In a fixed enclosing box every ordered rooted link differs from identity by $O_{\mathbb P}(\beta^{-1/2})$. Linearizing the finitely many words in that gauge sends each scaled fundamental log to the sum against any finite two-chain filling its cycle, up to $o_{\mathbb P}(1)$. Align the observation tree root with the ordered-gauge root, or start the entire argument at the chosen root by a bounded shift of center. Every such cycle has a filling in the contractible enclosing box. Fillings give the same Gaussian because their difference is killed by $\delta$ and hence by $P$. A combination of fillings of zero projected norm has zero boundary. Each distinct chord occurs only in its own cycle, so the joint Gaussian is nonsingular. This proves weak convergence.

Fix the observation tree by Haar translations on its interior vertices, leaving its root and all boundary vertices untouched. The joint Haar density $\rho$ on remaining links is smooth, with Wilson weight evaluated at the fixed tree. For any unit invariant derivative $Y_e$ on an observed chord, integration by parts and bounded incidence give
\[
 \mathbb E|Y_e\log\rho|^2=\beta\,\mathbb E Y_e^2 E\le C\beta .
\]
Multiply by a smooth cutoff in the observed variables supported in the product chart, equal to one near identity. Its lost mass is $o(1)$. In scaled logarithms the cut-off marginal density has uniformly bounded $L^1$ norm of its gradient. Each derivative costs $O(\beta^{-1/2})$ times bounded combinations of invariant derivatives, the cutoff and Haar Jacobian are smooth, and the score bound controls the differentiated weight after integrating out other links. Convolution at radius $\eta$ thus costs $O(\eta)$ in $L^1$ by translation. For fixed $\eta$ the convolutions converge pointwise by weak convergence and in $L^1$ by convergence of masses. Let $\eta\downarrow0$ using the Gaussian density. This proves joint TV for any sequence of boundary data and consequently the claimed uniformity.

Dependent extra words, unrelated roots without alignment and a tree selected after seeing the sample are outside this assertion. A tree alone without a chord gives a vacuous observation. A plaquette with three tree edges gives a nondegenerate one.

## 6. Sharpness at every finite positive ratio

Let $n/b_*\to c\in(0,\infty)$. Work first in the larger box $B_{3n}$ with side $L=6n$, using coordinates $0,\ldots,L$. Take a unit algebra vector $T$ and a fixed $\theta>0$ within the injectivity radius in the bi-invariant metric. On the tangential boundary prescribe the restriction of
\[
 U_2(x)=\exp(\theta x_1 T/L^2),\qquad U_j(x)=I\quad(j\ne2).
\]
Every full $12$ plane has perimeter holonomy $\exp(\theta T)$ based at its lower corner. All its perimeter edges are prescribed. Write $N=L^2(L+1)^2$ for the number of $12$ faces and $q=\theta/L^2$. The displayed field has $2E\le Nq^2$.

For any filling $V$ write $r_p=r(V_p)$. The geodesic distance from $I$ to a group element $H$ is at most $r(H)+C r(H)^2$ by the identity chart and compactness. Each perimeter is a product of conjugated elementary squares, so the bi-invariant distance triangle inequality gives
\[
 \theta(L+1)^2\le \sum_{p\parallel12} r_p+C\sum_{p\parallel12}r_p^2 .
\]
Completing squares gives the deterministic bound
\[
 \sum_{p\parallel12}(r_p-q)^2+\sum_{p\not\parallel12}r_p^2
                \le 2E(V)-Nq^2+Cq E(V).                              \tag{11}
\]
This uses the **entire** perimeter of a plane. Gauging the direction-one links to identity could change the opposite-wall links and would not justify a fixed lower bound for each individual row.

Sample the large box with these data. Its minimum is bounded by the displayed competitor, so (2) holds on the large box, and $\mathbb E E(B_{3n})^2=O(1)$. For the latter bound use the [two-temperature tail, (3)](../proofs/wilson-moments.md) with $L^4=O(\beta)$ and bounded minimum. Tile by $3^4$ boxes of side $2n$, including the central $B_n$. Thus (2) also applies to every tile in expectation, since its action is bounded by the whole action before refilling. For the simultaneous minimizing filling $V$, the same subtraction as in §3 gives $\mathbb E D_V(B_{3n})=o(1)$. Consequently the right side of (11) is bounded above by a nonnegative quantity of expectation $o(1)$, using $2a(B_{3n})\le Nq^2$ and $E(V)\le E(U)$. By the reverse triangle inequality for the vector of chords restricted to the central tile,
\[
 \mathbb E a_U(B_n)\longrightarrow
       \lim \tfrac12 (2n)^2(2n+1)^2 q^2=\frac{\theta^2}{2\cdot 3^4}.
\]
Indeed the squared difference between its norm and the reference norm is bounded by the left side of (11), and the reference norm stays bounded. The conclusion uses only minimum values, independently of choices of $V$.

Returning to the original sample, (2) now implies
\[
 \frac{\sum_{p\subset B_n}\mathbb E_\beta[\beta r(U_p)^2]}
      {6(2n)^2(2n+1)^2}
       \longrightarrow \frac g2+
                  \frac{\theta^2}{6\cdot 3^4\cdot 16c^4}.             \tag{12}
\]
The centered Maxwell value is $g/2$, since its Fourier projector has rank three per color away from zero and the six orientations are equivalent. Each face in this average is the positive central face of a radius-$n$ subbox about its base, contained in $B_{3n}$. Condition on that subbox exterior. The conditional law has deterministic tangential data once the exterior is fixed. Coordinate permutations allow any one prescribed positive orientation, exchanging inverse if needed. Therefore some deterministic data at radius $n$ have central expectation above $g/2$ by a fixed positive amount for every sufficiently large $\beta$. The average here is used only to **exhibit** adverse data, with no invariance assumption.

For these data the fourth-moment bound in (1) at this ratio makes $\beta r(U_p)^2$ uniformly integrable, and the log-chart failure probability tends to zero. Test the scaled log by $\min\{H,\beta r(\exp(z/\sqrt\beta))^2\}$ for fixed sufficiently large $H$. The actual truncation loss is bounded by $C_c/H$ up to the vanishing chart error, whereas the centered Gaussian expectation is at most $g/2$ by the exponential path length bound. This gives a **strictly positive limit inferior** for the supremum TV distance over deterministic boundary data at radius $n$. Use a fixed square with three tree edges and the remaining chord, or any fixed enclosing tree that contains those three edges.

At fixed $\beta$ this supremum for the central reading is nonincreasing with the radius containing the patch strictly inside, by conditioning and TV convexity. Hence bounded ratios tending to zero cannot restore uniform convergence either. Combined with §§3–5, divergence of the ratio is necessary and sufficient for the uniform assertion over all fixed patches. The argument does not identify a unique full law for nonzero limiting flux.

## 7. Provenance, checks and scope

The checkout at intake was `fc9e6c0637a00dfded0b6d8edf00577cbe70fa00`. The moments file was uncommitted. The main input hashes are SHA-256.

| File | Digest |
| --- | --- |
| [Wilson moments](../proofs/wilson-moments.md) | `35693241ebe845dc0c2985e88062650c9c86e9cf2c12e2011acad979575b137e` |
| [Wilson filling](../proofs/wilson-filling.md) | `59017b98d7a688d146ea1615a27a0ccdbed3aee1c50b31cb65568459160136b9` |
| [Curvature identities](../proofs/wilson-curvature.md) | `38f910291c844d21c636a6c09b16b7d5ad02e83f5ab5fca057efbf7a43f9b2cc` |
| [Earlier fixed-set Maxwell report](maxwell-local.md) | `132b549cd7955c4a6bf8099f42f675163233666d8cb9cde81dbe1c04b64e7536` |

The [entropy argument](maxwell-entropy.md), [integrated review](maxwell-integrated.md), [scale argument](maxwell-scale.md), [quarter-power review](maxwell-quarter-audit.md) and [sixth-power review](maxwell-sixth.md) concern periodic comparisons. Selecting a low-cost translate there does not control a specified center under arbitrary fixed boundary data. The rooted integration by parts and the score smoothing here build on the fixed-set report. The new elements proposed for scrutiny are the uniform minimum subtraction (3)–(4), the simultaneous refilling in §3, the plane-by-plane bound (7) for the Green error and the adverse-boundary extraction in §6.

[Chatterjee, arXiv:1602.01222v6](https://arxiv.org/pdf/1602.01222v6), especially Theorem 14.1, Lemma 15.4 and Lemma 16.2, gives antecedents for Gaussian restrictions, dividing into boxes and quadratic Wilson expansion for $U(N)$. [Brennecke, arXiv:2511.07297v2](https://arxiv.org/abs/2511.07297v2) evaluates the limiting Maxwell free energy. No value of that limit enters (4). These versions use the [arXiv distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), respectively. The literature check is limited and implies no priority claim. No external text or code was copied.

Analytic checks included the forest edge count, the eigenvalue loss in the chart, exact cancellation of the shared-face contributions to the decreases, the diagonal frame derivatives, orientation rank, the endpoint flux normalization and the order of limits. No simulation or formal replay was used. This is a microscopic bare Euclidean statement. It is compatible with massless Maxwell behavior, says nothing about a separately coupled sector invisible to these observables, and does not identify any physical time generator, vacuum, phase uniqueness, continuum limit or mass gap.
