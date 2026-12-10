# 449. Electron lepton composition through neutron–proton freeze-out

**LV2/P1.** Can weak interactions read the [energy-compensated composition](447-lepton-energy-amplitude.md) left invisible by relativistic thermometry? In the registered external-bath calculation, the neutron fraction responds to electron flavor even when the pair energy is exactly uniform. A single spatial mean can nevertheless agree with the unperturbed value while a nonzero Fourier mode of the squared degeneracy survives. The charge condition and flavor history matter. [Registration](../predictions/lepton-weak-freezeout.md) · [Pitrou et al., weak rates and BBN](https://arxiv.org/abs/1801.08023) · [Incomplete decoupling and freeze-out](https://arxiv.org/abs/1912.09378)

## Thermal state and kinetic equation

Prepare locally homogeneous patches at photon temperature Tᵢ=3 MeV with the same baryon-to-photon ratio. Heavy nonrelativistic nucleons are test particles, electrons and positrons have zero chemical potential, and neutrinos are ultrarelativistic. For the electron pair take ξ=μν/Tν and a temperature multiplier r=[1+30ξ²/(7π²)+15ξ⁴/(7π⁴)]⁻¹/⁴. After instantaneous decoupling set Tν,e=r Tᵣ, Tᵣ=Tᵢ[sγe(T)/sγe(Tᵢ)]¹/³. The other two pairs have ξ=0 and Tν=Tᵣ. Free redshift keeps the electron pair energy equal to the reference pair at every epoch. Entropy of the ideal photon–electron plasma gives sγe a³ constant. The Friedmann source is ργe+3(7π²/120)Tᵣ⁴. This is the common radiation-dominated limit for both models. The [early expansion bound](167-restricted-bbn-expansion.md) controls the direct change of dark density at common thermal state. It does not address corrections from plasma, matter or flavor kinetics.

Use all six charged-current directions at tree level with static nucleons. For electron/positron physical momentum p and E=√(p²+mₑ²), integrate dp p²Eν² times the occupied initial and empty final lepton factors. In n→p the three terms are (1−fₑ)(1−fν̄) for E<Q, (1−fₑ)fν for E>Q, and fₑ₊(1−fν̄) for all E. The first two use Eν=|E−Q|, the third Eν=E+Q. Reversing the occupations gives the three p→n terms. Normalize the common matrix element using neutron beta decay in vacuum with lifetime 879.4 s. This is the Born approximation; radiative, recoil and nuclear-rate corrections would enter an abundance analysis.

Let X=nₙ/(nₙ+nₚ), u=log(Tᵢ/Tγ), and λ↓,λ↑ denote proper n→p and p→n rates. Solve

    dX/du = (dt/du) [λ↑(1−X) − λ↓X],
    dt/du = (dργe/dT)/(3Hsγe).

The time factor follows from s′=(dρ/dT)/T and entropy conservation. Start at the local stationary fraction λ↑/(λ↓+λ↑). Compare patches on the same photon-temperature event. The stated local patch approximation assumes negligible gradients, conversion backreaction on the radiation bath, and transport between patches. It prescribes the incoming flavor state; oscillations and flavor repopulation could change it.

## Registered response

Write F(ξ)=X(Tγ,ξ). The table gives centered differences at ε=0.01, with the even coefficient defined as half the second derivative in the zero-step limit. Each entry is an absolute fraction per the indicated power of dimensionless ξ.

| Tγ (MeV) | F(0) | Signed response per ξ | Even response per ξ² |
| ---: | ---: | ---: | ---: |
| 1.0 | 0.256387 | −0.194657 | +0.039517 |
| 0.7 | 0.216542 | −0.177656 | +0.044283 |
| 0.4 | 0.178675 | −0.160335 | +0.048831 |
| 0.2 | 0.159742 | −0.150700 | +0.050562 |

At the final event the even coefficients for ε=0.04, 0.02 and 0.01 are 0.050513, 0.050552 and 0.050562. All fine-step and numerical resolution screens pass, and the final coefficient exceeds 10⁻⁴. Conditional on the supplied baths, an initial fraction shift of 0.1 leaves less than 1.5×10⁻¹² at 0.2 MeV for each tested composition. This follows by integrating exp[−∫(λ↑+λ↓)dt] for the difference of the two solutions. The equal-temperature control gives λ↑/λ↓=exp(−Q/T−ξ) to 7×10⁻¹⁶ relative; extrapolating the bath to 0.1 keV reproduces the vacuum lifetime normalization to 3×10⁻¹¹. The spectator-flavor control is exact in this model: moving the compensated pair to a flavor absent from the charged currents fixes H, both electron rates and their initial stationary fraction, hence all X events.

## A spatial-mean counterexample

Let ξ=c+ε cos θ on a periodic uniform-baryon photon slice. Write F=F₀+Aξ+Bξ²+⋯ at the final event. At c=0 the odd response averages away and the even response shifts the mean by Bε²/2 at leading order. A free homogeneous c changes the conclusion. The derivative of ⟨F(c+ε cos θ)⟩ with respect to c at the origin is A. For nonzero A the implicit function theorem gives a smooth c(ε)=−Bε²/(2A)+O(ε⁴) keeping the mean exactly F₀ for sufficiently small ε. Smoothness follows from the positive temperatures, Fermi functions and regular finite-time rate equation. The evidence for a nonzero A here is numerical. The complex second-harmonic coefficient of ξ² is exactly ε²/4 at any c. For ε=0.04, c=0.00026841234 leaves a mean residual 1.3×10⁻¹³ on 24 equispaced phases; the surviving coefficient is 0.000400. The analytic existence argument and finite quadrature check have different scopes.

This freedom changes mean electron lepton number. If that number is independently fixed to zero, the charge-neutral symmetric preparation c=0 retains the even response. Near zero the mean charge is locally monotone in c, since the charge density is proportional to Tν³(π²ξ+ξ³). A second independent observable with a different ratio of signed to even response could likewise test this cancellation. Additional flavors and their mixing require an explicit physical preparation and transport model.

**Reproduction and judgments.** Run `python -m experiments.lepton_weak_freezeout` with NumPy 2.5.5, SciPy 1.18.1 and one numerical thread. The [driver](../experiments/lepton_weak_freezeout.py) doubles the Gaussian integration order from 48 to 96 and the log-temperature grid from 81 to 161 nodes. The calculation is conditional, computed, supporting, corollary, pending independent review. A neutron fraction at 0.2 MeV is a kinetic diagnostic. An observational bound needs flavor transport, a nuclear network, spatial selection and calibrated light-element abundances. The finite-mass transfer from note 445 also requires a map from electron flavor to the late massive eigenstate. Empirical adequacy and predictive superiority remain open. GR with identical material, baths and reaction laws gives identical responses. Neither the abundance nor the lepton amplitude was independently supplied by the κ=2 action.
