# How much momentum does a single zero-mass passage transfer?

**LV2/D42.** The [test at 6d66127](../ROADMAP.md) asks whether the failure of uniform dilution in [note 323](323-dilute-mass-crossing.md) forces an order-one change in the classical crossing. Specify one real free scalar χ with mass squared g²φ², the ideal incoming vacuum and a prescribed homogeneous φ=vt with v≠0. The metric is Minkowski over the calculation. Use c=ℏ=1, b=g|v|, s=√b t, q=p/√b. The dimensionless positive-frequency mode y=b¼χₚ obeys y″+(q²+s²)y=0 with Wronskian i for y,y*. Its cosmic use needs H|t_match|≪1 and a nearly linear collisionless trajectory. The in-vacuum is fixed by extending the ideal sweep to negative infinity; a finite launch is a separate initial-state problem. [Kofman et al., Appendix A](https://arxiv.org/abs/hep-th/0403001v2) · [Boyle, Finn and Turok](https://arxiv.org/abs/1803.08930)

## Stress and mass force in one prescription

For one momentum the energy is (|χ̇ₚ|²+ω²|χₚ|²)/2, with ω²=p²+m²(t). Its derivative is (∂ₜm²)|χₚ|²/2. One explicit flat-space energy subtraction at a fixed positive mass μ uses Ω²=p²+μ² and δ=m²−μ². Subtract Ω/2+δ/(4Ω)−δ²/(16Ω³) from the energy and 1/(2Ω)−δ/(4Ω³) from |χₚ|². The subtractions are regular at p=t=0. They cancel the divergent large-p terms of the adiabatic vacuum at fixed t, and their derivatives obey the same work equation. The first derivative correction to the instantaneous energy is order p⁻⁵ or smaller. Differences from another finite reflection-symmetric local potential or constant kinetic normalization cancel between opposite endpoints on this linear flight. This calculation uses the homogeneous energy and the corresponding scalar force; it does not compute a renormalized spatial pressure in curved spacetime.

It follows that the finite energy difference Δρ=ρ(+T)−ρ(−T) equals ∫₋ᵀᵀ g²φv〈χ²〉ren dt. At first order the reaction impulse on the canonical modulus is −Δρ/v. The change of its kinetic energy cancels Δρ to this order. A finite normalization or potential can affect the trajectory *within* the interval, even when the endpoint work is invariant.

## Keep the phase of the produced pairs

Let E,O be the real even and odd solutions with E(0)=O′(0)=1 and E′(0)=O(0)=0. For y=A E+B O one may take the incoming mode proportional to Dν(−(1−i)s), ν=−1/2+iq²/2. The large negative s frequency normalization fixes the squared proportionality constant to exp(−πq²/4)/√2. The cylinder-function values and derivative at zero, followed by Γ(z)Γ(1−z)=π/sin πz, give A*B=[exp(−πq²/2)−i]/2. The imaginary part checks the canonical normalization. [Parabolic cylinder function definition and values at zero](https://dlmf.nist.gov/12.2)

The symmetric difference removes both diagonal mode energies. With dimensionless positive endpoint S the remaining integrand before the measure is

    Δe(q,S) = exp(−πq²/2) [E′O′+(q²+S²)EO] .
    ∂ₛ Δe(q,s) = 2s exp(−πq²/2) E O,    Δe(q,0)=0.

Integrate with q²dq/(2π²) to obtain Δρ/b². The second line computes the integrated force directly. It retains the coherent terms that assigning each produced particle its late rest mass discards. For any real solution X at s>0, the derivative of its positive energy ε=(X′²+(q²+s²)X²)/2 is sX²≤2sε/(q²+s²). Applying this to E and O and using Cauchy–Schwarz gives |E′O′+(q²+S²)EO|≤(q²+S²)/q for q>0. The resulting upper bound on the absolute omitted integral above q=8 is below 4.6×10⁻⁴⁴ at both surfaces. The zero mode is regular.

| S | Δρ/b² | Mass times asymptotic yield, in b² | Absolute work residual, in b² |
| ---: | ---: | ---: | ---: |
| 4 | 0.0162535894815 | 0.0161257672166 | 1.4×10⁻¹⁷ |
| 8 | 0.0325912366873 | 0.0322515344332 | 2.8×10⁻¹⁶ |

The [replay](../experiments/finite_crossing_work.py) evaluates the endpoint bilinear and separately integrates the force along the same modes. Refining momentum quadrature from 64 to 96 points and time-integration tolerances changes the displayed energy or work by less than 4.7×10⁻¹⁴. The mass-only column uses b|T| times the asymptotic number density b³ᐟ²/(2π)³. It is an approximation at finite time. The numerical agreement of the energy and work is a conservation check under the same prescription.

**Comparison.** At S=8 the signed fractional reaction on the incoming velocity is −0.03259124 g². A weak coupling can make the net first-order transfer small even though the outgoing soft modes have order-one occupation. The matching time, common mass coupling and prepared state are physical inputs. The crossing does not calibrate a nonzero cosmological volume or predict return, escape, an observational score or a protected vacuum. Equal-input semiclassical gravity has the same response. The remaining viability question is the self-consistent displacement and stress through the passage, including any finite potential fixed by the chosen microscopic theory.

Time reversal on the prescribed even mass history interchanges the in and out vacua and reverses the endpoint work. A reflection-invariant state (for example the equal statistical mixture of these two vacua) has even 〈χ²〉 and zero symmetric-interval impulse despite the nonzero simultaneous-occupation bound of note 323. This limiting case makes the incoming-state dependence explicit.
