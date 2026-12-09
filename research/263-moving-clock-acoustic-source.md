# Can the rolling scalar's self-interaction cancel its acoustic source?

**LV2/D42.** At a fixed regular epoch of the restricted theory, freeze the local square-root coefficient and the background velocity, retaining its finite sound speed. Compare the quadratic stress with the [canonical scalar at rest](254-radiation-beat-source.md). The decisive local test is the coefficient of the conserved metric source at an exact radiation difference frequency after including the particular second-order scalar solution. A cancellation would invalidate transfer from the resting control even before solving the compact cosmological problem. The [fixed-winding projection](260-quadratic-winding-mode.md) permits the use of the matched local scalar for the inhomogeneous quadratic equations with admissible matched data.

## Completing the scalar solution in the matter frame

Use a locally inertial matter frame, signature −+++, and freeze the scalar Lagrangian to −T√D with D=1−χ̇²+|∇χ|², χ=√A φ, T>0. The uniform solution is χ=vt with c²=1−v²>0. T has energy-density units and χ has length units. Frequencies and wavevectors below use proper matter time and length. This retains the highest derivative terms of the local material problem at a fixed epoch. It also defines an exact probe scalar problem on flat spacetime.

Use the flat ambient boost t′=(t−vχ)/c and Y=(χ−vt)/c only to solve the scalar equation. Matter and the radiation readout stay in their original frame. Then t′=ct−vY and χ=vt+cY. The action for the normal graph Y(t′,x) is even in Y about its static plane. Through quadratic order Y solves the free wave equation when its independently added second-order wave vanishes. If u(t,x)=cY₁(ct,x), the actual matter-frame graph through degree two is

    χ = vt + u − (v/2c²) ∂ₜ(u²),     ü = c²Δu.

The last term is the induced scalar solution. The quadratic action for u has time kinetic coefficient T/c³, so the canonically normalized first-order field is q=√(T/c³) u. The boost solution and its equivalence to a field redefinition are established. Gravity and the radiation do not possess this ambient boost as a symmetry. [Grall, Jazayeri and Stefanyszyn, section 4.2](https://arxiv.org/abs/2005.12937) · [Mizuno, Arroja, Koyama and Tanaka](https://arxiv.org/abs/0905.4557)

## The acoustic numerator in the frozen system

For the scalar metric stress put S=T₀₀+ΣᵢTᵢᵢ. Its exact flat expression is T[(1+2h)/√D−3√D], h=|∇χ|². At h=0 and χ̇=v, its derivatives with respect to velocity and h are

    S_v/T=v(c⁻³+3c⁻¹),    S_vv/T=c⁻³+3c⁻⁵,    S_h/T=−v²/(2c³).

Take positive-frequency q components Qᵢ exp(i kᵢ·x−iωᵢt), ωᵢ=c|kᵢ|, and their reality partners. For K=k₁−k₂ and ω=ω₁−ω₂ the coefficient of S is B Q₁Q₂*, where

    B=(1+3/c²)ω₁ω₂ − v² k₁·k₂ + v²(1/c²+3)ω².

The three terms come from S_vv, S_h and the particular solution in S_v, respectively. The coefficient is positive for positive input wavenumbers: the first two terms alone are at least (2+2c²)|k₁||k₂|. For c=1 it becomes the 4ω₁ω₂ of note 254. The stress so completed is conserved to the retained order in the scalar amplitudes. In the frozen weak-gravity calculation at first order in 1/M₄² the source numerator of radiation curvature at ω²=|K|²/3 is B Q₁Q₂*/(6M₄²), using the Ricci and constraint equations of note 254. Linear metric forcing of radiation is order 1/M₄² for fixed material stresses, and products of first-order forced radiation and metric perturbations are of higher order in that expansion. An independent incoming radiation wave is excluded. This ordering is a probe calculation and does not by itself bound cosmological corrections at finite wavenumber.

An exact lattice example away from the resting limit sets k₁=(4,3,0)k₀ and k₂=(2,0,0)k₀ in a cubic torus, k₀>0. Then |k₁|=5k₀, |k₂|=2k₀, |K|=√13 k₀. At c²=13/27 one has ω=3ck₀=|K|/√3. This speed occurs at ra⁶=14/13 on the restricted background, where the linear dark and radiation sound speeds differ. Reflection-related components with momenta −k₁ and −k₂ and the same positive frequencies make standing input profiles with zero net momentum in the flat probe. Their mutual difference at positive frequency lies at −K. They do not cancel the positive-frequency term at K. The argument uses Fourier modes on the whole torus; a monochromatic continuously driven oscillation does not define a freely outgoing packet.

**Assessment.** In the frozen normal-graph calculation the cubic dynamics about the moving background give a positive addition to the difference-frequency source. This closes a specific possible cancellation. A cosmological amplitude still requires compact data satisfying the Einstein and winding constraints, a finite propagation and overlap interval, removal of incoming radiation sound, both metric potentials, and a quantitative estimate for coefficient drift, fluid response and packet leakage. The regular plane and its constant T solve the probe equations; a nonconstant reconstructed coefficient in FLRW does not inherit the boost solution exactly. Neither a scattering cutoff nor an observational preference has been measured. GR supplied with the same rolling material and gravity has the same local numerator and that equality derives no clock scale.

The [independent referee](../reviews/2026-12-09-transfer/moving-acoustic-and-compact-scale.md) obtains B=(1136/27)k₀² for this integer pair and checks the retarded-pole normalization. A finite-time comparison also needs the integrated frequency mismatch, which can grow as the frequency drift times the square of the overlap duration.
