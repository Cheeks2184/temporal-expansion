# Independent review of the energy-density threshold

**Review date** 2026-12-16. Statement-first review on `research/yang-mills`. I checked the source definitions and external literature before writing this argument. I have not read the investigators' proofs. This is a mathematical review, with external analytic theorems explicitly identified. I did not run Lean or verify a Yang–Mills construction.

**Verdict.** In a reconstructed phase with the coverage and translation conditions below, the implication holds. In fact one fixed, real, compactly supported smooth product smearing of integral one suffices. There is a genuine missing hypothesis if the statement means only W0–W3 and `ContinuedStress` as Lean structures. The implementation law quantifies over grades and the Wightman cyclicity axiom quantifies over all labels. Their connection is a separate assertion. The full `Wilson.ContinuumLimit` supplies it.

## Scope and source audit

Fix any gauge group, one hierarchy and one character of that hierarchy. All states, fields, projections and charges below refer to the same continuum vacuum representation on Minkowski four-space. There is no limit over regulators or phases. Use natural units and the time scale of the translation representation. Write time first in formulas, with \(T=T_{00}\) denoting the **time-time** component of `minkowskiStress` (Lean's `timeAxis` is last). Write \(U(x)=\int e^{ip\cdot x}\,dP(p)\) with the Euclidean pairing of the source's characteristic function, \(U(t,0)=e^{itH}\). A spatial sign reversal has no effect on the cone. Denote the time marginal by \(P_H\).

I read the following sources at [c1bb5a5566b2bad9d593980d470439f815895317](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills) (original code Apache 2.0).

- [Wightman.lean, lines 62–114, 127–159 and 228–277](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L62-L114) gives an algebraically invariant dense domain \(D\), the span of vacuum words, single-field strong temperedness on \(D\), adjoints there, locality, covariance and the forward cone. Polarization of the diagonal spectral formula gives the indicated spectral integral. The cone, invariance and uniqueness imply \(P_H(\{0\})=|\Omega\rangle\langle\Omega|\). The sign uses [Mathlib's charFun](https://github.com/leanprover-community/mathlib4/blob/81a5d257c8e410db227a6665ed08f64fea08e997/Mathlib/MeasureTheory/Measure/CharacteristicFunction/Basic.lean#L126).
- [VacuumReconstruction.lean, lines 35–103 and 138–143](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L35-L103) gives the finite-cutoff `implements` identity, `PhaseSource.translations` (pure translations act trivially on labels) and the phase data. W2 alone allows a label action. The argument uses the time-translation instance of implementation, with arbitrary admissible test cutoffs, and does not need a Lorentz transformation of the spectral hypothesis.
- [CorrelationHierarchy.lean, lines 117–123](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L123) has `Hierarchy.Reconstructed.covers`. It is surjectivity onto the common label space, so it works in each phase. [Existence.lean](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Existence.lean#L19-L35) requires both reconstruction and phase data. For this argument it would suffice that vacuum words of implemented, translation-trivial labels are dense.

**Failure without coverage.** Take the ordinary four-dimensional free massless real scalar vacuum theory with field and unit labels. Give every grade just the span of the unit and take all stress labels zero. The domain is the polynomial vacuum span. The representation has one vacuum, with positive energies arbitrarily close to zero. The zero tensor obeys covariance, symmetry and conservation. For every graded field the label curve can be constant and the integral of each compactly supported total derivative in `implements` vanishes. The stress hypothesis therefore holds for every \(m>0\). This tests the stated field and implementation clauses alone, without claiming a Wilson hierarchy realization. The same defect is physical in a product of a massive scalar theory and a massless spectator, with stress and implemented fields confined to the massive factor. A nonzero stress confined to one factor cannot generate time translations on the other. These examples fail the coverage or full implementation requirement.

## Argument for the covered statement

**Input.** Let \(h(t,\mathbf x)=h_t(t)h_s(\mathbf x)\) be real smooth and compactly supported, both factors of integral one. Assume
\[
P_H((0,m))T(h)\Omega=0,\qquad m>0.
\]
This follows from the proposed all-Schwartz condition. Set \(B=T(h)-\langle\Omega,T(h)\Omega\rangle I\) on \(D\). Then \(B\Omega\) has energy support in \([m,\infty)\). All translations \(B_x=U(x)BU(-x)\) on \(D\) are the translates of this same centered smearing.

### 1. A commutator with one spectrally localized external vector

Let \(A\) be any word of compactly supported smooth field smearings. For \(0<a<m/2\), choose \(\delta>0\) small enough that \(a+\delta<m/2\). Localize an arbitrary Hilbert vector \(\psi\) to the joint spectral set
\[
 K=\{p\in\overline V_+ : 0\le p^0\le a,\ |\mathbf p-\mathbf p_*|\le\delta\}.
\]
No spectral projection of \(D\) into itself is assumed. Use inner products linear in the second variable. Define
\[
 F(x)=\langle\psi,B_x A\Omega\rangle,\qquad
 L(x)=\langle\psi,A B_x\Omega\rangle,\qquad C=F-L.
\]
These functions are continuous with polynomial bounds because translates of a fixed Schwartz test grow at most polynomially in each Schwartz seminorm. For the only potentially delicate order, \(g\mapsto A T(g)\Omega\) has closed graph into Hilbert space. Pair a prospective graph limit against any \(\eta\in D\), move the formal adjoint \(A^\dagger\) onto \(\eta\), and use W1 continuity and density. The closed graph theorem applies to the Schwartz space. More generally the same argument, moving all fixed factors on the left, gives separate continuity of each word vector in its tests. Separate continuity of a multilinear map on a finite product of Fréchet spaces implies joint continuity by uniform boundedness. This will justify simultaneous differentiation and compact-test density below.

Use spectral variable \(q=(w,\mathbf k)\) with plane waves \(e^{-iq\cdot x}\). Then
\[
 \operatorname{supp}\widehat L\subset\{w\le-m\},\qquad
 \operatorname{supp}\widehat F\subset\overline V_+-K
 \subset\{w\ge |\mathbf k+\mathbf p_*|-a-\delta\}.                    \tag{1}
\]
For \(L\), first test against \(\eta\in D\) in place of \(\psi\), giving \(\langle A^\dagger\eta,U(x)B\Omega\rangle\). Pass to arbitrary \(\psi\) by density using the polynomial bound on the vector. For \(F\) set \(v(x)=B U(-x)A\Omega=U(-x)B_x A\Omega\). It has polynomial norm growth. Pairing with \(\eta\in D\) gives \(\langle B^\dagger\eta,U(-x)A\Omega\rangle\), hence its vector Fourier support is forward by density. Now \(F(x)=\langle U(-x)\psi,v(x)\rangle\). Approximate \(U(-x)\psi\) by sums \(\sum_j e^{-ip_j\cdot x}P(K_j)\psi\) on finite Borel partitions of \(K\) of vanishing mesh, with \(p_j\in K_j\). They converge pointwise in norm, uniformly bounded by \(\|\psi\|\). Against Schwartz tests dominated convergence applies. Each sum in the first slot shifts the forward support by \(-p_j\), proving (1) because the cone minus the compact set is closed. No field is applied to \(\psi\) or to a sharp spectral projection.

### 2. Analytic completion at small energy transfer

Locality gives \(C(x)=0\) for \(|\mathbf x|>|t|+R_0\), for some finite \(R_0\) depending on the supports of \(h\) and the word. Split \(C=C_+-C_-\) with \(C_+=1_{t\ge0}C\), \(C_-=-1_{t<0}C\). Their supports are in translates of the closed future and past cones. Fourier–Laplace transformation with kernel \(e^{iq\cdot x}\) gives holomorphic functions on opposite open timelike tubes, with tempered boundary values by polynomial growth. The finite cone offsets cost at most \(e^{R_0|\operatorname{Im}\mathbf k|}\) in addition to the cone damping. For imaginary parts approaching zero this factor is bounded, giving boundary convergence by dominated convergence after testing. By (1) the boundary values agree on the region
\[
 \mathcal R=\left\{ -m<w<\sqrt{|\mathbf k+\mathbf p_*|^2+\epsilon^2}-b\right\},
 \qquad b=a+\delta+\epsilon<m/2,\quad \epsilon>0 .
\]
Indeed \(\sqrt{r^2+\epsilon^2}\le r+\epsilon\). The region is between two spacelike graphs and contains the timelike double cone between any timelike-ordered pair of its points. The [distributional edge-of-the-wedge theorem, Browder (1963), Theorem 1](https://doi.org/10.4153/CJM-1963-015-4) gives one holomorphic function on both tubes and a complex neighborhood of \(\mathcal R\).

**External step.** Use only Theorem IV, pp. 646–647 of [Bros, Messiah and Stora, *A Problem of Analytic Completion Related to the Jost–Lehmann–Dyson Formula* (1961)](https://doi.org/10.1063/1.1703750). In their embedding \(Q\mapsto(Z=Q^2,Q)\), if a plane cuts out a hyperbola with both real branches meeting the embedded coincidence region, the continuation includes a neighborhood of each finite same-branch arc with endpoints in that region. Their definition of the region is in §II. This analytic theorem allows **translated** causal supports via the tubes above. A representation requiring the position-space commutator to vanish everywhere outside the exact origin cone would not directly apply here.

**Application.** Choose \(b<c<m/2\). For any \(|w|<\min(c,m-2c)\) and **any** \(\mathbf k\), put \(\mu=c+w>0\). Choose a spatial unit \(n\perp(\mathbf k+\mathbf p_*)\). Consider the two real branches
\[
 Q_\pm(s)=\left(-c\pm\sqrt{\mu^2+s^2},\ \mathbf k+s n\right).
\]
Here the square in the embedding is Minkowskian, \(Q^2=(Q^0)^2-|\mathbf Q|^2\). These branches give precisely a plane section because \(Q=( -c,\mathbf k)+v\), \(v\in\operatorname{span}(e_0,(0,n))\), \(v^2=\mu^2\), so \(Z=Q^2\) is affine in \(v\) there. The lower vertex has time \(-2c-w\in(-m,-b)\), inside \(\mathcal R\), as are nearby points. The two ends of the upper branch for sufficiently large finite \(\pm s\) are also inside since
\[
 -c+\sqrt{\mu^2+s^2}<|s|-b\le \sqrt{|\mathbf k+s n+\mathbf p_*|^2+\epsilon^2}-b .
\]
Consequently the theorem covers the intervening upper vertex \(Q_+(0)=(w,\mathbf k)\). If distinct nonparallel chords are desired as in their footnote 19, choose the two lower points asymmetrically. Both original tube restrictions agree with the continuation near that real arc, starting at an endpoint and continuing along overlapping neighborhoods. Thus
\[
 \widehat C=0\quad\text{on}\quad |w|<\min(c,m-2c).                \tag{2}
\]
This is a strip for the scalar commutator, with no particle hypothesis and no prior physical gap. The strict inequality \(2c<m\) comes from the lower vertex. The argument uses the hyperbola theorem once, without invoking full envelope identification or growth estimates on its boundary.

### 3. Finite charges and density

Choose a real \(f\in C_c^\infty((-1,1))\) of integral one and \(g\in C_c^\infty(\mathbb R^3)\) equal to one on the ball of radius 3. Set
\[
 j_R(t,\mathbf x)=R^{-1} f(t/R)g(\mathbf x/R),\qquad R\to\infty.
\]
Equation (2) implies \(\int j_R(x) C(x)\,dx\to0\). Indeed the Fourier test, up to a sign and normalization, is \(R^3\widehat f(Rw)\widehat g(R\mathbf k)\). Multiply it by a smooth cutoff vanishing near \(w=0\) and equal to one outside a smaller strip than (2). Every Schwartz seminorm then tends to zero, since rapid time-frequency decay absorbs all powers of \(R\).

By continuity in the stress test this integral equals \(\langle\psi,[Q_R,A]\Omega\rangle\), where \(Q_R=T(j_R*h)\). Scalar centering cancels. The convolution is a product. Its time factor is real of integral one supported in \([-R-O(1),R+O(1)]\), and its spatial factor is one on the ball of radius \(3R-O(1)\). For all large \(R\) take the ball of radius \(2R\) and a fixed compact \(X\) containing every word support. The required outside-ball spacelike separation in `implements` holds by the triangle inequality. No limit of \(Q_R\) as operators is taken.

Set the Lorentz path constantly equal to the identity, \(V=0\), and the translation to the unit time direction. The label curve has constant image, so all nonzero-step difference quotients lie in the kernel of the grade map. This subspace of a finite-dimensional normed space is closed, so the derivative also maps to zero. The test contribution is \(-\partial_t\), the derivative of the translated test. The common-domain product rule and covariance give, for all sufficiently large \(R\),
\[
 i[Q_R,A]\Omega=\left.\frac{d}{dt}U(t,0)A\Omega\right|_{t=0}=iH A\Omega .
\]
Joint continuity in step 1 justifies the norm derivative, hence membership in \(\operatorname{Dom}H\). Therefore \(\langle\psi,H A\Omega\rangle=0\). The vector \(\psi\) has bounded energy, so \(H\psi\) is orthogonal to every such \(A\Omega\). These vectors span a dense subspace by coverage, W1 cyclicity and compact-test approximation. Thus \(H\psi=0\).

A finite collection of the spatial balls used to define \(K\) covers all momenta of energy at most \(a\) in the forward cone. Partition into disjoint Borel pieces to conclude \(P_H((0,a])=0\). Increasing \(a\uparrow m/2\) proves
\[
 \boxed{P_H((0,m/2))=0.}
\]

## Adversarial checks and limits

- **Sharp factor.** In the full real free scalar theory of mass \(M>0\), the normal-ordered canonical energy density takes the vacuum into the two-particle sector and the field itself creates one particle. For spatial momenta \(p,q\) the pair creation coefficient is proportional, up to nonzero normalization, to \(M^2-E_pE_q-p\cdot q\), directly from the time derivative, gradient and mass terms. At \(p=q\ne0\) this is \(-2|p|^2\). Open sets of such nearby pairs have energies arbitrarily close to \(2M\), and tests may be chosen nonzero in Fourier space there. Thus the all-test stress threshold is \(2M\) and the physical lower edge is \(M\). A larger universal factor fails. Exactly zero total spatial momentum would kill this coefficient, illustrating the danger of using a spatially integrated Hamiltonian as the vacuum probe. At \(M=0\) the same small nonzero momenta violate every positive stress threshold for a normalized test. In a product with a massless factor the true total energy density creates its low-energy pairs in an orthogonal summand.
- **Vacuum and phases.** In a direct mixture, centering by a scalar can leave invariant components. Step 1 uses the one-dimensional vacuum projection to remove them. Sectorwise statements need sectorwise hypotheses or a separately justified transfer. This review gives no inference from an uncentered mixed correlation directly to a selected character.
- **Useful sufficient estimate.** For the same \(B\Omega\), a bound \(\langle B\Omega,e^{-s_jH}B\Omega\rangle\le e^{-ms_j+o(s_j)}\) along any sequence \(s_j\to\infty\) suffices. Positive spectral mass below \(m\) would give a lower bound \(d e^{-r s_j}\) for some \(r<m\) and \(d>0\). Identifying a Euclidean observable with this spectral measure, or obtaining the bound for a suitable test from Wilson data, remains a separate task. A lower spectral exclusion alone does not give a finite excited edge without nontriviality. Nonzero \(B\Omega\) would suffice. Conversely, under all the covered hypotheses a vanishing \(B\Omega\) for this one test forces a trivial Hilbert space by applying the argument at every \(m>0\) and using vacuum uniqueness.

## Prior art and status

The analytic step is classical. The specific application above combines the two different spectral supports in (1), one explicit hyperbola and an exact local translation identity. I found no statement of this precise stress-to-full-spectrum implication in the sources searched. That search does not establish novelty.

- [Kastler, Robinson and Swieca (1966)](https://doi.org/10.1007/BF01773346) derive implementability of current symmetries given a mass gap. [Buchholz, Doplicher and Longo (1986)](https://www-library.desy.de/preparch/desy/postpr/1985/desy85-023.pdf) construct local symmetry implementers under split assumptions. The input here already fixes the local density and its commutators. [Morchio and Strocchi (2003)](https://arxiv.org/abs/hep-th/0301111) analyze domain and time-smearing issues for charges. The argument above needs only scalar integrals of the commutator on the vacuum, avoiding strong charge convergence.
- [Borchers (2002), §2, especially (2.4)–(2.6)](https://link.springer.com/content/pdf/10.1007/s00023-002-8609-6.pdf) uses translated cone supports and timelike coincidence regions to constrain widths of gaps in a representation without a vacuum. His \(2m_1\) bounds a different gap. His discussion of disconnected coincidence regions is a reason to check that the single region used above is between spacelike graphs. [Bros and Epstein (2002), §2](https://arxiv.org/abs/hep-th/0204118) discuss Lorentz-invariant dispersion laws and thresholds. The mixed matrix element here need not have invariant spectral support. Its displaced cone in (1) is essential.
- The substantive external analytic dependencies are Browder's Theorem 1 and the finite-arc part of Bros–Messiah–Stora Theorem IV cited at the point of use. This review checks the match to their hypotheses and treats the theorems as published inputs. It does not independently formalize their proofs. The result is conditional on the stress threshold in a covered phase and establishes no such threshold for pure Yang–Mills.
