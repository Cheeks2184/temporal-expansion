# Does the shear correlator at zero spatial momentum detect the full gap?

**Verdict.** Yes, in a covered four-dimensional vacuum phase with the full stress hypotheses below. The spatial integral converges absolutely at each Euclidean separation $t>0$. A threshold $m>0$ excludes physical energies in $(0,m/2)$. The factor is optimal for the abstract hypotheses. No assumption of an absolutely continuous mass distribution, absence of light-cone weight, particle interpretation or convergence of partial charges is needed.

**Review scope.** Statement-first review, 2026-12-16, on `research/yang-mills` at `c3a4ebedc3ff5d6259bd3c7b6b75ddbb35685de8`. I used the [energy-density argument](../proofs/stress.md) at that revision, including its asymmetric hole lemma, and the November source definitions. I received no proposed shear proof. This is a conditional mathematical argument. It supplies neither a Wilson infrared estimate nor a formal verification of the continuum construction.

**Attempted refutation.** At rest, shear sees only the spin-two part of the stress spectrum. Scalar stress weight can start lower, and the entire nonzero light cone can disappear from the spatial integral. Thus the tempting inference of a hole of the same width in local $T_{00}$ fails. A spin-two projection using inverse powers of $p^2$ offers no guarantee of locality. The way around both problems is a *spatial divergence* of a local linear combination of stress components. It kills the invisible polarizations, yet its first spatial moment in a commutator gives exactly $-2$ times the time-translation charge.

## Inputs and conventions

Fix one compact simple group, one trajectory and refinement and one vacuum character, in the fixed length unit $\ell_0$ of [the window argument](../proofs/window.md). The proof concerns its continuum infinite-volume representation. Write $\eta=\operatorname{diag}(1,-1,-1,-1)$, $U(x)=\int e^{ip\cdot x}P(dp)$ with $p\cdot x=Et-\mathbf k\cdot\mathbf x$, $H=P^0$, $V=\{E\ge |\mathbf k|\}$. Reverse the spatial momentum labels in the source's Euclidean characteristic function. The zero-energy projection is $|\Omega\rangle\langle\Omega|$ by the cone and vacuum uniqueness. Indices on $T_{\mu\nu}$ are lower, with time written first here and last in Lean.

I checked the following definitions at November revision [c1bb5a5566b2bad9d593980d470439f815895317](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills) (Apache 2.0).

- [Wightman.lean, W0–W3](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L213-L277) gives the spectrum, vacuum, common invariant dense polynomial domain, smeared adjoints, Poincaré covariance and locality.
- [ContinuedStress and PhaseSource](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L35-L143) give a symmetric, conserved, Lorentz tensor with Hermitian components, finite local implementation, translation-trivial labels, ordered Euclidean continuation and a joint tempered boundary. These tensor hypotheses are essential to the spectral argument here. The energy-density proposition's three numbered assumptions in isolation do not specify them.
- [Hierarchy.Reconstructed, lines 117–135](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L135) supplies grade coverage and injectivity. Use the same stress and all covered cyclic fields in the same phase.

Let $G(t,\mathbf x)$ denote the ordered Euclidean shear autocorrelation at points $(-t/2,0)$ and $(t/2,\mathbf x)$, with the reflected adjoint on the left. The Minkowski label is **minus** the grade-four Euclidean spatial label, so the two factors cancel. Rotational invariance forces the shear mean to vanish. Center all stress components for the spectral calculation, denoting the centered tensor again by $T$. The subtracted constant tensor is proportional to $\eta$ and does not affect commutators.

## The measure on each orbit

Let $M_{\mu\nu,\rho\sigma}(dp)$ be the centered stress vacuum two-point measure in the convention $\langle\Omega,T_{\mu\nu}(0)T_{\rho\sigma}(x)\Omega\rangle=\int e^{ip\cdot x}M_{\mu\nu,\rho\sigma}(dp)$, as a distribution in the difference. Here is a construction directly from the joint projection-valued measure (PVM). For $V_a(f)=T_a(f)\Omega$ with tensor index pair $a$, write $f^+(p)=\int e^{ip\cdot x}f(x)d^4x$. Translation covariance and strong Schwartz continuity imply
\[
 V_a(f*h)=f^+(P)V_a(h)=h^+(P)V_a(f)
\]
by integrating translated tests. On each momentum ball choose a Schwartz $h$ with $h^+=1$ there, and take $M_{ab}(dp)=\langle V_a(h),P(dp)V_b(h)\rangle$ on the ball. The identity just proved makes these restrictions consistent and the measure for arbitrary tests $f,g$ equal to $\overline{f^+}g^+M_{ab}$. A fixed smooth frequency cutoff scaled to balls of radius $R\ge1$ gives at most polynomial growth of the relevant Schwartz seminorms and hence of the masses of the diagonal entries. Polarization gives the tempered two-point representation. Thus $M$ is a positive matrix measure supported in $V$, has no atom at the origin after centering, and satisfies transversality in both pairs by field conservation. Positivity rules out derivatives of shell deltas.

The ordered continuation multiplies this measure by $e^{-tE}$ at separation $t>0$. One can first shift times on tests of compact time-frequency support using holomorphy, slice growth and the joint boundary as in [the point-vector lemma](../proofs/window.md#2-why-the-point-words-see-the-physical-space). Uniqueness on this dense test class and continuity of both separated kernels then give the pointwise identity. The factor $e^{-tE}$ is integrable against each component's variation by temperateness and the cone.

Put $s=p^2$, $E_s=\sqrt{s+|\mathbf k|^2}$, $d\lambda_s=d^3\mathbf k/((2\pi)^3 2E_s)$ on the positive shell. Define
\[
 Q_{\mu\nu}=p_\mu p_\nu-s\eta_{\mu\nu},\qquad
 J_{\mu\nu,\rho\sigma}=\tfrac12(Q_{\mu\rho}Q_{\nu\sigma}+Q_{\mu\sigma}Q_{\nu\rho})
                         -\tfrac13Q_{\mu\nu}Q_{\rho\sigma}.
\]
There are positive measures $a$ on $[0,\infty)$ and $b$ on $(0,\infty)$ such that
\[
 dM=\int d\lambda_s\,\big[Q\otimes Q\,a(ds)+J\,b(ds)\big].                 \tag{1}
\]
Here and below $b(\{0\})=0$ by convention. [Karateev, equations (3.47)–(3.52)](https://arxiv.org/pdf/2012.08538#page=22) gives the familiar timelike decomposition and explicitly flags $p^2=0$. The following details justify (1) for arbitrary positive measures.

1. Disintegrate the scalar component trace $\operatorname{tr}_{\rm mat} M$ weighted by $(1+|p|_{\rm Eucl}^2)^{-N}$ for sufficiently large $N$, with respect to the map $p\mapsto s$. Use the matrix Radon–Nikodym derivative relative to the trace and remove the weight on each conditional measure. This gives positive locally finite matrix measures $M_s$ on the nonzero orbits for almost every $s$ under the resulting finite base measure. The matrix trace here uses a Euclidean component basis. It need not be Lorentz invariant. For each proper orthochronous Lorentz transformation $L$, the covariance $M(LA)=D(L)M(A)D(L)^*$, with $D$ acting on covariant tensor components, holds also after restricting to any Borel set of $s$. Hence it holds for the **unweighted** $M_s$ almost everywhere. Use a countable dense subgroup and a countable determining family of compact tests, then continuity in $L$ on compact tests, to get a common full-measure set. Transversality descends in the same way.
2. Such an equivariant measure on one orbit has a smooth equivariant density relative to $\lambda_s$. Indeed it equals its average under the simultaneous pushforward and tensor action against any smooth compactly supported group density of integral one. This average has smooth kernel on the orbit pair since $(L,p)\mapsto(Lp,p)$ is a submersion. Locally this is integration of a smooth density over the excess coordinates, with compact group support and compact input range for compact output. The density is therefore determined by a positive matrix at one point invariant under its little group. This argument never evaluates an arbitrary measurable representative at rest.
3. For $s>0$, conservation at rest leaves a symmetric spatial tensor. Its complex rotation representation splits into the scalar and the irreducible five-dimensional traceless part, with multiplicity one. The two extremal invariant positive forms are proportional to $Q\otimes Q$ and $J$ there, since $Q_{ij}=s\delta_{ij}$. Transport gives (1). The two nonnegative coefficients are measurable, for example by contracting on the shell with the transported scalar and traceless projectors and integrating against a normalized smooth momentum bump. Absorb them into the base measure. This allows atoms and singular continuous mass support.
4. For a nonzero null momentum $p$, conservation puts the range of the positive density $N$ in $\operatorname{Sym}^2(p^\perp)$, identifying covectors with vectors by $\eta$. If $DND^*=N$, then $D$ acts unitarily on $\operatorname{ran}N$ for the metric from $N^{-1}$ on that range. This follows by factoring $N=BB^*$ with $B$ injective, so $DB=BU$ for a unitary $U$. Null rotations are unipotent, hence act trivially there. With transverse basis $e_1,e_2$ they fix $p$ and send $e_j\mapsto e_j+u_j p$ on $p^\perp$. Invariance for arbitrary $u$ first eliminates the $e_i e_j$ coefficients and then the $p e_i$ coefficients of a symmetric tensor. Only $p p$ remains. Thus the null term is a nonnegative multiple of $p^{\otimes4}d\lambda_0$, included in $a(\{0\})$. Compare [Weinberg, §3, equation (29)](https://arxiv.org/pdf/2010.05823#page=9) for massless particle matrix elements. Here positivity in the finite tensor range suffices, without a particle assumption.

There is no hidden integrability requirement on these coefficients at $s=0$. The $00,00$ component of (1) is $|\mathbf k|^4 d\lambda_s\,d\rho(s)$ with $\rho=a+2b/3$. Restricting to $1\le |\mathbf k|\le2$ bounds $\rho([0,S])$ by a constant times $\sqrt{S+4}$ times the mass of this component for $E\le\sqrt{S+4}$ on the annulus. This is finite and grows at most polynomially. In particular both measures are locally finite up to zero.

## What zero spatial momentum means

Use the spatial Fourier convention with inverse factor $(2\pi)^{-3}$. By (1) the spatial transform at fixed $t>0$ is
\[
 \widetilde G(t,\mathbf k)=\int\frac{e^{-tE_s}}{2E_s}
 \left[k_1^2 k_2^2\,a(ds)+
 \left\{\tfrac12(s+k_1^2)(s+k_2^2)+\tfrac16 k_1^2 k_2^2\right\}b(ds)\right].       \tag{2}
\]
Each polynomial factor is bounded by a constant times $E_s^4$. Thus the integrands extend by zero at $(s,\mathbf k)=(0,0)$ and are dominated on compact momentum sets by an integrable function of $s$. This defines a continuous representative, including at $\mathbf k=0$. The observable uses this spatial momentum density. The PVM mass of $\mathbf k=0$ would give a different test.

For clarity, one also has the absolute spatial tail estimate
\[
 \int_{|\mathbf x|>R}|G(t,\mathbf x)|\,d^3\mathbf x
 \le C(t^2+R^2)^{-3/2}\int e^{-t\sqrt{s}/2}\,d\rho(s),\qquad R\ge0.              \tag{3}
\]
Indeed for $E_s>0$ use
\[
 \frac{e^{-tE_s}}{2E_s}=\frac1{2\sqrt\pi}\int_0^\infty
 u^{-1/2}e^{-us-t^2/(4u)}e^{-u|\mathbf k|^2}\,du .
\]
Each term of (2) is of type $s^j\mathbf k^\alpha$, $2j+|\alpha|=4$. The inverse transform of the momentum part is a derivative of the normalized heat kernel. Its absolute integral outside radius $R$ is bounded by $C_\alpha u^{-|\alpha|/2}e^{-R^2/(8u)}$ by Gaussian scaling. Absorb $s^j$ using $s^je^{-us/2}\le C_j u^{-j}$, and use $us/2+t^2/(8u)\ge t\sqrt{s}/2$. The remaining integral is bounded by a constant times
$\int_0^\infty u^{-5/2}e^{-(t^2+R^2)/(8u)}du$. This proves (3) and justifies integrating the inverse transforms in $L^1$, also for a null atom. Their Fourier transform agrees with (2) by Fubini, with continuity fixing the value at the origin.

Hence for $c\in C_c^\infty(\mathbb R^3)$ equal to one near zero,
\[
 S(t)=\lim_{R\to\infty}\int c(\mathbf x/R)G(t,\mathbf x)\,d^3\mathbf x
     =\widetilde G(t,0)
     =\tfrac14\int_{(0,\infty)}s^{3/2}e^{-t\sqrt s}\,b(ds).                 \tag{4}
\]
This integral has **no volume divisor**. Equivalently one may smear both insertions with the same real $L^2$-normalized expanding test $R^{-3/2}h(\cdot/R)$, $\|h\|_2=1$, by the autocorrelation of $h$ and dominated convergence. There is no need to define a zero-mode field operator. Local contact terms in a time-ordered or Euclidean extension at coincidence do not enter $t>0$. The Wightman measure itself cannot be modified by a nonzero polynomial in four-momentum supported in $V$.

A threshold $m$ means that the positive Laplace measure in (4) gives zero mass to $(0,m)$. It is equivalent to $b((0,m^2))=0$, since $s^{3/2}$ is strictly positive off zero. Even an upper bound $S(t_n)\le e^{-mt_n+o(t_n)}$ for $t_n\to\infty$ suffices. Any positive weight below $m$ gives a lower bound $d e^{-r t_n}$ for some $r<m$, $d>0$. Conversely a hole gives the exponential bound for $t\ge t_0>0$ by factoring out $e^{-m(t-t_0)}$. A finite observation range cannot certify it.

## A local field with the requisite spectral support

Define the trace $\Theta=T_{00}-\sum_j T_{jj}$ and, with spatial indices only,
\[
 A_{ij}=\delta_{ij}(T_{00}-\Theta/3)-T_{ij},\qquad
 D_i=\sum_j\partial_j A_{ij},\qquad \sum_i A_{ii}=2T_{00}.                  \tag{5}
\]
These are local operator-valued distributions on the same domain. The derivative acts on tests with a minus sign. On the scalar polarization $T_{\mu\nu}=Q_{\mu\nu}$, $\Theta=-3s$ and $A_{ij}=|\mathbf k|^2\delta_{ij}-k_i k_j$. Thus the symbol of $D_i$ kills that polarization identically, **including** $s=0$. On the remaining term of (1), a threshold in (4) gives $E_s\ge m$. Consequently
\[
 \operatorname{supp}\widehat{D_i(\cdot)\Omega}\subset\{p^0\ge m\} .              \tag{6}
\]
Indeed the squared norm against any Fourier test missing that set is zero by (1). No division by $s$, energy or spatial momentum has been made. The derivative kills the vacuum constant even without centering.

## From the hole to a charge on every local word

Let $B$ be any finite word of compact smooth smearings and take any vector $v$ with compact joint spectral support $K\subset V\cap(P_*-V)$, $0\le P_*^0<m/2$. The scalar commutator
\[
 F_i(x)=\langle v,D_i(x)B\Omega\rangle-\langle v,BD_i(x)\Omega\rangle
\]
is tempered by the joint boundary and adjoints, expanding squared norms of word vectors on tensor tests. Locality gives support in $|\mathbf x|\le |x^0|+R_B$. With Fourier kernel $e^{-ip\cdot x}$ its support in momentum lies in
\[
 (P_*-V)\ \cup\ \{p^0\ge m\}.                                           \tag{7}
\]

**Unbounded fields.** For the second term a test excluded by (6) gives the zero vector before applying $B$. For the first, smooth $D_i$ by a compact approximate identity to obtain a translated insertion $U(x)LU(-x)$. The vector $w(x)=LU(-x)B\Omega$ is continuous and polynomially bounded in norm by translating the fixed tests of $B$. Pairing with any domain bra moves $L^\dagger$ onto it, so $w$ has support in $-V$ in Fourier space, by density after testing. In $\langle U(-x)v,w(x)\rangle$ approximate $U(-x)v$ by $\sum_j e^{-ip_j\cdot x}P(K_j)v$ for partitions of $K$ with shrinking mesh and $p_j\in K_j$. Conjugate linearity in the first slot gives support in $K-V$ for each sum. The bound $\|v\|$ in that slot gives convergence against Schwartz tests. Remove the smoothing in distributions. This proves (7) since $K-V$ is closed. No unbounded field acts on the spectrally projected bra.

**Analytic input.** The [asymmetric hole lemma](../proofs/stress.md#the-asymmetric-hole-lemma) applies componentwise. Only a neighborhood of zero in which $\widehat F_i=0$ is needed. Here is the finite-arc check of that step. Split $F_i$ in time by a smooth step into distributions supported in displaced future and past cones. Their Fourier–Laplace transforms are holomorphic on opposite timelike tubes, with tempered boundary values by exponential damping on those supports. The boundary difference vanishes by (7) on the region
\[
 P_*^0+\epsilon-\sqrt{\epsilon^2+|\mathbf k-\mathbf P_*|^2}<w<m,
 \qquad 0<\epsilon<m/2-P_*^0.
\]
Its graphs are spacelike and it contains the timelike double cone of each timelike-ordered pair in it. [Browder, Theorem 1](https://doi.org/10.4153/CJM-1963-015-4) glues the tubes there. Choose $P_*^0+\epsilon<c<m/2$, $|w|<\min(c,m-2c)$ and a spatial unit $n\perp(\mathbf k-\mathbf P_*)$. In the embedding $q\mapsto(q^2,q)$ the hyperbola
\[
 q_\pm(u)=\big(c\pm\sqrt{(c-w)^2+u^2},\ \mathbf k+u n\big)
\]
is a plane section since the square of its displacement from $(c,\mathbf k)$ is constant. The upper vertex has time $2c-w\in(c,m)$. Both ends of the lower branch at sufficiently large finite $\pm u$ are in the coincidence region since $c>P_*^0+\epsilon$. [Bros, Messiah and Stora, Theorem IV, pp. 646–647](https://doi.org/10.1063/1.1703750) continues through the intervening lower arc, including $(w,\mathbf k)$. Agreement with both original tubes propagates from an endpoint through overlapping balls centered along the real arc, since consecutive overlaps meet both tubes. This argument uses the analytic completion theorem, with no requirement of support in an undisplaced position cone. See also the [earlier finite-arc argument](stress-channel-independent.md) and [alternative direct estimate](stress-integrated.md).

**First moment.** Take $f_R(u)=R^{-1}f(u/R)$ with $f$ real smooth of integral one supported in $(-1,1)$, and $c_R(\mathbf x)=c(\mathbf x/R)$ with $c$ a compact smooth cutoff equal to one on $|\mathbf x|\le3$. For every sufficiently large $R$,
\[
 \begin{aligned}
 \sum_i\langle F_i,x_i f_R c_R\rangle
 &= -\sum_{ij}\langle v,[A_{ij}\big(f_R\otimes(\delta_{ij}c_R+x_i\partial_j c_R)\big),B]\Omega\rangle\\
 &= -2\langle v,[T_{00}(f_R c_R),B]\Omega\rangle
 = -2\langle v,H B\Omega\rangle .
 \end{aligned}\tag{8}
\]
Here $x_i$ is the ordinary Euclidean spatial coordinate. The differentiated cutoff is spacelike to every test of $B$ throughout the support of $f_R$, so that term vanishes **exactly**. The last equality is the time-translation instance of `implements`, taking the Lorentz path constant, a common ball of radius $2R$ and the union of the word supports. The label derivative vanishes by grade injectivity. The test derivative $-\partial_0$ implements the translation derivative on every letter by coverage. The product rule on the invariant domain and norm differentiability of the translated word by joint continuity give $B\Omega\in\operatorname{Dom}H$ and the indicated sign. Centering has no effect.

The left side tends to zero. Each Fourier test is $R^4$ times a fixed Schwartz function evaluated at the scaled four-momentum, up to the dual sign. Multiplying by a smooth cutoff zero near zero and one outside the hole leaves the pairing unchanged and tends to zero in every Schwartz seminorm. This takes a scalar limit only. In particular (8) makes no assertion about the norm of a charge applied to the vacuum.

Now $v\in\operatorname{Dom}H$ by compact support, and $Hv$ is perpendicular to the dense span of all $B\Omega$ by (8), cyclicity and compact-test approximation. Thus $Hv=0$. For each $p\in V$ of energy strictly between zero and $m/2$, take $P_*=p+\delta e_0$ with $P_*^0<m/2$. A small closed ball about $p$ intersected with $V$ lies in $P_*-V$ and stays at positive energy. Its projection therefore vanishes. A countable cover gives
\[
                  \boxed{P_H((0,m/2))=0.}
\]
This includes moving and null momenta, with no prior assumption that the low-energy spectrum has a rest frame.

## Phase transfer and order of limits

For the full November hierarchy the same implication holds from a threshold in the **unselected continuum mixture** to every phase. In fact (3) admits a bound using shear point data alone,
\[
 \int e^{-t\sqrt{s}/2}\,d\rho_\chi(s)\le C t^6 G_\chi(t/4,0).
\]
To see it, integrate (2) at time $t/4$ over the positive-volume patch $1\le t|\mathbf k|\le2$, $t|k_1|,t|k_2|\ge1/2$, including the inverse Fourier factor. The polynomial part dominates $k_1^2k_2^2\,d\rho_\chi\ge (16t^4)^{-1}d\rho_\chi$. The exponential divided by $2E_s$ is at least $ct e^{-t\sqrt{s}/2}$ there since $tE_s\le t\sqrt s+2$, and the patch volume scales as $t^{-3}$. At fixed $t>0$ compactness and pointwise phase continuity bound the right side uniformly over characters.

At fixed $t$, $|G_\chi(t,\mathbf x)|\le G_\chi(t,0)$ by the positive momentum measure. Thus on compact spatial domains dominated convergence gives phase continuity of the integral. Equation (3) gives uniform tails. Fubini and the mixture identity give $S(t)=\int S_\chi(t)d\nu(\chi)$, with $S_\chi(t)$ continuous in $\chi$. Tilt the positive measures in (4) by $e^{-t_0 E}$ for fixed $t_0>0$ and push them forward by $y=e^{-E}$. Their masses are uniformly bounded, and all polynomial moments are continuous in phase by the values $S_\chi(t_0+n)$. Uniform polynomial approximation on $[0,1]$ gives the same for every continuous test and identifies the tilted mixture. If it has a hole, every nonnegative continuous test supported inside $(e^{-m},1)$ has zero average and hence zero integral in each phase by full support. Exhaust the interval and apply the proof phase by phase.

For Wilson data use the actual reflected shear token and its adjoint, with fixed normalization. First take the mesh limit at fixed period and then the chosen period refinement for **each fixed separated configuration**. Form the continuum spatial integral afterwards, for instance by compact Riemann sums then $R\to\infty$ at fixed $t>0$. Only then test the large-time rate. No exchange with a finite-torus sum or diagonal limit is justified here. The resulting physical lower bound in ordinary units is $m/(2\ell_0)$.

## Further falsification checks and scope of sharpness

- **Improvements.** A scalar improvement $(\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)L$ is invisible in (4) and annihilated identically by (5). Its charge terms for a Poincaré Killing velocity $X$ are $X^0\nabla^2L+\sum_i X^i\partial_i\partial_0L$. Spatial integration by parts gives zero in the cutoff commutator since $\nabla^2 X^0=\sum_i\partial_i X^i=0$ and derivatives on the cutoff are spacelike to the word. For example $L=\lambda\phi$ in a massive free scalar theory introduces one-particle weight into local $T_{00}$ at mass $M$ for $\lambda\ne0$, while the shear threshold stays $2M$. This refutes the stronger intermediate claim about local $T_{00}$. For a massless free scalar it permits null weight, still invisible at zero spatial momentum. More general tensor improvements may change the spin-two measure. The proof applies afresh to any resulting stress satisfying the stated hypotheses. It does not assume invariance of that measure under arbitrary changes. For the charge-preserving improvement issue see [Callan, Coleman and Jackiw (1970)](https://doi.org/10.1016/0003-4916(70)90394-5).
- **Sharpness.** Take the full real Klein–Gordon field algebra in four dimensions, mass $M>0$, with the normally ordered canonical stress $T_{\mu\nu}=\mathopen{:}\partial_\mu\phi\,\partial_\nu\phi-\tfrac12\eta_{\mu\nu}((\partial\phi)^2-M^2\phi^2)\mathclose{:}$. Translation and Lorentz charges act locally here. In the commutator with a smeared free field the canonical commutation relations reduce the stress insertion to a linear field times derivatives of the causal Klein–Gordon kernel. The spatial integral of this commutator for any Killing velocity is independent of the integration time by conservation, symmetry and causal support. On the time slice through the field insertion the equal-time canonical relations give $i[Q_X,\phi(y)]=X^\mu(y)\partial_\mu\phi(y)$ as distributions. One can use this identity on each leg of a point-split Wick product and take the Wick limit since the vacuum subtraction is Poincaré invariant. This gives the tensor transformation of stress as well. Smearing time by any admissible normalized $f$ and cutting off outside the causal region leaves these identities unchanged. All these statements concern vacuum words on the common Wick field domain.

  The physical edge is $M$ by the one-particle field. Shear creates only pairs. At zero total momentum its creation amplitude is proportional to $2p_1p_2$ for momenta $\mathbf p,-\mathbf p$, up to a nonvanishing normalization. Equivalently (4) is proportional to $\int d^3\mathbf p\,p_1^2p_2^2 E_{\mathbf p}^{-2}e^{-2tE_{\mathbf p}}$, $E_{\mathbf p}=\sqrt{M^2+|\mathbf p|^2}$. Every positive interval immediately above $2M$ has positive weight, despite the zero at the endpoint. This saturates the factor for the abstract covered Wightman and Ward assumptions. The same integral for $M=0$ has no positive threshold. Neither example is offered as a pure Yang–Mills hierarchy.
- **Spectators and nonvacuity.** A massive factor's stress in a product with a gapless spectator would pass the shear test but fail the implementation law on the spectator. With the true sum stress the two vacuum excitations lie in orthogonal summands. Complete coverage and the common Ward law are essential. If $S$ vanishes identically, applying the result at all $m$ and using vacuum uniqueness forces a one-dimensional theory. In a nontrivial phase the shear edge $m_{\rm sh}$ is therefore finite. A physical hole of width $d$ excludes $b((0,d^2))$ since each such mass shell has an open spatial region with $E_s<d$ and positive shear density there. Thus $\Delta\le m_{\rm sh}\le2\Delta$ for the physical edge $\Delta$, including the gapless case. For the separate November nontriviality argument see [the unit and trace test](../proofs/window.md#2-why-the-point-words-see-the-physical-space).

The timelike tensor decomposition and analytic continuation theorems cited above are prior inputs. The local combination (5), its use in (8) and the zero-momentum and phase estimates are arguments supplied here. I make no claim of priority. Establishing a positive threshold in (4) along the actual Yang–Mills trajectory remains open.
