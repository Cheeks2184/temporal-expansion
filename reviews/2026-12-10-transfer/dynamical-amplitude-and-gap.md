# Independent falsification review of notes 456–458

**Revision examined:** `74fb1549feb3a2b30f159a1bc7dca7fb3684985c`. **Reviewer:** independent GPT-6.2 Astra, high effort. The LV2/P4 finite-gap and dynamical-amplitude rows and LV2/P1 incoming-amplitude row would fail their proposed classifications if an admissible pencil escaped the interval, the new action changed a calibrated background, or the constraint removed the signed event. All three checks pass on their stated domains. The largest synthetic radiation-event curvature is approximately $+2.48\times10^{-12}$ per unit primordial fractional amplitude. Its physical variance is unknown.

## Frozen spectrum

Here $Q=q^2$, $G=M^2$ is the common lower bound on the heavy squared rest frequency, and $0<Q<G$. I checked the extremum independently by compression and signs of the determinant. In a time-even positive-kinetic pencil, normalize the kinetic norm to the identity and use the canonical zero-mass vector as the first axis. The trial light vector gives an upper bound $sQ$. The span of this vector and the heavy projection of the exact lowest eigenvector has the same minimum Rayleigh quotient as the full pencil, since it contains the minimizer. A vanishing heavy projection already gives $sQ$. Otherwise the compression has heavy mass squared at least $G$, gradient eigenvalues in $[0,1]$, and the same light gradient diagonal $s$. This reduces the lower-bound problem to two dimensions even for noncommuting heavy mass and gradient blocks.

For the general two-scalar pencil the only independent antisymmetric mixing is a real $g$. With $L=\omega^2$, the off-diagonal product in the determinant is $B_{12}^2Q^2+g^2L$. If the measured squared gap is $G_*=m^2+g^2$, then $s=B_{11}m^2/G_*$. Write $0\le b_1\le b_2\le1$ for the gradient eigenvalues, so $b_2\ge s$. The determinant at $L=rQ$, divided by $Q$, equals

    f(r) = G_*(s−r) + Q(r−b₁)(r−b₂).

At $L=G_*$ the determinant divided by $Q$ is $G_*(s-b_2)-b_1(G_*-b_2Q)\le0$, so the heavier root lies above every trial $L<Q$. Take the lower trial ratio $r_-$ from $(b_1,b_2)=(0,1)$ at $G$. Then $0<r_-<s$. The product at $r_-$ is bounded below by $r_-(r_--1)$, whether $b_1$ lies above or below $r_-$. Since $G_*\ge G$, $f(r_-)\ge0$. For the upper trial $r_+$ from $(1,1)$ at $G$, $s<r_+<1$ and $Q(1-r_+)^2=G(r_+-s)$. If both gradient eigenvalues exceed $r_+$, their product of offsets is at most $(1-r_+)^2$. If they straddle $r_+$, it is nonpositive. If both are below $r_+$, it is at most $r_+(r_+-s)$, since $b_2\ge s$. In each case $f(r_+)\le0$. These signs bracket the light root, including for a reported lower bound on the gap.

The lower saturator is a time-even rank-one gradient with light diagonal $s$, and decoupling gives the time-even upper bound. The gyroscopic upper saturator has unit gradient matrix, $m^2=sG, g^2=(1-s)G$. In particular it violates the narrower time-even upper bound with positive quadratic energy. Expanding the determinant gives $C_4=(s-b_1)(s-b_2)/G_*$. Matching the *total* coefficient in note 437 therefore gives the stated limits on $W/h$. The compression used for the time-even class does not reduce an arbitrary multi-field antisymmetric frequency-dependent pencil. Extra higher-spatial-derivative contacts can also change $C_4$ without changing the rest frequencies. Neither generalization is covered.

## Aligned branch, multiplier, and total dark stress

Let $P=-\sqrt l(sz+l/z)/(2b)$ and separate the metric-independent density $l\sqrt{-g}J$. Label variation, using the divergence-free Jacobian cofactor, sets the spatial-label inverse-frame derivatives of $l$ to zero. Thus $dl\wedge d\phi=0$ on the invertible oriented patch. The clock equation still carries the derivative of $l$ from the topological current. Substituting a constant multiplier before varying all four labels would lose this equation. Varying $l=-\lambda$ instead gives $J=-P_l=(sz+3l/z)/(4b\sqrt l)$. On $z^2=l/s$ it gives the calibrated constraint $J=\sqrt{s}/b$. The pressure difference from the base is a negative square with a double zero there, so its metric and field first variations vanish.

For an explicit charge check use a coordinate cell of unit comoving volume, spatial winding $W>0$, and aligned proper clock rate $\mu>0$. Then $J=\mu W/a^3$. The shift charge is $Q_\phi=lW+2a^3P_Y\mu$, including the topological contribution. At stationarity $2P_Y=Al/(b\sqrt{s})$, hence $Q_\phi/W=l+2P_Y Y/J=l/s=C$. Consequently $z=\sqrt C$ is constant independently of the Friedmann source. Both $P_z$ and the wave operator on $z$ vanish at all times for every fixed $F>0$. The base energy density $C\sqrt{s}/b$, pressure, winding, and charge are preserved exactly. A constant kinetic coefficient for the alternative coordinate $z/\sqrt l$ generally gives a moving stationary value $1/\sqrt s$ and nonzero homogeneous kinetic stress. This exposes the independent kinetic-coordinate choice. Off the stationary branch the multiplier still enforces its *modified* equation.

For a nonzero harmonic one may set $\delta l=0$ in clock gauge. Varying $J=\mu n$ with spatial label density $n$ gives the explicit linear lift

    δn/n = [(1+s)/(2s)] α − U/2,      U=δz/z₀.

A zero-mean longitudinal displacement, including the spatial metric volume term when converting to coordinate density, realizes this harmonic on a periodic slice. The integrated zero harmonic instead involves the charge and winding. With frozen $K=2P_Y=A\sqrt l z_0/b$, the canonical clock and amplitude variables are $\sqrt K\delta\phi,F\delta z$. Differentiating $P$ gives $m^2=-P_{zz}/F^2=s^{3/2}/(bF^2)$, $g^2=(2\mu P_{Yz})^2/(KF^2)=\sqrt s(1-s)/(bF^2)$. The energy in velocities is the sum of canonical kinetic, gradient and mass energies; $g\chi\dot\pi$ cancels in the Legendre transform. Both matter fronts are luminal. The two poles solve $(L-Q)(L-Q-m^2)-g^2L=0$, hence the light mode saturates the wider upper endpoint. This is a local propagator on a prescribed metric.

On the aligned FLRW background $\dot z_0=0$. Both the scalar kinetic stress and its momentum have zero first variation. The clock gauge is therefore the total dark rest gauge, while radiation retains its own velocity. Writing $h=2YP_Y$, differentiation of $P$ and $2YP_Y-P$ gives $\delta p/h=-\alpha$, $D=\delta\rho/h=-\alpha+U$. The restoring force before eliminating the lapse is $-m^2[U+(1-s)\alpha/s]$. Substitution yields

    Ü+3H U̇+(q²+M²)U=M²(1−s)D,     δp_rest/h=D−U,     M²=√s/(bF²).

The perturbation of the metric wave operator on a constant $z_0$ vanishes. In Newtonian gauge $D=d+3v$ and $\delta p_N/h=D-U+9sv$, using $\dot p/\dot\rho=-3s$. This pressure feeds spatial Einstein evolution as well as fluid conservation. A frozen sound speed alone misses this source and the two oscillator data.

## Regular mode, constraint, and finite launch

With primes in $N=\ln a$, early amplitude damping gives $U''+U'=0$ at leading order. The independent bounded solution has arbitrary $U_i$; the singular solution scales as $1/a$. For $U_i=1$ the constant dark data obey $4D=1, 2v=D-1$, hence $v=-3/8, d=11/8$. The homogeneous matrix on $(d,v)$ has rows $(-12,-36),(1,1)$ and roots $-8,-3$. With the homogeneous growing radiation curvature set to zero, write $P=\Phi/\alpha_0, V=V_\gamma/\alpha_0, G_\gamma=\delta_\gamma/\alpha_0$. Radiation conservation gives $G_\gamma=4P, 11V=2P$. Einstein momentum gives $11P=2V+v/2$. Einstein energy independently requires $78P+d=0$. All four conditions give $P=-11/624, V=-1/312$. The apparent $+1$ exponent of the unconstrained unscaled radiation block has $V_\gamma=\Phi, \delta_\gamma=4\Phi$; its Hamiltonian residual is $24\Phi$ at leading order. The physical radiation exponents are $0,-3$. The scaled radiation block shifts all three exponents by $-10$, so the regular recursion with fixed $U_i$ has no positive-order resonance in these variables. The radiation event obeys $\zeta_\gamma'=-K^2 V_\gamma/3$, yielding $+\alpha_0 K_r^2/11232$ from the $a^{12}$ integral.

For a real sinusoid the spatially averaged gradient energy is $F^2 C q^2\epsilon^2/4$ to quadratic order for unit early transfer. Its ratio to the aligned dark density is $q^2\epsilon^2/(4M^2)$. A finite launch with allowed dark fraction $\eta$ thus requires $|\epsilon U(a_{\rm launch})|\le2\sqrt\eta M/q$. Since $M$ approaches a constant, imposing this condition back to $a=0$ removes every fixed nonzero-amplitude sinusoid with $k>0$. Relative to radiation the same gradient energy scales as $a^2$. First-order regularity at fixed $k$ and a uniform nonlinear dark energy budget have different implications. This calculation bounds one positive contribution, without controlling gravitational or other nonlinear terms.

## Independent signed-event integration

I used the spatial trace Einstein equation to evolve the potential and its derivative and reconstructed both photon variables from the two constraints at each step. This avoids using the note's radiation-density and momentum evolution as the solver. Independently integrated photon continuity tests the reconstructed event. The following gives the full numerical specification. Use $x=10^{-4}a^6, R=10^{-4}a^4, s=1/(1+x), f=1/(1+R\sqrt s), T=f s^{3/2}, A_0=3Rx, e=2(1-f)-A_0 T/2, K^2=f a^2, m_H^2=(M_1/H_{r,1})^2a^4 f\sqrt{1.0001s}$. Put $B=\Phi'/A_0, P=\Phi/A_0, Z=\zeta_\gamma/A_0, d=D-3v$. The $-10$ terms differentiate $A_0\propto a^{10}$.

    P′ = B−10P
    B′ = −(13+e)B−(K²/3+2e)P + T[(2/3)d+(3+9s)v−U]/2
    D′ = 3A₀(B+P)−(K²+6−3e)v−9sD
    v′ = (−2+e)v+D−U+A₀P
    U″ = −(1+e)U′−(K²+m_H²)U+m_H² xsD
    V = (P+B−Tv/2)/(2f)
    Gγ = −[2K²P+6(P+B)+Td]/(3f)
    Z′ = −10Z−K²V/3

Use the regular leading constants at launch, $B=10P, U'=0, Z=G_\gamma/4-P$. In CPython 3.12.3, I used classical fixed-step RK4 with $n=\lceil-\ln(a_{\rm launch})/h\rceil$ equal steps to the endpoint. The two choices $(a_{\rm launch},h)=(10^{-4},0.002),(10^{-5},0.001)$ give these finer *constraint-reconstructed* endpoint events:

| Endpoint $M/H_r$ | $\zeta_\gamma/\alpha_0$ | Absolute change on refinement |
| ---: | ---: | ---: |
| 0.1 | +0.0000826510973403 | 2.83e−13 |
| 1 | +0.0000819752002854 | 2.89e−13 |
| 10 | +0.0000371793185318 | 3.09e−13 |
| 100 | +0.0000008854894682 | 2.53e−14 |

The greatest discrepancy between algebraic and integrated $Z$ over every fine step and all four gaps was $8.76\times10^{-15}$. The algebraic Hamiltonian is enforced, so this continuity agreement is the independent check. All signs and the four registered event decisions reproduce. At gap 100 the fixed-step endpoint amplitude is more sensitive to oscillator phase than the event; the fine value 0.00634244 agrees with the note to about $4\times10^{-7}$ in $U$. The table measures convergence of the event itself.

## Prior art and scientific disposition

- **Spectrum.** Isolated-eigenvalue variational bounds and time-derivative mixing have established precedents. The unit-gradient two-branch dispersion and its positive quartic correction are explicit in Babichev, Ramazanov and Vikman, section 4.1. The contribution of note 456 is the sharp envelope over its specified classes at common slope and gap. Treat it as a supporting mathematical corollary. [Harrell (1978)](https://www.ams.org/journals/proc/1978-069-02/S0002-9939-1978-0487733-4/) · [Achúcarro et al.](https://arxiv.org/abs/1205.0710v2) · [Babichev, Ramazanov and Vikman](https://arxiv.org/html/1807.10281)
- **Action and early state.** Auxiliary completions of kinetic matter, covariant reference-label constraints, and regular isocurvature initial data all predate this work. The material-specific results are the exact constant-amplitude branch at finite $F$, the evaluated rest-pressure closure, and its signed radiation-event transfer. The independent amplitude is gauge invariant because the background amplitude is constant. These are supporting, conditional analytic results with a computed transfer. [Babichev and Ramazanov](https://arxiv.org/abs/1704.03367v3) · [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521) · [Bucher, Moodley and Turok](https://arxiv.org/abs/astro-ph/9904231) · [Wands et al.](https://arxiv.org/abs/astro-ph/0003278v2)
- **Empirical viability.** The extension inherits the aligned homogeneous predictions and gives an internally consistent synthetic linear example. Absolute viability on a thermal or survey band remains open. Neither a measured finite gap nor an initial covariance enters this test.
- **Predictive superiority.** The zero-curvature regular base preparation has zero signed event, while the extension allows a nonzero response of either sign by choosing $U_i$. This distinguishes the conditional transfer functions. It supplies no preference over flat ΛCDM, which has no such material initial datum. GR with the identical material, state and radiation gives a predictive tie.
- **Explanatory superiority and relevance.** Common inputs are Einstein gravity, minimal matter coupling, the clock and three spatial labels, the multiplier, the calibrated volume law with $A,b$, orientation, winding, conserved charge, and ordinary matter initial conditions. The extension additionally specifies an amplitude, its kinetic coordinate and normalization $F$, and a displacement and velocity per harmonic at finite launch. Regularity removes one singular amplitude datum. The remaining normalization can be set by an extra preparation prescription. Giving GR all these inputs reproduces both the exact background and the signed event. Explanatory superiority is unsupported for this comparison. Retain the results as supporting evidence for P1 and P4. A physical gap and a bound on the incoming spectrum on a finite observational band would change their reach.
