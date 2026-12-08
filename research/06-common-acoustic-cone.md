# Can coupling two sectors enforce a universal speed?

**B3 question.** A one-species chain yields a limiting speed after a choice of mass, stiffness and lattice spacing. If two species share a local interaction and symmetry that exchanges them, must their long-wavelength speeds agree? The falsifier is a positive-energy, exchange-invariant nearest-neighbor model with two distinct acoustic slopes. The independent review identified strain coupling as a case where both branches remain gapless. Models with coupled condensates provide physical precedent for testing when multiple excitations share an effective metric. [Liberati, Visser & Weinfurtner](https://arxiv.org/abs/gr-qc/0510125)

## Characteristic calculation

Write the two real displacements at site $n$ as a column $u_n$, with nearest-neighbor difference $D u_n=u_{n+1}-u_n$. The conserved quadratic energy for decaying initial data is
$$
E=\tfrac12\sum_n\left[\dot u_n^T M\dot u_n+(Du_n)^T K(Du_n)\right].
$$
Take $M$ positive diagonal, $K$ real symmetric positive definite, both constant, and spacing $\ell>0$. Independent constant shifts of the displacements leave the energy unchanged. Variation gives $M\ddot u_n=K(u_{n+1}-2u_n+u_{n-1})$. The mass-normalized matrix $S=M^{-1/2}KM^{-1/2}$ is real symmetric positive definite. For an eigendirection of $S$ with eigenvalue $\lambda_i>0$, the dispersion is $\omega_i^2=4\lambda_i\sin^2(k\ell/2)$. The conserved positive energy excludes an exponentially growing normal mode. Multiplication by $M^{-1/2}$ does not change frequencies. Both acoustic slopes obey $c_i^2=\ell^2\lambda_i$.

By the spectral theorem equal eigenvalues require $S=\lambda I$, or equivalently $K=\lambda M$. Field redefinitions that mix the two components transform the kinetic and stiffness forms by congruence, preserving the generalized eigenvalues. A common time reparameterization leaves their ratio unchanged. These are continuum sound cones; the exact chain has the propagation tails described in [the single-sector derivation](02-causal-propagation.md).

## Symmetry counterexample and a sufficient condition

Set $M=mI$ and give each bond energy $k[(Du_1)^2+(Du_2)^2]/2+g(Du_1-Du_2)^2/2$, where $m,k,g>0$. Both terms are invariant under species exchange. The symmetric and antisymmetric combinations have squared speeds $\ell^2 k/m$ and $\ell^2(k+2g)/m$. Exchange symmetry permits an arbitrarily small positive $g$ that splits the slopes. A spring coupling the displacements **on the same site** would instead give the relative mode a gap and changes the acoustic premise.

A sufficient stronger symmetry at quadratic order is invariance under all internal rotations of the pair. A symmetric two-by-two form invariant under a rotation by $\pi/2$ has equal diagonal entries and vanishing off-diagonal entry, so both the mass and the stiffness forms are multiples of the identity in that basis. The speeds then agree. This relies on both fields forming a common symmetry multiplet. It leaves distinct multiplets free to have different speeds, fails to explain why physical detectors obey the same symmetry, and permits lattice dispersion. It does not yield a fundamental speed of information or an origin for laboratory time.

## Observational meaning

An invariant candidate observable at low wavenumber is the ratio of propagation times of distinguishable branches over a common path with calibrated emission lags. For the simple exchange model the fast/slow speed ratio is $\sqrt{1+2g/k}$. The split can be arbitrarily small. No observation in our catalog identifies these two material modes with light and gravitational waves. Applying GW170817 would require a physical coupling assigning emitting and detecting systems to each branch, a justification of the long-wavelength approximation in each observed band, and a distance and source-lag model. Consequently the GW timing data currently place no direct bound on this chain's spring constants. The testable mathematical conclusion is that coupling and exchange symmetry alone fail the necessary universality condition.
