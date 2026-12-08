# Does a long cosmological gravitational wave require common material speeds?

Independent review by GPT-6.2 Astra at high effort for B2/D3-J, based on revision `43eb849` and the accompanying soft-scattering proposal. The discriminant is an adiabatic tensor consistency relation on a rolling background with two demonstrably different scalar principal cones. The stronger test asks whether even the full late-time two-point functions and their leading shear responses can agree. No observational inputs or parameter search enter.

### A rolling solution with freely specifiable propagation speeds

Take Einstein gravity with metric g of signature −+++, tensor light speed one, and a canonical homogeneous field φ with exponential potential proportional to exp(−√(2ε)φ/M), where M is the reduced Planck mass and 0<ε<1. The scalar-dominated solution has −Ḣ/H²=ε, φ̇=√(2ε)MH and a(η)=A(−η)⁻ᵖ, p=1/(1−ε), in conformal time η<0. For example H=1/(εt) and the required positive potential along the solution is M²(3−ε)H². The unit covector u=−dφ/√(−g⁻¹(dφ,dφ)) is defined throughout the open rolling patch. This avoids assigning a finite canonical rolling stress to exact de Sitter.

For each of two independent shift-symmetric spectators add

    S_i = (Z_i/2) ∫vol(g) [(uᵘ∂ᵤχ_i)² − c_i² (gᵘᵛ+uᵘuᵛ)∂ᵤχ_i ∂ᵥχ_i].

Choose constant positive Z_i, 0<c₁<c₂≤1 and zero classical spectator backgrounds. Their stress and clock source then vanish on the background. Covariance gives total stress conservation. The two quadratic scalar equations are diagonal because any variation of u multiplies two spectator gradients. In an orthonormal clock frame the equations have principal part ∂ₜ²−c_i²∇². Both kinetic and gradient energies are positive there. The tensor action is Einstein's and its quadratic propagation speed is one. The action prescribes independent couplings to the clock, providing exactly the freedom a successful common-cone argument would have to eliminate. Independent kinetic weights for extra fields on a rolling clock are established features of the multifield effective theory. [Senatore and Zaldarriaga](https://doi.org/10.1007/JHEP04%282012%29024)

### Identical late spectra and responses

For canonical variables v_i=a√Z_i χ_i the mode equation is v_i″+[c_i²k²−p(p+1)/η²]v_i=0. Choose the positive-frequency short-wavelength state v_i≈exp(−ic_i kη)/√(2c_i k) and a common Fourier convention. The Hankel mode has index ν=p+1/2. Its small-argument limit gives the prime two-point coefficient (with the momentum delta function removed)

    P_i(k) = 2^(2ν−2) Γ(ν)² / [π A² Z_i (c_i k)^(2ν)].

For p=1 this formula reduces to the familiar formal massless limit H²/(2 Z_i c_i³ k³); the rolling solution itself uses ε>0. Choose Z₁c₁^(2ν)=Z₂c₂^(2ν). The asymptotic equal-time two-point functions then agree at every finite k in the linear regime. A finite band suffices and avoids an assumption of finite all-space massless field variance. The two speeds still differ. Changing the normalization of an unmeasured field could already hide an amplitude, so the amplitude match by itself carries no physical identification claim. Even unequal calibrated amplitudes would obey the same fractional shear response.

Let the constant long tensor be γᴸ in g_ij=a²(exp γᴸ)_ij. It is transverse-traceless, frozen, and adiabatic to leading order in its soft momentum. There is no linear anisotropic stress on the homogeneous solution. The transformation x̃=exp(γᴸ/2)x removes it at this order. The Jacobian equals one, so the primed short-scale power changes to P_i(|exp(−γᴸ/2)k|) in the original coordinates. Differentiation gives

    δP_i = −(1/2) γᴸ_ij k_i ∂P_i/∂k_j
         = ν P_i γᴸ_ij k̂_i k̂_j.

For a helicity component with γ_ij=e^s_ij γ^s and per-helicity power P_γ, contraction with the long mode yields the leading squeezed primed correlator divided by P_γ(q). Its coefficient is −e^s_ij k_i∂P_i/∂k_j /2 (using real polarizations). The result uses the dimensionful Fourier power, including the k⁻³ factor in the scale-invariant limit. Dropping that factor would give the wrong response. The calculation explains why the matching powers also have matching leading mixed bispectra. It does not predict a local measured quadrupole from a spatially constant coordinate shear. [Maldacena's original tensor consistency relation](https://arxiv.org/abs/astro-ph/0210603v5) · [Adiabatic tensor conditions beyond single-field inflation](https://arxiv.org/abs/1605.08424)

### What would discriminate and what the argument establishes

At subhorizon wavelengths and fixed spatial wave number in common matter units, a locally sourced packet travels at c_i in the clock frame. Equivalently, the unequal-time short-mode correlation has a phase c_i k(η−η′) in the adiabatic oscillatory regime. Amplitude rescaling preserves that relative phase. Such a measurement needs a coupling that creates and reads the species against a shared clock and ruler. The counterexample concerns tree-level fluctuations, their long adiabatic tensor, and finite intervals with a regular timelike clock. It does not require that the two fields be observable today, nor that reheating, nonlinear interactions or loops preserve matching spectra. If adiabaticity fails, the quoted consistency relation itself needs revision.

**Verdict.** The leading tensor shear identity is compatible with unequal propagation speeds even when the background, late two-point functions and leading squeezed coefficients coincide. It therefore cannot substitute for the full vector Ward identity for scattering in a stationary vacuum. The latter constrains factorized residues on individual hard legs; the former follows from how spatial coordinates label an equal-time correlator. GR with the same preferred medium and spectator actions recovers the example immediately. Empirical and predictive assessments are unchanged; explanatory superiority for obtaining common speeds from this adiabatic identity is unsupported. The connection is decisive for this particular proposed transfer and a corollary of established tensor consistency and multifield theory. To reopen the route, derive an additional condition on short-distance poles or the clock-dependent kinetic operators and show that it removes the independent c_i while the clock continues to roll. [Flat scattering premise](https://arxiv.org/abs/1704.05071)
