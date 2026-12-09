# 306. Can a gas with quantized electric and magnetic charges select a bulk scale?

**LV1/D49.** A black hole's extremal mass can depend on the scalar measured far from its horizon. A population of such objects then exerts a force on that bulk scalar. The [registered test](../ROADMAP.md) at d16f78a asks whether the bulk coupling loses its initial-value dependence under expansion and whether the selection survives a vacuum shift. The comparison is ordinary Einstein gravity with the same scalar, charges and initial conditions. This tests a mechanism for selecting a scale relative to a reference material. It does not assume the scale already enters a lapse law. [Mass dependence and gas approximation](https://arxiv.org/pdf/hep-th/0409226v2) · [First law with a varying asymptotic scalar](https://arxiv.org/abs/hep-th/9607108)

## Which scale does the force select?

Use the four-dimensional Einstein-frame action with reduced Planck mass M, canonical scalar φ and Maxwell kinetic term −exp(−2λφ/M)F²/4. Take λ=g₂/2=1/√2 in the source convention, and set c=ℏ=1. In a fixed comoving volume let A and B be the two positive rest-density coefficients at a=1, including charge normalization, M and the unsigned electric and magnetic occupations. Their dimension is mass to the fourth power. Give each species zero net charge and neglect interactions, annihilations, peculiar speeds and changes of occupation. This is the source's dilute gas approximation to separate electrically and magnetically charged objects. Its point-particle use does not resolve the cores of the single-charge extremal solutions.

    ρ_g = a⁻³[A exp(λφ/M) + B exp(−λφ/M)]
        = a⁻³ 2√(AB) cosh[λ(φ−φ*)/M],
    φ* = M ln(B/A)/(2λ).

At fixed φ and particle numbers the total gas energy in the cell is independent of its volume. Its pressure is zero. The force in the canonical scalar equation is −∂ρ_g/∂φ. The gas gains energy at rate ∂φρ_g φ̇ in addition to its dust dilution, exactly balancing the scalar energy exchange. The kinetic energy of the homogeneous scalar has pressure +φ̇²/2. At the minimum the physical ratio of unit electric and magnetic masses follows their relative charge calibration times B/A. For example, unsigned counts (2,8) and (4,4) of equally normalized unit charges admit neutrality separately and have the same product. The minimum gas density is identical and the preferred scalar differs by M ln 4/(2λ). Charge quantization permits both states. An independently chosen equality of the populations would select the self-dual value of the coupling in these units.

## Does the expanding solution reach the minimum?

Set x=(φ−φ*)/M and linearize about the resting minimum at fixed occupations. The change in gas energy starts at x², and scalar kinetic energy is quadratic. With the independent dust abundance and expansion branch fixed, the linear homogeneous metric perturbation sourced by this displacement therefore vanishes. Proper time obeys

    ẍ + 3H ẋ + λ² ρ_g(φ*) x/M² = 0.

In flat dust expansion let f be the constant gas fraction of total dust. Then H=2/(3t) and λ²ρ_g/M²=4λ²f/(3t²). The two powers of t have exponents (−1±√(1−8f/3))/2. For every 0<f≤1 all solutions decay to the population-dependent minimum. At f=3/8 the repeated power t⁻¹ᐟ² gains a logarithm in the second solution; above this fraction the damped motion oscillates in ln t. As f tends to zero convergence becomes arbitrarily slow.

Now add an independent positive constant energy density Δ, holding the matter law and occupants fixed, and initialize the small displacement at rest at dust–vacuum equality. Put H_Δ²=Δ/(3M²), u=3H_Δ t/2 with big bang at t=0. Then ρ_dust=Δ/sinh²u, H=H_Δ coth u and u₀=asinh 1. Normalize the linear displacement by its nonzero initial value to obtain y(u₀)=1 and y′(u₀)=0. The exact linear equation is

    (sinh²u y′)′ = −(2f/3)y.

Until a first zero, y decreases and lies between zero and one. Integrating the equation twice bounds its total decrease by (2f/3) times the integral of (s−u₀)/sinh²s from u₀ to infinity. Integration by parts evaluates that integral as u₀−ln(2 sinh u₀)=ln[(1+√2)/2]. This bound is below one, so no first zero exists and the monotone limit satisfies

    1 ≥ y(∞) ≥ 1 − (2f/3) ln[(1+√2)/2] > 0.874.

Thus even a gas supplying *all* the dust retains over 87.4% of this equality-era initial displacement in the linear response at arbitrarily late time. The loss of attraction occurs for every Δ>0 with this specified preparation. Equality times differ as Δ varies. These limits do not claim the same residual for a common early-time launch or exclude capture before equality.

The [independent review](../reviews/2026-12-09-transfer/population-modulus-and-separation.md) obtains the sharp endpoint. Set s=ρ_dust/Δ and choose aₕ+bₕ=3/2, aₕbₕ=1/2+f/6. One solution is h(s)=s ₂F₁(aₕ,bₕ;2;−s) with h(0)=0 and h′(0)=1. The conserved Wronskian √(1+s)(yh′−hy′) equates the late transfer to √2 h′(1). In proper-time variable u, two positive solutions with f₂>f₁ have [sinh²u (y₁y₂′−y₁′y₂)]′=−2(f₂−f₁)y₁y₂/3. Their ratio y₂/y₁ strictly decreases from one. Hence the least transfer is attained at f=1 and equals 0.8784775591 to the precision shown. Numerical integration from equality independently reproduces this value. This is a response to an initial displacement, normalized in the scalar field coordinate with canonical kinetic energy.

The integral has a background-independent form at this order. Write G=a³ρ_g(φ*) and multiply the displacement equation by a³. For a resting launch at tᵢ, a sufficient condition for a surviving fraction of at least 1−J is J<1, where J=(λ²G/M²)∫ₜᵢ^∞(s−tᵢ)a(s)⁻³ ds. This follows from the same first-zero argument. For an eventual power law a∼Ctᵖ with p>2/3 the integral is finite and tends to zero for sufficiently late launches. Dust sits at the borderline. The survival criterion depends on the integrated restoring force and dilution, including in decelerating backgrounds.

If the calibrated restricted material already exists and there is zero independent vacuum term, its late density is proportional to a⁻³ with relative corrections O(a⁻⁶). With ordinary dust and subleading radiation, the flat background approaches dust expansion and the gas fraction of the total density tends to a positive constant for nonzero gas abundance. In ln a the limiting equation is x″+(3/2)x′+3λ²f_∞ x=0. Its characteristic roots have negative real part. Small late-time coefficient changes preserve exponential stability in ln a (for example use the positive quadratic Lyapunov form of the limiting matrix). The selected value remains population dependent. Supplying the calibrated rolling material for this limit cannot derive it.

**Inputs and discriminating consequences.** Both descriptions require Einstein and matter mass standards, one Maxwell field and charge lattice, one dilaton with a chosen exponential coupling, the compactification or microscopic mass law, frozen remaining moduli, separate unsigned occupations and volume normalization, dilution and neutrality, initial scalar and velocity, and the ordinary matter or vacuum background. These give a bulk force and a conditional late scale. At the minimum the gas itself sources dust. A common additive energy Δ survives in the Friedmann equation; even its effect on the relaxation can be measurable in principle. No physical four-volume constraint, reference-matter coupling to the rolling mode, or cosmological density scale follows. The transfer is homogeneous and local in perturbation amplitude. It does not establish the gas's formation, nonlinear capture, abundance, local-gravity viability or a measured time variation of masses.

**Judgments.** Conditional mathematical result, supporting corollary. The proposed gas does not explain the cosmological mass calibration independently of occupations and preparation. Einstein gravity predicts the same response with these inputs. The existence and abundance of the carriers remain untested. Reopen with a production mechanism that fixes the ratio and links the selected mass to the rolling action.
