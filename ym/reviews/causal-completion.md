# Independent review of the thickened-cone completion lemma

**Disposition, 2026-12-16.** The conjecture holds for tempered distributions as stated. I reviewed the question without a proposed proof. The analytic-disc argument below proves the required continuation directly after the distributional edge-of-the-wedge theorem. A separate check against the Jost–Lehmann–Dyson (JLD) completion gives the same bound. I make no claim of novelty or of a Yang–Mills gap.

Use signature $(+---)$, Fourier kernel $e^{ip\cdot x}$, $c=1$, and write
\[
 V=\{q:q^0\ge |\mathbf q|\},\qquad
 V_a=\{q:q^0\ge\sqrt{|\mathbf q|^2+a^2}\},\qquad
 \mu=\sqrt{P^2}.
\]
Let $P\in V^\circ$, $P^0<m/2$, and $F\in\mathcal S'(\mathbb R^{1+3})$ satisfy
\[
 \operatorname{supp}F\subset\{|\mathbf x|\le R+|t|\},\qquad
 \operatorname{supp}\widehat F\subset (P-V)\cup V_m
\]
with fixed finite $R\ge0$. Then in fact
\[
 \boxed{\operatorname{supp}\widehat F\subset(P-V_{m-\mu})\cup V_m.} \tag{1}
\]
In particular the whole open strip $P^0+\mu-m<p^0<m$ is empty of support. It contains $2P^0-m<p^0<m$, hence the origin. The invariant inclusion (1) only needs $0<\mu<m$ for future timelike $P$.

## From thickened support to a common holomorphic function

Take a smooth time cutoff $\chi$ equal to zero for $t\le-1$ and one for $t\ge1$. Set $F_+=\chi F$, $F_-=(\chi-1)F$. Then $F=F_+-F_-$ and, for $a=R+2$ and time unit vector $e_0$,
\[
 \operatorname{supp}F_\pm\subset\mp a e_0\pm V.
\]
For example, on $t\ge-1$ we have $R+|t|\le t+a$. Thus the two Fourier–Laplace transforms $f_\pm$ are holomorphic on the **full** tubes $T_\pm=\mathbb R^4+i(\pm V^\circ)$. The finite displacement can cause exponential growth deep in the tubes.

Here are the boundary details. Insert a smooth cutoff $\psi_\pm$ equal to one near the indicated translated cone and supported in a slightly larger translated cone of the same sign, with all derivatives bounded. One can convolve the indicator of an intermediate translated cone with a sufficiently small smooth compactly supported mollifier of integral one. For $z=p+iy\in T_\pm$, pair $F_\pm$ with $\psi_\pm(x)e^{iz\cdot x}$. On the cutoff support, $y\cdot x\ge -C|y|$ and it grows at least linearly at infinity locally uniformly for $y$ in the open cone. The test functions are Schwartz there, including after differentiation in $z$. As $y\to0$ within the cone, $\psi_\pm e^{-y\cdot x}\varphi\to\psi_\pm\varphi$ in Schwartz space for each Schwartz $\varphi$, by uniform derivative bounds for bounded $y$ and the Schwartz tails. Fourier transformation therefore gives distributional boundary values $\widehat F_\pm$.

Put
\[
 G=\{(E,k):\ell(k)<E<b(k)\},\qquad
 \ell(k)=P^0-|k-\mathbf P|,\qquad b(k)=\sqrt{m^2+|k|^2}.
\]
This is the complement of the two original closed spectral sets. Every fibre is nonempty since $\ell(k)\le P^0<m\le b(k)$ in the given frame. More generally, $\ell(k)\ge b(k)$ would give $P\in V_m+V\subset V_m$, contradicting $\mu<m$. The boundary values agree on $G$. [Browder, Theorem 1, p. 126](https://doi.org/10.4153/CJM-1963-015-4) applied to opposite wedges gives a common holomorphic $f$ on
\[
 \Omega=T_+\cup T_-\cup N(G)
\]
with $N(G)$ an open complex neighborhood of $G$. Local continuations glue by uniqueness, for instance on small balls centered on the real edge. No uniform width of $N(G)$ at infinity is needed. Multiplying an arbitrary distribution by a discontinuous Heaviside function, or applying a strict-cone representation directly to $F$, would require separate justification.

## Direct continuation by polynomial discs

The following argument uses only this holomorphic function, one-variable Cauchy integration and uniqueness. In any time-orientation-preserving Lorentz frame I claim that the boundary values coincide near every real $p=(e,k)$ satisfying
\[
             2P^0-b(k)<e<b(k). \tag{2}
\]
In the original frame this already gives the requested strip $2P^0-m<e<m$. To use another frame, apply the real Lorentz change of variables complex linearly to $\Omega$ and $f$. The tubes are preserved and $G$ has the same formula with transformed $P$. No covariance of $F$ or of any field is needed.

**Discs.** For an integer $n\ge0$, write $s=\sin\theta$, $c=\cos\theta$, $g(s)=(3s-s^3)/2$. Choose holomorphic polynomials $U,W$ vanishing at zero whose imaginary parts on $\zeta=e^{i\theta}$ are
\[
       \Im U=2s^{2n+1}c,\qquad \Im W=g(s)\Im U.
\]
Both data are real trigonometric polynomials with zero mean, being derivatives of polynomials in $s$. Each sine mode $\sin j\theta$ is realized by $\zeta^j$ and each cosine mode by $i\zeta^j$ for $j>0$. Except at $\zeta=\pm1,\pm i$, we have $|\Im W|<|\Im U|$ since $|g(s)|<1$ for $|s|<1$.

Denote circular average by $\langle\ \rangle$. The four remaining values are real and obey
\[
 U(\pm1)=D=2\langle s^{2n}c^2\rangle>0,\quad W(\pm1)=0,\qquad
 U(\pm i)=-A=-2\langle s^{2n+2}\rangle,\quad W(\pm i)=\mp B,
 \quad B=2\langle s^{2n+1}g(s)\rangle.
\]
Indeed for either polynomial $H$, its real part at $e^{i\phi}$ is the average of $\Im H(e^{i\theta})\cot((\theta-\phi)/2)$, as follows mode by mode, with removable singularities in these four evaluations. At $\phi=\pi/2$ the cotangent is $-(1+s)/c$. Substitution and parity give the formulas. In particular
\[
 \rho_n=\frac{B-A}{D}
 =\frac{\langle s^{2n+2}c^2\rangle}{2\langle s^{2n}c^2\rangle}
 =\frac{2n+1}{2(2n+4)}\longrightarrow\tfrac12 .
\]
The last ratio follows by integrating the derivative of $s^{2n+1}c^3$ over a period.

**Boundary and deformation.** By (2), $P^0<(e+b(k))/2$. Choose $0<d<b(k)-e$ with $e+d/2>P^0$, then $n$ large enough that $e+\rho_n d>P^0$. Fix a spatial unit vector $v$ perpendicular to both $k$ and $\mathbf P$, possible in three spatial dimensions. Take $e_*\in(P^0,b(k))$. For $0\le r\le1$ set $e_r=(1-r)e_*+re$, $d_r=rd$, and
\[
 Z_r(\zeta)=(e_r,k)+\frac{d_r}{D}\big(U(\zeta),W(\zeta)v\big).
\]
The initial disc is a point of $G$. For $r>0$, the boundary away from the four real crossings is in the tubes by strict timelikeness of its imaginary part. At $\pm1$ the energy $e_r+d_r$ is strictly between $P^0$ and $b(k)$. At $\pm i$ the energy is $e_r-Ad_r/D<b(k)$, and the spatial momentum is $k'=k\mp Bd_r v/D$. Orthogonality gives $b(k')\ge b(k)$ and
\[
 e_r-Ad_r/D+|k'-\mathbf P|\ \ge\ e_r+\rho_n d_r>P^0.
\]
Thus both crossings lie in $G$. All strict scalar inequalities in $r$ follow by affine interpolation at the endpoints.

**Agreement of the two germs.** Compactness of the boundary family gives a common small complex ball of translations $\eta$ about zero and a complex neighborhood of $[0,1]$ for $r$ on which
\[
 J(r,\eta)=\frac1{2\pi i}\int_{|\zeta|=1} f(Z_r(\zeta)+\eta)\frac{d\zeta}{\zeta}
\]
is well-defined and holomorphic. Near $r=0$ the entire translated disc lies in $\Omega$, after shrinking the ball, so $J(r,\eta)=f((e_r,k)+\eta)$ there. For each fixed such $\eta$ with $\Im\eta\in\pm V^\circ$, the right side is holomorphic in $r$ on a neighborhood of the full real interval, since each center stays in the corresponding tube for real $r$. Uniqueness along the interval gives $J(1,\eta)=f_\pm(p+\eta)$ on both sides. This supplies one holomorphic germ across $p$, ruling out a sheet ambiguity. The difference of the boundary distributions vanishes in a real neighborhood of $p$. This proves (2).

**Invariant improvement.** Only $p=P-w$ with $w\in V$ and $\lambda=\sqrt{w^2}<m-\mu$ needs to be removed. For timelike $w$, use the rest frame of $P/\mu+w/\lambda$. The two unit velocities have opposite spatial parts and equal time components. Thus $P^0 w^0+\mathbf P\cdot\mathbf w=\mu\lambda$ with the spatial dot Euclidean. Consequently
\[
 (P^0+w^0)^2-|\mathbf P-\mathbf w|^2=(\mu+\lambda)^2<m^2.
\]
For null or zero $w$, apply this construction to $w'=w+\epsilon P$ with $\sqrt{(w')^2}<m-\mu$. In that frame replacing $w'$ by $w$ only decreases the left side, by its expansion $\mu^2+w^2+2(P^0 w^0+\mathbf P\cdot\mathbf w)$. Hence in either case $b(\mathbf p)>P^0+w^0$, which gives both strict inequalities (2) at $p$. This proves (1), including the original cone surface and apex.

## Independent JLD geometry and primary-source check

[Borchers, *Fizika* 17 (1985), pp. 290–291](https://hrcak.srce.hr/file/477001#page=2) gives the opposite-tube setup and the JLD criterion. I checked the typeset definitions on the supplied scan (SHA-256 `4184106fab0aa9f99f9848c8f3bf8e280a843466eca7e74634d1967468e4e493`). [Bros, Messiah and Stora, *J. Math. Phys.* 2 (1961), 639–651](https://doi.org/10.1063/1.1703750), §II pp. 642–643 and §IV pp. 646–648, treat the analytic completion from the tubes and a complex neighborhood of the real domain. Their geometric condition includes the full double cone between timelike-related points of the domain. Their p. 648 attributes the last identification by admissible hyperboloids to an unpublished reference. The explicit discs above avoid any dependence on this identification.

In Borchers’s notation the open connected domain $G$ is order convex, $G=(G+V)\cap(G-V)$, since both graph functions are 1-Lipschitz and all vertical fibres are nonempty intervals. Its lower boundary is null with a vertex. If strictly spacelike graphs are preferred, inside $G$ replace $\ell(k)$ by $P^0+\delta-\sqrt{|k-\mathbf P|^2+\delta^2}$ for $\delta>0$. This is smooth and strictly spacelike, bounded above by $P^0$, and decreases to $\ell$ as $\delta\downarrow0$. Any compact subset of $G$ lies in such an inner domain for small enough $\delta$. In particular the four paths of real crossings above form a compact subset of the edge.

For the admissible hyperboloids let $h(u,M)=\{z:(z-u)^2=M^2\}$ with real $u$ and $M\ge0$. The condition $(q-u)^2<M^2$ for every $q\in G$ is equivalent, by the vertical fibres, to
\[
 u^0-\sqrt{|k-\mathbf u|^2+M^2}\le\ell(k),\qquad
 u^0+\sqrt{|k-\mathbf u|^2+M^2}\ge b(k)\qquad(\text{all }k).
\]
In particular $(u,M)=(0,m)$ works since $P\in V$. This verifies nonvacuity and the remaining JLD-domain condition. The inequalities say that for every future shell vector $w$ of mass $M$, both $P-u+w\in V$ and $u+w\in V_m$. Taking $\mathbf w=t n$ for all spatial unit $n$ and $t\to\infty$ forces $P-u,u\in V$ by subtracting $t$ from the energy and spatial norm bounds. Thus $0\le u\le P$ in causal order. Moreover
\[
 \inf_w\sqrt{(u+w)^2}=\sqrt{u^2}+M.
\]
For positive masses the reverse triangle inequality is saturated by parallel velocities. A nonzero null $u$ gives the infimum by boosting $w$ along it, and $u=0$ is immediate. The case $M=0$ is excluded by the nonempty fibre at $k=\mathbf u$. Hence $M\ge m-\sqrt{u^2}\ge m-\mu$. Every real upper sheet is in $V_m$ and every lower sheet is in $P-V_{m-\mu}$, since $P-u+w$ has mass at least $M$.

The interior in Borchers’s formula is a **complex** interior. The union of the admissible complex hyperboloids is closed here. The centers stay in the compact order interval $[0,P]$, the graph inequalities are closed in the parameters, and for a convergent sequence of points on these quadrics the equations bound $M$ as well. A convergent subsequence of parameters therefore witnesses membership of the limit. Thus the complement contains a complex neighborhood of every real point excluded from the sheets. This verifies the same conclusion using the stated JLD completion. No bound at large imaginary energy from a strict-support dispersion formula was imported.

## Sharpness and relevance

For $M>0$, let $\widehat{\Delta_M}(q)=\operatorname{sgn}(q^0)\delta(q^2-M^2)$. Its inverse transform is tempered and causal. Indeed its spatial Fourier transform is proportional to $\sin(t\sqrt{|k|^2+M^2})/\sqrt{|k|^2+M^2}$, the Klein–Gordon solution with zero displacement and point-supported initial velocity, so finite propagation applies by smooth compact approximation of the point source. The modulation with transform $\widehat{\Delta_{m-\mu}}(p-P)$ satisfies the original supports. Its upper sheet is in $V_m$ by the reverse triangle inequality, and its lower sheet reaches $p^0=P^0+\mu-m$ at $\mathbf p=\mathbf P$. The unshifted $\Delta_m$ reaches the other endpoint $m$. Taking any larger shell masses in the corresponding examples realizes every point allowed by (1) as a support point of some example. At $P=(m/2,0)$ the shifted example reaches the origin, so replacing the strict energy hypothesis by a non-strict one would fail in general.

This is a continuum support implication for a single distribution. Its use on a matrix element requires establishing the two initial support inclusions with the indicated energy signs and a positive $m$ in the same physical units. It neither produces that input bound nor establishes density of probes, vacuum uniqueness, or a bound on an unseen sector. In particular rapid decay outside a thickened cone has not been substituted for exact support.
