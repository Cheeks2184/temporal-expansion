# Local Maxwell limit of the periodic Wilson measure

Independent statement-first review, GPT-6.3 Astra, 2026-12-16. I examined the proposed local limit and total variation assertions before seeing any proposed proof. This is an independent analytic derivation, including a pressure argument for the stated aspect ratios. It has no kernel verification or second review of its own.

**Verdict.** In a single based frame the limit is the centered Maxwell field along the full sequence. The constant harmonic term vanishes. Joint total variation holds for the logarithms of distinct chords of a fixed tree, including a tree in just one spatial slice. Independent slice roots require alignment for the joint assertion. Without it there is a counterexample below.

## Conventions and scope

Write \(G\subset U(d)\) for the fixed faithful image, \(m=\dim_{\mathbb R}\mathfrak g\), with \(G\) connected compact simple. Use the real matrix inner product \(d^{-1}\operatorname{Re}\operatorname{Tr}(X^*Y)\), its norm and its orthogonal projection \(\pi\) to \(\mathfrak g\). Take one positive link per edge, inverse on reversal, path products in traversal order, one plaquette per site and pair \(i<j\), traversed first in direction \(i\), then \(j\). On a periodic rectangle of \(V\) sites take probability proportional to \(\exp(-\beta S)\) against product probability Haar, with
\[
 s(U)=1-d^{-1}\operatorname{Re}\operatorname{Tr} U
       =\tfrac12\|U-I\|^2,\qquad S=\sum_p s(U_p).
\]
All four sides tend to infinity, \(\beta\to\infty\), and \(\log\beta=o(L)\) for the **longest** side \(L\). All local paths, boxes and test sets are fixed in lattice units and embedded without wrapping for large tori. Choose deterministic paths \(\gamma_x\) from one root to every base vertex, with transports \(T_x\). The field tested is
\[
 F^\beta_p=\sqrt\beta\,\pi(H_p-I),\qquad H_p=T_x U_p T_x^{-1}.
\]
The lattice exterior derivative \(D\) uses forward differences, and \(P\) projects the real \(\ell^2\) space of two-cochains with orthonormal colors onto \(\mathcal E=\overline{D C_c^1}\). The claimed limit is a centered Gaussian random collection \(M\) with covariance \(P\) on finite tests. There is no claim of almost sure \(\ell^2\) membership. This is a Euclidean microscopic statement. No reflection, vacuum choice, continuum construction, physical time generator, mixing or gap enters.

## Pressure on rectangles

Let \(p_V(\beta)=V^{-1}\log Z_V(\beta)\) and \(z_\beta=\int_G e^{-\beta s(U)}\,dU\). I obtain
\[
 p_V(\beta)-3\log z_\beta\longrightarrow
 -m\int_{[-\pi,\pi]^4}\log\!\left(\sum_{j=0}^3|e^{iq_j}-1|^2\right)
                  \frac{d^4q}{(2\pi)^4}.                                      \tag{1}
\]
Only existence of a common finite constant is needed. In orthonormal exponential coordinates with Haar density \(j\), \(z_\beta\sim j(0)(2\pi/\beta)^{m/2}\). Indeed the minimum is unique, the Hessian there is the identity, and compactness gives exponential suppression outside a fixed chart. Under the normalized one-link weight, \(\sqrt\beta\log U\) tends to a standard color Gaussian by the same local change of variables. Any value assigned off that chart is harmless here.

**One long axis.** Relabel a longest direction as 0 for this calculation. Write \(N=V/L\). Gauge away the \(L-1\) nonclosing links on each of the \(N\) axial lines. This is a forest. Conditional on its links, the changes of all the other links are fixed left and right translations, so the remaining reference measure is product Haar. There are \(3V\) spatial variables and \(N\) closing axial links. The \(3N(L-1)\) nonclosing mixed plaquettes have prices
\(s(U_{t,e}U_{t-1,e}^{-1})\), where \(e\) ranges over the positive spatial links, including wraps. Thus their weights alone yield independent spatial-link random walks starting at independent Haar links at time 0, with independent left increments of the one-link law above, and factor \(z_\beta^{3N(L-1)}\).

**Fixed Gaussian block.** Fix \(k\ge 2\). Put \(B=\{1,\ldots,k\}^3\). Assign three spatial variables to every anchor \(x\in B\), even for links exiting \(B\). For one real color define the matrix \(Q_k\) of the form
\[
 A^TQ_kA=\sum_{t=1}^k\|A_t-A_{t-1}\|^2+
          \sum_{t=1}^k\|D_B A_t\|^2,\qquad A_0=0,                            \tag{2}
\]
where \(D_B\) takes only spatial squares wholly inside \(B\). Norms here sum over the indicated finite coordinates. Let \(J_k\) select anchors \((t,x)\) on any face of the four-dimensional block, as a diagonal projector on links. Put \(Q_k^+=Q_k+24J_k\).

**Upper bound.** Drop closing mixed plaquettes. Split the nonclosing steps into full successive runs of \(k\) and a remainder. Tile the spatial slices by disjoint full \(B\)'s plus a remainder. Keep only internal spatial plaquettes at the \(k\) arrival times in each full block. Each discarded weight is at most one. Crucially, every nonclosing mixed weight is still counted, including on all discarded spatial sites. Denote by \(b_{\beta,k}\) the supremum, over arbitrary starting spatial configurations in one cube, of the expected product of its kept spatial weights over one run under the normalized walks. Conditioning successively on the past and using independence across cubes bounds the remaining expectation by \(b_{\beta,k}\) to the power of the number of full blocks.

I claim \(b_{\beta,k}\to(\det Q_k)^{-m/2}\). For any sequence of starting configurations take a converging subsequence. If some initial internal holonomy has \(\sqrt\beta\|U_p-I\|\to\infty\), its first arrival differs by \(O_{\mathbb P}(\beta^{-1/2})\) in matrix norm. That factor goes to zero in probability and the product is bounded by one. Otherwise pass to a further subsequence with all scaled initial deviations converging, using the divergent case for any unbounded subsequence as needed. The limiting connection is flat inside a contractible cube. A fixed spatial gauge, constant in time, makes its internal links identity by path independence. This preserves the increment law by conjugation invariance. Exiting links play no role in the retained spatial factors.

In this gauge write the scaled initial holonomy deviations as \(b+o(1)\), necessarily tangent. For fixed \(k\), the scaled deviations at arrivals converge jointly to \(b+D_B A_t\), with \(A_t\) the partial sums of independent standard Gaussian link increments. Indeed, subtract the initial plaquette product before expanding in the increments. The derivatives approach the signed incidences as the initial links tend to identity, with no need for a rate on those links. The remainder after scaling is \(o_{\mathbb P}(1)\) by tightness of the finitely many scaled increments. For a centered Gaussian vector \(Y\) of covariance \(C\), completion of the square gives
\[
 \mathbb E e^{-\|Y+b'\|^2/2}
 =\det(I+C)^{-1/2}e^{-\langle b',(I+C)^{-1}b'\rangle/2}.
\]
Apply this to the stack of curls with repeated shift \(b\). The maximum is attained for zero shift, realized in the limit by identity starting links. The triangular increments-to-positions change has determinant one. Integrating the zero-shift weight gives precisely (2)'s determinant factor, including the unused exiting-link walks. This subsequence argument applies to maximizing starts.

For \(n_k=\lfloor(L-1)/k\rfloor\prod_{i=1}^3\lfloor L_i/k\rfloor\) full blocks, where \(L_i\) are the spatial side lengths, this gives \(Z_V\le z_\beta^{3N(L-1)} b_{\beta,k}^{n_k}\). We have \(n_k/V\to k^{-4}\). The normalization difference \(3|\log z_\beta|/L\) vanishes. Consequently
\[
 \limsup(p_V-3\log z_\beta)\le -\frac{m}{2k^4}\log\det Q_k .                 \tag{3}
\]

**Lower bound.** In the same forest gauge, tile all \(L\) sites in direction 0, beginning immediately after the closing seam, and the spatial sites as above. Write every remaining link as \(\exp(X/\sqrt\beta)\). Restrict full-block spatial coordinates to \(\|X\|\le R\) per link, residual spatial and closing axial coordinates to \(\|X\|\le1\). First hold \(k,R\) fixed. Within blocks the ordinary mixed differences for \(t=2,\ldots,k\) and the internal spatial curls give the Gaussian cost in (2) divided by two, up to \(o(1)\) per block uniformly on the restriction, with the artificial first term \(\|A_1\|^2/2\) added for an upper bound on cost.

For the remaining plaquettes we bound their action by sums of squared boundary coordinates. In fact
\[
 \beta s(U_p)\le 2\sum_{e\in\partial p}\|X_e\|^2
\]
by the unitary product telescoping inequality and \(\|\exp X-I\|\le\|X\|\), taking fixed links to have zero coordinate. Each link occurs at most six times. Every full-block variable in such a plaquette has an anchor on a block face. A spatial square crossing a cut uses anchors on either the last or the first plane normal to that cut. Mixed steps crossing time blocks or the seam use endpoint times only. This pays at most \(12J_k\) in the cost plus \(12\) times the sum of squared residual and closing coordinates. In particular there is no \(\log\beta\) charge per short-direction face.

After dividing by \(z_\beta\) per spatial link, the chart reference measure on bounded sets tends uniformly in density to \((2\pi)^{-m/2}dX\). The residual spatial links therefore cost only \(O(1)\) each on the log scale and are \(o(V)\) in number. The \(N\) extra closing links cost \(O(N(1+\log\beta))=o(V)\). The resulting lower bound factorizes. For each full block the normalized integral in the bound converges to
\[
 (2\pi)^{-3mk^4/2}\int_{\max_e\|X_e\|\le R}
    \exp\!\left(-\tfrac12\sum_{a=1}^m (X^a)^T Q_k^+ X^a\right)dX,
\]
where \(X^a\) stacks the link coordinates of color \(a\). Taking the joint limit at fixed \(k,R\), then \(R\to\infty\) by monotone convergence in a single block, gives
\[
 \liminf(p_V-3\log z_\beta)\ge -\frac{m}{2k^4}\log\det Q_k^+.               \tag{4}
\]

**Check of constants.** Both matrices have spectra in \([c/k^2,C]\), by summing axial differences from 0 and by bounded stencil size. Their difference has rank \(O(k^3)\), so interlacing bounds the normalized log determinant difference by \(O(k^{-1}\log k)\). This already squeezes all sequences to one constant. To evaluate it, replace the spatial curl by the periodic one and the initial condition by \(A_0=-A_k\). Again the rank change is \(O(k^3)\) with the same spectral bounds, now by the antiperiodic time frequencies. For \(q_0=(2l+1)\pi/k\), \(q_i=2\pi l_i/k\) in space, put \(\lambda_j=|e^{iq_j}-1|^2\). The three eigenvalues at each frequency are \(\lambda_0,\sum_j\lambda_j,\sum_j\lambda_j\), by the spatial curl symbol. The product of \(\lambda_0\) over time frequencies is \(4\) by evaluating \(z^k+1\) at 1. The other log sums converge to the integral in (1). Indeed the grid avoids the origin by at least \(\pi/k\) and has \(O((kr)^4)\) points within radius \(r\ge\pi/k\), so dyadic shells control the logarithmic singularity. This proves (1).

**Energy and tightness.** A short independent tightness check is useful. Keeping just the nonclosing mixed plaquettes gives \(Z_V\le z_\beta^{3(V-N)}\). Restricting all \(3V+N\) forest-gauge variables to the unit scaled ball gives \(Z_V\ge e^{-CV}(c z_\beta)^{3V+N}\) by telescoping. Thus \(p_V=3\log z_\beta+O(1)\), and the convex secant from \(\beta/2\) to \(\beta\) bounds \(\beta\mathbb E S/V\) uniformly. This suffices for the possible-constant classification below even without (1).

For the sharp value take convex secants of \(p_V\) at \(\beta,c\beta\) on the same rectangle. For \(c>1\), \(\beta\mathbb E S/V\ge[p_V(\beta)-p_V(c\beta)]/(c-1)\), with the opposite bound for \(0<c<1\). By (1) the quotient tends to \(3m\log c/[2(c-1)]\). Sending \(c\to1\) gives
\[
 \beta\,\mathbb E S/V\longrightarrow 3m/2,\qquad
 \sum_{i<j}\mathbb E\,\beta\|H_{x,ij}-I\|^2\longrightarrow 3m.              \tag{5}
\]
The second identity uses translations only. No finite-volume rotational symmetry between unequal axes is needed. This argument does not differentiate an uncontrolled remainder.

## Rooted integration by parts

For each fixed finite loop, express its word as a product of conjugates of elementary square words and their inverses, by commuting steps and cancelling backtracks in a finite enclosing box. Telescoping and (5) give a uniform second moment of \(\sqrt\beta\|U_{\rm loop}-I\|\). A based spanning tree in any such box therefore makes every link \(I+O_{\mathbb P}(\beta^{-1/2})\). Two fixed transports from the same root to the same point differ by such a loop, so conjugation changes the scaled curvature by \(o_{\mathbb P}(1)\). The root frame itself has simultaneous adjoint invariance. Arbitrarily chosen field-dependent frame rotations are a different operation.

The countable coordinate laws are tight by (5) and a summable allocation of coordinate tail probabilities. Let \(F\) be any local subsequential limit. In the finite tree gauge, writing \(A_e=\sqrt\beta\log U_e^{\rm tree}\) near identity, expansion gives \(F^\beta_p=(DA)_p+o_{\mathbb P}(1)\) on each fixed set. Thus \(DF=0\). Also
\[
 \sum_{i<j}\mathbb E\|F_{x,ij}\|^2\le 3m                                      \tag{6}
\]
by projection and lower semicontinuity. No exchange of weak limits with second moments has been used.

For any finitely supported real color one-cochain \(a\), use on the original product group the smooth vector field \(X\) with
\[
 XU_e=(\operatorname{Ad}_{T_x^{-1}}a_e)U_e,\qquad e=(x,x+\hat{\imath}).
\]
Its Haar divergence is bounded by a constant depending only on the fixed paths and \(a\). This accounts even for a transport containing the differentiated edge. The field is equivariant for gauge changes fixing the root. Hence its action on rooted words can be evaluated at a tree-gauged configuration by using a fixed gauge change at that point. At identity the two contributions from differentiating a conjugating path cancel, and the plaquette derivative is the signed incidence sum. Continuity on the fixed box gives \(XH_p\to (Da)_p\) in probability, with a uniform deterministic bound. In particular
\[
 \frac{XF^\beta_p}{\sqrt\beta}\longrightarrow (Da)_p,\qquad
 \sqrt\beta\,XS-\langle F^\beta,Da\rangle\longrightarrow 0
 \quad\text{in }L^1 .
\]
For the second assertion sum only plaquettes incident to the varied edges. Each summand is controlled by pairing \(\sqrt\beta(H_p-I)\), bounded in \(L^2\), with \(XH_p-(Da)_p\), tending to zero in \(L^2\). Conjugation alone differentiates the price to zero. The projection drops out against tangent \(Da\).

For a finite real color test \(w\), Haar integration by parts on \(f=\exp(i\langle F^\beta,w\rangle)\) gives
\[
 \mathbb E[(Xf+f\operatorname{div}X)/\sqrt\beta]
     =\mathbb E[f\sqrt\beta\,XS].
\]
The divergence vanishes after scaling and first moments of each fixed linear combination are uniformly integrable by (5). Writing \(\phi(w)=\mathbb E e^{iF(w)}\), the limit satisfies
\[
 \mathbb E[F(h)e^{iF(w)}]=i\langle h,w\rangle\phi(w),\qquad h=Da .
\]
Integrating the resulting scalar ODE along \(w+th\) gives
\[
 \phi(w+h)=\phi(w)\exp(-\langle h,w\rangle-\|h\|^2/2).                     \tag{7}
\]

### What the local equations leave open

With just bounded scaled second moments in place of the sharp (5), (7) still holds. On finite exact tests \(F(h)\) is a centered isonormal Gaussian family, extending by \(L^2\) continuity to \(W(h)\) on \(\mathcal E\). Define \(M(w)=W(Pw)\) and \(K(w)=F(w)-M(w)\). By approximation (7) holds for the joint characteristic function of \(F(w)+W(h)\) with arbitrary \(h\in\mathcal E\). Substituting \(h=u-Pw\) gives
\[
 \mathbb E e^{iK(w)+iW(u)}
 =\phi(w)e^{\|Pw\|^2/2}e^{-\|u\|^2/2}.
\]
Thus \(K\) and \(M\) are independent, including jointly across all coordinates. For exact \(h\), \(K(h)=0\), hence \(D^*K=0\). Also \(DM=0\) since \(D^2=0\) annihilates the range used in \(P\). Subtracting from \(DF=0\) gives \(DK=0\). The discrete Hodge Laplacian \(DD^*+D^*D\) acts as the scalar nearest-neighbor positive Laplacian on each component, by commutation of the differences. Each component of \(K\) is therefore harmonic as a uniformly bounded \(L^2(\mathbb P)\)-valued function of its anchor.

For clarity, the bounded harmonic conclusion needs no stationarity of the chosen paths. Pair with any scalar \(L^2(\mathbb P)\) random variable. The resulting bounded harmonic sequence equals its convolution with each \(n\)-step lazy simple walk law. The \(\ell^1\) distance of that law to its translate by one step tends to zero. Indeed the Fourier multiplier of the half-lazy walk is \(\tfrac12+\tfrac18\sum_j\cos q_j\), between zero and \(e^{-c|q|^2}\) on the frequency cube. A one-step difference supplies another \(O(|q|)\), giving a pointwise bound \(O(n^{-5/2})\). Sum inside radius \(R\sqrt n\) and bound both outside tails by \(O(R^{-2})\) using second moments. Take \(n\to\infty\), then \(R\to\infty\). Hence all neighboring values agree. This proves the possible remainder is one random constant two-form on all four axes. Conversely adding an independent constant satisfies closedness and (7), so those local tests cannot eliminate it.

### Why the Wilson remainder is zero

At frequency \(q\ne0\), \(D\) on one-cochains is exterior multiplication by the vector \((e^{iq_j}-1)_j\). The range has dimension three per color. The projection onto the closed range acts frequency by frequency, since the orthogonal complement is \(\ker D^*\), the pointwise null space of the adjoint symbol. Thus the sum of the six diagonal color traces of \(P\) at any site is \(3m\). By independence and centering of \(M\),
\[
 \sum_{i<j}\mathbb E\|F_{x,ij}\|^2
       =3m+\sum_{i<j}\mathbb E\|K_{x,ij}\|^2.
\]
Equation (6) forces the remainder to vanish, even without its harmonic characterization. This gives a unique local limit along all sequences under consideration.

There is no lost second-moment tail. In the tree chart the scaled full matrix deviations and their projections differ by \(o_{\mathbb P}(1)\) on fixed sets. The nonnegative sum in (5) inside the expectation thus converges in law to the Maxwell sum, and its expectations converge to that sum's expectation. This implies uniform integrability by truncation. In particular each orientation satisfies \(\beta\mathbb E s(U_p)\to m/4\) by isotropy of the limiting projection. Telescoping transfers uniform integrability of squared scaled deviations to each fixed loop. Neither higher moment estimates nor varying loop sizes are required.

## Chords and joint total variation

For a fixed tree rooted at \(r\) let \(T_x\) be its path products and \(V_e=T_xU_eT_y^{-1}\) for chords \(e=(x,y)\) with both endpoints in the tree. Use distinct unoriented chords with chosen orientations. The spatial case can be embedded in a larger box by extending the tree. The chord closes a fundamental cycle \(c_e\). Choose any finite oriented square chain \(b_e\) with \(D^*b_e=c_e\), componentwise in color when tested. The limiting variable is \(M(b_e)\), the linear circulation. Indeed in a finite enclosing tree gauge the first-order product along that cycle sums its signed link coordinates, equal to pairing \(DA\) with \(b_e\). Independence of the filling follows from \(P\ker D^*=0\). The limit has nonsingular joint covariance because a linear combination of fillings with zero projected norm has zero boundary, and each chord appears only in its own fundamental cycle. These arguments give joint weak convergence of \(\sqrt\beta\log V_e\). Use the inverse exponential near identity and any measurable definition elsewhere. The probability of leaving this chart tends to zero.

Here is a separate smoothing estimate, since an error tending to zero in probability alone does not imply total variation. Fix the tree gauge by conditional Haar translations as above. The joint law on **all** remaining links has smooth density \(\rho=Z^{-1}e^{-\beta S_{\rm tree}}\) for product Haar. For a unit invariant derivative \(Y\) on any chord,
\[
 \mathbb E_\rho|Y\log\rho|^2=\beta\mathbb E_\rho Y^2 S_{\rm tree}\le C\beta.  \tag{8}
\]
This follows by integrating \(Y((YS_{\rm tree})\rho)\). Only the six incident plaquettes enter and their second derivatives are bounded on the compact group.

Multiply by a smooth cutoff in the requested chord variables, supported inside a product log chart and equal to one near the identities, between zero and one. In scaled coordinates \(z=\sqrt\beta\log V\) the resulting subprobability has a smooth compactly supported density \(f_\beta\). Its \(L^1\) gradient norm is uniformly bounded. In fact each coordinate derivative is \(\beta^{-1/2}\) times a bounded combination of invariant derivatives in the chart. Differentiation of the cutoff and log Haar Jacobian costs \(O(\beta^{-1/2})\) in \(L^1\), and differentiation of \(\rho\) costs \(O(1)\) by (8) and Cauchy–Schwarz. Integrating out the unobserved links can only decrease the \(L^1\) bound.

For a smooth probability mollifier of radius \(\epsilon\), \(\|f_\beta-f_\beta*\eta_\epsilon\|_1\le C\epsilon\) by translation. Fixed-\(\epsilon\) convolutions converge pointwise by weak convergence and in \(L^1\) by convergence of their masses to one and Scheffé's lemma. The limiting Gaussian density is approximated in \(L^1\) as \(\epsilon\downarrow0\), and the cutoff lost \(o(1)\) mass. This proves joint total variation.

The same conclusion holds for fixed based loop words with linearly independent signed edge cycles. In a full tree gauge their scaled log map on bounded chord-coordinate balls tends in \(C^1\) to the cycle matrix, which has full row rank since a cycle supported on the tree vanishes. Replace the input law by its Gaussian limit at \(o(1)\) total variation cost. Append fixed linear rows to make the limiting matrix invertible. After composing with the inverse of that limiting matrix the augmented maps are \(C^1\)-close to identity on each fixed ball. They are injective there by the derivative bound on the convex ball. For a smooth input density supported strictly inside the ball, change of variables gives \(L^1\) convergence of pushforwards by uniform convergence of the maps and Jacobians (equivalently extend the perturbation by a smooth cutoff to a global near-identity diffeomorphism). Approximate the Gaussian by such densities and project back. This covers different fixed common-root connectors even if they traverse some of the observed edges.

## Frame and rank counterchecks

* A spatial tree in one slice works as stated. For several disjoint spatial trees, conjugate each set of cycles back along deterministic paths from one root. The signed connectors cancel in the linear cycles and the preceding full-rank argument applies. Without alignment, local gauge invariance gives invariance under independent adjoint actions at distinct roots. In fact the unaligned law equals the aligned law averaged over independent Haar conjugations of the components, since this averaging removes any choice of connectors. Use an equivariant chart cutoff for this equality, or discard its \(o(1)\) complement. Averaging contracts total variation.
* For a concrete difference take identical \(12\)-squares at consecutive times, each closed by three tree edges in its own slice. In a common frame their Maxwell cross covariance per color is
\[
 \int_{[-\pi,\pi]^4} \frac{(\lambda_1+\lambda_2)\cos q_0}{\lambda_0+\lambda_1+\lambda_2+\lambda_3}
                    \frac{d^4q}{(2\pi)^4}>0 .
\]
For almost every spatial frequency the denominator is \(a-2\cos q_0\) with \(a>2\). Pair opposite signs of the cosine to see strict positivity. Independent adjoint invariance would force the cross covariance to be zero because a simple nonabelian Lie algebra has no invariant vector. Thus the unaligned common-Gaussian assertion would fail even weakly. A bridge joining distinct unfixed roots has Haar marginal by left and right gauge invariance and need not be close to identity at all.
* Do not extend joint total variation indiscriminately to dependent words. For two free chords \(U,V\), the scaled logs of \(U,V,UV\) have a limiting linear relation \(z_3=z_1+z_2\). Near identity the exact relation has probability zero by absolute continuity and real analyticity, since the nonzero bracket term makes the difference nonidentically zero. The chart complement vanishes, so the distance from the limiting law tends to one in the supremum-over-events convention.

## Prior art and limits of use

* [Chatterjee, Theorem 2.1, arXiv:1602.01222v6](https://arxiv.org/pdf/1602.01222v6) gives the free-box \(U(N)\) weak-coupling pressure with a finite-size log coefficient and an axial Maxwell determinant. [Brennecke, Theorem 2, equation (14), published 24 June 2026](https://doi.org/10.1007/s10955-026-03649-4) evaluates that determinant constant. Equation (1) agrees with the four-dimensional value after the one-link normalization. Neither statement by itself supplies arbitrary periodic aspect ratios or general \(G\). The single-axis walk comparison above handles the short periodic directions without multiplying a short-axis surface fraction by \(\log\beta\).
* [Faria da Veiga and O'Carroll, arXiv:2205.07376v2, Theorem 4](https://arxiv.org/pdf/2205.07376v2) treat bounds on a generating function of gauge-invariant scaled plaquette observables on periodic cubes. Their traced sources differ from the common-frame color vector here. No such bound was imported. Both cited arXiv versions use the [arXiv nonexclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/), and the Brennecke journal version is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No external files or proof code were copied. This is a scoped literature check, with no claim of priority.
* The pressure error here is \(o(V)\) in \(\log Z\). It cannot resolve an order-one periodic partition-function difference. Fixed-set total variation does not supply control for a growing block, a full slice, rare conditionings, or a fixed nonzero physical separation. The Maxwell result itself is compatible with gapless large-scale behavior. No conclusion about a physical mass gap follows.
