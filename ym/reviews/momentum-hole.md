# A missing timelike momentum and the physical gap

Independent adversarial review, 16 December 2026. I examined the proposed implication directly against the November public definitions, without assuming a construction of bounded local algebras.

**Verdict.** The implication holds. In fact, if a future timelike point $p$ is outside the joint spectral support, then
\[
                         d>\tfrac12\sqrt{p^2}.
\]
The factor $1/2$ is sharp. If $d=0$, the support is the entire closed forward cone. The proof below obtains additivity by testing the **spectral measure of an already formed word vector**. It never applies a field to a spectrally filtered vector. The remaining Yang–Mills question is whether any such hole exists.

## Hypotheses and source check

Fix one allowed group, one Wilson trajectory and refinement as in [the regulated setup](../proofs/window.md#1-regulated-question-and-units), and one character phase after the continuum limit at fixed period followed by the infinite-volume refinement. All subsequent limits take place in that one Minkowski representation on $\mathbb R^4$. There is no further regulator, Euclidean reflection or change of coupling. Take $\hbar=c=1$, time last, inner product linear in the second argument, $k^2=k_t^2-|\mathbf k|^2$ and
\[
 U(a)=\int e^{i k\cdot a}\,E(dk),\quad H=P_t,\quad
 \Sigma=\operatorname{supp}E\subset V=\{k:k_t\ge|\mathbf k|\},\quad
 d=\inf\big(\sigma(H)\cap(0,\infty)\big).
\]
Here the dot is the Euclidean pairing of a covector with translation coordinates as in the source's [Mathlib characteristic function](https://github.com/leanprover-community/mathlib4/blob/81a5d257c8e410db227a6665ed08f64fea08e997/Mathlib/MeasureTheory/Measure/CharacteristicFunction/Basic.lean#L126-L128). Changing the sign assigned to spatial momentum leaves all statements invariant. Both $k$ and $d$ are in the same units, divided by the fixed reference length $\ell_0$ to give physical inverse lengths if coordinates were dimensionless. The edge is that of [Jaffe–Witten, §4, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6).

I checked the following definitions at local revision `c1bb5a5566b2bad9d593980d470439f815895317` of the [November archive](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317) (Apache 2.0). This is an analytic implication from the reported witness, without a new replay of its existence.

* [ContinuumLimit](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Existence.lean#L20-L46) supplies reconstruction and phases on the same hierarchy. [PhaseSource and Phases](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L89-L149) give the axioms for each character, trivial translation action on labels, and joint tempered vacuum functionals on all tensor tests. [Reconstructed](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L125) includes coverage of all labels by tags and of tags by tokens.
* [FieldSystem and DomainAxioms](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L62-L114) and [W0–W3](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L212-L277) give a dense cyclic polynomial domain $D$ invariant under the fields and symmetries, the smeared adjoint relation, spacelike commutation on $D$, and a normalized invariant vacuum $\Omega$ unique under **translations**. The [PVM and symmetry laws](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L123-L204) and W0 give the displayed spectral formula by polarization. Thus $E(\{0\})=|\Omega\rangle\langle\Omega|$, also the zero-energy projection by the cone condition.
* Use $\inf\varnothing=+\infty$ in the abstract lemma. For the full witness, [TraceTest](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L177-L197) and the phase axioms rule out a vacuum-only space. The centered trace and unit are independent labels, since in the selected phase proportionality would force zero by centering, contradicting the positive short-distance limit by multilinearity. In a one-dimensional phase translation-invariant smeared fields would all be scalars times integration against the test (a translation-invariant distribution is constant). Faithfulness would inject those two labels into one dimension. Thus $\Omega^\perp\ne0$ in every phase, and some $(0,n]$ has nonzero energy projection, giving $d<\infty$.

## Attempts to falsify the assertion

1. **Vacuum and one massless particle only.** Compress a free scalar to these two summands. The spectrum is the cone surface and the polynomial vacuum remains cyclic. But on the one-particle space the commutator for real smears is $|f_+\rangle\langle g_+|-|g_+\rangle\langle f_+|$, where $f_+,g_+$ are the one-particle wave functions. Choose a real compact smear with $f_+\ne0$ and let $g$ be a sufficiently distant spatial translate. The supports are spacelike separated and the wave functions are linearly independent, since the translation phase varies on an open shell patch where $f_+$ is nonzero. This violates W3 even though the vacuum expectation of the commutator vanishes. In the uncompressed massless theory the linear field alone still misses the entire timelike interior. Its products restore that support.
2. **Invisible sectors.** In a tensor product of massive and massless free theories, tests using only the massive factor miss the soft sector. They fail cyclicity on the full space. In a direct sum of two phases with a vacuum superposition, words supported on complementary central summands can each create a nonzero vector and have identically zero product at every separation. The invariant projection then has rank at least two. This defeats the factorization below and explains why it is applied within a phase.
3. **A projection with zero weight at one momentum.** Even points in the support of continuous spectrum have zero singleton projection. A hole here means $E(O)=0$ on an open neighborhood $O$ of $p$. Testing a finite set of vectors, an isolated Fourier value or small positive weight does not meet the premise.

## Additivity from a convolution limit

Write $A,B$ for finite polynomials in fields smeared with smooth compactly supported spacetime tests. Include the identity and use $A^\sharp$ for the reversed polynomial with the prescribed adjoints and conjugations on $D$. Write $A_a=U(a)AU(-a)$ on $D$. By covariance this just translates the tests. All products below are on $D$ before pairing. Adjoint moves use only the common-domain identity and its complex conjugate.

The vectors $A\Omega$ are total. Indeed, for each fixed list of labels the inner products of any two word vectors are vacuum functionals applied to joined tensor tests, using the adjoints on the first word. The joint tempered functionals above are continuous, and so is the tensor product of finitely many Schwartz tests. Expanding a norm squared of a difference gives norm continuity of the word vector. Smooth expanding cutoffs approximate the original Schwartz smears in that topology, so cyclicity applies. This argument also gives norm continuity under translating any subset of smears.

For a vector $v$ put $\mu_v(S)=\langle v,E(S)v\rangle$. Choose a nonnegative $\rho\in C_c^\infty(\mathbb R^4)$ of integral one with support strictly inside the spacelike region. Use **four-dimensional** averaging, so no uniqueness assertion for a spatial subgroup is needed. For $R>0$ set
\[
 C_z=A B_z\Omega,\qquad
 F_R(a)=\int \rho(u)\langle C_{Ru},U(a)C_{Ru}\rangle\,du .
\]
For each fixed $a$, compactness and strictly spacelike separation after scaling imply that for all sufficiently large $R$, uniformly on $\operatorname{supp}\rho$, the support of $B_{Ru}^\sharp$ is spacelike to both $A^\sharp$ and $A_a$. Indeed after dividing the differences by $R$ these are points of $\operatorname{supp}\rho$ up to a perturbation bounded by $O_a(1/R)$. Thus for $z=Ru$ locality gives
\[
\begin{aligned}
 \langle C_z,U(a)C_z\rangle
 &=\langle\Omega,B_z^\sharp A^\sharp A_a B_{z+a}\Omega\rangle\\
 &=\langle\Omega,A^\sharp A_a U(z)B^\sharp B_a\Omega\rangle\\
 &=\langle A_a^\sharp A\Omega,U(z)B^\sharp B_a\Omega\rangle .
\end{aligned}
\tag{1}
\]
In particular, taking **only $a=0$** here gives for all $R$ beyond a fixed $R_0$ and all $u$ in the support
\[
 |\langle C_{Ru},U(a)C_{Ru}\rangle|
 \le \|C_{Ru}\|^2\le
 \|A^\sharp A\Omega\|\,\|B^\sharp B\Omega\|
 \quad\text{for every }a .
\tag{2}
\]
This uniform bound allows all Fourier tails, including $a$ for which the commutation in (1) is unavailable.

The bounded average $\int\rho(u)U(Ru)\,du$ tends strongly to $E(\{0\})$. Its spectral multiplier $\int\rho(u)e^{i R k\cdot u}du$ is bounded by one, equals one at zero and tends to zero at each $k\ne0$. Apply dominated convergence to the squared difference against each finite diagonal measure. Equation (1) and rank one now yield
\[
 F_R(a)\longrightarrow
 \langle A\Omega,U(a)A\Omega\rangle
 \langle B\Omega,U(a)B\Omega\rangle .
\]
No rate, isolated vacuum or scattering theory enters.

For $\varphi\in C_c^\infty(\mathbb R^4)$ take the Schwartz function $h$ with $\varphi(k)=\int h(a)e^{ik\cdot a}da$. Integrate the last limit against $h$. By (2), Fubini and dominated convergence give
\[
 \lim_{R\to\infty}\int\rho(u)
 \langle C_{Ru},\varphi(P) C_{Ru}\rangle\,du
 =
 \iint\varphi(k+l)\,d\mu_{A\Omega}(k)\,d\mu_{B\Omega}(l).
\tag{3}
\]
Here $\varphi(P)=\int\varphi\,dE$ is bounded. Every occurrence of an unbounded field preceded the spectral test. In particular (3) needs neither $E(S)D\subset D$ nor a definition of the product of two translation-filtered unbounded operators.

Suppose $k_1,k_2\in\Sigma$ but $k_1+k_2\notin\Sigma$. Choose a nonnegative $\varphi$ supported off $\Sigma$ and at least one on $O_1+O_2$ for small neighborhoods $O_i$ of $k_i$. Both $E(O_i)$ are nonzero, so by totality pick $A,B$ with $\mu_{A\Omega}(O_1),\mu_{B\Omega}(O_2)>0$. The left side of (3) is zero and the right side is positive. Hence
\[
                           \Sigma+\Sigma\subseteq\Sigma.
\]
The argument through (3) uses translation covariance, locality, the domain, continuity and density properties, and uniqueness of the invariant vacuum. The cone and boosts enter the next step.

## The threshold and its sharpness

Conjugating translations by a Lorentz implementer and using uniqueness of the Fourier transforms of the finite diagonal measures gives invariance of $\Sigma$ under the dual Lorentz action. In the Euclidean pairing this action on states sends momenta by $\Lambda^{-T}$, which ranges over the same proper orthochronous group since $\Lambda^{-T}=J\Lambda J$ for $J=\operatorname{diag}(-1,-1,-1,1)$. Also $d=\inf_{k\in\Sigma\setminus\{0\}} k_t$ by the cone and the pushforward energy measure. Indeed an open positive energy interval has nonzero projection exactly when its inverse image meets $\Sigma$.

Let $p$ be future timelike of mass $M=\sqrt{p^2}>2d$. There is a nonzero $k\in\Sigma$ with $k_t<M/2$, so $\mu=\sqrt{k^2}<M/2$. The Lorentz orbit of $k$ contains both
\[
  \left(\ \pm\sqrt{M^2/4-\mu^2}\,\mathbf e_1,\ M/2\right).
\]
This includes $\mu=0$, since boosts along a null ray realize every positive rescaling and spatial rotations give its direction. Additivity gives $(\mathbf 0,M)$, then covariance gives $p$. When $d=0$, closedness gives all of $V$ by taking limits of future timelike points. When $0<d<\infty$, closedness also includes the entire threshold $M=2d$ by decreasing $M$ to it. Thus any missing future timelike point gives the strict bound claimed above.

For sharpness, a free scalar of mass $m>0$ has $d=m$. The one-particle support has mass $m$, and any sum of $n\ge2$ future mass-$m$ momenta has mass at least $nm$ by the reverse triangle inequality. Its Fock spectrum therefore misses the open band $m<M<2m$. Taking $M\uparrow2m$ excludes any larger universal multiplicative constant. This argument concerns support, without claiming an eigenvector at a chosen four-momentum or an isolated particle in the general theory.

## Prior art and application boundary

* Additivity is classical. [Haag, *Local Quantum Physics*, 2nd ed., II.5.4, Theorem 5.4.1, pp. 102–103](https://doi.org/10.1007/978-3-642-61458-3_2) uses almost local operators with restricted momentum transfer and clustering. Compare the bounded spin-system version in [Bachmann, Dybalski and Naaijkens, Prop. 5.3](https://arxiv.org/pdf/1412.2970v2#page=26). That setting has additional hypotheses. Equation (3) is an independent way to handle the polynomial-domain issue here. I make no priority claim.
* [Borchers, §5.2, p. 101](https://www.esi.ac.at/preprints/esi773.pdf#page=102) attributes additivity to Wightman. I could not locate the claimed proof in the cited [Wightman 1964 paper](https://www.numdam.org/item/AIHPA_1964__1_4_403_0.pdf). Its §IV, pp. 419–420, does discuss the difficulty of passing from unbounded fields to local algebras. [Hepp, Jost, Ruelle and Steinmann, pp. 542–544](https://doi.org/10.5169/seals-113183) give a related projection identity assuming an **isolated** simple vacuum and discuss mixtures. The spacelike averages here only require simplicity.

For a practical formulation, one fixed nonnegative smooth compact momentum test positive at $p$ suffices if its diagonal expectation vanishes for **every** compact word vector. Positivity and totality then kill the projection on the open positivity set. Even vanishing of those expectations averaged over the November character law suffices, one word at a time. For each fixed word the integrand is continuous in the character by the joint boundary continuity at each translation and Fourier inversion dominated by $|h(a)|\max_\chi\|A\Omega_\chi\|^2$ on the compact character space. Full support then gives vanishing in each phase before applying the argument. This uses the common labels and adjoints and does not factor a mixed vacuum expectation. No bound establishing such vanishing in the Wilson limit, or identification of a particular single field as a complete test, follows from spectral additivity.
