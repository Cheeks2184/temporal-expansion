# Does a neutral catalytic scatterer leave the charge gas ideal?

**LV1/D47.** The [registered test at dfb9629](../ROADMAP.md) asks whether the same short-range interaction can generate a state-selective collision and have zero equilibrium effect at finite detector density. This matters because the [neutral clock](354-neutral-catalytic-clock.md) uses the unperturbed partition density to predict its transition scale. Work at fixed positive temperature with distinguishable massive Boltzmann carriers and mobile neutral detectors in three dimensions. Retain the mixed two-body cluster term, with the volume large compared with the range and thermal wavelengths. Pair conversion fixes opposite charge chemical potentials separately from the elastic detection scattering. The two-body origin of the second virial coefficient is established. [Uhlenbeck and Beth](https://www.sciencedirect.com/science/article/pii/S0031891436803462) · [Beth and Uhlenbeck](https://www.sciencedirect.com/science/article/pii/S0031891437801895)

## One relative Hamiltonian for collisions and equilibrium

For either carrier sign take h=p²/(2m_r), where m_r is the reduced mass. Tensor this with the three degenerate detector levels and add λ U(r) times the Hermitian exchange matrix on that sign's single allowed edge. Its two off-diagonal entries are one, and its eigenvalues are +1,−1,0. The same real smooth compactly supported nonzero U of energy dimension enters both charge sectors; λ is dimensionless. The internal sign exchange and time reversal relate the two collision directions, for Maxwellian relative velocities. The first Born amplitude for changing the detector state is proportional to λ times the Fourier transform of U at the momentum transfer. Hence a thermal average over an open set of momenta gives a positive transition rate of order λ² in weak coupling. This statement assumes the sign-selective interaction and equal level energies. The relative spectral problem also determines the equilibrium weight.

Write β=1/T and f(λ)=Tr exp[−β(h+λU)] in a finite periodic box. After dividing by the three equally weighted detector states, the change of the relative trace is

    Δ = [f(λ)+f(−λ)−2f(0)]/3
      = (βλ²/3) ∫₀^β dt Tr[e^(−(β−t)h) U e^(−th) U] + O(λ⁴).

Differentiating the Gibbs trace twice gives the integral, using cyclicity. In the eigenbasis of h each summand is a positive Boltzmann weight times |U_ij|². A nonzero potential makes the coefficient strictly positive. The same differentiation about any finite λ, using the eigenbasis of h+λU, proves strict convexity in the box. Thus a cancellation of the first-order diagonal trace does not cancel the two-body partition shift.

For a single localized U the large-box second-order coefficient is finite and remains positive. With plane waves the trace integral has integrand ∫d³p d³p′/(2π)⁶ exp[−(β−t)E_p−t E_p′] |Û(p−p′)|². Gaussian integration over one momentum leaves a bounded factor proportional to β⁻³ᐟ² times |Û|² times a Gaussian in the momentum difference, also at the two endpoints t=0,β. These properties follow for the specified smooth finite-range potential. The infinite-volume weak-coupling conclusion uses the relative trace *difference*, with the extensive free trace canceled.

## What changes in a dilute material?

For species i let λ_i=√(2πβ/m_i) be its thermal wavelength with ℏ=1. The center-of-mass partition density is λ_CM⁻³ and λ_carrier³ λ_detector³/λ_CM³=λ_r³. In terms of the free activity densities a₊=z exp(x), a₋=z exp(−x), and a_D including the detector degeneracy and rest energy, the pair contribution to p/T is

    K(T) a_D(a₊+a₋),        K(T)=λ_r³ Δ.

Here Δ denotes its large-volume relative excess. The coefficient K has volume units and is positive at weak nonzero coupling for this microscopic realization. Differentiating the grand pressure with respect to log activities counts the particles. At fixed physical detector density d and charge chemical potential the two carrier densities are a₊(1+K d), a₋(1+K d) to mixed second order, dropping higher density clusters. Replacing a_D by d in this mixed term changes only higher orders. Conversely at fixed densities the mixed interaction contribution to the Helmholtz density is −T K d(n₊+n₋) at this order. In a comoving cell d=D/V, so the change in the inferred neutral pair scale is volume dependent. An independent constant recalibration of z cannot remove it for all volumes in this dilute model.

The same microscopic interaction produces a transition probability and an equilibrium correction at order λ², with different thermal weights. A collision coefficient measured at a single temperature is insufficient to infer the full virial response without further scattering information. This calculation does not give the order-density correction to the recorded cycle rate; consistent many-body kinetics and changes in the thermal balance could also affect it. It establishes failure of the exact *ideal-partition* premise for this potential, with a controlled trace-density limit available. Extra diagonal potentials can change the result and are new inputs. A spectator vacuum term is unconstrained by either calculation.

**Assessment.** This supplies a two-body material cost of the neutral readout on the specified Hamiltonian. An equally equipped Einstein comparator gives the same cluster term and collision channel. Absolute cosmological viability, a universal clock rate, the full negative rolling pressure and a calibrated vacuum subtraction are open. No observation or formal proof was added.

The [referee](../reviews/2026-12-09-transfer/finite-clocks-virial-and-publication.md) independently derived the mixed normalization and proposed resolving the thermal state weights of the two active levels and the spectator level. This would distinguish an instantaneous internal measurement from an asymptotic collision record.
