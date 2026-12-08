# Does the soft clock argument survive on an accelerating background?

**B2 and D3-J.** There are two different soft limits to test. A very long cosmological tensor acts as a spatial shear. A graviton can also be soft relative to a hard particle while both remain well inside the Hubble radius. Neither operation alone enforces the common clock cone of [stationary vacuum scattering](135-soft-clock.md) in the following explicit rolling medium. No fit or new observation enters.

Take a canonical scalar φ with exponential potential proportional to exp(−√(2ε)φ/M) in Einstein gravity. The scalar-dominated flat solution has 0<ε=−Ḣ/H²<1, φ̇=√(2ε)MH and a(η)=A(−η)⁻ᵖ with p=1/(1−ε). Normalize u=−dφ/√[−g⁻¹(dφ,dφ)]. For each of two shift-symmetric fields χ add

    Sχ = (Z/2) ∫vol(g) [(u·∂χ)²−c²(g⁻¹+uu)(dχ,dχ)].

Give them constant Z>0, unequal speeds 0<c₁<c₂≤1 and zero classical backgrounds. Their background stress and clock source vanish. The independent positive kinetic and gradient terms give local propagation at each c, while Einstein tensors have speed one. Such clock-dependent kinetic couplings are allowed by covariance. No mass, readout or universal coupling is assumed for these test species. [Multifield effective action](https://doi.org/10.1007/JHEP04%282012%29024)

### A shear measures the slope of a spectrum

For v=a√Z χ the mode equation is v″+[c²k²−p(p+1)/η²]v=0. Choose the short-wavelength positive-frequency state. Writing ν=p+1/2, the late-time power with the Fourier delta function removed is

    P(k)=2^(2ν−2) Γ(ν)²/[πA²Z(ck)^(2ν)].

Set Z₁c₁^(2ν)=Z₂c₂^(2ν). The two late powers then agree on any finite band. A frozen adiabatic tensor changes gᵢⱼ to a²(exp γ)ᵢⱼ. Removing its constant shear maps k to exp(−γ/2)k with unit Jacobian. Thus δP=−γᵢⱼ kᵢ ∂P/∂kⱼ /2=νP γᵢⱼ k̂ᵢk̂ⱼ. Both species have the same leading squeezed tensor response despite their different speeds. The spatially constant shear itself is locally removable. The equality concerns Fourier correlators in the stated coordinates. [Original tensor consistency relation](https://arxiv.org/abs/astro-ph/0210603v5) · [Conditions on the long mode](https://arxiv.org/abs/1605.08424v2) · [Independent mode calculation](../reviews/2026-12-08-primary-fit/cosmo-soft.md)

Finite-time dynamics can separate the species. For ε=1/2 the Hankel index is 5/2 and the exact ratio P(k,η)/P(k,0⁻) is 1+(ckη)²/3+(ckη)⁴/9. After normalizing the late amplitude, the ratio of the two quadratic coefficients at the same time is c₁²/c₂². Equivalently, short-wavelength unequal-time phases depend on ck(η−η′). A transfer to a measurement requires readout couplings, a shared clock and ruler and control of the initial state.

### Local energy exchange survives the short-wavelength limit

Write E_I=(δSχ/δI)/√(−g). Diffeomorphism invariance gives ∇ᵤTᵘᵥ=Eχ ∂ᵥχ+Eφ ∂ᵥφ, with the last tensor index lowered. On shell for χ the clock still appears. In local inertial coordinates set φ=φ_background(t+π), neglect expansion during propagation, and work to first order in π. Then u⁰=1 and uⁱ=−∂ᵢπ to that order. The interaction is −Z(1−c²)χ̇ ∇π·∇χ. Varying π produces a spatial divergence. The full stress including the clock is conserved.

For hard local momentum p and energy E=c|p|, the clock vertex on a wave carrying soft momentum q is proportional at leading order to Z(1−c²)E p·q. In a factorized external leg the inverse propagator is proportional to ZE(ω−v·q), v=∂E/∂p. For generic directions the ratio is finite and nonzero when H≪|q|≪|p| in tensor-speed units. The small clock vertex can therefore contribute at the order of the contracted tensor Ward identity. This is a local expansion with slowly varying background, without a cosmological scattering matrix or an on-shell clock quantum at the graviton momentum. The extra insertion removes the inference that a tensor-only identity must close on the hard species. [Independent local Noether calculation](../reviews/2026-12-08-primary-fit/medium-ward.md)

**Empirical and predictive judgments.** Agreement of the leading late spectra or tensor response cannot discriminate these two speeds. Different finite-time spectra and propagation phases are conditional predictions, with no data scored here. **Explanatory verdict.** The ordinary covariant rolling-medium baseline reproduces both counterexamples with freely prescribed cᵢ. Cosmological coordinate symmetry alone cannot replace the stationary scattering premise. A further symmetry must control the clock insertion or restrict the independent spatial kinetic operators before this route can explain common material clocks on an accelerating solution.
