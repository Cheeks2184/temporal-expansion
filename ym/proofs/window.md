# A bounded-time criterion for a gap in Wilson vacuum sectors

**Status.** Conditional analytic reduction. No infrared inequality for Yang–Mills is assumed to have been proved. The input is an inhabited instance of the public November structures, or the explicitly listed analytic hypotheses below. The application to the Millennium Problem separately requires the Yang–Mills identification. See [sources](../sources/frontier.md) and the [ledger](../LEDGER.md).

## 1. Regulated question and units

Fix a compact gauge group in a faithful unitary representation of dimension $d$ with nonabelian simple real Lie algebra. Choose one Wilson construction, one strictly increasing period sequence and one refinement supplied by [Construction.Realizes](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Existence.lean). Write $p_j$ for the resulting period indices. All observables, tests and phase statements below use these **same witnesses**.

Fix the unit of length $\ell_0>0$ at the reference cutoff, independently of any spectral measurement. Coordinates in the formulas are in this unit, $\hbar=c=1$. With $D_N$ the integer denominator and $P_p$ the period, the mesh is $a_N=\ell_0/D_N$, $D_0=1$, the physical side is $L_p=\ell_0 P_p$, and each direction has $P_pD_N$ sites. Both integer sequences diverge. The Euclidean probability density against product normalized Haar measure is proportional to
\[
 \exp\{-\beta_{Np}\sum_\square(1-d^{-1}\operatorname{Re}\operatorname{Tr}U_\square)\}.
\]
The positive reference inverse coupling is fixed for all $p$ at $N=0$. The trajectory bounds $\beta_{Np}$ between one half and twice $\beta_0+2b_W\log D_N$ and has $\beta_{Np}/\log D_N\to 2b_W>0$ uniformly in $p$. The normalization of $b_W$ is [wilsonOneLoop](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/LatticeFields.lean#L11-L19). No identification of a physical $\Lambda$ from that leading slope alone is used.

A word $W$ consists of a finite list of microscopic tokens $v_i$ and spacetime points $(t_i,x_i)$ with $0<t_1<\dots<t_n<b$ for a fixed $b>0$, $x_i\in\mathbb R^3$ arbitrary. Include the vacuum. Every token denotes the **actual** $N,p$-dependent gauge-invariant local insertion $I_{Np}(v,y,U)$, including normalization, operator mixing and additive counterterms. It has a finite stencil for each fixed token. There is no assumption of a common multiplicative $Z$ or uniform bare norm. Let $\theta W$ reverse order, reflect time and apply `starToken`. Define
\[
 C_{Np,W}(s)=\mathbb E_{\beta_{Np}}\prod_{(z,v)\in(\theta W,\,W+s e_t)}
      I_{Np}(v,[D_N z],U),\qquad s\ge0 ,
\]
where the product runs over the concatenated list, and brackets round each coordinate to a nearest node modulo the period. This is `finiteMoment`. For each fixed finite test take $p$ large enough that all points lie inside the open centered period and then $N$ large enough to resolve them and the stencils. No diagonal limits are needed. Convergence in [FixedPointReturns.fixedPeriod](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/FiniteVolume.lean#L33-L43) on singletons and then `ContinuumLimit.pointwise` gives
\[
 C_W(s)=\lim_{j\to\infty}\lim_{N\to\infty} C_{N p_j,W}(s)
        =\int_X C_{\chi,W}(s)\,d\nu(\chi).
\]
Here $X$ is compact metric, $\nu$ has full support and is a probability, and each phase value is continuous in $\chi$ at fixed $W,s$. These are [Hierarchy.Reconstructed](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L144) properties. No volume-independent lower bound on the first finite-volume excitation is required.

Fix $\tau>0$, $q\in(0,1)$ and a countable set $D\subset(0,b)$ with an accumulation point in $(0,b)$. For each word and every finite list $h_i\in D$, $c_i\in\mathbb C$, define a real score
\[
 A(C)=\operatorname{Re}\sum_{i,j}\bar c_i c_j
  \{qC_W(h_i+h_j)-(1+q)C_W(h_i+h_j+\tau)+C_W(h_i+h_j+2\tau)\}.
 \tag{1}
\]
The family includes **all** lengths and labels. The following is the sought regulated inequality for the all-phase version, one fixed finite test at a time,
\[
 \liminf_{j\to\infty}\liminf_{N\to\infty} A(C_{N p_j})\ \ge 0 . \tag{2}
\]
Equivalently, for each test and $\epsilon>0$ all sufficiently large $j$ admit an $N_0(j,\epsilon,\mathrm{test})$ above which the score is at least $-\epsilon$. The error need not be uniform in matrix size or words. The common $q,\tau$ cannot depend on them. For dimensional fields evaluate each score in fixed $\ell_0$ units. The conclusion concerns $\Delta_{\rm phys}=(-\log q)/(\tau\ell_0)$. Its numerical value in other units would require a scale setting. Rescaling units after seeing cutoff-dependent gaps would not give (2).

**Theorem 1.** For the given witnesses, (2) is equivalent to the absence of spectrum in $(0,\Delta_{\rm phys})$ in **every** component physical Hamiltonian. All insertions in (2) have time coordinates between $-b$ and $3b+2\tau$. Arbitrarily fine resolution and unbounded word and matrix sizes are allowed.

**Theorem 2.** For existence in **at least one** component it is necessary and sufficient that for every finite sum $B$ of scores (1) with nonnegative real coefficients,
\[
                     \max_{\chi\in X} B(C_\chi)\ge0 . \tag{3}
\]
This looks weaker than requiring one simultaneous witness. Section 4 proves equivalence and gives a test using only unselected Wilson words with a further separation limit. A phase obtained this way may differ from the formally designated phase. Any additional identification theorem needed for that phase must be checked separately.

## 2. Why the point words see the physical space

We spell out this step because cyclicity of smeared Minkowski fields alone does not identify a separated Euclidean moment with a vector. Use the following public hypotheses in each phase, with the inner product linear in its second entry.

* [W0–W2 and translation compatibility](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L213-L267) give a joint PVM supported in the forward cone, translations $U(t)=e^{itH}$ (dimensionless generator), an invariant unit vacuum, cyclic common domain, adjoint relation and covariance. The characteristic function on diagonals determines all matrix coefficients by polarization. Since zero energy in the cone forces zero momentum, $P_{\{0\}}$ is the vacuum projection.
* [PhaseSource](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L92-L153) gives translation-invariant labels, common adjoints, an ordered complex-time wave $F$, continuous also in the real spatial points and holomorphic in times with strictly increasing imaginary parts. On each fixed ordered imaginary slice it is bounded, locally uniformly in those heights, by the stated inverse power of minimum separation. Its Schwartz distributional boundary is the Wightman functional on tensor tests. At purely imaginary times it equals the indicated phase table. [AdjointOn](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/LatticeFields.lean#L74-L87) and reconstruction ensure the adjoint correspondence and label coverage.

**Lemma.** There exist vectors $v_{\chi,W}$ with
\[
 C_{\chi,W}(s)=\langle v_{\chi,W},e^{-sH_\chi}v_{\chi,W}\rangle
 =\int_{[0,\infty)} e^{-sE}\,d\mu_{\chi,W}(E) . \tag{4}
\]
Their linear span for the indicated $b$ is dense. The measures are positive and finite.

**Proof.** Suppress the phase. Use $\hat f(p)=\int e^{-ipt}f(t)\,dt$ in each real time. Take tensor Schwartz tests with smooth compact time-frequency support, leaving spatial variables Schwartz. For any strictly ordered height vector $\eta$, the distribution obtained by pairing the wave at imaginary heights $\eta$ with $f$ equals its boundary distribution on $f_\eta$, where
\[
                 \widehat{f_\eta}(p,x)=e^{\eta\cdot p}\widehat f(p,x).
\]
Indeed along $r\eta$, differentiate the integral with test $f_{(1-r)\eta}$ for $0<r\le1$. Holomorphy gives $i\eta\cdot\partial_t F$, integration by parts cancels the test derivative, and the slice bounds on small complex polydiscs justify differentiation. At $r\downarrow0$ the tests converge in Schwartz space. Uniform boundedness for the convergent family of continuous slice functionals on that Fréchet space justifies using a varying test. This fixes the sign without assuming a pointwise real-time boundary value.

For positive ordered heights use the ordinary smeared word vector with tests $f_\eta$. Its pairing with another such vector is the wave integral with the two **unmodified** tests, conjugated and reversed on the left, and heights $(-\eta_n,\dots,-\eta_1,\eta'_1,\dots,\eta'_m)$. This follows from the previous identity for the joined tensor, the adjoint rule, and $\overline{f_\eta}=(\bar f)_{-\eta}$. A vacuum factor is allowed. No product of operator-valued distributions at coincident times is taken.

Center normalized Schwartz approximate identities with compact time-frequency support at each real spacetime argument, then shrink their widths. The joint inner products converge by boundedness and continuity on that fixed slice, also for two independent widths. Expanding the squared difference proves the vectors are Cauchy. Denote the limits by $V(z,x)$ with $0<\operatorname{Im} z_1<\dots<\operatorname{Im} z_n$. Their pairings are the wave evaluated at reversed conjugated times on the left and the original complex times on the right. Pairings give joint continuity in norm, bounded norms on each fixed-height slice and locally bounded norms as heights vary. Translation covariance of the approximants yields $V(z+t\mathbf 1,x)=U(t)V(z,x)$ for real $t$.

For $v=V(i\eta,x)$, the function $w\mapsto\langle v,V(i\eta+w\mathbf1,x)\rangle$ is holomorphic for $\operatorname{Im} w>-\eta_1$. Its real values of the argument give the characteristic function of the positive energy measure of $v$. That measure gives a holomorphic extension to the upper half-plane continuous up to the boundary. Their difference there is zero by Schwarz reflection across the real axis and the identity theorem. Evaluation at $w=is$ gives (4).

Finally, for a vector orthogonal to all the indicated point words, pairing with $V(z,x)$ is holomorphic for ordered positive heights. This holds first for linear combinations of arbitrary complex-time point vectors by the wave formula, then for their closed span by local boundedness, and trivially on the orthogonal complement. Vanishing for purely imaginary heights in the open ordered box implies vanishing throughout the connected tube by the identity theorem, applied successively in small polydiscs. Integrating $V(t+i\eta,x)$ against a tensor test $f$ recovers the smeared vector with $f_\eta$. Both norms squared and the cross pairing equal the same absolutely convergent double wave integral, by the approximate-identity argument. The multiplier is invertible on compact time-frequency supports. Arbitrary Schwartz tests can be approximated there by expanding smooth Fourier cutoffs. For a fixed-length tensor word this convergence holds in vector norm by the adjoint formula and continuity of the boundary functional on the joined tensor. Thus the original vector is orthogonal to a cyclic set and is zero. $\square$

**Finite upper edge.** Even if a new phase is chosen, its entire space cannot consist of vacuum multiples. In the designated phase the unit label and centered stress trace label are independent. Centering would force any proportionality constant to be zero, whereas a zero label would contradict the positive rescaled short-distance limit in [TraceTest](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L177-L202) by multilinearity of the ordered wave. Labels are common. In a one-dimensional phase every smeared field is scalar and translation invariant. A translation-invariant tempered distribution is a constant multiple of integration (all first derivatives vanish), so faithfulness would inject that label space linearly into $\mathbb C$, impossible. Each phase has a nonzero orthogonal complement to its vacuum. A nonzero vector there has positive spectral mass in some $(0,n]$ by countable exhaustion. This ensures finiteness of the positive lower edge, with no claimed uniform upper bound over groups.

## 3. Proof of Theorem 1

Push (4) forward by $x=e^{-\tau E}$ to a finite measure $\lambda_{\chi,W}$ on $[0,1]$, with no atom at 0. Its total mass $C_{\chi,W}(0)$ is bounded uniformly in $\chi$ for each fixed word. For every continuous function $f$ on this interval, $\chi\mapsto\int f\,d\lambda_{\chi,W}$ is continuous. Indeed this holds for every monomial by (4) and the continuity of the separated phase correlations, hence by uniform polynomial approximation. Define
\[
 d_q(x)=(1-x)(q-x),\qquad
 p(x)=\sum_j c_j x^{h_j/\tau}.
\]
Equation (1) on a phase is $\int d_q |p|^2\,d\lambda_{\chi,W}$, already real. The vacuum and every other exact constant cancel. In particular averaging the scores cannot introduce a variance of phase means.

The span of these fractional powers is uniformly dense in the continuous functions on $[0,1]$ vanishing at 0. Otherwise Hahn–Banach and Riesz representation give a finite complex measure annihilating the powers but nonzero on such a function. Its transform $\int x^z\,d\lambda(x)$, with $0^z=0$, is holomorphic on $\operatorname{Re}z>0$ by boundedness on closed interior strips of $x^{\operatorname{Re}z}|\log x|^m$ for every fixed $m$. The accumulation point forces it to vanish there. In particular the measure annihilates all positive integer powers, whose span is dense in the space by ordinary polynomial approximation and subtraction of the constant term. This is a contradiction. Real coefficients suffice by taking real parts.

Use this density to approximate
\[
 f_q(x)=(x-q)_+,\qquad
 L_W(\chi)=\int (1-x)(x-q)_+^3\,d\lambda_{\chi,W}(x).
\]
The corresponding scores converge **uniformly over phases** to $-L_W$. More precisely the error is at most
\[
 \|d_q\|_\infty\|p-f_q\|_\infty
       (2\|f_q\|_\infty+\|p-f_q\|_\infty)\max_{\chi} C_{\chi,W}(0).
 \tag{5}
\]
The continuous nonnegative function $L_W$ vanishes exactly when the vector measure gives no mass to $(q,1)$. If (2) holds, every averaged score is nonnegative by the ordered limits, so $\int L_W\,d\nu=0$. Full support implies $L_W=0$ everywhere for that word. Apply this argument separately to each word. It requires no uncountable intersection of almost-sure events. The bounded spectral projection of $H_\chi$ onto $(0,-\log q/\tau)$ now kills a total set, hence vanishes. The spectral theorem excludes spectrum throughout that open interval. Conversely, when the gap holds in every phase the multiplier $d_q$ is nonnegative on each spectral support. Integrating proves (2). $\square$

An alternative large-time estimate is
\[
  0\le C_W(s)-C_W(s+\tau)\le K_W e^{-ms},\qquad s\ge s_W,\qquad m>0. \tag{6}
\]
Here $m$ is in reference units and common to the words. For a gap of size at least $m$ one may take $K_W=C_W(0)$ and $s_W=0$. Conversely any positive weight in an interval $[a,d]\subset(0,m)$ gives a lower bound proportional to $(1-e^{-\tau a})e^{-ds}$ in that phase. A nonnegative continuous cutoff there and full support extend the contradiction to the average. A countable exhaustion and the lemma conclude. Even rates along unbounded sequences depending on the word suffice. Polynomial decay cannot be substituted in (6).

## 4. Proof of Theorem 2 and a Wilson-only version

A single gapped phase gives (3) by positivity. Suppose none is gapped at the proposed threshold. By totality the sets $\{\chi:L_W(\chi)>0\}$ form an open cover of the compact phase space. Choose a finite subcover. The sum of its $L_W$ has a strictly positive minimum $\delta$. By (5) choose one finite score per word within $\delta/(2n)$ of $-L_W$ uniformly over the phases, where $n$ is the subcover size. Their sum is everywhere below $-\delta/2$, contradicting (3) (choose errors strictly below their budgets). This also shows unit coefficients in (3) suffice. No maximizing phase is required to be shared by different finite tests. $\square$

The following version of (3) uses only ordinary moments of the Wilson limit. For every such $B$ and every rational $\epsilon>0$, require that **some real polynomial** $P$ satisfy
\[
              \int_X (B+\epsilon)\,P(B)^2\,d\nu>0 . \tag{7}
\]
Rational coefficients suffice. If $\max B\ge0$, a continuous cutoff on its compact range supported where $B>-\epsilon/2$ and nonzero near the maximum gives a strict positive integral by full support. Polynomial approximation preserves it. If $\max B<0$ use $0<\epsilon<-\max B$. This proves equivalence, including the case of equality.

Expand the integrand as a finite linear combination of monomials in separated phase signatures and their conjugates. Each factor is a **whole word**, for example the entire reflected pair at one separation. [ObservablePhases.Law.trains](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Phases.lean#L26-L49) gives each integrated monomial as the limit of the unselected moment of a concatenation, using the reflected word for a conjugate and translating cluster $j$ by $jR$ in Euclidean time. In order, first send $N\to\infty$, then $p_j\to\infty$ along the fixed refinement, then integer $R\to\infty$. Each finite train is separated for all sufficiently large $R$. The further limit costs arbitrarily long total time extent. Only the internal score itself has bounded extent. The construction involves neither direct access to a pure phase nor a uniform cluster rate.

If one needs the specifically designated phase, (2) suffices. Criterion (7) cannot by itself guarantee a gap in that designated phase. Conversely (2) may fail in a theory admitting a suitable individual phase. For example a two-point phase law with one massive and one gapless component has just this distinction.

## 5. Scope and prior art

The localizing-matrix idea has substantial precedents. See [Lasserre on moment support](https://arxiv.org/abs/1011.0138), [Jorgensen, Neeb and Ólafsson on interval positivity and Widder's theorem](https://arxiv.org/abs/1608.04010), [Lawrence on spectral duality](https://arxiv.org/abs/2408.11766) and [the Euclidean correlator bootstrap](https://arxiv.org/abs/2511.08560). The project-specific deductions are the use of separated token words, vacuum cancellation in a mixed Wilson limit, bounded-time tests on an accumulating set, and one-phase selection via whole-word trains. No priority is claimed for the underlying moment problem or the spectral theorem.

Ordinary reflection positivity controls the same forms **without** $d_q$. In (1) that would only give positivity of $|p|^2$, with no discrimination of $(q,1)$. A finite numerical matrix can refute a proposed bound if errors are certified, but passing a finite list does not prove this theorem's hypothesis. The missing task is a dynamical estimate valid for arbitrarily ill-conditioned filters or a different argument controlling the same infrared leakage. Neither (2) nor (7) is presented as established Yang–Mills dynamics.
