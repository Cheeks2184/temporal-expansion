# Does one stress two-point function see every low-energy sector?

**Conditional reduction.** We use units and phase fields of [the bounded-window argument](window.md). The conclusion below reduces the dynamical target to one scalar function per theory. No lower bound on its threshold is known here. In particular a theorem about the trace anomaly alone would not supply the hypothesis.

## The statement

Fix a phase. Let $\Omega$ be the unique vacuum, $U(x)=e^{iP\cdot x}$ the translation representation and $H=P^0$. Use signature $(+---)$, reversing the spatial momentum labels of the Euclidean characteristic function if needed. Let $T(x)=T_{00}(x)$ be the Minkowski energy density, with its constant vacuum expectation removed. Assume the following.

1. Translations have joint spectrum in $V=\{p:p^0\ge|\mathbf p|\}$, the fields are covariant under translations, and the compactly smeared field polynomials $B$ on a common field- and translation-invariant dense domain have cyclic vacuum. Smeared fields admit their formal adjoints on this domain. Matrix elements and norms of their finite words have the joint Schwartz continuity furnished by Wightman distributions. The field $T$ is local with respect to every field in that algebra.
2. For every such $B$, real $f\in C_c^\infty(\mathbb R)$ of integral one and spatial cutoff $c\in C_c^\infty(\mathbb R^3)$ equal to one on a sufficiently large ball (depending on the supports of $B,f$), the local translation identity gives
\[
               [T(f\otimes c),B]\Omega=H B\Omega .                 \tag{8}
\]
The identity is on the common domain. There is no assumption of norm convergence of partial charges on the vacuum.
3. For some $m>0$ we have the **single-channel** condition
\[
                 P_H((0,m))T(g)\Omega=0\quad(g\in\mathcal S(\mathbb R^4)).
                                                                    \tag{9}
\]

**Proposition.** These assumptions imply $P_H((0,m/2))=0$. No one-particle hypothesis, scattering completeness, vacuum cyclicity of the stress subalgebra, phase uniqueness across volumes, energy bound on the unbounded operator $T$, or a priori full gap is imposed. The factor two is attained by the normal-ordered stress tensor of a massive free real scalar on its full field space.

## Input correspondence

For each character use [Wightman W0–W3](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L228-L279) and [ContinuedStress.implements, PhaseSource and Phases](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L50-L153). The [reconstruction coverage and injectivity assumptions](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L125) matter here. Every label in the cyclic algebra must be in the image of a grade, and the phase source must leave labels fixed under translations. Otherwise a decoupled untested algebra could evade (8). Compact tests are dense in Schwartz space and a fixed finite word is norm continuous in its tests by expanding its norm squared with the joint tempered boundary. These facts also justify differentiating a word with all its tests translated. This gives $iH B\Omega$ by translation covariance and the strong generator theorem. Take the constant identity Lorentz path, zero Lorentz derivative and time unit translation in the local implementation law. The label derivative vanishes by injectivity in a grade, and the test derivative is $-\partial_t$. Therefore $i[T(f\otimes c),A]$ is precisely the derivative of a translated single field $A$. One common ball works for the finite union of the test supports. The Leibniz rule on the common domain proves (8). The vacuum term removed from $T$ is a scalar multiple of the identity by translation invariance of its one-point function, and drops out of the commutator. In the [continued stress definition](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L35-L40), the full time-time coefficient is $-(-i)^2=+1$. The leading minus cancels the Wick factors.

## The asymmetric hole lemma

Let $F$ be a tempered distribution supported in $|\mathbf x|\le R+|t|$. Use Fourier kernel $e^{-ip\cdot x}$. Suppose
\[
 \operatorname{supp}\widehat F\ \subset\
       (P_*-V)\ \cup\ \{p:p^0\ge m\},\qquad 0\le P_*^0<m/2 .
                                                                    \tag{10}
\]
Then $\widehat F$ vanishes on $|p^0|<m-2P_*^0$. We only need the neighborhood of the origin.

Here we use the analytic completion theorem of [Bros, Messiah and Stora, J. Math. Phys. 2 (1961), 639 ff.](https://doi.org/10.1063/1.1703750) in its Jost–Lehmann–Dyson domain form as stated in [Borchers, *Locality and covariance of the spectrum*, pp. 290–291](https://hrcak.srce.hr/file/477001#page=2). Specifically, holomorphic functions on the opposite tubes with coinciding distributional boundary values on a connected open, causally order-convex domain $G$ between sheets of some real mass hyperboloid extend in common to the interior of the complement of the union of complex hyperboloids
\[
         (z-u)^2=M^2,\qquad u\in\mathbb R^4,\quad M\ge0,\qquad
         (p-u)^2<M^2\text{ for every }p\in G .
\]
Only continuation through real points connected to $G$ inside that interior is used. This is a statement about analytic domains. A causal integral representation requiring support in the **unthickened** cone is unnecessary.

Indeed split $F=F_+-F_-$ by multiplying it by $\chi(t)$ and $\chi(t)-1$, where $\chi$ is smooth, zero below $-1$ and one above $1$. Each support lies in a displaced future or past cone with displacement of magnitude $R+2$. Their Fourier–Laplace transforms are holomorphic throughout the respective opposite tubes. To see the boundary assertion, cut the plane wave off smoothly outside a slightly larger displaced cone, with cutoff one near the support and all derivatives bounded. Timelike imaginary momenta of the correct sign give exponential decay there, locally uniformly in the interior. As imaginary momenta approach zero in the cone the exponential factor on this support has all derivatives uniformly bounded for bounded imaginary momenta. After multiplication by any Schwartz test it converges in Schwartz space by splitting into a compact part and a rapidly decreasing tail. Thus the boundary difference is $\widehat F$.

Take the coincidence domain
\[
          G=\{(t,k):P_*^0-|k-\mathbf P_*|< t < m\}.
\]
It is connected, with nonempty vertical intervals and a common horizontal slice. It is order convex because its lower boundary is 1-Lipschitz and the upper boundary is constant. It lies strictly between the two sheets centered at $(0,\mathbf P_*)$ of mass $m$. The boundary values agree there by (10).

Write the center of an admissible hyperboloid as $(a,u)$. For all $k$,
\[
 a-\sqrt{M^2+|k-u|^2}\le P_*^0-|k-\mathbf P_*|,\qquad a+M\ge m ,
\]
the second by taking $k=u$ at the top. For arbitrary $r>0$, one of $k=u\pm r e$ for a fixed spatial unit vector has $|k-\mathbf P_*|\ge r$. Letting $r$ tend to infinity gives $a\le P_*^0$. Consequently $M-|a|\ge m-2P_*^0$. No such complex hyperboloid can meet
\[
           |\operatorname{Re}z^0|+|\operatorname{Im}\mathbf z|
                          < m-2P_*^0 .
\]
In this open set the real part of $(z-(a,u))^2$ is strictly less than $M^2$. The real strip meets $G$ at sufficiently large spatial momentum and is connected. This proves the lemma. The [Lean file](../formal/MassGap/CausalStrip.lean) checks the last geometric step in any real normed space supplied with a unit vector. It uses only the real part equation for Euclidean spatial coordinates. The complex analytic completion theorem is a separate external input.

## Charge detection of low energies

Let $v$ have compact joint spectral support $K\subset V\cap(P_*-V)$ with $P_*^0<m/2$. The test bra $v$ need **not** be in the field domain. For each compactly smeared local polynomial $B$ consider
\[
       F(x)=\langle v,T(x)B\Omega\rangle-\langle v,BT(x)\Omega\rangle .
                                                                    \tag{11}
\]
Both terms are tempered. For example the norm squared of $BT(g)\Omega$ is the evaluation of a joint tempered distribution on a tensor of the fixed tests, $g$ and their reversed conjugates. This bounds the norm by finitely many Schwartz seminorms of $g$. Locality gives the thickened cone support with $R$ covering the space and time radii of the tests in $B$.

The second term has Fourier support in $\{p^0\ge m\}$. The vector distribution $T(x)\Omega$ has this support by translation covariance, (9) and centering. In detail, convolving at a compact spacetime test produces a translate of its vacuum vector, with that support by the spectral theorem. Approximate identities give the assertion for the distribution. A test whose Fourier pairing misses this support gives the zero vector, which $B$ takes to zero. No adjoint of $B$ has been applied to $v$.

For the first term the support is in $K-V$. Here are details to handle the unbounded field. Smooth $T(x)$ by a compact approximate identity, so the translated insertion is $U(x)A U(-x)$ with $A=T(g)$ on the common domain. Consider independently
\[
                 G(y,z)=\langle v,U(y) A U(z) B\Omega\rangle.
\]
It is continuous and polynomially bounded, uniformly in $y$ and polynomially in $z$ by translating the tests of $B$ and using joint temperedness. Its Fourier support in $y$ is in $K$ by the PVM. In $z$ it is in $V$. To see this, the integral of $A U(z)B\Omega$ against any Schwartz test supported in the dual pairing away from $V$ vanishes when paired with every common-domain vector, by moving $A$ onto that vector and using the spectrum condition. The vector integral exists by the polynomial bound, hence vanishes by density. The two partial statements imply joint support in $K\times V$ by tensor test density on open rectangles. To take the diagonal $G(x,-x)$, test $G$ against $\varphi(y)\rho_\epsilon(z+y)$ with a compact approximate identity $\rho_\epsilon$. Its Fourier test contains the factor $\widehat\varphi(\xi-\zeta)$ up to the simultaneous dual sign. Thus Fourier tests off $K-V$ give zero, since $K-V$ is closed. The limit exists by continuity and the polynomial bound. Finally remove the smoothing of $T$ in distributions. This proves (10) for (11).

The spatial integral of $F$ is the constant distribution $\langle v,H B\Omega\rangle$ in time by (8). For compact time tests this definition is independent of all sufficiently large compact spatial cutoffs by locality. Extend from normalized real tests by linearity (subtract a fixed test of integral one). For Schwartz time tests use a smooth multiplier equal to one near $|\mathbf x|\le R+|t|$ and zero outside $|\mathbf x|\le C(1+|t|)$ with polynomially bounded derivatives. For example use a bump in $\mathbf x/(R+2+\sqrt{1+t^2})$. Multiplication sends a Schwartz time test continuously to spacetime Schwartz space. This defines a tempered spatial integral and agrees with the constant distribution by density.

Choose a Schwartz time test with integral one and smooth compact Fourier support strictly inside $|p^0|<m-2P_*^0$. The hole lemma gives zero pairing with this test times **each** compact spatial cutoff. Taking the cutoffs $c(\mathbf x/n)$ with $c=1$ near zero gives the spatial integral, since after multiplication by the preceding cone cutoff the discarded tails tend to zero in every Schwartz seminorm. Thus
\[
                        \langle v,H B\Omega\rangle=0 .
\]
Compact spectral support places $v$ in the domain of $H$. Cyclicity implies $Hv=0$.

Finally every point $p\in V$ with $0<p^0<m/2$ lies in the interior of a region $P_*-V$ with $P_*^0<m/2$, by taking $P_*=p+\epsilon e_0$. A countable cover by relatively compact patches with closure inside these regions and strictly positive energies suffices. The corresponding joint projections vanish by the preceding argument. Countable additivity proves the proposition. This patch step avoids doubling the temporal bound unnecessarily.

**Sharpness check.** In the ordinary real massive free field of mass $M>0$, the full edge is $M$ and the vacuum-subtracted canonical energy density is quadratic. On the vacuum it creates only two particles. Its creation coefficient is proportional to $M^2-\omega_p\omega_q-\mathbf p\cdot\mathbf q$, up to a nonzero normalization. It vanishes for opposite momenta, but is nonzero for equal small nonzero momenta and on open neighborhoods thereof. Hence the threshold is $2M$. Restriction to spatial momentum exactly zero would remove the signal of the conserved total energy.

## The actual Wilson target

Fix one positive height $t_0<b$ and spatial origin. Choose one grade-four token projecting to the **uncentered** temporal energy density, using its OS star at the reflected point. Denote this word by $W_T$. A gap of size $m$ in the measure in (4) for **this one word** implies (9). Indeed the low spectral projection commutes with spatial translations. It annihilates the vector at all spatial coordinates at height $t_0$ and all common real-time shifts by covariance. Integrating these real translations against tests with compact time-frequency support and using the invertible exponential multiplier in [the point-vector lemma](window.md#2-why-the-point-words-see-the-physical-space) gives the assertion for bandlimited smeared fields and then all Schwartz tests. Subtract the one-point scalar in each phase separately. It drops out of positive spectral projections and time differences. Conversely (9) implies annihilation of the point vector by the approximate-identity construction. In particular the support edge seen by this energy density is between the physical edge and twice that edge, including the gapless alternative. The trace and the spatial integral of the energy density cannot simply replace this local field.

All-phase test (2) can therefore be restricted to $W_T$ alone, at the cost of the factor two in the conclusion. So can the one-phase test (7), with the same qualification. Alternatively it suffices to bound the **one** difference
\[
 \lim_{j\to\infty}\lim_{N\to\infty}
 \operatorname{Re}\big[C_{N p_j,W_T}(s)-C_{N p_j,W_T}(s+\tau)\big]
       \le K e^{-ms}
\]
for unbounded $s$ with fixed $m,K,\tau>0$. Positivity, continuity in phase and full support turn this into (9) in every phase, as in (6). The length unit remains fixed and the lower bound becomes $m/(2\ell_0)$. A nonzero vacuum-sector Hilbert space by itself cannot ensure a finite excited edge. The unit and trace argument in Section 2 of the bounded-window note supplies this independently.

## Literature boundary

The analytic completion is classical. [Borchers on the charged-sector spectrum](https://doi.org/10.1007/s00023-002-8609-6) is related in method. The use here concerns the **vacuum spectrum of one local charge density** and its commutator action on arbitrary local words. No priority claim is made. The open dynamical task is to control its positive low-energy weight in a Yang–Mills limit. An inverse power, a finite-temperature screening mass, and an exponential fit on a finite range would each leave (9) undecided.

**Independent checks.** The [statement-first review](../reviews/stress-channel-independent.md) obtains the implication by a finite hyperbolic arc. It gives a single compact smearing variant and a counterexample when label coverage is dropped. The [analytic-disc review](../reviews/causal-completion.md) treats the stronger forward invariant mass hypothesis in (10) and derives a wider strip for moving external momentum. Its extra hypothesis is unnecessary in the flat energy-bound argument here.
