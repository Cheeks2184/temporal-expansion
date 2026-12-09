# Review of note 247 · Delayed ordinary pressure and exterior curvature

**Revision examined** `e04f77af0bd6a7320884c9bb02a04e5dea2e5e45`. **Independent reviewer** GPT-6.2 Astra, high reasoning effort. **Decision** Accept the signed coefficient as conditional mathematics for LV2/D42. The new distinction is that the incoming geometry, dark state and full stress history can agree while an internal ordinary-matter preparation differs. The strongest qualification is that this preparation already carries the future choice. The construction gives no operation that selects between the solutions after their complete physical histories agree. [Note 247](../../research/247-delayed-ordinary-pressure.md)

### Independent stress and constraint checks

Write jᵢ = −Tₙᵢ for normal momentum density, θ for expansion, and Δ for the plus preparation minus the minus preparation. In the minus preparation change field variable to −Z. The two actions in these variables have opposite interaction signs and identical incoming fields. In the common past the interaction vanishes identically. The mass, gradient, mixed momentum and anisotropic stresses are even under the original field reflection. This remains true during backward evolution when the bump develops a velocity. The field sign is locally distinguishable given a sign-sensitive probe. Reflection fails to be a symmetry of the full potential once T is positive. At activation the radiation compensation makes the Hamiltonian constraint spatially constant. All initial momentum densities vanish. A varying radiation pressure and a nonzero scalar gradient stress are compatible with those constraints and are common to the pair.

Write Π for a scalar's normal velocity and use the definitions u = N₀(t−t₀) and D = 2λvʳG(z). At leading order the Klein–Gordon force gives ΔΠ_T = −(D/v)uʳ and ΔΠ_Z = −2λvʳG′(z)uʳ⁺¹/(r+1) in the reflected variables. Common Hubble damping, spatial derivative terms and lapse acceleration enter their differences later. In particular the common Π_Z starts at order u and the gradient difference of Z starts at order r+2. The trigger loses kinetic energy D uʳ as the potential gains D uʳ. Their pressures each change by −D uʳ. Thus the first stress difference is isotropic, ΔSⁱⱼ = −2D δⁱⱼ uʳ + O(uʳ⁺¹), and ΔE has zero coefficient at order r.

Two further components check this cancellation. Integrating the trigger velocity gives ΔT = −(D/v)uʳ⁺¹/(r+1) at leading order. Its gradient and the reflected Z velocity each contribute +(∂ᵢD)uʳ⁺¹/(r+1) to the momentum density. Their sum is exactly what momentum conservation requires for the gradient of the leading pressure. Normal energy conservation then gives ΔE_ord = 2θ₀D uʳ⁺¹/(r+1) + O(uʳ⁺²), since the divergence of the flux enters one order later than the pressure work. This agrees with the linear variation of the Hamiltonian constraint on the isotropic initial slice, δE = (2/3)M²θ₀ δθ at this order. Spatial curvature and the dark density first vary at higher order.

### Winding, lapse and the measured coefficient

Let c = 3/[M²(r+1)(r+2)], h = c uʳ⁺², and let D̄ denote the initial proper-volume mean. Raychaudhuri gives Δθ = (r+2)cD uʳ⁺¹ + O(uʳ⁺²) from −ΔRₙₙ = 3D uʳ/M². In the difference equations for the spatial metric and lapse a time integration intervenes before either field can feed back into this term. Spatial derivatives of fixed smooth profiles preserve its time order. The leading changes follow directly by expanding the winding-rate quotient around its initially constant weights and integrating the normal-coordinate lapse equation of [note 219](../../research/219-remote-plane-curvature.md).

| Quantity at common u | Leading difference |
| --- | --- |
| k/N₀ | −2A(r+2)c D̄ uʳ⁺¹/N₀² |
| ln\|K_clock\| | −2A D̄ h/N₀² |
| N | (N₀²−A)(D−2D̄)h/N₀ |
| ln s | (D−2D̄)h |
| ln √γ | D h |

Each remainder is one power of u higher, for fixed B. The entries allow two independent conservation checks. The variation of the winding integrand s√γ divided by its initial value is 2(D−D̄)h, with zero integral. The averaged fractional variation of the charge weight N²√γ/s is +2A D̄ h/N₀², canceling the multiplier variation in Q. The winding number itself is exactly conserved. Its rate constraint changes the multiplier.

In the homogeneous exterior D=0. Substitution in ρ ∝ |K_clock|N/s gives zero coefficient of h. Substitution in p ∝ K_clock s/N gives Δp = −4p₀ A D̄ h/N₀² to this order. At fixed u the two proper times differ by the integral of ΔN/N₀, of order r+3. Each proper time equals u+O(u²), so comparison at equal elapsed proper time preserves the first differing coefficient. The exterior remains homogeneous before causal contact for each prescribed multiplier history. There Z=0 is an exact solution because G(0)=G′(0)=0, and the homogeneous trigger obeys a³ dT/dτ = v with a(0)=1. Radiation redshifts as a⁻⁴. At fixed u the scale factor has no order-r+2 difference there, by the last row of the table. Proper-time conversion preserves this cancellation. The ordinary exterior trace therefore contributes zero at this order, including the rolling trigger's kinetic trace. The local Einstein trace yields

    ΔR(τ) = 36 p₀ A D̄ τʳ⁺² / [N₀² M⁴(r+1)(r+2)] + O_B(τʳ⁺³).

The coefficient is negative for λ>0 on the stated branch. It vanishes for zero integrated source. An equal-time gauge shift cannot remove an invariant evaluated on the marked radiation worldline with the clock zero fixed at activation.

### Local readout, regularity and scope

An initially comoving pair of freely falling test masses in the homogeneous exterior measures relative acceleration per unit proper separation, ä/a, in the infinitesimal-separation limit. In this flat isotropic patch R=6(ä/a+H²). The local Friedmann constraint puts the H² difference above order r+2 because the total exterior density agrees through that order. Thus Δ(ä/a) has **one sixth of the displayed Ricci coefficient** at the same proper time. This gives an operational check using a single tidal component; a finite instrument still needs a baseline, a clock, calibration, and sufficient pre-contact sampling time and sensitivity. Displacement integrates the already high-order acceleration difference twice. No detector data or noise floor were supplied. Gravitational-compass reconstruction from relative accelerations has independent primary precedent. [Puetzfeld and Obukhov](https://arxiv.org/abs/1511.08465v2)

The switch max(T,0)ʳ has only r−1 continuous derivatives across zero. Compactness and a uniform transverse crossing give one common interval on each side. On the future side the interaction has a smooth polynomial extension through activation, so sufficiently regular one-sided developments justify the Taylor coefficients and the stated remainders. Two-sided differentiation through order r would be invalid. This review assumes the classical developments and their one-sided regularity as in the note. An analytic switch vanishing on a past open interval would vanish locally throughout. A smooth switch flat at activation would require a different test since every finite Taylor coefficient of the switch vanishes. The torus is finite, and the prescribed homogeneous trigger kinetic energy is extensive. The coefficient scales as 1/B for a fixed proper bump and fixed background. Its fixed-box remainder gives no detectability or finite nonzero response in the infinite-volume limit.

### Relevance, prior art and judgments

**Relevance and novelty.** Decisive for the narrowed finite-torus locality question, supporting for cosmological viability. The delayed ordinary-source construction is a corollary of the compact constraint response with a new matched stress history. Barvinsky and collaborators analyzed the canonical branches of generalized unimodular gravity. Nesterov derived explicit spatial delocalization in its parametrized action. These supply prior art for global dependence. Neither primary record located in this search supplied this delayed scalar preparation and proper-time coefficient. [Barvinsky et al.](https://arxiv.org/abs/1903.09897v1) · [Nesterov](https://arxiv.org/abs/2505.13548v1)

| Judgment | Independent verdict |
| --- | --- |
| Empirical viability | Open for the compact response. There is no measured curvature, instrument error model, or absolute observational comparison here. |
| Predictive superiority | A specified common-multiplier local evolution predicts zero pre-contact exterior contrast for these matched exterior data. The global theory predicts the coefficient above. This is an untested theoretical discriminator. GR with the identical constrained material, winding and initial data predicts the same coefficient. |
| Explanatory superiority | Unsupported for this construction relative to that GR baseline. Both accounts supply the global dark constraint, its scales and charges, the radiation compensation, and the two scalar fields with the same potential and prepared data. The calculation derives the curvature response from these inputs and removes no independent cosmological premise. |
