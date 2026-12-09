# 310. Which initial states can a thermal mass calibration capture?

**LV2/D42.** States that become massless at a distinguished shape change the spectrum in the [periodic torus test](308-thermal-torus-shape.md). In the low-energy type II examples of Liu and Partouche, extra light multiplets give a positive thermal scalar mass, proportional to temperature. The [registered question](../ROADMAP.md) at 5f5f8f4 asks how far that restoring effect reaches for a finite displacement or launch speed in an expanding bath. Consider a one-dimensional trajectory with masses g|φ|. This is a local effective spectrum motivated by an enhanced-symmetry locus. A single radial field with this light spectrum does not model both shears of the torus. Including a shape-dependent massive tower, a second light direction or a curved moduli metric changes the capture problem. No four-dimensional compactification with all moduli stabilized is assumed. The reference prediction comes from Einstein gravity with the same canonical scalar, bath and preparation. [Liu and Partouche, conifold and non-Abelian loci](https://arxiv.org/abs/1111.7307)

## Fixed entropy sets the depth of the thermal minimum

Use natural units and dimensionless scale factor a. In flat radiation-dominated spacetime let η be conformal time and a=Aη with A>0. Work to leading order in the medium's backreaction on that prescribed expansion. Give the bath a neutral massless component with effective energy degeneracy d₀>0 and additional d_B real bosonic and d_F fermionic on-shell polarizations with the common mass, counting antiparticles. Use zero chemical potentials, fast equilibration and reversible exchange with a homogeneous canonical scalar of zero bare potential. Assume the zero-temperature vacuum terms have been matched. The calculation tests the thermal response; unpaired ordinary matter thresholds would be separate inputs.

Set q=aφ, τ=aT, and S=a³s, the fixed entropy per external comoving volume. Let F(q,τ)=a⁴f(φ,T) be the thermal free energy in these variables. It is the sum of −C₀τ⁴ and the usual three-dimensional free Bose and Fermi thermal integrals with energy √(p²+g²q²), using comoving p. Here C₀=π²d₀/90. Define the comoving bath energy by

    U(q,S) = max_{τ>0} [F(q,τ)+τS],        −F_τ(q,τ)=S.

The heat capacity is positive. For S>0 and finite q, the neutral component ensures a finite temperature solution. For q>0 the derivative of each massive excitation's free energy with respect to mass is the integral of its positive occupation times m/E. The envelope derivative U_q=F_q is strictly positive. The minimum is at zero and its even reflection covers q<0. With C₁=π²(d_B+7d_F/8)/90 the two exact levels are

    U(0,S) = 3(S/4)^(4/3)(C₀+C₁)^(−1/3),
    U(∞,S) = 3(S/4)^(4/3) C₀^(−1/3).

Indeed 0<τ≤(S/4C₀)^(1/3) and the massive contributions to both entropy and free energy tend to zero exponentially at large |q|. Sending q to infinity here concerns the ratio g|φ|/T. It need not send a dimensionful field outside its local patch. The radial curvature at zero is g²τ₀²(d_B/12+d_F/24), from the thermal integrals of 1/p times the Bose or Fermi occupation, with τ₀=(S/[4(C₀+C₁)])^(1/3). Symmetry makes F_qτ vanish at zero. Dividing by a² recovers the positive physical squared thermal mass proportional to T².

## Escape criterion in a radiation background

Varying the bath at fixed entropy gives the same force as differentiating f at fixed T and then inserting its entropy-matched temperature. The scalar equation in conformal time is φ″+2(a′/a)φ′+a²(∂f/∂φ)_T=0. The factor a³ relating the physical force to F_q and the identity a″=0 give

    q″ = −U_q(q,S),       E = q′²/2 + U(q,S) = constant.

The initial conformal speed is q′=a′φ+aφ′. A resting physical launch generally has nonzero q′. The directly specified criterion uses this combination and the initial entropy. It includes the changing temperature of the massive plasma along the orbit.

* If E<U(∞,S), both turning points are finite. Away from the trivial minimum the even potential gives a periodic conformal motion. The physical φ tends to zero as a⁻¹ with bounded oscillations in q. The ratio g|φ|/T=g|q|/τ(q,S) oscillates with fixed extrema.
* At E=U(∞,S) the outward branch eventually runs to |q|→∞ with |q′|→0. Any initially inward branch crosses the minimum and exits on the other side. Since |q′| tends to zero, |q|/η→0. The physical displacement therefore tends to zero while the gap in units of bath temperature diverges.
* If E>U(∞,S), the conformal speed tends to √[2(E−U(∞,S))] in magnitude. Consequently |φ| tends to a nonzero constant √[2(E−U(∞,S))]/A. The high-speed trajectories retain a continuous memory of their launch. At q=0 the critical squared speed is exactly 2[U(∞,S)−U(0,S)].

The dimensions of E are energy per comoving volume in these units. Its value includes the boundary term from rescaling a minimally coupled scalar. The physical density and pressure sourcing a Friedmann calculation would instead be

    a⁴ρ = (q′−a′q/a)²/2 + U(q,S),
    a⁴p = (q′−a′q/a)²/2 − F(q,τ).

Any independent dominant radiation and an independent vacuum contribution must also be included. The physical scalar kinetic term differs from q′²/2. Thus E cannot be substituted for a⁴ρ when estimating backreaction. For instance at a q=0 threshold launch the kinetic fraction relative to the bath is [(1+C₁/C₀)^(1/3)−1]; it can be small. This gives a parametrically inexpensive launch when d₀ is large compared with the additional degeneracy. A controlled finite interval still requires small stress corrections throughout it. In an exact evolving geometry the conformal equation has the extra force (a″/a)q. Late-time claims above concern the prescribed radiation solution. A positive vacuum density, dissipative friction, or freeze-out of rare heavy particles can invalidate extrapolation. A viable material must establish its reaction rates relative to expansion and the rate of mass change, and bound nonthermal production near a zero of the mass.

**Judgments.** The specified equilibrium bath derives a finite basin in launch energy. The symmetry locus is a local scale selector for captured trajectories in proper field units, with a distinct limiting gap relative to temperature. It does not select a finite ordinary mass or a rolling density universally. Both descriptions require the field normalization, spectrum, coupling g, neutral entropy and preparation, the radius of validity of the light-state mass law, vacuum matching and the radiation background. Equal-input gravity predicts the same threshold. The actual occupations, reactions, nonlinear gravitational history and an ordinary instrument remain untested. Explanatory superiority for the restricted lapse law is open only with a physical map to that law and its stress. A finite-temperature well in this material alone supplies no such map.

**Resting launches and equilibration.** For an initially resting scalar, E=U(qᵢ,S)+qᵢ²/(2ηᵢ²). It increases strictly with |qᵢ|. At any fixed nonzero but small proper displacement, a sufficiently late resting launch exceeds the threshold. On a positive escaping branch the conformal speed decreases from qᵢ/ηᵢ and remains positive. Thus 0<φ≤φᵢ throughout, entirely inside the original proper-field patch. The near-locus physical oscillation rate is √U″(0)/a. Reversible equilibrium requires sufficiently rapid redistribution of the changing populations even during a passage through g|φ|≲T, and accumulated friction must be small over the claimed time. Expansion alone cannot enforce either condition.

On the critical outward orbit put x=g|q|/τ∞. The leading Boltzmann pressure gives U∞−U proportional to x^(3/2) exp(−x), so η grows as exp(x/2)x^(−3/4). Above threshold x instead grows linearly in η. For stable particles with only pair annihilation and a nonrelativistic rate coefficient proportional to 1/m², the equilibrium chemical rate divided by H scales as η x^(−1/2) exp(−x). It vanishes on either outgoing tail. The freeze-out value and subsequent scalar motion need a kinetic calculation. In a self-gravitating radiation history E′=(a″/a)qq′, so a finite margin relative to its integrated change is needed near threshold. [Independent derivation and kinetic counterexample](../reviews/2026-12-09-transfer/exchange-cover-and-thermal-capture.md)
