# 742 · A fraction error outlasts the pair transition

**LV2/P1.** [Protocol e910a23](../predictions/clock-pair-memory.md). Use [622](622-clock-thermal-rate.md)'s ideal thermal history, with a separate barotropic photon and equilibrium pair fluid after instantaneous neutrino decoupling. Take the leading k→0 coefficient of nonzero scalar modes per unit curvature. The induced material is passive. For the Einstein and kinetic equations see [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) and [Bashinsky and Seljak](https://arxiv.org/abs/astro-ph/0310198). This comparison concerns the changing equation of state within a specified species list.

## Leading equations

Use primes for d/d ln a, x=k/ℋ, r=−ℋ′/ℋ=(1+3p/ρ)/2 for the total radiation, w_i=ℋθ_i/k², h=1+Φ, S=Φ−Ψ. Separate barotropic energy conservation gives [δρ_i/(ρ_i+p_i)]′=3Φ′ at leading order. Thus each density ratio is 3h, because the compensated launch densities in [741](741-clock-kinetic-split.md) vanish at order zero and Φ starts at −1. The normalized adiabatic incoming mode has the same integration constant. The Einstein energy and momentum constraints imply total enthalpy-weighted velocity −h. Each individual Euler row w_i′=−(r+1−3c_i²)w_i+3c_i²h+Ψ is consistent with w_i=−h, since the quadrupole itself is order x². The common velocity holds initially for each branch.

For f=ρ_ν/ρ after the split, S=3f F₂/x² and F₂′=(8/15)x²w_ν+O(x⁴). Since f′/f=2r−2, the changing factors in f/x² cancel except for dilution by a⁻². Hence

    h′=1−(2+r)h+S,       S′=−2S−(8/5)fh.

Before decoupling set the streaming fraction to zero and keep neutrinos in the homogeneous density and heat capacity. Start the regular control at ln(3 MeV/T)=−14 with h=1/3,S=0 in that extrapolated bath. Even a unit error in h there decays by at least exp(−2·13) to the split by entropy conservation and r≥1/2. After the split differences contract in the maximum norm because the row sums with absolute off-diagonals are negative. The numerical start is a mathematical approximation with the same restricted species list, without a physical assumption of equilibrium up to that temperature. Match total density and velocity on the local 3 MeV surface and start the free hierarchy isotropically in the fluid frame. Each daughter has the same curvature there. Separate Newtonian density perturbations need not be continuous across an unperturbed coordinate time.

## Endpoint at a=10⁻⁶

Run python -B -m experiments.clock_pair_memory. The [driver](../experiments/clock_pair_memory.py) uses the [same equilibrium integrals](../experiments/lepton_weak_freezeout.py) as 622 and changes time to ln(3 MeV/Tγ), multiplying the rows by heat capacity over three times entropy density of the coupled bath. The asymptotic free fraction is .40587340782. At a=10⁻¹⁰ the incoming (h,S)=(.31590063,−.08704904) is replaced by (0,0) for the reset. Pure radiation controls have h=1/(3+.8f), S=−.8fh.

| Reset minus control | Φ | Ψ | Weighted velocity | 10⁻⁸ |
|---|---:|---:|---:|---|
| Final fraction, regular | +1.0511·10⁻⁹ | −2.3327·10⁻⁹ | −1.0511·10⁻⁹ | pass |
| Fixed .40, regular | −.00042569 | +.00085137 | +.00042569 | fail |
| Same changing bath, incoming | −4.19·10⁻¹¹ | −3.89·10⁻¹¹ | +4.19·10⁻¹¹ | pass |

Maximum movement is below 6.8·10⁻¹⁴. The fixed-fraction miss is present even for an ideal instantaneous decoupling prescription. The fraction depends on the species, electron mass and decoupling temperature. The present photon temperature cancels from the fraction but sets the epoch of the transition. The difference between the pure radiation controls follows algebraically from their stationary values.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-pair-memory.md). The failure concerns replacing one bath by another. It does not invalidate 736's nonlinear solution within the prescribed .40 model. The leading coefficient supplies no error bound at a measured wavenumber. Noninstantaneous heating, pressure corrections, matter and the dark readings remain open. Ordinary GR with the same radiation has identical transfer here. No empirical exclusion, predictive advantage or explanatory saving follows.
