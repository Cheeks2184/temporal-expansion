# Independent audit of the periodic Wilson thermal estimate

**Assignment and revision.** GPT-6.3 Astra, 16 December 2026. I saw the proof and was asked to try to falsify §§3–6 of [Thermal rank at a common bare coupling](purity-uv-audit.md), SHA-256 `e91f5b438c8cdb882e3f17c40d3b077f3b2779753fe90c69caaf92e1c71c1509` in the shared tree at `b2d500e085478ba664ccc747089cd4f99f795f35`. I checked its Wilson argument independently of the proposed renormalization group comparison. I did not review that comparison.

**Verdict.** Equations (5)–(12) survive the audit under the stated scale restrictions. Use a Cartesian partition, the same at all time lengths in (5), and count both based time faces at period two. I found no missing gauge volume, center factor or boundary cost of leading order. Only the fourth moment of a thin rectangle is needed. Below I give a quantitative joint-limit check and a further first-correction calculation for separate review. This is an analytic audit with a small exact arithmetic check, without kernel formalization.

Fix the faithful embedding of a compact matrix group $G\subset U(d)$, $h=\dim G>0$, probability Haar, $\|A\|^2=\operatorname{Tr}(A^*A)/d$, and $v(U)=\|1-U\|^2/2$. Constants may depend on that embedding. Use the untwisted Wilson density proportional to $\exp(-\beta\sum_f v(U_f))$, one link per positive direction and one face per unordered pair of directions at each site, on periods $(q,s,s,s)$ in sites. Let $M=\lfloor\beta^{1/4}\rfloor$, $s\ge M$, $2\le q\le M$, all periods integral, $\beta$ sufficiently large. Use $\lfloor s/M\rfloor$ intervals on each spatial circle, with any remainder added to the last interval. Delete every spatial link crossing an interval end, including the wrap for one interval. The boxes have side lengths $m_i\in[M,2M)$, volumes $v_B$ and internal spatial edge counts $e_B$. This explicit choice avoids any assumption concerning interfaces of an arbitrary tiling.

## 1. The trace and the seam

**Objection.** Full temporal gauge on a time circle can change the trace. In particular it can silently replace the gauge-invariant spectrum by the kinematic spectrum.

**Disposition.** Write $L$ for the spatial slice kernel with spatial half-weights on both sides and temporal factor $\prod_e\exp(-\beta\|x_e-y_e\|^2/2)$. It is positive semidefinite by restriction of a Euclidean Gaussian Fourier integral, and commutes with the unitary slice gauge action. Haar averaging gives the orthogonal projection $P$ onto invariant functions. Integrating one set of time links gives $T=LP=PL$. Its nonzero spectrum is the one on the full invariant space, with all allowed flux sectors. Reflection reverses time bonds and complex conjugates. Positivity improving follows from the strictly positive continuous kernel, giving a simple positive top $\lambda_0$. The Hilbert–Schmidt trace pairing yields $Z(q,s)=\operatorname{Tr}T^q$ for each integer $q\ge2$. At $q=2$ the two sets of time links are separate integration variables. The trace includes the vacuum. No thermodynamic phase has been chosen.

For an internal cylinder let $P_k(x)$ transport along the spatial tree from root $o$ to $x$, and $t_k(x)$ denote the original forward temporal link. Put $R_0=1$, $R_{k+1}=R_k t_k(o)$ for $k<q-1$, using $R_0$ at the wrap. Gauge by $R_kP_k(x)$ on the left and the inverse at the terminal vertex on the right. The new time link is $W_{k,x}g_k$, where
\[
 g_k=R_k t_k(o) R_{k+1\bmod q}^{-1},\qquad
 W_{k,x}=R_k P_k(x)t_k(x)P_{k+1\bmod q}(x)^{-1}t_k(o)^{-1} R_k^{-1}.
\]
Thus $g_k=1$ except for the seam value $g$ and $W_{k,o}=1$. Under the reference product Haar measure one first conditions on the $q(v_B-1)+q-1$ tree links. The changes on the others are independent left and right translations, including on all cut bonds. Then condition on $g$ and translate the other time links on the right by $g_k^{-1}$. This leaves exactly $q(e_B-v_B+1)+q(v_B-1)=qe_B$ chart candidates plus $g$. There is no quotient of $g$ by conjugation. These are statements about the integration measure, with no independence assumption under the Wilson density.

For $e=(x,y)$ the time face in this gauge is
\[
 A_{k,e}W_{k,y}\big(g_k A_{k+1,e}^{-1}g_k^{-1}\big)W_{k,x}^{-1}.
\]
This gives precisely (6) with $d_0 b=b(y)-b(x)$ and twist $\operatorname{Ad}_{g_k}$, even for $g$ far from one. In particular a noncontractible root loop never needs a small-log estimate for the upper bound.

## 2. Determinants and mode count

Let $D$ be the spatial incidence with the root column deleted, $U$ the chord embedding and $\Pi$ projection orthogonal to gradients. Reordering rows places the identity on the chords and the reduced tree incidence on the other diagonal block of $[U,D]$. The latter is unimodular by leaf removal. Taking orthonormal transverse and gradient coordinates therefore gives
\[
  1=|\det(\Pi U)|\sqrt{\det D^*D}.
\]
Completing the square in the temporal logs on every slice contributes $(2\pi)^{(v_B-1)/2}/\sqrt{\det D^*D}$ per color. The transverse change of spatial variables contributes the inverse of $|\det(\Pi U)|$. They cancel apart from the Gaussian power of $2\pi$. The adjoint twist commutes with the spatial projections. There is no $q$-dependent longitudinal determinant.

For spatial curl $C$, the full edge Laplacian is $C^*C+d_0d_0^*$ with **all** vertex columns in $d_0$. Tensoring the path incidence singular vectors gives a cosine at vertex coordinate $x$ proportional to $\cos(\pi n(x+1/2)/m)$ and a sine on edge $x\to x+1$ proportional to $\sin(\pi n(x+1)/m)$. On the block $p_i=\pi n_i/m_i$, $0\le n_i<m_i$, there are $k=\#\{i:n_i>0\}$ edge directions. In this basis the gradient is a vector of signed components $2\sin(p_i/2)$ and the curl is exterior multiplication by the same vector up to orientation. Hence $C^*C$ has $k-1$ transverse eigenvalues $\lambda=4\sum_i\sin^2(p_i/2)$ for $k\ge1$. The zero tuple has no edge vector. This also counts $e_B-v_B+1$ transverse modes and proves strict positivity there.

For one such mode with $\omega=2\operatorname{arsinh}(\sqrt\lambda/2)$, the twisted time shift has roots $z^q=e^{i\theta}$ on an adjoint eigenspace. Each determinant factor is $e^\omega|1-e^{-\omega}z|^2$. Their product is $e^{q\omega}|1-e^{-q\omega+i\theta}|^2$, minimized at $\theta=0$. For $q=2$ it is $(\lambda+2)^2-2-2\cos\theta$, which would change if one used a single unoriented time edge. Complexification counts the real determinant once, including both members of any nonreal conjugate pair. Restoring the chart density $j(0)$ in orthonormal Lie coordinates gives
\[
 J_B(g)\le J_B(1)=c_\beta^{qe_B}\prod_j
 e^{-qh\omega_j/2}(1-e^{-q\omega_j})^{-h},\qquad
 c_\beta=j(0)(2\pi/\beta)^{h/2}.
\]
An adjoint-trivial center or disconnected component can give equality in the determinant comparison. Its Haar weight cannot increase the upper bound. The lower comparison uses just a small neighborhood of the identity.

## 3. The upper estimate is local in the true marginal

I checked the needed [strip proof, §§1–3](wilson-strip-moments.md) at SHA-256 `4c05ab829ac9fd7e178f6f5597074d27019d6241d24fea2b1e22c875380732c3` and its [audit](wilson-strip-audit.md) at `49a8d01322445ef4ea780ca6f02cba3b6754076784bcfd53b86908a31de6fcab`. The first hash differs from the older one quoted in §4. The required bound is present in this revision. In particular the long axis can be spatial, with time period two among the transverse sides. The transported scalar source telescopes after multiplying the endpoint by the ordered gauge transports. Compressing the sphere variable to degree four preserves the fourth derivative between constant endpoints. Gaussian Fourier conjugation of the kernel with the marked direction removed gives positive compressed kernels at imaginary source. For complex source the form bound against that positive operator costs $e^{(\operatorname{Re}z)^2/2}$ per marked step. Schatten Hölder around the full period $N$ then costs at most $b_4^{r/N}e^{r(\operatorname{Re}z)^2/2}$ after dividing by $Z$, where $b_4$ is the fixed angular dimension. Cauchy at $2/\sqrt r$ and the sphere fourth moment give $\mathbb E\|1-U_{1\times r}\|^4\le C_d(r/\beta)^2$. The constant endpoint projection and imaginary-source positivity matter, respectively, for closing the angular path and for odd $N$.

In the coordinate-ordered tree, inserting an extra spatial step and commuting it past the later runs produces at most two thin rectangles. The explicit $W$ formula gives at most three by successively removing the spatial runs on the two adjacent slices. All lengths are at most their period. Dependent conjugations are harmless by the pointwise triangle inequality and bi-invariance. For the event $E_B$ that all candidates fit the fixed chart,
\[
 \Pr(E_B^c)\le C_G qM^3(M/\beta)^2\le C_G M^{-2}.
\]
This weaker estimate already suffices. It applies separately to each cylinder, so $s$ can grow arbitrarily fast. Conditioning costs at most a factor two in nonnegative moments for large $M$. For maximal unscaled face log norm $a$ and linear sum $l$, the matrix product differs from $1+l$ by $O_G(a^2)$, uniformly in the seam conjugation. Thus
\[
 \beta\,\mathbb E[|v(U_f)-\|l\|^2/2|\mid E_B]
 \le C_G\beta\,\mathbb E[\|1-U_f\|a^2+a^4\mid E_B]
 \le C_G(M/\sqrt\beta+M^2/\beta)\le C_G/M .
\]
Here the unit face itself has second moment $O_G(1/\beta)$ by the same strip estimate. The mean log Haar-density error is $O_G(\sqrt{M/\beta})$.

Write $H$ for the cut integral, $\nu$ the joint law of internal coordinates and $\pi=\prod_B\pi_B$ their reference product Haar. The exact identity for $f=\log Z$ is $\mathbb E\log H-\beta\sum_B\mathbb E S_B-D(\nu\Vert\pi)$, with $S_B$ the internal action without $\beta$. Subtracting marginal entropies in place of the joint entropy gives an upper bound by nonnegative mutual information. Splitting each marginal pays binary entropy at most $\log 2$. The bad conditional contribution is nonpositive because its relative entropy uses the original probability Haar reference and its action is nonnegative. On the good part, changing variables and using the Gaussian variational inequality gives at most $\Pr(E_B)\log J_B(1)+O_G(qv_B/M)$ before binary entropy. Since $\omega_j\gtrsim M^{-1}$, $|\log J_B(1)|\le C_Gqv_B\log\beta$. The discarded probability times this absolute value is affordable. Bounding a bad Haar volume in units of an exponentially small partition function would fail here.

There are $Q=q(3s^3-\sum_B e_B)=O(qs^3/M)$ cut links. At each outgoing spatial interface retain faces for a spanning tree of its transverse rectangle times the time cycle. A tree edge uses two cut links of this interface and two internal links, including when the interface returns to the same box. Omit all other crossing faces, including those at intersections. Leaf integration costs $\int e^{-\beta v}\le C_G\beta^{-h/2}$ by compactness, faithfulness and the quadratic identity chart. The $3b_0$ interface roots for $b_0$ boxes lose $O_G(b_0\log\beta)$, so $\log H\le Q\log c_\beta+O_G(qs^3/M)$. This restores the full power $3qs^3$ of $c_\beta$ in the upper estimate.

## 4. The lower comparison and pinning

**Objection.** Fixing $g=1$ has zero Haar mass. Narrowing all boundary variables could also lose a logarithm per surface site through either their density or the Gaussian determinant.

**Disposition.** Restrict each $g$ to radius $\beta^{-2}$, paying $O_G(\log\beta)$ per box. Lipschitz continuity bounds the change to the identity twist in the scaled internal action by $C_G/\beta$ per seam face, uniformly before averaging. The root time log at the seam is now zero in the comparison Gaussian. This last condition removes a genuine flat direction in the boundary calculation.

Take the tree of §5, with each top interior row attached at only one end. It has a spanning subtree on the spatial shell, and each root path consists of a bounded number of straight runs. Let $H_0$ be the one-color Hessian in the free scaled coordinates, $B'$ the boundary coordinates (tangential spatial chords and nonroot boundary temporal variables), $I$ the rest, $k=|B'|=O(qM^2)$. The Schur complement is the quadratic form obtained by minimizing over $I$, so dominates the Gram matrix $S$ of the shell faces in $B'$. Any zero of $S$ has zero spatial circulations on a cubical two-sphere at each slice. The fundamental cycles bound sums of faces, so all its tree-gauged spatial entries vanish. The remaining time curls set the temporal values constant on each connected shell, hence zero at every time by the root. Consequently $S$ is positive definite and integral. Thus $\det H_0/\det(H_0)_{II}\ge\det S\ge1$.

More explicitly, for $V_h$ the Euclidean unit ball volume in $h$ dimensions, the ratio of the interior Gaussian mass times the boundary ball volumes to $J_B(1)$, retaining the same constant chart factors, is
\[
 \left(\frac{V_h}{(2\pi)^{h/2}}\right)^k
 \left(\frac{\det H_0}{\det(H_0)_{II}}\right)^{h/2}.
\]
The ratio is bounded below by $e^{-C_G k}$. There is no additional power of $\beta$ per pin. Under independent centered uniform balls the cross energy with the interior averages to zero, and the boundary self-energy costs $O_G(k)$ by bounded incidence.

For the conditional Gaussian with boundary zero, linear variances are bounded by the unconditioned ones. If $K$ collects the curls of (6) at $g=1$, their covariance $K(K^*K)^{-1}K^*$ is a projection. Along a tree path the time curls sum with signs to the temporal variable, giving variance $O(M)$. A chord reads its tree-cycle current $j$ against the transverse spatial variable. The marginal precision after integrating temporal logs dominates the direct sum of spatial transverse curl precisions. Thus the variance is at most $\langle j,(C^*C+d_0d_0^*)^{-1}j\rangle$ because $d_0^*j=0$. For a straight run in direction $i$, a normalized product coefficient is at most $C M^{-3/2} M/n_i$ by summing the sine, with $n_i\ge1$. Using $\lambda\gtrsim |n|^2/M^2$ gives a bound
\[
 CM\sum_{a=1}^{2M}a^{-2}\sum_{b,c=0}^{2M}(a^2+b^2+c^2)^{-1}
 \le CM\log(2M).
\]
Apply the triangle inequality in the inverse-Laplacian norm over the bounded number of runs. The interior stays in the chart except with probability at most $C_GqM^3 e^{-c_G\beta/(M\log(2M))}$. Restrict to this symmetric event and use independent boundary balls. The Gaussian quadratic in $I$ cancels against the trial density. Joint sign reversal kills the homogeneous degree-three Taylor term in expectation, without requiring that the true Wilson weight have this symmetry. The scaled fourth-order remainder costs $O_G(M^2\log^2(2M)/\beta)$ per face and the log Haar correction costs $O_G(\sqrt{M\log(2M)/\beta})$ per variable. Both are $O_G(1/M)$. Jensen now gives at least $\log J_B(1)-O_G(qM^2+\log\beta)$ for the log of the restricted internal integral, including the holonomy restriction.

Restrict translated cut links to radius $\beta^{-1/2}$ at cost in log measure $Q\log c_\beta-O_G(Q)$. Any crossing face either has only cut links or has its remaining links tangent to the boundary cylinder. These include the small seam factors even for adjacent boxes with independent roots. Hence all $O(Q)$ crossing faces cost $O_G(1)$ each in scaled action. This proves the lower bound with the same normalization.

### Exact small-volume control

I used single-threaded Python integer arithmetic, without simulation. For replay take vertices $\{0,1,2\}^3$, root $(0,0,0)$, and a parent lowering $y$ if positive on the bottom, otherwise lowering $x$ on the bottom away from the root. Above it lower $z$ except at $(1,1,2)$ where the parent lowers $x$. Use positive edges, omit tree and root columns, and build rows from spatial square circulations and $a_{k,e}+b_{k,y}-b_{k,x}-\sigma_k a_{k+1,e}$ with $\sigma_k=1$ except for the last sign $\sigma$. The $-1$ test represents one twisted real color. Compute $H=K^*K$, its interior principal minor and the boundary-only Gram $S$ by fraction-free Bareiss elimination. Each slice has 28 chords and 26 time variables, of which 48 variables lie on the boundary. With $t_0=2$, $t_1=2+\lambda$, $t_{r+1}=(2+\lambda)t_r-t_{r-1}$, I checked exact equality
\[
 \det H=\prod_{n\in\{0,1,2\}^3}
 [t_q(\lambda_n)-2\sigma]^{(k(n)-1)_+},
 \quad \lambda_n=\sum_i (0,1,3)_{n_i},
\]
and $\det H\ge \det H_{II}\det S>0$ in all four cases. The two residue columns below use modulus $1{,}000{,}000{,}007$.

| $q$ | $\sigma$ | $\det H$ mod prime | $\det S$ mod prime | exact $\det H_{II}$ |
| --- | --- | --- | --- | --- |
| 2 | +1 | 670705111 | 75865835 | 117964800 |
| 2 | −1 | 400034570 | 887586769 | 191102976 |
| 3 | +1 | 460648592 | 452781612 | 1778446285056 |
| 3 | −1 | 553286869 | 373137994 | 1920800000000 |

## 5. Uniform extraction and leading constants

Define $\psi(x)=-\log(1-e^{-x})$, $\Phi(q)=h\sum_{B,j}\psi(q\omega_j)$, $A=3s^3\log c_\beta-(h/2)\sum_{B,j}\omega_j$, $X(q,s)=f(q,s)-q\log\lambda_0$, and $F(q,s)=2X(q,s)-X(2q,s)=-\log P(q,s)$ with $P(q,s)$ the purity. The two comparisons give
\[
 |f(q,s)-qA-\Phi(q)|\le C_G qs^3/M .
\]
Since $\omega(p)\asymp |p|$ on the momentum cube, shell counting gives $\Phi(q)\le C_Gs^3/q^3$. Equivalently, the integral comparison below gives the same bound. Positivity of the ordinary normalized trace spectrum makes $X$ nonnegative and decreasing at fixed $s,\beta$. Taking $l=\lfloor M/2\rfloor$ gives
\[
 \frac{f(2l,s)-f(l,s)}l\le\log\lambda_0\le\frac{f(l,s)}l,
 \qquad |\log\lambda_0-A|\le C_G s^3/M .
\]
The thermal term here contributes only $O_G(s^3/l^4)$. This proves the second half of (5). It also gives a bulk check. Since $\omega$ is Lipschitz, a spatial Riemann sum with the plane modes counted separately yields
\[
 \frac{\log\lambda_0}{s^3}=3\log c_\beta-
 \frac h{\pi^3}\int_{[0,\pi]^3}\omega(p)\,d^3p+O_G(M^{-1}).
\]
Averaging $\log(\lambda+2-2\cos t)$ in $t$ gives $\omega$ by factoring out $e^\omega$ and integrating the logarithm series. This agrees with the four-dimensional Maxwell constant in Brennecke's formula below.

**Uniform joint-limit check.** For a box let $\delta_i=\pi q/m_i$, $x_i=\delta_i n_i$ and $u_q(x)=\psi(q\omega(x/q))$ on $[0,\pi q]^3$. This function decreases in each coordinate and is bounded by $\psi(c|x|)$ for a fixed $c>0$. The sum for all three indices positive, multiplied by $\prod_i\delta_i$, lies between its integrals on $\prod_i[\delta_i,\pi q]$ and $\prod_i[0,\pi q-\delta_i]$, by opposite corners of mesh cells. The missed slabs cost $O(q/M)$ since the two-dimensional integral of the radial bound on a coordinate plane is finite. The plane sums have two positive indices and multiplicity one. Their weighted contribution is also $O(q/M)$ by the same comparison in two dimensions. The origin and axes have zero multiplicity. Hence uniformly in $s$,
\[
 \frac{q^3\Phi(q)}{s^3}
  =\frac{2h}{\pi^3}\int_{[0,\pi q]^3}u_q(x)\,d^3x+O_G(q/M).
\]
The weights in summing the errors are $v_B/s^3$ and sum to one. By dominated convergence the integral with its prefactor tends to $h\pi^{-2}\int_0^\infty r^2\psi(r)\,dr=2h\zeta(4)/\pi^2=h\pi^2/45$. The Wilson error after normalization is $O_G(q^4/M)$. Therefore for **any** joint sequence $\beta\to\infty$, $s\ge M$, $q\to\infty$, $q^4/M\to0$,
\[
 \frac{q^3 X(q,s)}{s^3}\longrightarrow\frac{h\pi^2}{45},\qquad
 \frac{q^3 F(q,s)}{s^3}\longrightarrow
 (2-2^{-3})\frac{h\pi^2}{45}=\frac{h\pi^2}{24}.
\]
The purity comparison uses $2q\le M$ eventually. It holds for the smallest allowed $s=M$ as well as for unboundedly many boxes.

**Additional calculation for review.** For $r=|x|>0$, $n=x/r$ and $r\le\varepsilon q$ with fixed small $\varepsilon$,
\[
 q\omega(x/q)=r-\frac{r^3}{24q^2}\left(1+\sum_i n_i^4\right)+O(r^5/q^4).
\]
Taylor expand $\psi$ using $-\psi'(r)=1/(e^r-1)$. The integrated error is $O(q^{-4})$ since the pointwise remainder is bounded by
$C q^{-4}[r^5/(e^{cr}-1)+r^6 e^{cr}/(e^{cr}-1)^2]$ and the omitted tail is exponentially small. The spherical average of $\sum_i n_i^4$ is $3/5$. Thus the integral correction coefficient is $h(1+3/5)\,120\zeta(6)/(24\pi^2)=8h\pi^4/945$. For $2\le q\le M/2$ this gives
\[
 \begin{aligned}
 q^3 X(q,s)/s^3&=h\pi^2/45+8h\pi^4/(945q^2)+O_G(q^{-4}+q^4/M),\\
 q^3 F(q,s)/s^3&=h\pi^2/24+h\pi^4/(60q^2)+O_G(q^{-4}+q^4/M).
 \end{aligned}
\]
The second correction uses $2-2^{-5}$. Resolving the displayed corrections requires $q\to\infty$ and $q^6/M\to0$ by this estimate. The relative correction to $X$ is the familiar $8\pi^2/(21q^2)$ for the Wilson free energy.

## 6. Long times, failure tests and scope

At $q_0=\lfloor M^{1/4}\rfloor$, combining $q_0^{-3}$ and $q_0/M$ gives $X(u,s)\le X(q_0,s)\le C_Gs^3M^{-3/4}$ for $u\ge q_0$ and $0\le F(u,s)\le2X(u,s)$. This proves (11) including the $\lceil\beta^{1/16}\rceil$ threshold, without applying a short-time pressure expansion at $u$. A normalized positive spectral power also gives this bound for real $u\ge q_0$ by monotonicity. The literal Wilson periods are integers.

Use the [project trajectory](../proofs/window.md) solely for the following implication. Take physical step $D_N^{-1}$, $\beta=\beta_{Np}\asymp\log D_N$ fixed across comparison rectangles, $s/D_N\to R>0$, $u/D_N\to t>0$, first refining at fixed parent and then taking the prescribed parent subsequence. Set $B_N=s^3 M^{-3/4}$ and $E_i=-D_N\log(\lambda_i/\lambda_0)$ on positive eigenvalues. Then $q_0/D_N\to0$ and $B_N\to\infty$. Taking out the factor at $u-q_0$ gives
\[
 \sum_{E_i\ge K B_N} e^{-uE_i/D_N}
 \le \exp\{[C_G-K(u-q_0)/D_N]B_N\}.
\]
The asserted $K>2C_G/t$ suffices for decay. For fixed $E$, the count instead satisfies only $\log\#\{i:E_i\le E\}\le C_G B_N+q_0E/D_N$. These statements are uniform in the parent only with uniform running and shape estimates.

At $q\asymp M^{1/4}$ the normalized pressure error need no longer vanish. At fixed positive physical time the short-time regime fails by a much larger factor. Neither the purity seed nor a cutoff-independent rank bound follows. For example, tensoring an abstract transfer with $\operatorname{diag}(1,e^{-m_N/D_N})$, $m_N\downarrow0$, increases $X$ by at most $\log 2$ and preserves both leading limits and the bound (11), yet introduces an arbitrarily soft excitation. Taking $m_N=0$ models degenerate sectors and forfeits simplicity of the finite-volume top. These tests concern the inference from the estimates alone. They make no claim about the actual Wilson spectrum. The reviewed proof does not establish phase selection, a physical mass gap or continuum identification.

## 7. Primary comparisons

* [M. Lüscher, DESY 76/54, Propositions 1–2 and footnote 3](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf) treats Wilson transfer positivity for $SU(N)$ and qualifies temporal gauge fixing for cyclic boundary conditions. The direct projected-kernel derivation above keeps the finite-period Haar integral. I found no separate reuse license on the DESY record.
* [S. Chatterjee, arXiv:1602.01222v6, Theorem 2.1 and §§9–10](https://arxiv.org/pdf/1602.01222v6) treats the weak-coupling bulk free energy in $U(N)$ boxes. [C. Brennecke, arXiv:2511.07297v2, Theorem 2, (14)](https://arxiv.org/pdf/2511.07297v2) evaluates its Maxwell determinant constant. A bulk $o(1)$ per site alone would leave the thermal scale $q^{-4}$ unresolved. The former carries the arXiv nonexclusive distribution license, the latter CC BY 4.0.
* [J. Engels, F. Karsch and T. Scheideler, hep-lat/9905002v1, (2.9)–(2.10)](https://arxiv.org/pdf/hep-lat/9905002v1#page=6) distinguish the derivative observable from the vacuum-subtracted free energy at lowest order. The latter has the relative coefficient $8/21$ in powers of $\pi/q$, matching the independent calculation. [B. Bringoltz and M. Teper, hep-lat/0506034v2, (3.1)](https://arxiv.org/pdf/hep-lat/0506034v2#page=9) use the same free-gas normalization. [F. Gliozzi, hep-lat/0701020v2, (2)](https://arxiv.org/pdf/hep-lat/0701020v2#page=3) discusses a shape-dependent logarithm for a free periodic gas. Here $s/q\to\infty$ and the audit resolves no logarithmic finite-size contribution. All three arXiv records link to the assumed nonexclusive distribution license.
* The [open-box proof](../proofs/maxwell-scale.md) and [quarter-power audit](maxwell-quarter-audit.md) supply project precedents for the boundary and entropy methods. The finite-period estimate reviewed here requires the retained time circle and the error bound for the interacting measure. I found no justification for inferring it from the cited bulk or free-gas results alone. No claim of priority.
