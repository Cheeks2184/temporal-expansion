# Which Euclidean probes can certify the physical gap?

Independent spectral review for the Yang–Mills program, 2026-12-16. Base revision `00e792df382d2dbcfa362eac658545527be824d6`. Assignment performed by GPT-6.3 Astra at high effort. This is a mathematical reduction conditional on construction, with its own prior-art check. It has not received a second review.

**Verdict.** A positive, observable-dependent decay exponent suffices on a nonmeagre part of a complete local source space, or even on uncountably many members of a specially constructed analytic curve. Density of a polynomial domain alone is insufficient. For scaling limits, §3 gives an exact test with just one large separation per chosen cutoff. The successful source values can change completely at every step and occupy a shrinking fraction of an interval. No lower bound on the regulated gaps is needed. The missing Yang–Mills input is a long-distance estimate for these sources at a fixed positive rate in physical units. None of the arguments supplies that estimate or constructs the theory.

## 1. Physical target and baseline

Assume a nontrivial positive-metric Wightman vacuum representation of the physical observable fields in four dimensions, with separable Hilbert space, forward-cone translation spectrum and a unique translation-invariant vacuum vector up to phase. Write \(H=P^0\), \(Q=1-|\Omega\rangle\langle\Omega|\), \(K=Q\mathcal H\) and
\[
 m=\inf\sigma(H|_K),\qquad P_b=\mathbf 1_{[0,b)}(H|_K).
\]
The cone condition identifies zero energy with translation invariance. Thus \(m>0\) is precisely the physical gap in the [Jaffe–Witten problem, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6). Lorentz invariance of the joint spectrum allows a timelike momentum to be boosted to rest and a nonzero null momentum to arbitrarily small energy. Consequently this tests the invariant mass threshold as well. It requires neither a lowest isolated particle nor a pole. All rates below use \(\hbar=c=1\) and physical time. A gauge-fixed indefinite inner product, an algorithm's relaxation time or the spectrum of a spatial screening operator alone does not give this test.

For a finite-norm centered vector \(v\in K\), use the reflected diagonal
\[
 C_v(t)=\langle v,e^{-tH}v\rangle=\int e^{-tE}\,d\mu_v(E),\qquad
 h(v)=\lim_{t\to\infty}-t^{-1}\log C_v(t)=\inf\operatorname{supp}\mu_v .
\]
Set \(h(0)=+\infty\). For nonzero \(v\), sandwich \(C_v(t)\) between \(e^{-bt}\|P_bv\|^2\) for any \(b>h(v)\) and \(e^{-h(v)t}\|v\|^2\). This is the spectral theorem, explicitly [Keller, Lenz, Vogt and Wojciechowski, Thm. 1.1(b)](https://arxiv.org/pdf/1101.0373#page=3). No positivity-improving assumption is needed. Exponential smallness even along a vector-dependent unbounded time sequence forces the corresponding support bound. Signed cross-correlations do not have this property. For a local polynomial \(A\), take \(v=QA\Omega\) on the Wightman domain, or a correctly reflected, vacuum-subtracted Osterwalder–Schrader block. Contact terms at coincident unsmeared points are outside the argument.

The only completeness input needed below is that the probes detect every nonzero \(P_b\). Dense linear span in \(K\) suffices. By [Reeh–Schlieder, reviewed by Witten, §§2.1–2.2](https://arxiv.org/pdf/1803.04993), one bounded open double cone suffices *when using the complete generating family and its smeared products*. A chosen collection of loops or flowed fields needs its own density or detection argument. A fixed time buffer \(e^{-sH}\), \(s>0\), preserves density of the span by injectivity and self-adjointness. In a larger direct sum of superselection sectors the vacuum test certifies only the cyclic vacuum sector.

## 2. Removing a common rate after reconstruction

**Baire criterion.** Let \(X\) be a Banach or Fréchet space and \(J:X\to K\) continuous linear with dense range. If \(h(Jx)>0\) on a nonmeagre subset of \(X\), then \(m>0\). Indeed the success set is
\[
 \bigcup_{n\ge1}\ker(P_{1/n}J)
\]
in fixed energy units. A proper closed linear subspace is nowhere dense. One kernel must be all of \(X\), whence \(P_{1/n}=0\). Conversely a gap works everywhere. One may take a bounded local von Neumann algebra in operator norm if cyclicity is established, or simply \(X=\ell^1\), \(Jx=\sum_j x_j v_j\) for a total sequence of vectors of norm at most one. Passing from finite sums to this completion is a substantive hypothesis.

**One analytic family.** For the same sequence indexed from zero, define
\[
 V(z)=\sum_{j\ge0}z^j v_j,\qquad |z|<1 .
\]
For each rational \(b>m\), \(P_bV\) is analytic and nonzero as a function, since some coefficient is nonzero. A scalar component already has isolated zeros. Hence **\(h(V(z))=m\) except at a countable set**. In particular positive individual rates on *any uncountable set* of real source values suffice. For a specified lower bound \(d\), infinitely many values with an interior accumulation point and \(h\ge d\) suffice by the identity theorem applied to \(P_dV\). A source drawn from a nonatomic law on the interval sees the edge almost surely, but this does not justify selecting one particular operator by hand. The curve can be a Hilbert-space limit of polynomial vectors. It need not be a single local Wightman field.

Countability is a real boundary for the variable-rate version. In \(K=\ell^2\), take \(He_n=e_n/n\) for \(n\ge1\) and enumerate any distinct dense \(z_i\in[-1/2,1/2]\). The analytic vector
\[
 W(z)=\sum_{n\ge1}4^{-n}\prod_{i<n}(z-z_i)e_n
\]
has bounded Taylor coefficients (uniformly bounded on the closed unit disk), and their span is dense. Indeed \(W(z_k)\) is supported on the first \(k\) coordinates with nonzero last coordinate, so these evaluations span all finite sequences and belong to the closed coefficient span. Yet \(h(W(z_k))=1/k\) for every \(k\), while \(m=0\). This is a spectral counterexample, with no claim of relativistic locality.

## 3. A moving set of successful sources in a scaling limit

The following variant is useful when a lattice estimate is available only on a diagonal of growing physical distances. Its quantifiers are important.

Let \(k\) index regulators tending to a **specified** continuum limit. In possibly different Hilbert spaces let \(H_k\ge0\) be self-adjoint physical transfer generators and \(v_{k,j}\) centered vectors of norm at most one. Take the limiting \(v_j\in K\) of norm at most one as in §2. Require only, for each fixed \(j\) and fixed \(s>0\),
\[
 C_{k,j}(s)=\langle v_{k,j},e^{-sH_k}v_{k,j}\rangle
 \longrightarrow C_{v_j}(s),
 \qquad \overline{\operatorname{span}}\{v_j\}=K . \tag{1}
\]
An unbounded discrete set of fixed \(s\)'s suffices. Norm control can be obtained by division by \(1+\|v_{k,j}\|\) if the unnormalized norms converge to finite limits and the rescaled limits remain total. Uniform boundedness after rescaling alone does not establish (1). For a positive contractive transfer matrix with time step \(a_k\), use \(H_k=-a_k^{-1}\log T_k\) on the complement of its kernel, projecting away that kernel at positive times. Rounding each fixed \(s\) to a lattice separation tending to \(s\) gives the same argument. Use the vacuum transfer expectation, or control the finite temporal extent and its wraparound errors explicitly.

Fix \(I=[-r,r]\), \(0<r<1\). At a chosen cutoff let \(N_k\to\infty\) be any finite truncation schedule and set
\[
 V_k(x)=\sum_{j=0}^{N_k} x^j v_{k,j},\qquad
 D_k(x,t)=\|e^{-tH_k/2}V_k(x)\|^2 .
\]
No mixed matrix-element convergence is assumed. This is a **coherent** sum before taking the reflected norm.

**Claim.** For \(d>0\), \(m\ge d\) if and only if along some subsequence there exist physical times \(t_k\to\infty\), a common error \(u_k=o(t_k)\) and measurable sets \(S_k\subset I\) such that
\[
 \log(|I|/|S_k|)=o(t_k),\qquad
 D_k(x,t_k)\le \exp(-d t_k+u_k)\quad (x\in S_k). \tag{2}
\]
Equivalently one can replace the measure condition by finite sets of successful values with cardinality tending to infinity and minimum pairwise distance \(\eta_k\) satisfying \(\log^+(1/\eta_k)=o(t_k)\). Neither condition requires a fixed successful value. The implication from (2) works on **any** such diagonal. The reverse implication guarantees a possibly slow diagonal, with success on all of \(I\).

**Proof of sufficiency.** Fix \(0<b<d\) and write \(R_k=\mathbf1_{[0,b)}(H_k)\). On the successful set,
\[
 \|R_k V_k(x)\|\le \exp(-(d-b)t_k/2+u_k/2).
\]
Suppose \(\|R_kv_{k,j}\|\ge c>0\) for a fixed \(j\) along a further subsequence. Pair \(R_kV_k(z)\) with the normalized \(R_kv_{k,j}\), taking the scalar product linear in the polynomial. The scalar polynomials \(f_k\) have coefficients bounded by one and coefficient \(j\) at least \(c\). Diagonal coefficient extraction and geometric domination give locally uniform convergence on the unit disk along a subsequence to a nonzero analytic \(f\).

Choose \(r<R<1\) with no zeros of \(f\) on \(|z|=R\). By Rouché's theorem, eventually \(f_k\) has a fixed finite number \(L\) of zeros \(a_{k,i}\) inside, counted with multiplicity. Divide out \(\prod_{i=1}^L(z-a_{k,i})\). On the circle the modulus of the quotient is bounded below uniformly by \(\min_{|z|=R}|f|/[2(2R)^L]\), and inside by the minimum modulus principle. If \(L=0\) there are no successful points eventually. Otherwise all successful points lie in at most \(L\) disks of radius
\[
 O\big(\exp(-(d-b)t_k/(2L)+u_k/(2L))\big).
\]
Their real sections have exponentially small total length and contain at most \(L\) points at the prescribed subexponential separation. Both alternatives contradict (2). Thus \(\|R_kv_{k,j}\|\to0\) for each fixed \(j\). Now
\[
 C_{k,j}(s)\le \|R_kv_{k,j}\|^2+e^{-bs}.
\]
Taking the fixed-time limit and then the spectral edge gives \(h(v_j)\ge b\). Totality and \(b\uparrow d\) prove the result. This direction never exchanges the cutoff and long-time limits.

**Proof of necessity.** If \(m\ge d\), at a fixed large time \(s\) every limiting diagonal is at most \(e^{-ds}\). Choose a finite \(J(s)\) with \(r^{J(s)+1}\le e^{-ds/2}\). By (1), take the cutoff sufficiently far along that \(N_k\ge J(s)\) and all diagonals through \(J(s)\) at this time are at most \(2e^{-ds}\). The triangle inequality for the propagated vectors, with the rest bounded by a geometric tail, gives
\[
 \sup_{x\in I} D_k(x,s)\le
 \left(\frac{\sqrt2+1}{1-r}\right)^2 e^{-ds}.
\]
Repeat for growing \(s\) and successively finer cutoffs. A grid of order \(1+s\) equally spaced values suffices for the finite-set version. The harmless time-rounding error can be absorbed in \(u_k\). This proves necessity without a convergence rate.

**One random source at each cutoff.** A consequence avoids even a common rate in the hypothesis. Fix any diagonal with \(t_k/\log(k+1)\to\infty\) in fixed units, and let each \(X_k\) be uniform on \(I\), with arbitrary dependence across cutoffs. Then
\[
 \limsup_k -t_k^{-1}\log D_k(X_k,t_k)\le m\quad\text{almost surely}.
\]
Indeed for any rational \(d>m\) the probability of \(D_k(X_k,t_k)\le e^{-dt_k}\) is eventually at most \(e^{-c_dt_k}\) for some \(c_d>0\). Otherwise a subsequence with subexponential probability would satisfy (2). Sum the bounds and apply the first Borel–Cantelli lemma, then take the countable intersection. In particular, a strictly positive limsup on a positive-probability event certifies a gap, even if the observed exponent depends on the draw. The same uniform random value can be reused throughout. Conversely when \(m>0\), the necessity construction with \(d=m\) can take the selected times growing at least linearly in the subsequence index, so the exponent converges to \(m\) almost surely on that diagonal. This is a statement about a probability law or almost every infinite sequence, without a finite-sample confidence guarantee.

**Sharpness and use.** In a two-direction spectral example let the unit vector \(v_0\) have energy \(d\) and \(v_1\) be a unit vector with spectral edge zero, orthogonal in a separate summand. Then \(D(x,t)\le e^{-dt}+x^2\) for this pencil. Even a gapless theory passes on \(|x|\le e^{-dt/2}\). One can append a total sequence in the low summand at powers \(j\ge2\), changing only the constant. A single moving source can also give a false certificate. Take \(x_k\to0\) and replace the constant coefficient by \((v_0-\sum_{j=1}^{N_k}x_k^j v_j)/2\), with all other coefficients halved. For \(|x_k|\le1/2\) the norm bounds hold, the fixed coefficients converge to a total family, and at \(x_k\) only \(v_0/2\) survives. This works even for subexponentially small \(x_k\).

The practical target is a positive fraction, or even \(e^{-\sqrt{t_k}}\) of the interval in fixed time units, satisfying a reflected-block upper bound with a physical rate. An alternative is an equally spaced grid spanning the interval with polynomial size and any diverging number of successful points. This is a theorem about exact inequalities. A tiny measured signal, a fit over a finite range or absolute cutoff errors exceeding the required exponential scale cannot certify (2). Comparing several inequivalent scaling limits requires checking each one, or proving uniqueness.

## 4. What the tempting shortcuts miss

1. **Even a finite generating list can miss a massless state in its two-point matrix.** In four-dimensional free-field Fock space let \(\phi\) be a real scalar of mass \(M>0\), \(\chi\) an independent massless real scalar, and use as generating fields \(A=\phi\), \(B={} :\!\phi\chi\!:\). Restrict to the closed vacuum-cyclic space of their polynomials. Both single insertions create at least one massive quantum, so every linear combination of their smearings has edge at least \(M\). But the one-\(\chi\) component of \(A(f)B(g)\Omega\) is
   \[
   \int d^4y\,g(y)\left[\int d^4x\, f(x)\Delta^+_M(x-y)\right]\chi(y)\Omega .
   \]
   Choose nonnegative smooth bumps with mutually spacelike separated supports and nonzero integrals. The massive two-point kernel is strictly positive there (at separation \(\rho=\sqrt{-(x-y)^2}\), it is \(M K_1(M\rho)/(4\pi^2\rho)\)). The effective smearing thus has nonzero Fourier transform at zero and overlaps arbitrarily small positive massless energies. The remaining term has two massive quanta and cannot cancel this weight. The centered polynomial vector itself has edge zero. This is a Wightman counterexample within the generated sector, stronger than adjoining an invisible tensor factor. The construction uses ordinary free Wick products, for which see [Brunetti, Fredenhagen and Köhler](https://arxiv.org/pdf/gr-qc/9510056#page=18). It is not a model of Yang–Mills dynamics.

2. **Every finite polynomial can have its own gap.** Take countably many independent free scalar species with masses \(M/n\), \(n\ge1\), on symmetric Fock space over the direct sum of one-particle spaces. Every finite polynomial using finitely many species, once centered, creates only excitations above the smallest mass it uses. Their linear span is dense, the vacuum is unique, and the full edge is zero. Each finite family of Wightman distributions is just that of ordinary free fields. This counterexample uses an infinite field list and imposes no phase-space or nuclearity bound. It explains exactly why the completeness of the **source topology** in §2 matters. A finite product list giving a positive variational effective mass likewise need not bound the full edge from below.

3. **A collapsing regulated gap can disappear.** In fixed units the diagonal
   \[
   C_k(t)=(1-k^{-1})e^{-Mt}+k^{-1}e^{-t/k}
   \]
   converges for fixed \(t\) to \(e^{-Mt}\), although its regulated edge tends to zero. At \(t_k=k\) the apparent exponent tends to zero, while at \(t_k=\sqrt{\log k}\) it tends to \(M\). This is a positive two-atom spectral example. The limiting cyclic reconstruction of this channel loses the soft atom. If another normalized limiting probe retains it, the totality check must include that probe. Conversely finite truncations of the species example all have gaps and yield a gapless limit. A lattice gap bounded away from zero in lattice units would instead send its physical threshold to infinity as \(a\to0\), suppressing all bounded-norm centered fixed-time diagonals.

4. **No massless pole is too weak.** A finite measure with density \(e^{-1/E}\mathbf1_{(0,1)}(E)\) has no atom at zero and all inverse moments finite, but edge zero. Uniform factorial or root growth requirements must be specified carefully. For a nonzero finite measure the exact inverse-moment criterion is boundedness of \((\int E^{-n}d\mu)^{1/n}\) as \(n\to\infty\), by the \(L^p\)-to-\(L^\infty\) limit. A single channel still needs spectral detection.

## 5. Simpler control and prior-art disposition

If diagonal estimates suffice, the least complicated reference test is the positive sum \(F(t)=\sum_{j\ge0}2^{-j-1}C_{v_j}(t)\). Its exponent is exactly \(m\), since every nonzero low projection contributes and the weights are summable. At the regulators, one upper bound \(\sum_{j\le N_k}2^{-j-1}C_{k,j}(t_k)\le e^{-dt_k+o(t_k)}\) implies \(m\ge d\) by bounding each fixed term and then its low projection as in §3. Necessity on a slow diagonal follows by cutting the weight tail below \(e^{-ds}\). Prefer this control when positivity allows it. The analytic version buys something specifically when only coherent sources can be controlled, possibly on small cutoff-dependent sets where cancellations cannot be excluded term by term.

The source search covered the physical definition and cluster theorem, local cyclicity, semigroup spectral edges, finite-basis lattice extraction, analytic sublevel sets and spectral smearing in the continuum limit. The [Osterwalder–Seiler lattice positivity result](https://doi.org/10.1016/0003-4916(78)90039-8) supplies relevant regulated structure for its actions. It does not provide (1) or (2) on a Yang–Mills scaling trajectory. [Blossier et al.](https://arxiv.org/abs/0902.1265) treat generalized eigenvalue extraction and omitted states. [Hansen, Lupo and Tantalo](https://arxiv.org/abs/1903.06476) address reconstruction with controlled smearing. Neither finite-basis extraction nor a smoothed spectral plot proves a support hole. The analytic ingredient belongs to the classical Remez and sublevel-set literature, including [Brudnyi on analytic functions](https://arxiv.org/abs/math/9908105) and [covering numbers of sublevel sets](https://doi.org/10.1016/j.jat.2009.03.005). The proof here uses just elementary one-variable compactness and zero counting.

**Assessment.** The diagonal spectral theorem, Baire argument, positive mixture and analytic uniqueness are standard or immediate corollaries. The specific combination in §3 of fixed-index diagonal convergence, changing Hilbert spaces, growing finite coherent sources and subexponentially sparse successful values is a proposed reduction. I did not locate this precise formulation in the sources checked. Priority is unestablished. Its significance depends on proving (2) more readily than the positive-sum bound. A productive next test would start from a proposed gauge-invariant block estimate, verify that all fixed smeared products can appear with surviving normalization in (1), then track its source dependence, separation and volume errors against (2). A bound only for one glueball channel, or a decay constant vanishing in physical units, leaves the physical gap open.
