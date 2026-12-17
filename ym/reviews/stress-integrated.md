# Adversarial review of the single stress channel

Reviewed 2026-12-16 at `f6648d85d17f7eb317bbc8504a909f362eed74ad` on `research/yang-mills`. Scope includes [stress](../proofs/stress.md), the [window reduction](../proofs/window.md) and [CausalStrip](../formal/MassGap/CausalStrip.lean). I derived the alternative argument below before consulting the other two stress reviews.

**Disposition.** I find the conditional $m/2$ implication valid in a covered November phase. There is a sign correction in the correspondence, and two hypotheses should be explicit if the proposition is quoted separately. I obtain a stronger support inclusion from the flat energy hypothesis by a different method. None of these arguments establishes the positive stress threshold for Wilson theory. The Lean theorem covers only a geometric inequality.

## Corrections to make

1. **Time-time coefficient.** In [VacuumReconstruction.lean, lines 35–40](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L35-L40) the two axis factors have product $(-i)^2=-1$, while the full coefficient is $-(-i)(-i)=+1$. Replace the last sentence at stress line 25 by “With time last, the continued time-time label is exactly the image of the grade-four Euclidean time-time stress. The leading minus cancels the two Wick factors.” Using the negative of this label reverses (8), though it preserves the two-point threshold.
2. **Domain assumptions.** At stress line 9 explicitly include translation invariance of the common field domain and the formal smeared adjoint identity there, at least for the stress insertion. The argument at line 78 moves the smoothed field onto a dense set of test bras. Joint continuity in the smearing variables alone does not supply such a move. Both assumptions are present in W1–W2. I found no missing axiom in the actual application.
3. **One token across phases.** At line 94 choose a token projecting to the **uncentered** grade-four time-time stress. Subtract the scalar separately within each phase in (11). This avoids requiring simultaneous representation of different centered labels. The spectral projection onto $(0,m)$ and the score difference both kill the zero-energy term. The restricted tests are equivalent to exclusion below $m$ in the stress measure, sufficient for a physical gap of $m/2$, and necessary given a physical gap of $m$. They need not be necessary for a physical gap of $m/2$.

## Independent proof with a flat upper boundary

Here is a configuration-space proof using one-variable maximum principles and a moment argument. It avoids analytic completion in momentum space, the distributional edge-of-the-wedge theorem and any choice of continuation sheet. The first estimate is related to the cluster method of [Fredenhagen, 1985](https://doi.org/10.1007/BF01213409). I give the details for unequal spectral bounds, polynomial growth and a thickened cone.

Use $p\cdot x=p^0t-\mathbf p\cdot\mathbf x$ and Fourier kernel $e^{-ip\cdot x}$. Write $V_D=\{p:p^0\ge\sqrt{D^2+|\mathbf p|^2}\}$ and $V=V_0$. Let $F$ be as in the asymmetric hole lemma, allowing **any** $P_*^0<m$. Put $d=m-P_*^0>0$. Then
\[
 \boxed{\displaystyle
 \operatorname{supp}\widehat F\subset
 (P_*-V_d)\ \cup\ \{p:p^0\ge m\}.} \tag{A}
\]
In particular $2P_*^0-m<p^0<m$ is free of support. No Lorentz transformation of the flat upper boundary will be used.

**Split in frequency and smooth in position.** Write $e^{-iP_*\cdot x}F=A-B$ by a smooth energy partition between 0 and $d$, with $\operatorname{supp}\widehat A\subset -V$ and $\operatorname{supp}\widehat B\subset\{p^0\ge d\}$. If $\widehat A=0$ we are done. Otherwise put
\[
 a=-\sup\{p^0:p\in\operatorname{supp}\widehat A\}\ge0,\qquad
 \alpha=(a+d)/2,\qquad \beta=(d-a)/2 .
\]
For arbitrary $h\in C_c^\infty(\mathbb R^4)$ let $A_h=A*h$ and $B_h=B*h$. They agree when $|\mathbf x|>|t|+R_h$ for a finite $R_h$. The inverse Fourier integral, interpreted by distributional pairing with $\widehat h(p)e^{ip\cdot z}$, gives the following bounds with constants depending on $h$,
\[
\begin{aligned}
 |A_h(z)|&\le C(1+|z|)^N &&(\Im z\in -V),\\
 |A_h(t-i y,\mathbf x)|&\le C(1+|t|+|\mathbf x|+y)^N e^{-ay} &&(y\ge0),\\
 |B_h(t+i y,\mathbf x)|&\le C(1+|t|+|\mathbf x|+y)^N e^{-dy} &&(y\ge0).
\end{aligned}
\]
In the last two lines $t,\mathbf x$ are real. For rigor, insert a smooth cutoff equal to one near the relevant closed spectral support and zero outside its $2\epsilon$ neighborhood, with derivatives of order $j$ bounded by $C_j\epsilon^{-j}$. Convolve an enlarged indicator with a smaller bump. Take $\epsilon=(1+|\Im z|)^{-1}$. The exponential on the enlarged support costs only a constant beyond the displayed bound and the remaining seminorms grow polynomially. Cutoffs agreeing near the support give identical pairings. Locally fixed cutoffs justify holomorphy in the interior and continuity up to real arguments by Schwartz convergence. The $B_h$ extension only needs complex time.

**Decay at spacelike points.** Fix $\mathbf x$ and $0<L<|\mathbf x|-R_h$. Glue $A_h(z,\mathbf x)$ below the real time axis to $B_h(z,\mathbf x)$ above it through $(-L,L)$ by continuity and Morera's theorem. Call this function $J(z)$ on the plane slit along the two exterior rays. With $w=\sqrt{L^2-z^2}$ positive at the origin and $\Re w\ge0$, apply the maximum principle to
\[
                 \frac{J(z)e^{-i\beta z+\alpha w}}{(1+w)^{N+1}} .
\]
Indeed $|J(z)e^{-i\beta z}|$ is bounded by a polynomial times $e^{-\alpha|\Im z|}$. On either lip $\Re w=0$, $|z|\le L+|w|$ and $|1+w|\ge (1+|w|)/\sqrt 2$. At infinity $\Re w=|\Im z|+O_L(1/|z|)$, so the quotient tends to zero for fixed $L,\mathbf x$. At the two slit tips continuity from both sides suffices. The resulting bound for real $|t|<L$ is
\[
 |A_h(t,\mathbf x)|\le C'(1+|\mathbf x|+L)^{2N+1}
               \exp\big(-\alpha\sqrt{L^2-t^2}\big). \tag{B}
\]
The constants here are independent of $L,\mathbf x$. The order of limits matters. The maximum principle first sends the outer circle to infinity at fixed $L,\mathbf x$.

**Pass to imaginary time in any timelike direction.** Fix a future unit timelike vector $u$ and an orthogonal unit spacelike vector $v$. For $r>0$ use
\[
 j_r(\zeta)=A_h\big(r(u\sinh\zeta+v\cosh\zeta)\big),
 \qquad \zeta=\sigma-i\theta,\quad |\sigma|\le S,\quad 0\le\theta\le\pi .
\]
The imaginary part of the argument is $-r\sin\theta(u\cosh\sigma+v\sinh\sigma)$, past timelike inside. Thus $j_r$ is holomorphic inside and bounded by $C_S(1+r)^N$ on the rectangle. On each horizontal edge the argument is real, $|\mathbf x|^2-t^2=r^2$ and $|\mathbf x|+|t|\le C_S r$. Take $L=|\mathbf x|-R_h-1$. For fixed $S$ and sufficiently large $r$, $L>|t|$ and $\sqrt{L^2-t^2}\ge r-C'_S$. Equation (B) therefore bounds these two edges by a polynomial in $r$ times $e^{-\alpha r}$.

For $0<c<1$ the harmonic function
\[
 b_S(\sigma,\theta)=1-
 \frac{\cosh(c\sigma)\cos(c(\theta-\pi/2))}
      {\cosh(cS)\cos(c\pi/2)}
\]
is at most 1 on the horizontal edges and at most 0 on the vertical edges. Apply the subharmonic maximum principle to $\log |j_r|+\alpha r b_S$. At the center, first send $r\to\infty$ and then $S\to\infty$. Since $b_S(0,\pi/2)\to1$,
\[
        \limsup_{r\to\infty}|A_h(-iru)|^{1/r}\le e^{-\alpha}. \tag{C}
\]
The complex curve uses just the original past cone of $\widehat A$. No bound on imaginary spatial translates of $B_h$ has entered.

**Recover support without a positivity assumption.** Define a compactly supported distribution $\rho$ by
\[
 \langle\rho,\varphi\rangle=(2\pi)^{-4}
 \langle\widehat A,\widehat h(p)\chi(u\cdot p)\varphi(e^{u\cdot p})\rangle ,
\]
where $\chi$ equals one on $(-\infty,1]$ and zero on $[2,\infty)$. The test on the right is Schwartz, continuously in the smooth test on the compact range involved. The support of $\rho$ is in $[0,1]$ and its $n$th moment is $A_h(-inu)$. By (C) the Laurent series of its Cauchy transform $\langle\rho,(z-x)^{-1}\rangle$ at infinity converges for $|z|>e^{-\alpha}$. It agrees there with the transform in each open half-plane by uniqueness from infinity. Hence the distributional jump vanishes on $(e^{-\alpha},\infty)$. The jump recovers $\rho$ up to sign and $2\pi i$, as is seen by subtracting the two kernels at height $\pm\epsilon$ and using the Poisson approximate identity on smooth tests, including their derivatives on the compact support.

Consequently $\chi(u\cdot p)\varphi(e^{u\cdot p})\widehat A=0$ for every $\varphi$ supported in that interval, since the Fourier transforms of the arbitrary $h$ are dense in Schwartz space. This excludes $u\cdot p>-\alpha$ on $\operatorname{supp}\widehat A$. Taking $u=e_0$ gives $a\ge\alpha$, hence $a\ge d$. Using all $u$ gives $u\cdot(-p)\ge d$ for every future unit timelike $u$. For $-p\in V$ the infimum of these pairings is its invariant mass, by a rest frame for timelike vectors and a limiting boost for null vectors. Thus $\operatorname{supp}\widehat A\subset -V_d$, proving (A).

**Boundary controls.** Modulating the Pauli–Jordan distribution of mass $d$ by $e^{iP_*\cdot x}$ gives causal support and shifted upper and lower mass shells, with the lower vertex at $2P_*^0-m$. Causality follows from finite propagation for the Klein–Gordon Cauchy problem. Equality at $P_*^0=m/2$ can reach zero energy. Conversely $e^{imt}\delta^{(3)}(\mathbf x)$ obeys the hypotheses with unrestricted momentum at energy $m$. Adding it to the shell example shows concretely why the upper half-space cannot be silently replaced by $V_m$.

## Audit of the proof at the reviewed revision

### Analytic completion and the same sheet

I checked [Borchers, *Locality and covariance of the spectrum*, pp. 290–291](https://hrcak.srce.hr/file/477001#page=2) against the supplied scan (SHA-256 `4184106fab0aa9f99f9848c8f3bf8e280a843466eca7e74634d1967468e4e493`). His definition uses order convexity and containment between two sheets. It allows proper subsets of the region between them. [Bros, Messiah and Stora (BMS), §§II and IV](https://doi.org/10.1063/1.1703750) use a real domain with the timelike double-cone property. Their Theorem IV gives the finite hyperbola continuation. The final identification by admissible hyperboloids on p. 648 invokes their reference 7, listed as unpublished on p. 639. For the full formulation, cite Borchers explicitly as the external statement, as the note does. The proof of (A) avoids this dependency.

* With the negative Fourier sign, the piece supported in the displaced future cone goes into the **past** imaginary tube, and vice versa. The smooth time split and $R+2$ displacement work even on the tips. A convolution of a slightly enlarged cone indicator with a smaller smooth bump supplies the cutoff at line 44. The cutoff times the Fourier test converges in Schwartz space as the imaginary part tends to zero inside its cone. The split therefore gives a distributional edge, with no assumption of polynomial growth arbitrarily deep in a tube.
* Write $P=P_*^0$ and $p=\mathbf P_*$. The lower graph $\ell(k)=P-|k-p|$ and upper graph $m$ obey the order inequalities for every intermediate point, giving $G=(G+V)\cap(G-V)$. Every slice at height in $(P,m)$ is an entire spatial plane. The centered mass-$m$ sheets at $(0,p)$ strictly enclose $G$. For an interpretation requiring smooth strictly spacelike graphs, take the inner lower boundary $P+\delta-\sqrt{\delta^2+|k-p|^2}$ with $0<\delta<m/2-P$. It is above or equal to $\ell$, below or equal to $P$, and has slope of norm less than 1. The same center argument gives $a\le P+\delta$, sufficient on any fixed strictly interior strip for small $\delta$. No upper hyperbolic boundary is required.
* A real shell missing $G$ must have negative defining polynomial throughout $G$, by connectedness and the common horizontal plane extending to infinity. The lower graph bound for all $k$ even gives $a+|\mathbf u-p|\le P$ by taking the ray from $p$ through $\mathbf u$ and continuing to infinity. Together with $a+M\ge m$ this gives $M-|a|\ge m-2P$. The open complex neighborhood at line 58 misses **every** admissible quadric by the real-part inequality. No compactness of admissible centers is needed. In the flat case their time components can tend to $-\infty$.
* Under the cited analytic extension, start in the intersection of the real strip with $G$ and join any target point of the strip by a real path in it. Cover the path by a finite chain of overlapping complex balls centered on the real path, carrying the continued germs. At each overlap there are open subsets in **both** original tubes, obtained by small positive or negative imaginary time shifts. Each ball intersects each tube in a convex set. The identity theorem propagates agreement with both initial functions along the same chain. This establishes equality of the original boundary distributions locally at the target. A mere assertion about the projection of a many-sheeted envelope would not by itself justify this step.

After deriving (A), I compared the [finite arc review](stress-channel-independent.md) and [disc review](causal-completion.md). The former uses only BMS Theorem IV. The latter's original-frame disc deformation also works for the flat boundary by taking $b(k)=m$ throughout, since its comparison $b(k')\ge b(k)$ becomes equality. Its subsequent change of frame with a fixed invariant upper mass requires the stronger premise. The independent proof above never boosts that upper support.

### Domain, adjoints and the commutator

I checked the clean public [November source tree](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills) at `c1bb5a5566b2bad9d593980d470439f815895317` (project license Apache 2.0). The assertions below use one instance of **Existence.lean** lines 20–46 with one fixed refinement and one choice of the phase family in it. This is an audit of the public implications. I did not replay the construction.

* **Wightman.lean** lines 63–119, 127–159 and 213–277 give the algebra on a common domain, W1 adjoints, W2 pullback covariance and W3 locality. Polarization of W0 and the PVM identities give the spectral representation with positive time sign by [Mathlib's characteristic function](https://github.com/leanprover-community/mathlib4/blob/81a5d257c8e410db227a6665ed08f64fea08e997/Mathlib/MeasureTheory/Measure/CharacteristicFunction/Basic.lean#L126). Flip spatial momentum labels to get the Minkowski pairing. Cone support and vacuum invariance and uniqueness identify $P_H(\{0\})$. **VacuumReconstruction.lean** lines 92–149 give the same labels under translations and the joint tested boundary. The norm squared of any difference of word vectors expands into finitely many such boundary evaluations by adjunction. This supplies joint continuity and polynomial seminorm bounds, also for translated tests. In particular the norm derivative of a translated word follows by expanding difference quotients of the tests on the finite product.
* **CorrelationHierarchy.lean** lines 117–125 supply both coverage of all labels by grades and token surjectivity. In **VacuumReconstruction.lean** lines 65–87 use the constant identity path and the time unit vector. Injectivity in a grade makes the label curve constant. The test term is $-\partial_t$, with the plus sign of $i[Q,A]$ matching $U(t)=e^{itH}$. Take $X$ to be the finite union of the word supports. A ball of radius greater than the spatial radius of $X$ plus the time radii of $X$ and the charge test makes the exterior strictly spacelike. The common-domain derivation rule and strong generator theorem give (8). Cyclicity for compact tests follows by Schwartz approximation. Dropping coverage admits an immediate massive factor with a gapless spectator whose translations the partial stress never generates.
* In (11), for the second term the translated vacuum insertion has positive frequencies by covariance. Centering and (9) leave only $p^0\ge m$. Smear with any test dual to the complement. Approximating the insertion by convolution gives a zero vacuum vector in the limit. Apply $B$ to **that zero vector**, without taking a limit through $B$. The separately defined word-valued map $g\mapsto BT(g)\Omega$ is tempered by the joint norm estimate.
* For the first term, for fixed smoothed $A$ the vector $AU(z)B\Omega$ grows at most polynomially in real $z$. Pairing with domain vectors moves $A$ to their formal adjoints. This proves support in $V$ by density after integration. The independent $y$ variable has support in $K$, so the joint support is in $K\times V$ by tensor test density. With Fourier dual test $\psi(\xi-\zeta)$ the approximate diagonal contributes the other factor $\widehat\rho_\epsilon(\pm\zeta)$, up to Fourier convention. For compact $\psi$ off $K-V$ the product is Schwartz and vanishes on a neighborhood of $K\times V$. Compact truncations justify testing the support against this noncompact product. The diagonal limit follows by dominated convergence on real variables, and convolution removal by distributional continuity. At no stage does $v$ need to be in the field domain.
* The spatial integral exists as a distribution. A cone cutoff equal to one on a neighborhood of the thickened cone maps a time Schwartz test continuously to spacetime Schwartz space, since its spatial support at time $t$ has radius $O(1+|t|)$. For compact time tests linearity extends the normalized identity, using one sufficiently large ball for the finite list of tests. Density extends it to all Schwartz time tests. After inserting the cone cutoff, the error of $c(\mathbf x/n)$ tends to zero in every seminorm by the Schwartz tail, including differentiated cutoffs. Thus no uniform partial-charge limit on the vacuum is assumed.
* Around each positive-energy point strictly below $m/2$ choose $P_*=p+\epsilon e_0$ and a relatively compact ball whose closure lies in the interior of $P_*-V$ at positive energy. Intersect the closed ball with $V$, including its null boundary. A countable subcover by the open balls suffices. On each resulting compact spectral subspace cyclicity gives $Hv=0$, and positivity away from zero forces $v=0$. Disjointify before using countable additivity. A single covering cone centered on the time axis would generally lose a factor.
