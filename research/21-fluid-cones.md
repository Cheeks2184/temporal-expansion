# Does positive material pressure close the gap between the wave speeds?

Decision recorded before the numerical replay. Fix flat Einstein gravity, a canonical shift-symmetric scalar with zero potential, constant disformal coupling, and a comoving isentropic fluid with positive energy density and pressure, positive enthalpy and causal sound propagation. The baseline is the [dust result](15-scalar-cone.md). A regular, strictly accelerating initial state with positive kinetic and gradient energies and a tensor, photon and scalar speed spread at most $2/\sqrt3$ would falsify the proposed extension. Treat longitudinal sound as a fourth mode and examine sharpness separately. This is a local characteristic test, with no astronomical timing input.

## Background and clocks

Use $c=\hbar=1$, Einstein signature $(-,+,+,+)$, positive lapse $N$, scalar velocity $u=\dot\phi/N$, and material metric $\bar g=g+D\,d\phi\otimes d\phi$. The dimensionless lapse ratio is $b=\sqrt{1-Du^2}>0$. Both metrics have spatial scale $a$. Ideal material clocks read $d\tau=Nb\,dt$, and test photons follow the material null cone. The scalar normalization makes $u^2$, energy density and pressure have the same units, and $D$ has inverse density units. Common reparameterizations of time preserve all proper-time and characteristic ratios below.

Let $e(n)$ be the fluid's material rest energy per physical volume, $n$ its particle density and $p=ne_n-e$. Conservation of the material current $n\bar U^\mu$ fixes $na^3$. Thus $de/d\ln a=-3(e+p)$. The fluid action at fixed comoving number reduces to $-Na^3 b e(n)$. Vary the lapse and scale factor before setting $N=1$. The fluid contributes $e/b$ and $bp$ to Einstein density and pressure. The expanding Friedmann root, the scalar charge and its derivative give
$$
3M^2H_E^2=u^2/2+e/b,\quad P=a^3u(1+De/b),\qquad
K\frac{du}{d\ln a}=-3uG,\quad K=1+De/b^3,\quad G=1-Dp/b .
$$
Here $a^3K=\partial P/\partial u$ at fixed $a$ and number. The total Einstein stress obeys continuity, with energy exchange between the rolling scalar and material fluid. Fix a regular point with $K,G>0$, positive $a$ and the expanding root. These data specify a local charge branch. Put $s=b^{-2}$ and $q=-a(d^2 a/dt_*^2)/(da/dt_*)^2$ using the indicated proper time $t_*$. Since $H_m=H_E/b$,
$$
q_E=\frac{2u^2+e/b+3bp}{u^2+2e/b},\qquad q_m=q_E+3(s-1)G/K .
$$
In particular $D\ge0$ precludes acceleration on this branch. A stationary field ($u=0$) also decelerates. At $D=0$ one recovers the usual GR scalar and fluid background and coincident metric and scalar cones.

## Density perturbations and the scalar cone

Freeze $u,b$ in a local Einstein orthonormal frame comoving with the fluid. For $\phi=ut+\pi$, complete the square in the material line element:
$$
d\bar\ell^2=-b^2(dt-Du\,d\pi/b^2)^2+d\mathbf{x}^2+(D/b^2)(d\pi)^2 .
$$
Use $t'=t-Du\pi/b^2$ as a change of variables **inside the matter action**, transporting the material fields with it. The background matter metric in these variables has no linear scalar perturbation. Its remaining quadratic perturbation couples to the background stress via $\delta S_m=\int b\bar T^{\mu\nu}\delta\bar g_{\mu\nu}/2$. This supplies $De\dot\pi^2/(2b^3)+Dp|\nabla\pi|^2/(2b)$ to the original quadratic action. Varying coefficients and the difference between evaluating these quadratic terms at $t$ or $t'$ do not affect the frozen principal part.

In the transformed matter variables the displacement $\xi$ has linear compression $\delta n=-n\nabla\cdot\xi$, material velocity $\dot\xi/b$, and sound speed $c_a^2=dp/de=ne_{nn}/e_n$. In material proper time the kinetic density is enthalpy times squared velocity divided by two. The compression energy is $e_{nn}(\delta n)^2/2$ after integration of boundary terms for compact support. Including the scalar gives
$$
2\mathcal L^{(2)}_{\rm pr}=K\dot\pi^2-G|\nabla\pi|^2+
 (e+p)b^{-1}\big[|\dot\xi|^2-b^2c_a^2(\nabla\cdot\xi)^2\big].
$$
The four Einstein-frame speeds are $1,b,\sqrt{G/K},bc_a$ for tensors, test light, the scalar and longitudinal sound. Transverse vorticity is advected. The ratios survive time relabeling and conversion to material clocks. The gauge-fixed Einstein equations couple to stress perturbations of at most first derivative order in these variables, and the scalar and displacement equations contain at most first derivatives of the metric perturbation. The second-order tensor block keeps the Einstein cone. Positive $K,G,e+p$ and $0<c_a^2\le1$ give regular propagating principal modes. Cold dust recovers the three-speed result and zero acoustic stiffness. This is a short-wavelength calculation within the fluid description. Nonlinear evolution, acoustic dissipation, finite-frequency gravitational stability and any scalar source or detector require separate physics.

The pressure dependence of the scalar principal tensor was already derived covariantly. The fluid action above retains the independent acoustic mode when the two matter-dependent wave speeds coincide. [Koivisto et al., Eq. 7](https://arxiv.org/pdf/1205.3167v2) · [Zumalacárregui et al., §IV.A](https://arxiv.org/pdf/1210.8016v2) · [Gleyzes et al., Appendix B](https://arxiv.org/pdf/1504.05481v1)

## The gap and an attainable limit with sound included

Take $D=-k<0$, $t=1-s$, $y=1-K$, $h=G-1=kp/b$ and $v=K/G$. A rolling regular point has $0<s,v<1$, $y=k e/b^3>0$ and $h\ge0$. The squared spread of tensor, light and scalar speeds is $1/\min(s,v)$. Substitution of $y=1-v-vh$ gives
$$
v(t+2y)q_m =
\underbrace{v(2t+1-v)-3t[t+2(1-v)]}_{\text{dust numerator at }(s,v)}
 +vh(3-v+6t).
$$
A spread at most $2/\sqrt3$ puts $s,v$ in the closed dust square $[3/4,1]^2$. The [dust inequality](../formalization/Dust.lean) makes the first term nonnegative there. For positive pressure the second is strictly positive. The same Lean module checks the cleared positive-pressure sign in `fluid_square` over a linearly ordered commutative ring. Hence acceleration requires a speed spread strictly above $2/\sqrt3$ already among the first three waves. Including sound can only increase that spread.

Is the four-wave constant sharp? Fix $k>0$ and define $e_0=(1/4)/[k(3/4)^{3/2}]$, $w=4/5$, and a reference density $n_0>0$. Choose one material equation of state on its compressed branch:
$$
e(n)=\frac{e_0}{1+w}\left[w+(n/n_0)^{1+w}\right],\qquad p=w(e-e_0),\qquad n>n_0 .
$$
Set $s=K=3/4-d$, $y=1-s$, $e=y/(ks^{3/2})$, $h=kp\sqrt{s}$. For each small positive $d$, $e>e_0$ fixes a unique $n>n_0$. Even at fixed comoving number density per coordinate volume $J=na^3$, choose $a^3=J/n$, take $ku^2=y/s$, and fix the charge from these data. The Friedmann root exists and $K>0$. These are different solutions of one theory. In the limit $d=0$ the pressure vanishes, $q_m=0$, and differentiation from the compressed side gives
$$
h'(0)=8/5,\qquad q_m=1+h/y-3y(1+h)/s,\qquad q_m'(0)=-8/15 .
$$
Every sufficiently small positive $d$ therefore gives strict acceleration and strictly positive pressure in an open time neighborhood. The squared speeds order as $1<w/s<1/s<(1+h)/s$. Material sound stays inside the spread even as pressure tends to zero, because its speed depends on the derivative of pressure. The four-wave ratio tends to $2/\sqrt3$ from above. No global positive-pressure history, constant-$p/e$ sharpness for four modes, or empirical speed comparison follows. The [offline replay](../experiments/fluid_cones.py) evaluates the Friedmann and charge expressions independently of the cleared sign identity.
