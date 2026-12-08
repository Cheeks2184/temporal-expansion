# A homogeneous lapse and the limits of the equivalence

**Question A1.** Can a comoving observer measure a second expansion rate in a single FLRW metric with a temporal prefactor? The following argument is kinematic. It applies even if the Einstein equations fail.

## Equivalence on an interval

Use a time-oriented product $I\times\Sigma$ with a regular FLRW slicing,
$ds^2=-c^2 b(t)^2dt^2+a(t)^2d\Sigma_k^2$. Take $a,b$ smooth and positive, $t$ in seconds, the spatial coordinates dimensionless, $a$ a length and $k=0,\pm1$. The matter histories must transform along with the metric. Ideal clocks and photons use this same metric. Define
\[
\tau(t)=\tau_*+\int_{t_*}^t b(s)\,ds,\qquad A(\tau)=a(t(\tau)).
\]
Strict monotonicity and the inverse function theorem give a diffeomorphism onto its image $J$, which can be finite even for unbounded $I$. The pullback of $-c^2 d\tau^2+A(\tau)^2d\Sigma_k^2$ is exactly the original metric. Under $t\mapsto s(t)$ the lapse becomes $b\,dt/ds$. Thus its pointwise magnitude or logarithmic slope cannot be recovered from any diffeomorphism-invariant observation of the full transformed solution. This is a conditional mathematical equivalence. [Kim, Lasenby & Hobson](https://arxiv.org/abs/1601.07890v2)

**Proper and cosmological time.** Proper time along any timelike curve is $\int\sqrt{-ds^2}/c$. Cosmic time $\tau$ realizes that integral along the chosen comoving congruence. Write $u^\mu=(1/b,0,0,0)$ with $u^2=-c^2$. From $\nabla_\mu u^\mu=(\sqrt{-g})^{-1}\partial_\mu(\sqrt{-g}u^\mu)$ one gets $3H$, where $H=(da/dt)/(ab)$. In a local inertial frame $d\tau_{\rm clock}=dt_{\rm lab}\sqrt{1-v^2/c^2}$ for a moving clock. This follows from the Lorentzian metric. Choosing the lapse has supplied neither its signature nor a mechanism for Lorentz symmetry.

**Light and redshift.** Radial null propagation gives $d\chi=\pm cb\,dt/a$. Conformal time $d\eta=d\tau/A$ here has units of time per length. The metric becomes $A^2(-c^2d\eta^2+d\Sigma_k^2)$. A comoving emitter and receiver at fixed separation obey $\int_{\tau_e}^{\tau_o}c\,d\tau/A=\Delta\chi$. Differentiating at fixed $\Delta\chi$ yields $d\tau_o/d\tau_e=A_o/A_e=1+z$, equivalently the emitted-to-received ratio of $-u\cdot k_{\rm photon}$. This relates neighboring wave crests or short source intervals in geometric optics. Peculiar motion, intervening potentials and intrinsic source evolution must be modeled separately. The local orthonormal-frame null speed is $c$ for all $b$. A varying $d\chi/dt$ is insufficient evidence for varying signal speed.

**Dynamics.** In GR with mass-equivalent energy density $\rho$, pressure $p$, cosmological constant $\Lambda$ and primes denoting $d/d\tau$,
\[
H^2=8\pi G\rho/3+\Lambda c^2/3-kc^2/A^2,\quad
A''/A=-4\pi G(\rho+3p/c^2)/3+\Lambda c^2/3,\quad
\rho'=-3H(\rho+p/c^2).
\]
These assume the Einstein equation and conserved homogeneous perfect-fluid stress. Vary the lapse in a minisuperspace action before gauge fixing, or impose the Hamiltonian constraint separately. Fitting $\dot a/a$ in an uncalibrated time coordinate changes its meaning. [Carroll, §§1, 4, 8](https://arxiv.org/abs/gr-qc/9712019)

## Attempts to break the argument

- Holding $a(t)=\exp(ht)$ in fixed length units and changing $b$ from 1 to 2 at fixed $h$ changes $H$ from $h$ to $h/2$. For flat slices the curvature scalar $12H^2/c^2$ changes. An equivalence compares transformed histories. For constant $a$, every positive homogeneous lapse gives zero comoving redshift.
- With $b=e^{-t/T}$ for $t>0$, the future is only $T$ proper seconds from $t=0$. Fixed physical endpoints retain the modulus $D=\int b\,dt$. Relabelings fixing both endpoint numbers can make the lapse constant at $D/(t_f-t_i)$, as follows by rescaling $\tau$ linearly to that interval. Degeneracy at an interior zero invalidates the chart theorem. A finite image alone says nothing about extendibility. A lapse of constant negative sign can be handled by time orientation and $|b|$.
- For spatially varying $b$, $d(b\,dt)=\partial_i b\,dx^i\wedge dt$ can be nonzero. Integrating separately on worldlines can introduce a shift. The simple time-only proof then fails. Static observers can measure a relative gravitational redshift even in coordinates where the metric has no time dependence.
- For a material clock $X$ the scalar $dX/d\tau$ is relational. Holding its readings fixed is an extra physical specification. A second signal metric provides a different comparison. Neither change invalidates the single-metric theorem.

A genuine Weyl rescaling $g\mapsto\Omega^2g$ keeps the null directions and unparameterized null geodesics, while massive proper times and generally curvature change. If it is used as an invertible field redefinition, transform the full action, units and measuring apparatus. Changing only the matter coupling can yield a distinct theory. Dimensionless clock or cone ratios specify what the comparison measures. [Faraoni & Nadeau](https://arxiv.org/abs/gr-qc/0612075)
