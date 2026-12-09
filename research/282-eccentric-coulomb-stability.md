# Does eccentricity remove the growing material wave?

**LV2/D42.** The [circular calculation](281-circular-coulomb-stability.md) leaves a regular eccentric preparation as a possible escape. At a fixed physical volume, compute the linear evolution over the entire orbit. A real positive Floquet exponent proportional to nonzero physical wave number k on each regular eccentric orbit would close that escape in the rapid-orbit, resolved-wave regime. No time-averaged fluid perturbation law is assumed. The comparison is with the same planar material equations of [note 280](280-coulomb-action-stress.md) in ordinary GR. Long-wave self-resonance and pressure derivatives on oscillating backgrounds have precedents. [Hertzberg et al.](https://arxiv.org/abs/1408.1396)

## One nontrivial shear in the orbit map

Use the reflection-invariant plane, 0<ℓ<I and regular periapsis, with the volume frozen and physical momenta per proper volume. There is a smooth local action-angle chart on the regular compact invariant torus of the central problem: radial action J, angular action ℓ, and angles θᵣ, θₗ. The energy is E(I), I=J+ℓ. The symplectic one-form in these variables is I du+ℓ dg up to a differential, with u=θᵣ and g=θₗ−θᵣ. On the orbit u advances at Ω=E′(I)>0, and g is constant. Over the period P=2π/Ω the unperturbed linearized canonical map in (u,g,I,ℓ) is

    M₀ = 1 + P E″ eᵤ eᵢᵀ ,

where eᵢ is the unit vector of action I. This Jordan block expresses the period change under a change in I. The two neutral directions describing orientation within the plane and angular action are retained. The local chart is periodic around the orbit, so its linearized map and the Cartesian monodromy have the same multipliers.

At quadratic order in an in-plane Fourier perturbation of wave number k, the gradient energy at fixed canonical momenta is k²G(t)|δφ|²/2, G=F/h with h=√(1−|φ̇|²). This follows by differentiating the Legendre transform with respect to the squared spatial gradient at fixed momentum, or by expanding the trace square root directly on the homogeneous orbit. The canonical perturbation δφ includes its dependence on *all four* action-angle perturbations. For the initial vector eᵤ the unperturbed solution is constant in these coordinates, with δφ=φᵤ=φ̇/Ω. Writing M(k)=M₀+k²M₁+O(k⁴), the I equation integrated over P therefore gives

    eᵢᵀ M₁ eᵤ = −∫₀ᴾ G |φᵤ|² dt = −P I/Ω .

Indeed p=Gφ̇ and ∮p·dφ=2π(J+ℓ) because both original angles complete a turn. The variation of constants has no feedback from unperturbed changes in the other coordinates into the I row. The full evolution depends analytically on k² over a finite period with smooth coefficients.

## Splitting the unit multipliers

Put λ=1+k b. For fixed b≠0 the determinant of λ−M(k), divided by k⁴, tends to

    b² [b² − P E″ eᵢᵀ M₁ eᵤ].

For example, factor kb times the identity minus k²M₁+O(k⁴) out of the determinant, then apply the rank-one determinant lemma to the single shear in M₀. The term proportional to 1/k cancels since eᵢᵀeᵤ=0. This argument allows all matrix elements involving the two other neutral directions. The two nonzero limiting roots are real and simple because E″<0. Real smooth coefficients and the implicit function theorem give real multipliers 1±kP√(−I E″/Ω)+O(k²). The growing one has exponent

    lim(k→0⁺) log λ₊/(kP) = √(−I E″/Ω) = √[3 I²/(I²+v²)].

The coefficient is independent of eccentricity for every fixed regular orbit. At I=v its value is √(3/2). It agrees with the small-k limit of the circular dispersion derived without using this chart. The remainder need not be uniform as ℓ/I approaches zero or one. No conclusion about a collision orbit or the full spectrum at finite k follows from this limit.

**Physical scope.** For long wavelengths relative to the orbit time, the frozen solution has a growing in-plane wave. On a compact regular family near I=v with an effective theory admitting an intermediate band H≪k≪Ω, the local growth rate can exceed H. Use of the frozen Floquet exponent for an expanding solution additionally requires slow parameter drift compared with the growth and control of mode transport; the exact multipliers above refer to the frozen system. Fragmentation time and measured cosmological consequences require initial power, a cutoff and propagation in the expanding geometry. Changing eccentricity alone cannot make any of these frozen orbits linearly stable at all wavelengths. A different spatial response or a non-orbital state would change the question. The restriction concerns this material implementation and gives no empirical score or stability verdict for the constrained κ=2 theory. Identical matter in GR gives identical evolution.

## Which spatial completions can change this coefficient?

There is a stronger restriction on the proposed escape by changing the spatial response. Grant minimally coupled Lorentz scalar fields with a local first-derivative Lagrangian L(φ,X), Xⁱʲ=−gᵘᵛ∂ᵤφⁱ∂ᵥφʲ, a regular homogeneous Legendre transform, twice continuously differentiable L with identical homogeneous restriction L(φ,wwᵀ) at all nearby positions and velocities w, and the same closed planar subsystem. For a time-shift displacement δφ=φ̇ δu/Ω, the spatial-gradient part of the quadratic Hamiltonian at fixed momentum is

    k² (∂L/∂Xⁱʲ) φ̇ⁱφ̇ʲ (δu)²/Ω²
        = k² (p·φ̇)(δu)²/(2Ω²).

Here pᵢ=2(∂L/∂Xⁱʲ)φ̇ʲ with the symmetric matrix differential. The Legendre transform cancels changes of velocity induced at fixed momentum. This identity supplies exactly the matrix element used in the splitting proof. Other gradient entries can change, including finite-wave-number dispersion and transverse speeds. Every completion in this class preserves the long-wave coefficient. In particular a determinant instead of the trace square root, agreeing as a Lagrangian on this whole homogeneous neighborhood, cannot stabilize this mode by altering its spatial gradients alone. Independent spatial background gradients, new dynamical degrees of freedom changing the homogeneous monodromy, singular constraints, or nonlocal responses require their own test.

The [independent referee](../reviews/2026-12-09-transfer/eccentric-coulomb-stability.md) falsified the stronger version based only on equal frozen trajectories. On the planar annulus let α=dθ for the azimuth and add q√(αᵢXⁱʲαⱼ) on a neighborhood where angular velocity is positive. In homogeneous mechanics this is qθ̇, a locally exact derivative with nonzero period 2πq. Frozen trajectories and energy at fixed velocity persist while the averaged pressure changes by qΩ. The tangent-gradient matrix element is then −P(I+q)/Ω at the original orbit. Even small q changes the growth coefficient. Keeping the restricted averaged stress and period integral rules out this particular counterexample. Equal-input GR reproduces both versions. The [first referee](../reviews/2026-12-09-transfer/coulomb-action-stress.md) independently derived the eccentric trace result and tested the Cartesian variational equations. [Numerical return map](../experiments/coulomb_orbit_monodromy.py)

At I=v=T=1 and eccentricity 0.85, the Cartesian replay at 7,000 RK4 steps gives γ/k=1.21479237, 1.22222565 and 1.22411306 for k/Ω=0.05, 0.025 and 0.0125. Halving the resolution changes the last ratio by 0.00000025. The limiting prediction is 1.22474487. This checks one noncircular family member and the units of the exponent.
