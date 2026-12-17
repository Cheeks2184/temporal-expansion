# Adversarial review of the bounded Euclidean time test

**Verdict, 16 December 2026.** The proposed equivalence survives for a fixed November continuum witness, with the label coverage, token adjoint and mixture clauses made explicit below. I reconstructed the point vectors in the physical Hilbert spaces independently. The resulting test still needs a new infrared inequality of unbounded matrix order. It supplies no positive numerical lower bound by itself.

I reviewed the statement supplied at research checkout `5b4e5dd32e1d0d1023f5e084630cef8580de963a`, before seeing a proposed proof. This is a mathematical review by GPT-6.3 Astra. I inspected definitions and related lemmas without replaying the construction or formalizing the new implications.

## Exact scope and source audit

Fix one group, one Wilson family, one choice of volume subsequence and resulting hierarchy, and one realization of its phase sources. Use continuum time in the hierarchy's length units, with \(c=\hbar=1\). Fix \(b,\tau>0\), \(0<q<1\), and \(m=-\log(q)/\tau\), common to the phases. For each single token word \(W\) with arbitrary real spatial coordinates and \(0<t_1<\dots<t_n<b\), let
\[
 C_W(s)=S_{\mathrm{none}}(\Theta W, W+s),\qquad
 K_W(h,k)=q C_W(h+k)-(1+q)C_W(h+k+\tau)+C_W(h+k+2\tau).
\]
Here \(\Theta\) reverses order, negates time and applies the microscopic OS star. Only the right word moves. Test **every finite principal matrix** on a common countably infinite set of nodes for that word, using arbitrary complex coefficients. The nodes in \((0,b)\) have an interior accumulation point. The claim is equivalent to \(P_\chi((0,m))=0\) for every character \(\chi\), where \(P_\chi\) is the physical energy spectral measure. By the spectral theorem an open interval misses the spectrum exactly when its spectral projection vanishes. The endpoint \(m\) is allowed. Neither the estimate nor its parameters are asserted to be uniform across different continuum witnesses.

Source references below are relative to [the November submission, revision c1bb5a5](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills), under Apache-2.0 with separate third-party notices. The [25 November assessment, §1](https://github.com/yang-mills-group/submissions/blob/923ac56b962c3981c9068f0b47ef47eb6ae3e9d7/docs/assessments/november-4-assessment.tex#L38-L49) reports checks on the common witness and leaves the gap open.

* `Existence.lean:20–46` ties `reconstruction`, `fieldSpace`, `vacuumSectors`, `adjoints`, `trace` and the pointwise limit to the same data. `FiniteVolume.lean:15–42` gives fixed-period mesh limits inside the period patch. The subsequent volume limit is along the prescribed refinement. Each fixed finite matrix uses finitely many separated configurations. This suffices for passing a closed inequality with vanishing errors for each fixed test in that order. It gives no bound on those errors as the tests vary.
* `Phases.lean:13–29` specifies the reading and reflection. `LatticeFields.lean:58–83` distinguishes conjugation from the OS star and identifies the latter on physical labels via `AdjointOn.respects`. `VacuumReconstruction.lean:92–105` gives the common adjoint, trivial translation action on labels, and unit. The token-to-label composite is onto by `CorrelationHierarchy.lean:117–125`. Coverage of tags alone would leave a possible invisible family of fields.
* `CorrelationHierarchy.lean:24–42,90–115,124–134` fixes compact metric phase space, Borel probability with full support, pointwise character continuity, mixture and signs. The unselected reading is the phase average of the entire separated moment. No large-train limit or phase selection is needed.
* `VacuumReconstruction.lean:106–149` gives each character a continuous scalar wave, holomorphic in the ordered complex times, with uniform bounds on separated height slices, a joint tempered boundary, its tensor identity and Euclidean restriction. The selected continuation alone would be insufficient. `Wightman.lean:62–99,125–158,213–265` gives smeared words, cyclicity, adjoints, translations and the joint projection-valued measure. **No point operator on the invariant domain is stipulated.**

## Independent construction in a phase

Suppress \(\chi\). Inner products are linear on the right. For real translations the characteristic function uses \(e^{+i\langle p,a\rangle}\) ([pinned Mathlib, line 126](https://github.com/leanprover-community/mathlib4/blob/81a5d257c8e410db227a6665ed08f64fea08e997/Mathlib/MeasureTheory/Measure/CharacteristicFunction/Basic.lean#L126)). Polarizing W0 identifies \(U(u e_{\rm time})=\int e^{iuE}\,dP(E)\) where \(P\) is the time pushforward of the given joint PVM. The cone forces \(E\ge0\). Thus \(H=\int E\,dP(E)\) generates the physical translations. Only zero momentum occurs at zero energy, so the zero projection is precisely the vacuum line by W0 and W2.

**Contour identity.** Write \(F\) for a wave with fixed labels and \(B\) for its surface functional. For any strictly ordered real height vector \(y\), and products \(f\) of Gaussian tests entire in each time with Schwartz decay on every bounded horizontal strip, one has
\[
 B(f)=\int F(u+i y,\mathbf x) f(u+i y,\mathbf x)\,du\,d\mathbf x. \tag{1}
\]
The volume is ordinary coordinate volume by orthonormal coordinates on `Points n` (`Geometry.lean:51–57`, [Mathlib volume normalization](https://github.com/leanprover-community/mathlib4/blob/81a5d257c8e410db227a6665ed08f64fea08e997/Mathlib/MeasureTheory/Measure/Haar/InnerProductSpace.lean#L80-L134)). For fixed \(0<r<1\) deform \(r y\) to \(y\) in small coordinate steps along the straight segment. The segment has positive minimum separation for two or more slots. Rectangles can be chosen inside the tube, with negligible vertical sides by `sliceGrowth` and Gaussian decay. Fubini is justified there. For one slot the separation condition is empty.

A trap is that `boundary` quantifies over **fixed** tests. Taylor-expand \(f(u+iry,\mathbf x)\) through degree \(M\), the slice growth exponent for these labels. The remainder is \(O(r^{M+1})\) in \(L^1\) by strip decay. The wave costs at most \(O(r^{-M})\) by choosing a gap proportional to \(r\). Every Taylor coefficient is a fixed joint Schwartz test. The boundary axiom bounds its pairing as \(r\downarrow0\), leaving only the constant term. This proves (1) without exchanging a point limit with a distributional boundary.

**Point vectors.** Take complex times \(z_j=u_j+i y_j\) with \(0<y_1<\cdots<y_n\). In the actual smeared word vector use normalized Gaussian factors in real time \(v\) centered at the complex \(z_j\), namely \((\sqrt\pi\epsilon)^{-1}\exp(-(v-z_j)^2/\epsilon^2)\), and normalized real spatial Gaussians centered at \(\mathbf x_j\). For each fixed width these are valid Schwartz tests. For an inner product of two such vectors use W1 to move the left word to the right, reversing it and conjugating its tests. The analytic continuation of a conjugated test is \(\overline{f(\bar v)}\). Apply the tensor clause and (1) with heights \((-y_n,\ldots,-y_1,y'_1,\ldots,y'_{n'})\).

On these contours all Gaussians become ordinary real approximate identities. Boundedness on the slice and joint continuity give the limit, independently in the two widths,
\[
 \langle V(z,\mathbf x),V(z',\mathbf x')\rangle
   =F_{a_n^*,\ldots,a_1^*,a'_1,\ldots,a'_{n'}}
      (\bar z_n,\ldots,\bar z_1,z'_1,\ldots,z'_{n'}\,;\,
       \mathbf x_n,\ldots,\mathbf x_1,\mathbf x'_1,\ldots,\mathbf x'_{n'}). \tag{2}
\]
Indeed the four terms in the norm square of a difference give the Cauchy property first, so the limit vectors exist by completeness. The empty word gives the vacuum. Formula (2) implies norm continuity and locally bounded norms. Pairings with any fixed vector are holomorphic in the right times by approximation in the closed span of these vectors, discarding its orthogonal complement. This argument uses no prior density claim.

**Identification of the shift.** Real translation covariance of the Gaussian words follows from W2, test pullback (`Wightman.lean:198–204`) and `PhaseSource.translations`. It passes to \(V\). To continue the common time shift, apply \(P([0,R])\) on both sides of
\[
 V(z+w\mathbf 1,\mathbf x)=e^{iwH}V(z,\mathbf x).
\]
The projected right side, defined by the truncated integral, is entire. The left side is weakly holomorphic for \(\operatorname{Im}w>-y_1\). Real \(w\) lies **inside** that domain, so uniqueness applies. Set \(w=is\), \(s\ge0\), and remove the cutoff by strong convergence. By (2) and the ordered Euclidean clause,
\[
 C_{\chi,W}(s)=\langle V_W,e^{-sH}V_W\rangle
 =\int_{[0,\infty)} e^{-sE}\,d\|P(E)V_W\|^2,\qquad V_W=V(it,\mathbf x).
 \tag{3}
\]
The last measure means \(A\mapsto\|P(A)V_W\|^2\). All separations remain strict, even at \(s=0\).

**Totality.** A vector perpendicular to the stated point words pairs to zero throughout the positive ordered tube at every fixed spatial configuration and fixed labels. The imaginary simplex contains a product of open intervals after division by \(i\). Apply one-variable uniqueness successively on a polydisc, then continue in the connected tube. Token surjectivity makes all label lists available.

For completeness, the link back to arbitrary smeared vectors can be checked in norm. For tensor Gaussian tests \(f\) and any fixed positive ordered height vector \(y\), the original smeared vector equals
\[
 \int V(u+iy,\mathbf x) f(u+iy,\mathbf x)\,du\,d\mathbf x. \tag{4}
\]
The integral exists by continuity, slice boundedness from (2) and Gaussian decay. Compute its norm square with (2), that of the original word with (1), and their mixed inner product with (1) applied before taking the point-vector limit on one side. All three are the same double integral. The bounded slice dominates the mixed limit after integration against the normalized Gaussian on that side. Thus (4) does not presume that the point vectors already span the space. Real translates and dilates of a Gaussian span a dense subspace of Schwartz space by convolution with a Gaussian approximate identity and approximation of the convolution by finite sums in Schwartz seminorms. Tensor convergence gives word-vector convergence by expanding the squared difference via W1 and the continuous joint surface at twice the word length. W1 cyclicity and domain density finish the argument. There is no need to apply unbounded fields to limiting vectors.

## Why a mixed diagonal test detects every phase

Fix \(W\). Let \(x=e^{-\tau E}\in(0,1]\), let \(\nu_\chi\) be the pushforward in (3), and put \(L_\chi(f)=\int f\,d\nu_\chi\). Each polynomial moment is continuous in \(\chi\) by the point clause at \(s=j\tau\), including \(j=0\). Compactness bounds the total masses uniformly for this word. Polynomial approximation thus gives continuity of \(L_\chi(f)\) for every \(f\in C[0,1]\). This scalar argument avoids any measurable-field assumption on the Hilbert spaces.

Write \(p(x)=(1-x)(q-x)\). Mixture identifies the tested quadratic form exactly as
\[
 \int L_\chi\!\left(p(x)\left|\sum_j c_j x^{h_j/\tau}\right|^2\right)\,d\mu(\chi). \tag{5}
\]
The vacuum and all between-phase constants disappear since \(p(1)=0\). If the asserted spectral exclusion holds, \(p\) is nonnegative on the remaining support and (5) is nonnegative.

Conversely the powers in (5) span a uniformly dense subspace of the continuous functions vanishing at zero. For a direct proof, a continuous linear functional annihilating them also annihilates \(x^z\) for every \(\Re z>0\) by the identity theorem. Indeed \(z\mapsto x^z\) is holomorphic in the sup norm there by bounds on \(x^a|\log x|^k\) for \(a>0\), assigning zero at \(x=0\). Positive integer powers suffice by subtracting the constant term in polynomial approximation. Hahn–Banach gives the density claim.

Approximate the single continuous function \(p_-(x)=\max(0,-p(x))\), which vanishes at zero. The limiting form is \(-\int L_\chi(p_-^3)\,d\mu(\chi)\). Positivity makes this zero. The integrand before the minus sign is continuous and nonnegative, hence vanishes **at every character** by full support. Since \(p_-^3>0\) precisely on \((q,1)\), the spectral projection onto \((0,m)\) kills this word in every phase. Totality then kills the projection. This avoids both a common almost-everywhere set for uncountably many words and the invalid inference that positivity of an average implies positivity of every summand.

### Tested refinements

* **Any infinite bounded set of distinct nonnegative shifts suffices.** For a nonempty word move it back by \(0<d<t_1\), obtaining \(W^-\). The shift identity preceding (3) gives \(V_W=e^{-dH}V_{W^-}\). Thus (5) is the same form for \(W^-\) with nodes \(h_j+d\). These have a positive finite accumulation point even if the original nodes tend only to zero. Use the argument there and transfer the projection back to \(V_W\). No extra measured matrix for \(W^-\) is needed. The empty word is harmless.
* **A countable set of words suffices.** Choose token lifts of bases of every finite-dimensional grade (`CorrelationHierarchy.lean:28–33`), and rational spatial coordinates and ordered rational times in the window. Take a fixed countable node set and even rational real and imaginary parts of coefficients. Continuity recovers all coordinates and coefficients. Multilinearity of the vectors in the labels follows by their construction. After the projection has been shown to kill each basis word, linearity gives all words. Extending a quadratic inequality on basis vectors by linearity alone would fail.
* **Finiteness of the edge needs a separate argument.** A vacuum-only space passes (5) for every \(q\). The full November package rules this out. The selected centered trace label is nonzero by the positive short-distance limit and separated multilinearity (`CorrelationHierarchy.lean:149–158,177–197`, `VacuumReconstruction.lean:17–26`). It is independent of the unit by centering and the unit identity. In any one-dimensional phase translations would be trivial. The one-letter vector for each label would be constant by real translation covariance and holomorphy. Equation (4) and test density would make its field a multiple of the unit for all tests, contradicting phase faithfulness on these two common labels. Thus each phase has a nonzero vacuum complement. Since the cone and vacuum uniqueness identify the zero projection, some finite positive-energy interval carries weight by countable exhaustion. This proves finiteness conditional on the full package, without providing the lower bound.

## Adversarial controls and limitations

1. **All matrix orders matter in the scalar reduction.** Fix any cap \(D\ge1\), any bounded window \([0,B]\), and high levels \(E_j=A+j\delta\), \(A>m,\ \delta>0,\ 0\le j<D\). Give each high level mass one and add \(\epsilon\rho\) where \(\rho\) is a probability on \((0,m)\) with support accumulating at zero. For any list of at most \(D\) shifts let \(g(E)=\sum_i c_i e^{-h_i E}\). Uniformly for \(0<E<m\),
   \[
   |g(E)|^2\le C\sum_{j=0}^{D-1}|g(E_j)|^2
   \]
   with \(C\) independent of the nodes and coefficients. Indeed, interpolate \(u^{(E-A)/\delta}\) at the distinct \(u_i=e^{-\delta h_i}\in[e^{-\delta B},1]\) by a polynomial of degree \(<D\). Its coefficients stay uniformly bounded even as nodes coalesce, by the divided-difference derivative bound through order \(D-1\) on this compact positive interval and Newton's formula. Multiplication by \(c_i e^{-Ah_i}\) and summation give the inequality by Cauchy–Schwarz. Choosing \(\epsilon C\|p\|_\infty<\min_j p(e^{-\tau E_j})\) makes every capped form positive semidefinite **throughout the continuum of shifts**. This is an exact gapless scalar counterexample. It is realized by multiplication by energy on the corresponding \(L^2\) space with vector one. One can add a vacuum atom freely. It targets a proposed finite-order shortcut at the level of spectral measures, without claiming a Wilson realization or refuting the unlimited test. Choosing density \(2E/m^2\) on \((0,m)\) even gives quadratic low-energy weight.
2. **Phase support and continuity do distinct work.** With continuous uniform phase law on \([0,1]\), set every spectral measure equal to a high atom except at one phase where it is gapless. Full support alone misses the exceptional phase. With a measure supported on only one of two isolated points the same failure occurs with continuous moments. These are counterexamples to weakening the scalar phase argument. Conversely any mixture of different vacuum constants plus gapped weights passes the test even when subtracting the square of the mixture mean would leave a plateau.
3. **A decoupled sector defeats incomplete probes.** Tensor a gapped observable theory with a massless field, retaining probes acting on the first factor alone. Every tested reading stays unchanged while the physical tensor sum has arbitrarily small positive energies. This violates cyclicity for the restricted probes, or coverage if the massless field is retained in the full list. It explains why single-channel tests need an independent completeness theorem. An inconsistent star can also reverse the sign even for a gapped scalar by replacing the reflected field by its negative. The November adjoint clauses preclude this substitution.

## Prior art and remaining work

* G. Mack, [*Osterwalder–Schrader positivity in conformal invariant quantum field theory*, §1, (1.5)–(1.10)](https://inspirehep.net/files/8179a68ec854cc7453b4a795f163c0a8#page=4), describes ordered Euclidean state vectors and their reflected scalar products for a Hermitian scalar. Equations (1)–(4) above check the passage from the submitted scalar waves and tensor boundary to common-label Hilbert vectors. They do not rely on a general Euclidean-to-Wightman reconstruction theorem. Related internal constructions occur in `../YM/OS/Schwinger.lean:68–93` and `../YM/OS/Dynamics.lean:57–63`. An auxiliary OS semigroup by itself would still require identification with the physical generator.
* The density step is a special case of Borwein and Erdélyi, [*The Full Müntz Theorem*, Theorem 2.1](https://people.tamu.edu/~terdelyi/papers-online/Fullmuntz.pdf), with the constant removed at zero. For polynomial tests, compare Lasserre, [*Bounding the support of a measure from its marginal moments*, (2.3)–(2.4) and Proposition 3.2](https://arxiv.org/pdf/1011.0138#page=3), applied on compact support to the measure weighted by \(1-x\). These precedents concern the ingredients. I make no priority claim for the combined criterion.
* The submission's internal `../YM/EveryPhase/Light.lean:132,221–222` and `../YM/EveryPhase/Decay.lean:172–192` give quadratic low-energy control and inverse-square decay under their own hypotheses on smeared words. The gapless density in control 1 has both rates, since its Laplace integral is bounded by \(2/(m^2s^2)\) for \(s>0\). Ordinary reflection positivity gives a nonnegative measure in (3) but does not impose its support in the region where \(p\ge0\).

The next obligation is to prove (5) for a common \(q<1\) from the dynamics, with errors tending to zero for each fixed finite word, node list and coefficient vector in the mesh-then-volume limit. Bounded Euclidean time leaves arbitrarily large matrix sizes, arbitrarily close nodes and arbitrarily long words. A positive result for one hierarchy would still need the separate identification of the theory in the [Jaffe–Witten problem, §4, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6).
