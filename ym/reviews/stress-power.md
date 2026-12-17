# Independent review of the stress-energy power bound

**Statement reviewed, 16 December 2026.** In one four-dimensional positive-metric Wightman vacuum with simple joint ground, take a symmetric, conserved, Lorentz covariant local stress tensor with a joint tempered boundary and its corresponding ordered Euclidean continuation. Is the centered, adjoint-paired point correlation \(C(t)\) of the time-time component at a common spatial point and Euclidean times \(0,t\) with \(t>0\) a positive Laplace integral with energy density
\(\int_{[0,E^2]}(E^2-s)^{5/2}\,\rho(ds)\), up to normalization? Is \(t^6 C(t)\) nonnegative and nonincreasing? This is a statement-first review by GPT-6.3 Astra, independent of any proposed proof. No investigator draft was consulted.

**Verdict.** Yes to both, including singular mass measures. The proof below differentiates boosts on compact momentum tests. It works at the nonzero light cone without continuing a massive spin projector through zero. A null atom gives a constant summand in \(t^6 C(t)\). The exponent is optimal even for a tensor implementing Poincaré transformations. With the local charge identity and a nontrivial covered theory the decrease is strict. This last refinement is a separate argument for review. None of these conclusions proves a gap.

## Hypotheses and conventions checked

I checked the Apache-2.0 source [OpenAI-YM-20261104 at c1bb5a55](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills), in particular the following definitions.

* [Wightman.lean](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L228-L277) gives the joint spectral representation, cone support, uniqueness among translation-invariant vectors and vacuum invariance under the full symmetry. Use also the common-domain adjoint and continuity on each domain vector, the translation pullback and the full proper orthochronous group. W0 alone does not supply vacuum invariance.
* [VacuumReconstruction.lean](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L35-L150) supplies `ContinuedStress.symmetric/tensor/conserved` and `PhaseSource` for the **same** character. In particular `translations` fixes the labels, `stressAdjoint` fixes the Minkowski stress, and \(-(-i)^2=+1\) identifies its time-time component with the Euclidean grade-four one. The time reflection pairs the earlier adjoint with the later insertion. No mixed-component Wick phase enters this diagonal.
* [CorrelationHierarchy.lean](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L90-L145) orders imaginary times increasingly and uses ordinary products of tests. For the selected character use the identifications in `Phases`. The stronger `PhaseSource` conditions on the joint boundary and slice growth are available here. This argument does not establish their construction or reproduce a Lean kernel check.

Use \(c=\hbar=1\) and fixed physical length units, no finite box or cutoff limit. Write time as index \(0\) although it is last in Lean. In the [pinned mathlib definition of charFun](https://github.com/leanprover-community/mathlib4/blob/81a5d257c8e410db227a6665ed08f64fea08e997/Mathlib/MeasureTheory/Measure/CharacteristicFunction/Basic.lean#L126-L130) the phase is positive with the Euclidean pairing. Thus the Lean spectral variable is \((-\mathbf k,E)\) when we write \(p=(E,\mathbf k)\), \(p\cdot x=E x^0-\mathbf k\cdot\mathbf x\), \(U(x)=\int e^{ip\cdot x}P(dp)\). Polarize the diagonal identities to obtain this weak operator formula. The forward cone gives \(E\ge r=|\mathbf k|\). Its zero-energy projection is \(P(\{0\})=|\Omega\rangle\langle\Omega|\) by invariance and uniqueness.

## Independent derivation

### Build measures without a field at a point

Let \(A,B\) denote stress components, \(V_A(f)=(1-P(\{0\}))T_A(f)\Omega\), and \(\widehat f(p)=\int e^{ip\cdot x}f(x)\,d^4x\). Translation covariance and continuity give
\[
  \widehat f(P)V_A(h)=V_A(f*h)=\widehat h(P)V_A(f).
\]
Indeed one integrates the translates of \(h\) in Schwartz space before applying \(V_A\). Choose \(h\) with strictly positive Gaussian transform. On every compact momentum set divide by \(\widehat h\) to obtain the positive semidefinite matrix of locally finite measures
\[
 M_{AB}(dp)=|\widehat h(p)|^{-2}\langle V_A(h),P(dp)V_B(h)\rangle,
 \qquad
 \langle V_A(f),V_B(g)\rangle=\int\overline{\widehat f}\widehat g\,dM_{AB}.
\]
Compact exhaustion gives the second equality globally by Cauchy–Schwarz. A smooth compact Fourier cutoff equal to one on the radius-\(R\) ball, obtained by dilation from a fixed bump, has inverse-transform Schwartz seminorms growing at most polynomially for \(R\ge1\). The diagonal norm identity and continuity therefore give polynomial measure growth. Polarization or matrix positivity controls the off-diagonal variations. There is no origin atom. Write \(M=M_{00,00}\) and \(N_i=M_{00,i0}\).

### Boost and divergence identities

For real \(u\) put \(T_{uu}=u^a u^b T_{ab}\) and \(M_u=M_{uu,uu}\). With lower field indices the source has \(T_{uu}(f)\mapsto T_{\Lambda u,\Lambda u}(f\circ\Lambda^{-1})\). Hence \(M_{\Lambda u}=\Lambda_* M_u\), since the transformed Fourier test is \(\widehat f(\Lambda^{-1}p)\). Products of Fourier tests determine all compactly tested measures. The divergence condition with second index zero gives
\[
  E\,dM+\sum_{i=1}^3 k_i\,dN_i=0. \tag{1}
\]
The spatial minus in `conserved` cancels the minus in the Fourier covector. More explicitly, pair the conserved smeared vector with \(V_{00}(g)\) and use \(\widehat{-\partial_a f}=i p_a\widehat f\), where \(p_i=-k_i\). In particular restricting (1) to \(r=0,E>0\) eliminates all remaining weight there.

Use a boost with \(\Lambda'(0)e_0=e_i\), so its momentum vector field is \(B_i=k_i\partial_E+E\partial_{k_i}\). Differentiate the covariance identity at \(u=e_0\) on real compact smooth tests \(\psi\). Symmetry in each pair gives
\[
 \int B_i\psi\,dM=4\operatorname{Re}\int\psi\,dN_i.
\]
The tests stay in a common compact set for small rapidity and the other side is polynomial in the transformed vector. No generator domain for \(T(0)\Omega\) is involved. Substitute \(\psi=k_i\chi\), sum and use (1). The derivative of the three factors \(k_i\) contributes \(3E\), while (1) moves \(-4E\) to the left. Thus
\[
 \int \left(\sum_i k_iB_i\chi+7E\chi\right)dM=0. \tag{2}
\]

### Solve the radial equation, including the endpoint

Set \(s=E^2-r^2\) and let \(\mu\) be the image of \(M\) under \((s,r)\) on \(r>0\). For radial tests \(\sum k_i B_i=Er\partial_r|_s\). Use \(\chi=r^{-7}\phi(s,r)\) in (2), with \(\phi\in C_c^\infty(\mathbb R\times(0,\infty))\). These tests are smooth and compact in momentum, including across \(s=0\). It follows that
\[
      \int\partial_r\phi\,dL=0,\qquad dL=E r^{-6}\,d\mu .
\]
Consequently \(L=\rho(ds)\,dr\). Explicitly, choose \(b\ge0\) smooth, supported in \((1,2)\), with integral one and define \(\rho(D)=\int 1_D(s)b(r)\,dL\). The difference \(\phi(s,r)-b(r)\int\phi(s,v)dv\) is the radial derivative of a compact smooth primitive, proving the product identity. The fixed annulus proves local finiteness even at \(s=0\), and polynomial growth follows from the ball bound for \(M\). Cone support gives \(\operatorname{supp}\rho\subset[0,\infty)\). In particular no hypothesis on an ordinary invariant-mass density has entered.

At fixed \(s\), \(d\mu=\rho(ds)r^6dr/E\) and \(r\,dr=E\,dE\). Thus the time pushforward is
\[
   \nu(dE)=1_{E>0}\,dE\int_{[0,E^2]}(E^2-s)^{5/2}\rho(ds). \tag{3}
\]
All constants are included in \(\rho\). For shell measure \(d^3\mathbf k/[2E(2\pi)^3]\) times \(r^4\), the angular factor absorbed is \(1/(4\pi^2)\). Even a massive atom has a continuous energy density. Evaluating at one spatial point integrates over all spatial momenta.

### Match the ordered Euclidean point

Translation invariance makes each one-point distribution a constant times integration. Center by that character's own one-point value. The adjoint and `PhaseSource.tensor` identify the centered joint boundary on product tests with
\(\int e^{ip\cdot(y-x)}M(dp)\), hence on all joint Schwartz tests by density. The one-point continuation is constant as well, using height zero for one insertion, continuity and holomorphy.

Shift the second real time by \(+it\), leaving the first real. The explicit Fourier integral with factor \(e^{-tE}\) is continuous, holomorphic in the ordered time difference, and has the prescribed tempered boundary by cone support and polynomial growth. To check uniqueness, let \(D_t\) be the difference from the centered source slice. In the ordinary real-variable Fourier convention with kernel \(e^{-i\xi x}\), Cauchy–Riemann gives
\(\partial_t\mathcal F D_t=-\xi_{y^0}\mathcal F D_t\).
Uniform slice bounds on closed interior substrips and the Cauchy estimates justify differentiation against Schwartz tests. On compact frequency tests \(e^{t\xi_{y^0}}\mathcal F D_t\) is independent of \(t>0\). Its limit is zero by the joint boundary and equicontinuity of the converging distributions on Schwartz space (uniform boundedness, or apply it to each sequence tending to zero). Thus the slices agree distributionally and by continuity pointwise. The same proof works along any fixed ordered height ray with the matching linear combination of frequencies. By `euclidean`,
\[
     C(t)=\int_0^\infty e^{-tE}\nu(dE),\qquad t>0.
\]
The positive measure here can have infinite total mass. For \(t_0>0\) the finite measure \(e^{-t_0 E}\nu(dE)\) is the energy spectral measure of \((e^{-t_0 E/2}/\widehat h)(P)V_{00}(h)\), defined by compact exhaustion and the norm identity.

## Consequences and attempted counterexamples

Tonelli and \(u=tE\) give
\[
 t^6 C(t)=\int F(t^2s)\rho(ds),\qquad
 F(y)=\int_0^\infty e^{-u}(u^2-y)_+^{5/2}du .
\]
The nonnegative integrand decreases with \(t\), strictly for every \(s>0\). Thus the function decreases strictly if \(\rho((0,\infty))>0\), with limit \(120\rho(\{0\})\) by domination at any fixed positive time. For a stronger check, substitute \(x=u^2-y\), use the Gaussian integral
\(e^{-\sqrt z}/\sqrt z=\pi^{-1/2}\int_0^\infty a^{-1/2}e^{-az-1/(4a)}da\),
integrate \(x^{5/2}\) and put \(v=1/(4a)\). This gives
\[
 F(y)=60\int_0^\infty v^2 e^{-v-y/(4v)}dv .
\]
So \(q^3 C(\sqrt q)\) is completely monotone in \(q>0\). This last assertion uses **squared** separation.

* **Contacts and zero modes.** A spacetime contact in the translation-reduced Wightman distribution would add a momentum polynomial with support outside the cone unless zero. Time-ordered renormalization contacts do not change separated ordered values. Positivity excludes derivative measures on a shell. A constant in position space instead corresponds to an origin atom. A mixture of vacua with different means leaves a positive variance after subtracting the common mean, and defeats monotonicity after multiplying by \(t^6\). The phasewise ground projection is essential.
* **Sharpness with charges.** In the four-dimensional free massless real scalar Fock vacuum take the normal-ordered canonical tensor plus \(\lambda(\partial_a\partial_b-\eta_{ab}\Box)\phi\) for real nonzero \(\lambda\) of mass dimension one. The addition is symmetric, local and identically conserved. Its \(00\) component is \(\lambda\Delta_{\mathbf x}\phi\), its \(0i\) components are \(\lambda\partial_0\partial_i\phi\). The canonical charge acts on the free field by the equal-time canonical commutator with its conjugate momentum, then on derivatives and Wick products by differentiation and the derivation rule with invariant vacuum contractions. Charge conservation and locality permit time averaging with the prescribed large spatial cutoff. For the added term in a cutoff charge with affine Killing velocity, integrate spatial derivatives by parts. The Laplacian of the affine time component and the spatial divergence of the spatial velocity both vanish. Every remaining term differentiates the spatial cutoff and commutes with the prescribed local field by spacelike separation, just as in `implements`. Thus the change preserves the local Poincaré commutators. Wick parity kills the mixed term. With scalar shell normalization as above, the one-particle contribution is \(\lambda^2\int_0^\infty E^5 e^{-tE}dE/(4\pi^2)\). The quadratic part has diagonal derivative pairings \((3,1,1,1)/(2\pi^2t^4)\) and zero cross pairings. Wick contraction gives
\[
    C(t)=\frac{3}{2\pi^4t^8}+\frac{30\lambda^2}{\pi^2t^6}.
\]
  Hence every exponent larger than six fails at large time. The improvement alone gives exact equality but does not generate translations. This example concerns the stated Wightman and charge assumptions, with no claim to satisfy Yang–Mills ultraviolet data.
* **Gap and coverage.** Already the unimproved massless scalar gives strict decrease and zero limiting plateau without a gap. Conversely the canonical massive free scalar stress first creates two particles while the full scalar theory contains a one-particle sector at mass \(m\). A tensor acting in just one factor of a product can entirely miss a gapless spectator if implementation on the spectator is dropped. The estimate alone supplies neither a stress threshold nor a full-sector exclusion argument.

## Further independent argument for strictness under implementation

Suppose equality holds at two distinct positive separations. Then (3) has only the possible \(s=0\) term. On the punctured light cone, rotation invariance of \(M\) fixes the angles by averaging tests over rotations. Thus
\[
   dM=\rho(\{0\}) E^4 d\lambda_0,\qquad
   d\lambda_0=\frac{d^3\mathbf k}{4\pi E},\quad E=r>0.
\]
The latter is invariant, equivalently proportional to \(1_{E>0}\delta(p^2)d^4p\). Covariance and homogeneity now give \(dM_u=\rho(\{0\})(p\cdot u)^4 d\lambda_0\) for every future timelike \(u\). Such squares span the symmetric tensors, so positivity gives absolute continuity of the entire centered matrix with respect to \(\lambda_0\) and no support elsewhere. At almost every momentum factor its positive density as a Gram matrix, writing its quadratic vector as \(A(u,u)\). Use a countable dense set of timelike vectors and then a polynomial identity to obtain
\[
 \|A(u,u)\|^2=\rho(\{0\})(p\cdot u)^4
\]
for every real \(u\) on one common full-measure set. If \(p\cdot w=0\), then \(A(u+zw,u+zw)\) has bounded norm for all real \(z\), hence is constant. Thus \(A(u,w)=0\) and the amplitude is proportional to \(p_a p_b\). This excludes hidden transverse null contributions without a particle decomposition.

In particular \(D_{ij}=\partial_j T_{0i}-\partial_i T_{0j}\) annihilates the vacuum as a distribution. The constant vacuum part drops out. Locality upgrades this to a common-domain identity. Indeed for compact \(f\), a compactly smeared field word \(W\), and a domain vector \(\psi\), the function
\(\langle D_{ij}(f)^*\psi,U(a)W\Omega\rangle\)
vanishes on an open set of translates placing the whole word spacelike to \(f\). Along every future timelike direction it is a continuous boundary value of a bounded upper half-plane holomorphic function by positive energy. Reflection across a zero interval and uniqueness extend the vanishing along that line. Sweeping successively along four independent future timelike directions extends the open set to all translations. Compact words are dense by cyclicity and the joint tempered moments applied to squared norms of cutoff approximations. This proves the identity by the common-domain adjoint.

For spatial \(i\) choose \(j\ne i\). Smear that curl with \(x^j c(\mathbf x)f(x^0)\) using the admissible cutoffs of `ContinuedStress.implements`. Then
\[
 T_{0i}(cf)=T_{0j}(x^j f\,\partial_i c)-T_{0i}(x^j f\,\partial_j c).
\]
Such cutoffs exist for every compact insertion by taking a ball larger than its spatial extent plus the maximum time difference from the averaging support. Both terms on the right commute with the local insertion. For a pure spatial translation choose the constant identity Lorentz path. The label derivative maps to zero since the grade is finite dimensional and the kernel of its label map is closed. The charge identity therefore forces \(B(-\partial_i h)=0\) for every covered label and compact test, then for Schwartz tests by continuity. In particular the centered \(T_{00}\) measure is supported at \(\mathbf k=0\), already excluded. With `Hierarchy.Reconstructed.covers`, differentiating translated tests on each domain vector shows that spatial translations act trivially on every field and hence on the cyclic Hilbert space. Boost covariance then makes all translations trivial, and vacuum uniqueness leaves dimension one. Thus a nontrivial covered phase with the given local implementation has **strict** decrease, without a universal stronger power.

## Prior art and scope

* [Cappelli, Friedan and Latorre, Nuclear Physics B 352 (1991), §3.1, (3.1)–(3.5)](https://andrea-cappelli.github.io/papers/papers_old/cfl.pdf#page=12) give the positive spin-zero and spin-two decomposition. For four time indices both structures reduce to multiples of the squared spatial Laplacian. Their fixed-point discussion of delta terms uses scale invariance, absent here.
* [Karateev, arXiv:2012.08538v3, §3.1, (3.47)–(3.53)](https://arxiv.org/pdf/2012.08538v3#page=22) gives the Wightman projectors and explicitly qualifies the reduction after (3.48) at zero invariant mass. From (3.49) away from zero the coefficient of \(r^4\) in four dimensions is \(\rho_\Theta/(9s^2)+(2/3)\rho_{\hat T}^{2}\) in his notation. One cannot divide the trace measure by \(s^2\) at a null atom. The boost argument avoids this step.
* [Weinberg, arXiv:2010.05823, §3](https://arxiv.org/pdf/2010.05823#page=8) derives the momentum-product structure for a symmetric traceless field coupling to ordinary massless one-particle states with trivial little-group translations. That particle hypothesis is unnecessary above. [Baume, Miscioscia and Pomoni, (4.20)](https://arxiv.org/pdf/2409.09006#page=25) exhibit a linear scalar improvement of precisely the relevant derivative form in a Higgs-phase example. The free-scalar normalization and optimality check above are independent.
* [Hartman and Mathys, JHEP 01 (2024) 102, §3.2.2](https://doi.org/10.1007/JHEP01(2024)102) derive related complete monotonicity via positive spectral and Schwinger integrals for a two-dimensional chiral stress component. That is a distinct component and dimension.

I found no exact assertion of the four-dimensional bound with these endpoint and implementation details in the sources checked. The ordinary massive-channel formula is a direct specialization of established stress spectral representations. No priority claim is warranted. The charge refinement and measure proof here are paper arguments, open to independent checking and formalization.
