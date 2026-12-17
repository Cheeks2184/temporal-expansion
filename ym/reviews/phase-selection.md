# Can unselected Wilson moments detect one gapped phase?

Independent statement-first review, 16 December 2026, GPT-6.3 Astra. I received the proposed equivalence and moment tests without their proof. The arguments below are mathematical checks on the public definitions. I did not replay the submission or formalize these arguments.

**Verdict.** The equivalence holds for a fixed November continuum hierarchy, with the physical correspondence established below. A much smaller test suffices. Use a single fixed offset, unit coefficients, a finite set of words and a *common* late translation. If every phase fails, a single finite sum is strictly negative everywhere. The unselected train moments recover the required extrema exactly in an infinite hierarchy of tests. An attained polynomial witness at threshold zero can fail. None of this proves the requisite Wilson estimate.

## Statement and independent proof

Fix one nonempty compact character space \(X\), and a physical positive-energy Hamiltonian \(H_\chi\) in each vacuum sector. Put \(m=-\log(q)/\tau\), \(0<q<1\), \(\tau>0\), in inverse physical length units with \(\hbar=c=1\). A pass means \(P_\chi((0,m))=0\). The zero eigenspace and existence of finite positive spectral weight require separate checks. For every finite word \(W\) of strictly increasing positive Euclidean times, arbitrary spatial sites and microscopic tokens, assume

\[
C_{\chi,W}(s)=\langle v_{\chi,W},e^{-sH_\chi}v_{\chi,W}\rangle ,
\qquad s\ge0 .
\]

The words span densely in each sector and each indicated separated reading is continuous in \(\chi\). No common Hilbert space or measurable field of Hilbert spaces is required. For the smaller test also use
\(C_{\chi,T_uW}(s)=C_{\chi,W}(s+2u)\) for \(u\ge0\), where \(T_u\) moves the whole word forward. This is a physical translation of the insertions.

Let \(x=e^{-\tau E}\) and let \(\nu_{\chi,W}\) be the pushforward of the diagonal spectral measure of the word. The proposed score, with arbitrary finite complex \(c_i\) and \(0<h_i<b\), is exactly

\[
A_{W,c,h}(\chi)=\int (1-x)(q-x)
       \left|\sum_i c_i x^{h_i/\tau}\right|^2\,d\nu_{\chi,W}(x).
\]

This has the advertised sign and kills the *entire* zero-energy subspace. A phase passing the gap test makes every score nonnegative, hence \(\max_X B\ge0\) for every finite positive linear combination \(B\). The question is the converse.

**A direct obstruction without a minimax exchange.** Fix any \(h_0\in(0,b)\). Suppress \(\chi\) and set

\[
D_{W,n}= C_W(2h_0+n\tau)-C_W(2h_0+(n+1)\tau),\qquad
S_{W,n}=qD_{W,n}-D_{W,n+1}.
\]

Then \(S_{W,n}\) is just the one-entry score \(c=1,h=h_0\) on \(T_{n\tau/2}W\). For \(d\lambda_W=x^{2h_0/\tau}(1-x)d\nu_W\), one has \(D_{W,n}=\int x^n d\lambda_W\) and

\[
q^{-n-1}S_{W,n+1}-q^{-n}S_{W,n}
=-q^{-n-1}\int x^n(q-x)^2\,d\lambda_W\le0 .
\]

If \(W\) sees any \(0<E<m\), then \(q^{-n}S_{W,n}\to-\infty\). Indeed the positive contribution is bounded by \(qD_{W,0}\), and some \([q+\delta,1]\) has positive \(\lambda_W\)-mass, giving a negative contribution at most \(-\delta(1+\delta/q)^n\lambda_W([q+\delta,1])\). Otherwise every \(S_{W,n}\ge0\).

If no phase passes, totality makes the open sets \(\{S_{W,n}<0\}\) cover \(X\). Pick a finite subcover and let \(F\) be its finite set of words. At every character at least one of these words drives the normalized sum to \(-\infty\), and the others are bounded above by their initial values. Thus the increasing open sets \(\{\sum_{W\in F}q^{-n}S_{W,n}<0\}\) cover \(X\). By compactness one common \(n\) works everywhere. Continuity gives \(\max_X\sum_{W\in F} S_{W,n}<0\). This disproves the proposed supremum condition whenever no phase passes. **It suffices to test equal positive weights, one \(h_0\), and any unbounded subsequence of common \(n\).** The translated words need unrestricted absolute times.

**If translation closure is unavailable**, the original full scores still work. Choose \(0<a<b\) and use the measures \(x^{2a/\tau}d\nu_W\) of uniformly bounded mass \(C_W(2a)\). The span of \(x^{(h-a)/\tau}\), \(a<h<b\), is uniformly dense in the continuous functions on \([0,1]\) vanishing at zero. Indeed any finite signed measure annihilating it has Mellin transform \(\int_{(0,1]}x^z\,d\mu\) holomorphic for \(\Re z>0\), zero on an interval, hence zero at every positive integer. Polynomial approximation and subtraction of the constant term finish the duality argument. Approximate \(g(x)=(x-q)_+\) by this span. Each word's scores then converge uniformly in \(\chi\) to
\(\int(1-x)(q-x)g^2 x^{2a/\tau}d\nu_W\), nonpositive everywhere and strictly negative exactly where the word sees forbidden energy. A finite subcover by strict negativity, followed by uniform approximation of that finite sum, gives the same contradiction. An offset set with an accumulation point strictly inside the interval also works.

The logical risk is real. For two unrestricted scores taking values \((1,-1)\) and \((-1,1)\) at two characters, every positive combination has nonnegative maximum but neither character passes both. Convex separation alone can produce a probability distribution. Here spectral filtering prevents cancellation. Conversely, testing each word independently can miss two sectors with a vacuum and two excited levels, one below \(m\), one above. With words probing the two eigenvectors individually, interchange the low and high energies between phases. Each word individually passes somewhere. No phase passes both. This is a control for the abstract probe hypotheses.

Compactness cannot simply be discarded. On discrete \(X=\mathbb N_{\ge1}\), let phase \(j\) have a vacuum and one low energy \(m/2\), with probe \(W_i\) equal to that excited vector if \(i=j\) and zero otherwise. Include the vacuum and all forward translates. Each finite sum vanishes somewhere, yet all phases fail. For failure without continuity, compactify by one accumulation phase with the same energy, extend all finite-index excitation probes there by zero and add a probe \(W_\infty\) supported only at that phase. If the phase measure omits an isolated passing character, train moments cannot distinguish its presence from its absence.

## A quantitative version involving positive differences only

For a finite nonempty \(F\), write \(D_{F,n}=\sum_{W\in F}D_{W,n}\) and \(r_F(\chi)=\sup\operatorname{supp}\sum_{W\in F}\lambda_{\chi,W}\), taking the empty edge as zero. Then

\[
\boxed{\quad\min_{\chi\in X} e^{-\tau m_\chi}
 =\sup_{F\ {\rm finite}}\ \lim_{n\to\infty}
       \big(\min_{\chi\in X} D_{F,n}(\chi)\big)^{1/n}\quad}
\]

where \(m_\chi=\inf(\operatorname{spec}H_\chi\cap(0,\infty))\), with \(\inf\varnothing=+\infty\). The left side measures the **largest achievable gap**. A fixed choice of units or positive normalization per word is implicit when adding different field dimensions. Such weights do not change the support.

Indeed all polynomial moments of the summed measure are continuous and its mass is bounded on \(X\). Polynomial approximation gives weak continuity against every continuous function on \([0,1]\). For \(s\ge0\) the set \(r_F>s\) is open, detected by integrating \((x-s)_+\). If \(0<s<\min_X r_F\), this integral has positive minimum \(d\), so \(D_{F,n}\ge d s^n\) uniformly. Evaluation at a minimizing character gives the reverse root bound, including the zero case. Thus the limit is \(\min_X r_F\). Totality gives \(\sup_F r_F(\chi)=e^{-\tau m_\chi}\), including accumulation at zero energy. This supremum is lower semicontinuous and attains its minimum. For any \(s\ge0\) strictly below that minimum use a finite subcover by \(r_{\{W\}}>s\). Union of the corresponding words proves the displayed equality. In particular the optimal phase exists in this hierarchy, even when every gap is zero. An estimate \(\min_\chi D_{F,n}(\chi)\le K_F q^n\) for each finite \(F\) along arbitrarily large \(n\) suffices. There need be no uniform bound on \(K_F\) across \(F\).

**One predetermined sequence suffices.** In November enumerate the words \(W_i\), \(i\ge1\), with rational coordinates, strictly increasing positive times and a token for each vector in a fixed basis at each finite grade. Alternatively use the coordinate bases in the pre-refinement raw spaces. Their images span by GradedTokens.onto and AdjointOn.quotient. The Gram kernel below is continuous at every ordered pair of words and multilinear on the right in the physical labels. Thus this one countable family is total in *each* character. Fix positive units for each reading, put \(a_i=2^{-i}/(1+\max_X D_{W_i,0})\) in these units and set

\[
L_n=\min_X\sum_{i=1}^n a_i D_{W_i,n}.
\qquad
\lim_{n\to\infty}L_n^{1/n}=\min_X e^{-\tau m_\chi}.
\]

The upper bound follows at a minimizing phase since \(\sum_i a_iD_{W_i,0}\le1\). For the lower bound keep any fixed finite prefix as \(n\) increases and apply the preceding proof, then exhaust the list. Consequently \(L_n\le q^n\) along arbitrarily large \(n\) is necessary and sufficient for a phase with gap at least \(m\). Necessity actually holds for all \(n\). Each extremum here is recoverable by the train limits below. The growing prefix uses exact continuum values and gives no license to grow the lattice word length while taking a mesh limit.

## What the Wilson data determine

Use the same refinement throughout. In the November source, \(\chi\mapsto\operatorname{signature}_\chi(w)\) is continuous for every separated token word. The phase measure \(\mu\) is a full-support Borel probability on compact metric \(X\). Each \(C_W(s)\) is the reading of the whole separated word \((\theta W,T_sW)\). Expanding any power of a real score sum \(B\) gives finitely many products of such readings. The train law gives their joint moments by taking the unselected reading of one long train, with independent adjoint flags for conjugate factors. Repetitions are allowed. There are no cross-cluster collisions for sufficiently large separation at fixed length. The empty product has expectation one.

For \(R=\lim_{k\to\infty}(\int B^{2k}d\mu)^{1/(2k)}=\|B\|_\infty\), one has

\[
\max_X B=\lim_{k\to\infty}\left(\int(R+B)^k\,d\mu\right)^{1/k}-R
=\sup_{\substack{p\in\mathbb R[t]\\\int p(B)^2d\mu>0}}
  \frac{\int Bp(B)^2\,d\mu}{\int p(B)^2\,d\mu}.
\]

Continuity and full support give positive mass to every strict neighborhood of the top value, which proves the root formula. The same neighborhoods give the quotient formula by concentrating with \(p(t)=(R+t)^j\), treating the constant case by \(p=1\). For minima use \(-B\). The even powers alone return the absolute maximum. Polynomial witnesses require **for every \(\epsilon>0\) some \(p\) with positive denominator and quotient \(>-\epsilon\)**. Requiring an attained nonnegative quotient fails for \(B(\chi)=-\chi\) with Lebesgue measure on \([0,1]\). This can arise from a low-energy component of amplitude proportional to \(\sqrt{\chi}\) absent from the Hilbert space at \(\chi=0\), with a separate above-threshold probe in all sectors. The endpoint still passes.

For a prescribed finite list of signature readings one may also localize near any single character by squares of polynomials in the readings and their conjugates. The unital self-adjoint algebra separates points by the train law's separate injectivity clause. Stone–Weierstrass applied to square roots of continuous neighborhood bumps, then normalization, gives weak approximation to the point mass. Injectivity is unnecessary for the scalar extrema. This does not identify the designated character from unselected data or realize a particular phase by changing the boundary condition.

The nesting of limits matters. For each fixed train first take the full mesh limit at fixed period, then the chosen increasing volume refinement, then the integer train spacing to infinity. Only afterwards take a polynomial-degree or root limit. In the quantitative formula take the late physical translation limit after evaluating the minima, and then the supremum over finite families. No diagonal estimate follows from separate limits. Ordinary averages of all scores being nonnegative would force **every** phase to pass, by the nonpositive continuous filters above and full support. This is stronger than existence.

Finite moment data generally cannot establish the sign at a threshold. For any degree \(d\), take \(d+1\) distinct points in \((0,1]\) with strictly positive probability weights. Interpolation represents evaluation at zero through degree \(d\) by a signed combination of their evaluations. Subtract a sufficiently small positive multiple of those coefficients from the weights and add that much mass at zero. All moments through \(d\) agree but \(\max(-\chi)\) changes from strictly negative to zero. This is a moment obstruction, without a claim that either example is a Wilson theory.

## Source audit and physical correspondence

I checked the [4 November source](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills) at `c1bb5a5566b2bad9d593980d470439f815895317`, Apache-2.0, Lean 4.32.0, Mathlib `81a5d257c8e410db227a6665ed08f64fea08e997`. The [25 November assessment](https://github.com/yang-mills-group/submissions/blob/923ac56b962c3981c9068f0b47ef47eb6ae3e9d7/docs/assessments/november-4-assessment.pdf) and [verification record](https://github.com/yang-mills-group/submissions/tree/923ac56b962c3981c9068f0b47ef47eb6ae3e9d7/reviews/openai-20261104) are reported checks. The latter includes the important restriction of the transferred OS comparison to the selected centered trace on diagonal-flat joint Schwartz tests. The assessment leaves conventional perturbative identification under review.

* **Regime.** Geometry.lean 18–53 takes a closed unitary matrix subgroup with nonabelian simple real Lie algebra and time last. WilsonLattice.lean 20–77 uses normalized real plaquette trace, product probability Haar prior, weight proportional to \(\exp(-\beta\,\mathrm{wilsonEnergy})\), mesh \(a_N=1/\mathrm{denominator}(N)\), and periodic sides \(\mathrm{period}(p)\) in continuum units. CutoffTrajectory.lean 30–39 and LatticeFields.lean 50–67 constrain the actual bare coupling, with \(\beta/\log(1/a_N)\to2\,\mathrm{wilsonOneLoop}\) uniformly in period. Keep this representation and trajectory fixed. There is no inferred universal gap across groups, representations or refinements.
* **Quantifiers.** Existence.lean 18–46 and FiniteVolume.lean 31–44 supply one fixed lattice and period table, then a chosen refinement for each requested strictly increasing sequence. ContinuumLimit includes reconstruction, table laws, a nonempty family of vacuum sectors, adjoints, the train law, OPE, Ward, trace and UV clauses together. CorrelationHierarchy.lean 24–52, 117–143 gives compactness, full support, mixture and continuity on separated configurations. Phases.lean 13–48 specifies signatures, reflection and trains. Crossing refinements or maximizing different words on unrelated volume limits would lose the argument.
* **Fields and sectors.** Gauge invariance and locality are WilsonRegularity in CorrelationHierarchy.lean 12–22. LatticeFields.lean 71–84, Reconstructed.covers and VacuumReconstruction.lean 17–33, 92–149 give surjective presentation of physical labels and the common adjoint. Reverse the word, negate time and apply starToken, including index reflection. Plain conjugation of the microscopic insertion is a different operation. Reconstruction.Phases supplies Wightman axioms, faithfulness, trivial translation action on labels, the unit, continued stress, ordered waves and tempered boundaries at **every** character. Reconstructed.root alone only concerns the designated selection.
* **Physical energy.** Wightman.lean 125–164, 213–277 supplies the joint PVM and translation action. Mathlib's charFun uses \(e^{+i\langle p,t\rangle}\), so \(U(te_{\rm time})=e^{itH}\) by diagonal equality and polarization. Positive energy restricts the joint measure to the forward cone. At \(E=0\) only zero momentum remains. W0 uniqueness, W2 invariance and W1 normalization therefore give \(P(\{0\})=|\Omega\rangle\langle\Omega|\) in each phase. This is the Hamiltonian of the physical observable vacuum representation. A hidden orthogonal summand with energies \(1/j\) would defeat the test if totality were dropped.

### Deriving the word hypothesis from PhaseSource

Here is an independent argument for the bridge. W1 cyclicity by itself concerns real-time *smeared* fields. It does not supply point operators. Fix a character. Write \(F\) for its ordered wave and \(L\) for its joint tempered boundary with labels fixed. Use Schwartz tensor tests \(f\) with smooth compact Fourier support in time, e.g. fully band-limited Schwartz factors. For strictly increasing heights \(\eta\),

\[
\int F(t+i\eta,\mathbf x)f(t,\mathbf x)\,dt\,d\mathbf x
   = L\big(f(t-i\eta,\mathbf x)\big).
\]

Indeed replace the two imaginary shifts on the integral side by \(i\lambda\eta\) on \(F\) and \(i(\lambda-1)\eta\) on \(f\). For \(0<\lambda\le1\) its derivative integrates a total real-time derivative. Cauchy estimates from sliceGrowth on closed subintervals away from zero and uniform Schwartz decay of the shifted tests justify this calculation. As \(\lambda\downarrow0\) the tests converge in Schwartz topology. The wave functionals are equicontinuous by uniform boundedness on the Fréchet Schwartz space, since boundary convergence and sliceGrowth give pointwise boundedness. This justifies the moving-test limit.

Let \(V(f)\) denote the product of smeared Wightman fields on the vacuum. For \(0<\eta_1<\cdots<\eta_k\), set \(V_\eta(f)=V(f(\cdot-i\eta))\), shifting each test separately. W1 adjoints, PhaseSource.tensor and the preceding identity give the complete Gram kernel of \(V_\eta(f),V_\xi(g)\) by integrating the wave at heights \((-\eta_{\rm rev},\xi)\) against reversed conjugate \(f\) and \(g\), with reversed adjoint labels on the left. Conjugating the shifted test changes the sign of the imaginary displacement, as required. Include the vacuum for the empty word.

Take tensor approximate identities at arbitrary real configurations using scaled Schwartz factors of integral one with smooth compact Fourier support. Their \(L^1\) norms stay bounded. At fixed admissible heights the wave is bounded and continuous, so every mixed Gram entry converges to the point kernel. The norm of a difference proves convergence of the kets in the given Hilbert space to \(K(t+i\eta,\mathbf x)\). Their norms are locally bounded in heights uniformly in the real arguments. Smearing \(K\) against the original tensor \(f\) returns \(V_\eta(f)\), by the same Gram identity for the two squared norms and mixed product. The integrals exist by kernel continuity and the uniform norm bound.

These complex-time kets are total. One can undo the imaginary shift on every band-limited test. Fourier truncation is dense in Schwartz topology, and convergence of tensor word vectors in norm follows from the joint tempered boundary for the doubled word. Apply W1 cyclicity and density. Pairing \(K\) with any other such ket gives a holomorphic function of the right times by PhaseSource.holomorphic. Totality and the local norm bound extend weak holomorphy to every bra. If a bra annihilates the purely imaginary positive ordered kets at every spatial configuration, the identity theorem on a product of time intervals followed by connectedness makes it annihilate all kets. Thus the purely Euclidean vectors are total as claimed. The same argument allows any open positive time interval, keeping all spatial sites.

Finally W2 covariance with trivial translation on labels gives \(K(z+t\mathbf1,\mathbf x)=U(te_{\rm time})K(z,\mathbf x)\) for real \(t\), first for smeared vectors and then the limits. For a common shift in the upper half-plane compare weakly with \(e^{itH}K(z,\mathbf x)\). Both are holomorphic inside and continuous to the real boundary. Their zero boundary difference extends by Schwarz reflection and vanishes. Hence \(K(z+iu\mathbf1,\mathbf x)=e^{-uH}K(z,\mathbf x)\). PhaseSource.euclidean reads its Gram entries at ordered imaginary times as the actual reflected Wilson word values. This supplies both the required Laplace identity and the factor \(2u\) for moving both halves. No Euclidean point field on the physical domain was assumed.

### What survives a change of phase

The designated \(T.\mathrm{selected}\) need not be the maximizing character. Use the actual phase theory and its wave. The Ward identities (StressTensor.lean 59–91), ordinary OPE remainder, finite-tree spectator estimates, and Maxwell limit (ShortDistance.lean 43–64, 98–110) cover phase readings. On a MatchedRun the correlation estimates in PerturbativeMatching/Correlations.lean 31–64 also quantify over phases. Choosing a phase does not resolve the external interpretation of the perturbative reference.

**Nonvacuity actually transfers.** CorrelationHierarchy.lean 145–197 defines \(A\) as the stress trace centered in the designated vacuum. Its adjoint is fixed in every PhaseSource. The selected trace test gives \(r^8\log^2(1/r) S_*(A,A;r)\to 3\dim_{\mathbb R}\mathfrak g/\pi^4>0\). Apply FixedFieldLaws.phaseBound (FieldMeasurements.lean 19–22) to the two *fixed* grade-four tags \(A,A\) at the singleton shape \((-e_t/2,e_t/2)\), with \(\delta=1/2\). The scaled difference between any phase and the designated one is at most \(2r^{1/2}\log^2(1/r)\to0\), uniformly. For one insertion sliceGrowth bounds the entire time wave by a constant (take gap one), so it is time independent. Its boundary is translation invariant by W2 and PhaseSource.translations, giving a constant in space too by continuity. This one-point value is real for a self-adjoint label and bounded across the compact character space. Multilinearity and unit deletion give the newly centered two-point value \(S_\chi(A,A;r)-S_\chi(A)^2\), with the same positive leading coefficient. If \(H_\chi\) had no positive spectrum, the word identity would make the uncentered two-point value constant for \(r\ge 2u\) for every \(u>0\), hence constant for all \(r>0\). This is impossible. Every phase has genuine finite positive spectral weight, and the upper bound on its gap is finite. No claim that this trace probes the lowest excitation is needed.

The selected TraceTest.excludes clause is also not a direct all-phase field. Its asymptotic obstruction can be checked separately. Angular integration of a submitted Mode with spatial and temporal orders \(j,k\) gives a constant times \(\int_M^\infty y^k(y^2-M^2)^{(j+1)/2}e^{-ry}dy\). Split above \(2M+1\). The lower part is analytic. Expand the tail in powers of \(y^{-2}\) through enough terms that the remainder has any prescribed number of integrable moments. The integrated integer powers have expansions in integer powers of \(r\) with polynomial logarithms, by the elementary exponential integral at exponent \(-1\) and differentiation or integration by parts. Taylor expansion of the remainder then works to any needed finite order. Finite sums and products retain this property since every pole order is finite. After multiplication by \(r^8\log^2(1/r)\) no such expression has a nonzero finite limit. This checks the obstruction after recentering. Rebuilding the bundled Lean witness with a different selected character or extending the independent selected-trace OS comparison would still require explicit proofs.

## Prior art and remaining obligation

The physical target and finite upper edge follow [Jaffe–Witten, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf). The endpoint recovery by polynomial squares is a compact-support case of the moment and localizing matrix method in [Lasserre, §§3.2–3.3](https://arxiv.org/abs/1011.0138). For related Euclidean cyclicity see [Hoole, Jaffe and Jäkel, Theorem 2](https://arxiv.org/abs/1304.6138), under their own field hypotheses. The argument above uses the submitted ordered waves directly. I make no priority claim.

The outstanding dynamical question is whether for each required group one admissible hierarchy admits **one** \(q<1\) controlling the displayed extrema for all finite word families. Compactness turns a universally failing threshold into a finite obstruction. It supplies no successful threshold, no finite train error bound, and no proof of uniqueness or of a gap for the originally designated character.
