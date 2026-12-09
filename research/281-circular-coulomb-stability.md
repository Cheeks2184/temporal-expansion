# Does the radial degree of freedom stabilize the circular material orbit?

**LV2/D42.** In the local trace square-root completion of [note 280](280-coulomb-action-stress.md), compute the actual coupled phase and radius eigenfrequencies. A positive gap at zero wave number is insufficient. A growing mode with physical wave number and growth rate both well above H on the regular accelerated branch would obstruct using this circular preparation as smooth dark energy. The calculation is local, classical and at leading order in slow expansion. Canonical spinning fields exhibit a related instability. [Boyle, Caldwell and Kamionkowski](https://arxiv.org/abs/astro-ph/0105318v2) · [Kasuya](https://arxiv.org/abs/astro-ph/0105408v4)

## Two physical modes

Freeze a circular orbit of proper radius R and angular frequency ω at charge density n=ℓ=I. Put s=n/v, F=√(T²+v²/R²), h=√(1−R²ω²). The double root of the radial momentum and the action derivative give R=(v/T)s√(1+s²), ω=(T/v)(1+s²)^(−3/2). The orbital speed s/(1+s²) never exceeds one half. Perturb within the orbital plane by R→R+σ and θ→ωt+π. Reflection in the orbital plane makes this a closed linear subsystem. A single growing solution in this subsystem suffices. Use physical wave number k and local proper time. Write L₀(R,ω)=−Fh+v/R and evaluate at L₀,R=0. The quadratic density is

    2L₂=A(σ̇²−|∇σ|²)+Bπ̇²−D|∇π|²+2Cσπ̇+Uσ²,
    A=F/h,  B=FR²/h³,  D=FR²/h,  C=∂R∂ω L₀,  U=∂R² L₀.

All three kinetic or gradient coefficients A,B,D are positive. Charge is n=∂ωL₀. At fixed local charge the radial frequency squared is (C²/B−U)/A. Directly, the second radial variation of the frozen Hamiltonian at fixed n has positive oscillator frequency ω: the regular radial frequency ∂E/∂J at J↓0 equals the circular angular frequency. Equivalently expanding pᵣ² about its double root gives ωᵣ=√(T²−E²)/[R(E+v/R)]=ω. Along the circular family dn/dω=B−C²/U. These identities and D=n/ω yield

    K² ≡ U/A = [3s²/(1+s²)] ω²/h²  > 0.

For example, avoiding division by U, differentiate L₀,R=0 to get U(dR/dn)+C(dω/dn)=0 and n=L₀,ω to get C(dR/dn)+B(dω/dn)=1. Elimination gives dω/dn=−U/(ABω²) using the fixed-charge radial gap. Substituting the explicit dω/dn proves the expression for K.

For a mode of squared proper frequency z the exact frozen dispersion relation in this plane is

    z² − [ω²+(1+h²)k²] z + h²k²(k²−K²) = 0.

It follows by varying L₂, including the term linear in the phase velocity. Thus for 0<k<K there is exactly one negative z, despite the positive homogeneous radial gap. The small-k slope of the lower branch is −3s²/(1+s²), obtained here from the microscopic wave equations. It equals the averaged dp/dρ on this circular preparation. The high-k characteristics have squared speeds 1 and h². The low-k growth is a physical instability rather than loss of high-frequency hyperbolicity.

## Reach of the local result

At s=1 the material has p/ρ=−1/2, h²=3/4 and K²=2ω². At k=ω/2 the quadratic gives z₋/ω²=(23−√865)/32, hence a growth rate about 0.45ω. If the effective theory resolves that wave number and temporal scale and H/ω is sufficiently small, the instability acts within a Hubble time. Coefficients vary only by order H/ω over one growth time in a slowly expanding background. For a compact interval around s=1 with a parametrically large separation, a comoving Fourier mode initially well inside the band remains there for many growth times. Metric perturbations sourced by this material are parametrically suppressed at subhorizon k in a regular Einstein background with ordinary nonnegative densities and no large cancelling vacuum terms. This is a local instability criterion. Its nonlinear endpoint, abundance, possible decay and actual history need a preparation and a dynamical calculation.

**Judgments.** This calculation obstructs a stable, rapidly rotating circular background of the specified three-scalar trace action in the resolved band through the transition. It establishes no empirical exclusion of the constrained κ=2 action, which has different perturbation dynamics. Ordinary gravity with the same material gives the same mode. There is no predictive advantage from the tied background. A calculable stable eccentric state, a different independently motivated spatial response, or a physical cutoff and averaging window that consistently change the conclusion would reopen the construction. A UV cutoff below the orbital frequency requires a new justification for the orbit dynamics itself.

The [independent matrix calculation](../reviews/2026-12-09-transfer/coulomb-action-stress.md) gives γ/ω=0.44759365 at s=1 and k=ω/2. The [eccentric return map](282-eccentric-coulomb-stability.md) addresses the suggested change of orbit.
