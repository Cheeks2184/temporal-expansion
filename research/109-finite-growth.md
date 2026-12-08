# Matter growth and the Weyl potential on the fitted lapse history

**D42 gains a finite-wavelength prediction under a specified growing mode.** At redshift 0.5 and comoving wavenumber 0.03 Mpc⁻¹, the derivative of the matter contrast with respect to ln a is 2.41% smaller than in flat ΛCDM with the same present matter density and Hubble constant. Changing the scalar rest sound speed to one while holding the history fixed changes this derivative by less than one part in a million there. Most of this particular signal is an expansion-history effect. At larger wavelengths the gravitational potential is appreciably more sensitive to the pressure law and to the entropy data. These are linear transfer functions on a dust-plus-scalar background. [Decision rules at 7c96727](../predictions/finite-growth.md) · [Independent Newtonian-gauge calculation](../reviews/2026-12-08-research-cells/growth-derivation.md)

**Model and boundary.** Use the [native Planck distance fit](106-native-planck.md) for the late parameters. Collect all the fitted matter into one conserved pressureless fluid, drop radiation and neutrino stresses and impose spatial flatness. Photons used as ideal light rays respond to the same metric. In this auxiliary universe extend dust domination to the initial boundary and normalize the comoving matter density contrast D to D/a→1. A common infinitesimal Fourier amplitude may multiply every perturbation at each k. This convention controls the growth comparison. It does not specify a curvature spectrum or a measured σ₈. The dust continuation into the radiation era cannot supply that spectrum.

**Evolution.** Work in synchronous gauge comoving with dust. Then D is the gauge-invariant dust comoving density and D′=−h′/2 for the synchronous trace h. Primes here denote d/d ln a. With ℋ=aH/c in Mpc⁻¹, define q=k/ℋ, j=(ln ℋ)′, S=δₓ/u, V=ℋθₓ/k², u=1+w and b=cₛ²−cₐ². θ is the conformal velocity divergence. For a time-slicing shift the density and velocity change, while u(S+3V), the scalar comoving density contrast, is invariant. Transforming the rest pressure gives δpₓ/ρₓ=u(cₛ²S+3bV). Conservation and the Einstein trace yield

    D″ + (1+j)D′ = (3/2)[Ωm D + Ωx u(S+3cₛ²S+9bV)]
    S′ = D′ − q²V − 3b(S+3V)
    V′ = (j−1+3cₛ²)V + cₛ²S.

Here j=1−3(Ωm+Ωx u)/2, cₛ²=−w/(κ−1) and cₐ²=(1+κ)w. The scalar and dust carry no shear, so the Weyl potential equals either Bardeen potential. The comoving Poisson constraint gives its transfer W=Φ/Φᵢ=[D+(Ωx/Ωm)u(S+3V)]/a, with Φᵢ=−3Ωm₀(H₀/c)²/(2k²). This is a local Fourier potential. A shear observation also needs a source distribution and a line-of-sight projection. [Perturbation equations](https://arxiv.org/abs/astro-ph/9506072) · [Rest-pressure transformation](https://arxiv.org/abs/1004.5509)

At early a, initialize D=D′=a. The regular adiabatic mode has S=s a, V=v a to first order, where (1+3b)s+9bv=1 and (5/2−3cₛ²)v=cₛ²s. This branch has vanishing leading relative entropy on superhorizon scales in Newtonian gauge. Requiring bounded normalized density and velocity removes the two past-divergent homogeneous scalar solutions. A regular metric alone would impose a weaker prior. For a separate finite-epoch solution, restart at a=0.5 with S increased by D and the other three Cauchy data fixed. The energy constraint adjusts the spatial curvature. This selects another solution from that epoch forward. It models neither a physical sudden injection nor a measured primordial entropy amplitude.

| z | k (Mpc⁻¹) | D | D′ | W | D′ for matched ΛCDM | W for unit rest speed |
|---:|---:|---:|---:|---:|---:|---:|
| 0.5 | 0.003 | 0.601776 | 0.449824 | 0.902668 | 0.460924 | 0.902666 |
| 0.5 | 0.03 | 0.601776 | 0.449823 | 0.902665 | 0.460924 | 0.902664 |
| 0 | 0.0003 | 0.778672 | 0.413215 | 0.799299 | 0.415151 | 0.798249 |
| 0 | 0.003 | 0.778525 | 0.410885 | 0.786225 | 0.415151 | 0.780432 |
| 0 | 0.03 | 0.778405 | 0.409028 | 0.778535 | 0.415151 | 0.778421 |
| 0 | 0.1 | 0.778403 | 0.409001 | 0.778415 | 0.415151 | 0.778404 |

At z=0 and k=0.003 Mpc⁻¹ the entropy boundary gives W=0.778918, a 0.93% decrease from the adiabatic lapse value. At k=0.03 Mpc⁻¹ the independently distance-fitted vacuum gives D′=0.401757 today, reversing the sign of the contrast obtained with the matched-density vacuum. Parameter fitting and normalization therefore matter even for its sign. The exactly matched k-essence action gives the same (w,cₛ²,δp) and the same solution for identical data by uniqueness of the finite-a linear initial-value problem. There is no independent origin discriminator in that comparison. [Action with spectator matter](https://arxiv.org/abs/2011.06521)

**Checks and scope.** Evaluate u directly to preserve enthalpies far below floating-point precision relative to one. The registered outputs change by less than 10⁻⁷ fractionally on moving the start from 10⁻⁸ to 10⁻⁹ and halving the step. The finite-epoch sound oscillations required a finer step after a=0.5. The independent Newtonian solution checks the Hamiltonian constraint and reproduces the growing results at its four scalar endpoints. The remaining test requires a physical early transfer, velocity normalization and survey covariance. D3-A, D3-L and D3-J stay open. [Offline calculation](../experiments/finite_growth.py)
