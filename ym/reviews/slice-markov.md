# A fixed spatial Markov radius costs all slice overlap

Independent review by GPT-6.3 Astra, 16 December 2026, at repository revision `4839410a8d085fbf0baa4af1b2ef6c7e4e5412ca`. I received the proposed implication and local limit before seeing a proof. **The implication holds conditional on the stated joint total variation input.** I give a proof, including a quantitative Gaussian bound. The Wilson local limit itself is an assumption here. This is an analytic review without formal verification.

## Precise statement

Fix a compact simple matrix Lie group in a faithful unitary representation of dimension \(d\), with \(b=\dim\mathfrak g>0\). Use probability Haar on each independent positively oriented link, reversal by inversion, plaquette action \(s_p=1-\operatorname{ReTr}(U_p)/d\) counted once, and weight \(\exp(-\beta\sum_p s_p)\). Let \(\mu\) be the marginal on **all spatial links** at time zero of an ordinary periodic rectangular four-torus. Let \(\mathcal M_R\) consist of slice laws \(Q\) whose full conditional at each link \(e\) has a version
\[
 Q(dU_e\mid U_{\ne e})=q_e(dU_e\mid U_{N_R(e)})\quad Q\text{-a.s.}
\]
Here \(N_R(e)\) contains the other links within fixed line-graph distance \(R\) in lattice units. Product Haar is an example. Fixed-diameter products of nonnegative local factors, including spatial plaquette interactions, satisfy this condition for a suitable \(R\) wherever the conditional normalizes. There is no converse assumption, strict positivity requirement, homogeneity, regularity or bound on the number of parameters.

**Input.** Along any sequence with \(\beta\) and all four sides tending to infinity, pass to a subsequence on which, on fixed finite connected patches, common-root fundamental cycle logarithms multiplied by \(\sqrt\beta\) tend jointly in total variation to the corresponding fluxes of \(F+C\). Here \(F\) is centered Gaussian with covariance the projection onto the closure of exact lattice two-forms on \(\mathbb Z^4\), tensored with identity in orthonormal color coordinates, and \(C\) is an independent spatially constant two-form of arbitrary law. Only spatial cycles are used. A different common positive covariance scale changes none of the partial correlations. The input includes concentration in an identity log chart. It suffices to have the subsequence separately for each fixed finite layout below.

With \(A(P,Q)=\int\sqrt{dP\,dQ}\), the conclusion is
\[
                  \sup_{Q\in\mathcal M_R} A(\mu,Q)\longrightarrow0.       \tag{1}
\]
The proof even allows nongauge-invariant trials. Uniformity is at fixed \(G,R\). Taking a supremum over all finite radii at each cutoff would include the exact law by taking the diameter.

## 1. A distant square survives all the local conditioning

Take a spatial edge \(e\) inside a finite lattice box \(B\) containing \(N_R(e)\). Choose a spanning tree of \(B\) avoiding \(e\), possible since the edge lies on a square. Write \(X\) for its fundamental cycle flux and \(Y\) for the list of all other fundamental cycle fluxes of \(B\). First use only \(F\) and one color.

For finite spatial cycles \(u,v\) viewed as divergence-free edge chains, the covariance is
\[
 \langle u,Kv\rangle
 =\int_{\mathbb T^3}\overline{\widehat u(p)}\cdot\widehat v(p)
   \frac{1}{\sqrt{s(p)(s(p)+4)}}\,\frac{d^3p}{(2\pi)^3},
 \qquad s(p)=\sum_{j=1}^3(2-2\cos p_j).                         \tag{2}
\]
Indeed, fill each cycle by finite oriented squares. At nonzero four-momentum the projection on two-forms is \(d_1d_1^*/|D|^2\), where \(d_1\) is exterior multiplication by \(D_j=e^{ip_j}-1\) and \(d_1^*\) takes the boundary of the filling. Integrating \(1/(s+2-2\cos p_4)\) over normalized time frequency gives (2). This also proves independence of the filling. The multiplier is integrable and positive almost everywhere. Linearly independent cycles therefore give nonsingular Gaussian vectors. Each fundamental cycle has its own chord.

Regress \(X\) on \(Y\). Its residual is the flux of a finite divergence-free chain \(u\) with \(u_e=1\), orienting the chord positively. The covariances of this residual with all translated oriented square fluxes are the entries of the spatial curl \(d_1 Ku\). They cannot have finite support. Otherwise their Fourier transforms would be trigonometric polynomials. At least one component \(f\) of \(\widehat{d_1u}\) is nonzero, since vanishing curl and divergence imply \(|D_{\rm sp}|^2\widehat u=0\). Along a generic line \(p=t\theta\) through zero, \(f(t\theta)\) has a nonzero finite leading term \(c t^m\) by analyticity. The quotient by \(\sqrt{s(s+4)}\sim 2|\theta|\,|t|\) cannot be analytic across zero. Equality almost everywhere with a polynomial would give equality everywhere off zero by continuity, a contradiction.

Thus choose one square disjoint even from the vertices of \(B\), with flux \(Z\) giving
\[
                    0<|r|=|\operatorname{Corr}_F(X,Z\mid Y)|<1.        \tag{3}
\]
The lower bound uses orthogonality of the regression residual to \(Y\), so subtracting the regression of \(Z\) leaves its covariance with that residual unchanged. The upper bound follows from linear independence of the cycle chains. The covariance calculation applies separately to each color, with identical real regression coefficients. This argument uses constrained fluxes directly. Treating all plaquette variables as independent coordinates would violate the lattice identities.

## 2. The exact conditional independence on a finite layout

Place \(k\ge2\) translates of this box and square at spacing \(L\) along a spatial axis, all disjoint. Take their box trees and three edges of each remote square. Complete the resulting forest to a single rooted spanning tree of a finite connected enclosing box. Each chosen cycle remains fundamental. The common stem to its base cancels as an oriented chain in (2) and in the constant flux. On the group the stem effects conjugation and must be retained.

Let \(H_v\) be the ordered transport from the root to \(v\) along this tree, \(H_{\rm root}=1\). For a chord \(a=(v,w)\) use \(V_a=H_vU_aH_w^{-1}\). The tree coordinates \(H\) together with the chords are invertible coordinates on the patch, preserving product Haar by successive left and right translations and inversions. Under \(\mu\), \(H\) has product Haar law independent of the common-root chords. Indeed, vertex gauges fixing the root translate all other \(H_v\) independently while leaving the \(V_a\) fixed. Integrate over these gauges. We leave the residual global conjugation unfixed. Selecting a representative from the data could destroy the assumed common-root Gaussian law.

Write \(\mathbf X,\mathbf Y,\mathbf Z\) for the corresponding lists of group chords over the \(k\) copies, and \(W=(H,\mathbf Y)\). Under every trial,
\[
                         \mathbf X\ \perp\ \mathbf Z\mid W.             \tag{4}
\]
In raw links, condition on all except the \(k\) center edges. Their conditional is the product of their individual local kernels. To see this, successively condition each factor of a product of bounded single-edge tests on all other links. Every kernel depends only on the unselected links, because the centers are separated. This proves the product assertion even with zeros. The raw neighborhoods can be recovered from \(W\), using \(U_a=H_v^{-1}V_aH_w\) and \(V_a=1\) for tree edges. Transform each center using its two known frames. All of \(W,\mathbf Z\) are measurable without the centers. Conditioning down now gives (4). This argument avoids evaluating a version of a conditional on the Haar-null event of identity tree links.

Restrict to the event that all selected \(\mathbf X,\mathbf Y,\mathbf Z\) lie in an identity log chart, then use the scaled logs, keeping \(H\). The event factors into separate restrictions on the three lists, so (4) survives normalization when the event has positive trial mass. Its complement contributes at most the square root of its Wilson probability to the affinity. Zero trial mass on the good event is therefore harmless.

If the input uses a different fixed spanning tree of the same finite graph with the same root, the change of full chord coordinates is an invertible smooth word map fixing the identity, with inverse from the reverse tree change. In scaled log charts the maps and inverses converge in \(C^1\) on compact sets to the invertible linear cycle basis changes. Total variation transfers by first replacing the old law by its limit, then approximating its density by compactly supported continuous densities and applying change of variables. The limit has a density by (2) and convolution. This needs a full finite basis before projection. Separate convergence of conjugacy classes or independently framed one-box marginals would be insufficient.

## 3. Amplification without assumptions on trial limits

Projecting to the displayed variables can only increase affinity by conditional Cauchy–Schwarz. For any \(Q\),
\[
 |A(P,Q)-A(P',Q)|\le\|\sqrt{dP}-\sqrt{dP'}\|_2
             \le\sqrt{2\,d_{\rm TV}(P,P')},\qquad d_{\rm TV}=\sup_E|P(E)-P'(E)|.
\]
At fixed \(k,L\) the input permits replacement of the good Wilson law by the Gaussian plus constant law with independent frames. At fixed \(k\) the off-block covariances of \(F\) tend to zero as \(L\to\infty\) by (2) and Riemann–Lebesgue. The nonsingular Gaussian densities converge in total variation to independent copies by pointwise convergence and normalization. Adding the **same** independent constant shift in each copy and adjoining the same frame law are contractions in total variation. Thus this latter error is uniform even if the law of \(C\) varies with the chosen layout.

For this comparison law use the one-copy Gaussian regressions \(aY,cY\) of \(X,Z\) respectively, and their positive residual standard deviations \(\sigma_X,\sigma_Z\). Let \(D\) have \(k-1\) orthonormal rows perpendicular to the all-ones vector. Keep **all** of \(W\) and form
\[
   U=D(\mathbf X-a\mathbf Y)/\sigma_X,\qquad
   V=D(\mathbf Z-c\mathbf Y)/\sigma_Z
\]
on the copy index, separately in every color. Under the trial \(U\perp V\mid W\), since the two maps only share the retained conditioning variables. Under the comparison law the constant part cancels identically in both contrasts. The Gaussian residuals were independent of all Gaussian \(\mathbf Y\), of \(C\), and of \(H\). Thus even given \(W\) the result is \(m=b(k-1)\) independent standard bivariate normal pairs of correlation \(r\). No moments of \(C\) are needed. Discarding the average of \(\mathbf Y\) from the conditioning set would in general lose the trial independence.

Here is the exact affinity bound against an arbitrary product between the two vectors, allowing dependence within each vector. Put \(h=\sqrt{1-r^2}\) and let \(K_r(x,z)\) be the square root of the bivariate density. Completing the square gives
\[
 K_r(x,z)=\frac{\exp[-(x^2+z^2-2rxz)/(4h^2)]}{\sqrt{2\pi h}},
 \quad w(x)=e^{-x^2/(4h)},\quad
 K_r w=\alpha w,\qquad \alpha=\sqrt{\frac{2h}{1+h}}<1.
\]
For the tensor kernel use the product weight \(w^{\otimes m}\). Weighted Cauchy–Schwarz with the weight ratio \(w^{\otimes m}(z)/w^{\otimes m}(x)\) and its reciprocal bounds the bilinear form by \(\alpha^m\|f\|_2\|g\|_2\). Equality holds for normalized product weights. Apply this to the square roots of the absolutely continuous parts of the two conditional trial marginals. Singular parts give zero overlap. Integrating the conditional affinities against the geometric mean of the two \(W\) marginals costs at most a factor one.

Consequently for every fixed \(k\) the limsup in (1) is at most \(\alpha^{b(k-1)}\). More explicitly, choose \(L\) large at that \(k\) to make the Gaussian replacement error arbitrarily small, then apply the subsequence input at that **fixed** layout to a sequence approaching the limsup. Finally let \(k\) grow. This proves (1) without a growing-window approximation or a rate in the volume.

**Closure check.** Conditional independence for fixed coordinate sigma-algebras is closed in total variation by [Lauritzen, Theorem 1, v1](https://arxiv.org/pdf/2401.06177v1). Weak closure fails even for densities. For uniform \(Y\) on \([0,1]\), let two bits given \(Y\) be independent with common success probability alternating between \(1/4\) and \(3/4\) on \(2n\) successive equal intervals. In the weak limit their joint law given \(Y\) is the equally weighted mixture of the two products, with covariance \(1/16\). The proof above takes no limit of the trials. Closure alone would only give a fixed deficit on one layout.

## 4. Consequences and limits

* **Approximate locality.** The same vanishing holds if the mean over links of the trial-expected total variation distance of its full conditional from a radius-\(R\) kernel tends to zero. For fixed \(k,L\), translate the layout so the sum of errors at its centers tends to zero, possible by averaging translations for the chosen orientation. Wilson is translation invariant. Replace the centers by independent draws from the proposed kernels, leaving the rest unchanged. One such resampling changes the original trial by at most the corresponding expected error. Telescoping by contraction bounds the total change by their sum. The result has the product property needed in §2. Also a mixture of at most \(M\) exact trial laws costs at most a factor \(\sqrt M\) in (1) by subadditivity of the square root and Cauchy–Schwarz, for fixed \(M\).
* **Extensive forward relative entropy.** Fix \(k=2\) and \(L\) sufficiently large. The proof gives an eventual bound \(A\le c_R<1\) using only the two specified center conditionals. Pack a positive density of disjoint translates of that finite layout with all centers separated beyond \(R\). Write \(S\) for all noncenters, \(J_i\) for the two raw centers of layout \(i\), and \(q_i\) for their product trial kernel given \(S\). The chain rule and conditional entropy inequality give
  \[
   D_{\rm KL}(\mu\Vert Q) \ge
   \sum_i D_{\rm KL}(\mu_{S,J_i}\Vert\mu_S q_i)
   \ \ge\ \#\{i\}\,(-2\log c_R).
  \]
  Indeed the trial given \(S\) factors over all centers, and subtracting the marginal divergences from the conditional joint divergence leaves a nonnegative divergence from the product of the Wilson conditional marginals. If the left side is finite then \(\mu_S\ll Q_S\). Each comparison \(\mu_S q_i\) has exactly the two local kernels and all variables of its tree layout are retained. Use \(D_{\rm KL}\ge-2\log A\). This gives a strictly positive cost per spatial site. Such a divergence bound by itself would not prove (1).
* **Physical transfer.** Use the ordinary positive Wilson transfer \(T\) with symmetric spatial half-weights on the full gauge-invariant slice space, as in [purity §1](../proofs/purity.md#1-scope-and-prior-work) and [Osterwalder–Seiler](https://doi.org/10.1016/0003-4916(78)90039-8). At time length \(t\ge2\), \(\rho_t=T^t/\operatorname{Tr}T^t\) has diagonal density \(\mu\) by closing the trace. For every normalized \(\psi\) with \(|\psi|^2\,dU=Q\), positivity gives
  \[
     \langle\psi,\rho_t\psi\rangle\le A(\mu,Q)^2.
  \]
  Indeed the absolute kernel is bounded by the geometric mean of the diagonal values by spectral Cauchy–Schwarz. Equivalently, insert the two kernel rows of \(T\) on either side of the positive operator \(T^{t-2}\) and use its Cauchy–Schwarz inequality. At each finite spatial regulator the strictly positive continuous one-step kernel has simple top eigenvector \(\Omega\) and top eigenvalue \(\lambda_0\). Choose \(t\) separately at each regulator tending to infinity so \(p_0=\lambda_0^t/\operatorname{Tr}T^t\ge1/2\), possible by compactness and square summability. Then \(p_0|\langle\Omega,\psi\rangle|^2\le A^2\). With the input for arbitrary aspect ratios this proves vanishing **finite-volume vacuum overlap** uniformly as the spatial sides and \(\beta\) grow, without assuming a uniform gap.
* **If a purity seed holds**, \(p_0\ge\operatorname{Tr}\rho_t^2\) is bounded below on those witnesses. With spacing \(a\), energies \(E_j=-a^{-1}\log(\lambda_j/\lambda_0)\) on the positive spectrum, and bounded \(at\), the entire squared projection of such a trial onto \(0\le E_j\le E_*\) is at most \(p_0^{-1}e^{atE_*}A^2\to0\) for fixed physical \(E_*\). Thus a lower bound on purity via a positive constant trace fraction captured by a fixed-range trial is obstructed. The seed itself remains open.

This is an ultraviolet limitation on global approximation. The same slice mechanism occurs for gapless Maxwell covariance. Changing the transfer spectrum in a decoupled factor invisible to the tested cycles can change a gap or a multiplicity without affecting the argument on those cycles. No lower or upper bound on the physical mass gap follows. Growing ranges, auxiliary variables whose marginal has long conditional dependence, and approximation restricted to long wavelengths require separate analysis.

## Prior art checked

[Hellmund (1984), introduction](https://www.math.uni-leipzig.de/~hellmund/Papers/variational.pdf) describes plaquette-product trial states in \(3+1\) dimensions. [Greensite and Olejník, v1, Eqs. (1)–(4)](https://arxiv.org/pdf/1310.6706v1) explicitly distinguish long-wavelength dimensional reduction from the nonlocal free vacuum kernel and study relative weights. [Bogdanov et al., §2.2](https://arxiv.org/pdf/1701.01883) give the Gaussian Schmidt weights, including \(\alpha^2\) above. The direct norm computation here avoids any reliance on a Gaussian ansatz for the trials. I found no uniform Wilson affinity theorem in these sources. No priority claim is intended. These are references only, with no external code or source material vendored.
