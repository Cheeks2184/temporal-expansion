# Independent review of the collisionless radiation crossing

Reviewed [note 303](../../research/303-collisionless-crossing.md) and [its experiment](../../experiments/collisionless_crossing.py) at `4e5d8e6140d4bfbd5765803665cb004d521e98ee`. Reviewer was GPT-6.2 Astra, high effort, on 2026-12-09. The test was registered at `dd5d398`. For LV2/D42, a normalization, phase or conservation error, or failure of the finite complex-ratio thresholds under independent ray transport, would change the numerical decision.

**Decision.** Accept the scoped computation. An independent angular integration propagated the unshifted brightness, dark Newtonian-gauge density and momentum, and the metric potential. All three exit ratios reproduce the hierarchy to better than 3.2 × 10⁻⁸ in relative complex distance. The highest-mode discrepancy from the monochromatic susceptibility is 0.21976%, within the registered 15%. This is supporting evidence for conditional linear evolution in the specified expanding box. The unresolved physical range of the material and the cosmological initial state still limit any transfer to the fitted universe.

## Sources, normalization and conservation

Write angular averages as ⟨A⟩ = ∫A dμ/2. In the convention of Ma and Bertschinger, F = 4Θ is integrated fractional energy brightness. Its coefficients are Fₗ = iˡ⟨Pₗ F⟩. The energy contrast, velocity divergence and shear obey δᵣ = F₀, θᵣ/k = 3F₁/4 and σᵣ = F₂/2. Subtracting the isotropic metric perturbation gives Y₀ = 3(Θ₀−Φ) and Yₗ = 3Fₗ/4 for l ≥ 1. Hence the curvature itself is Y₀/3, the dipole is θᵣ/k and σᵣ = 2Y₂/3. Initial zero Y means isotropic Θ = Φ at entry. Setting Θ to zero would launch a different monopole. The paper's angular transport equation gives Θ′ = Φ′−ikμ(Θ+Ψ), including both metric terms with the stated signs. Bashinsky and Seljak previously derived the directional transport, line-of-sight solution and Bessel multipoles for an equivalent shifted distribution. Their notation exchanges the potential names relative to this note. [Ma and Bertschinger, Eqs. 46–50](https://arxiv.org/pdf/astro-ph/9506072v1) · [Bashinsky and Seljak, Eqs. 14–21](https://arxiv.org/pdf/astro-ph/0310198v3)

With gⱼ = 4πGa²(ρⱼ+pⱼ), the trace-free Einstein equation gives k²(Φ−Ψ) = 3gᵣσᵣ = 2gᵣY₂. The energy and momentum constraints give −k²Φ = g_d u + gᵣ(3Θ₀+3ℋY₁/k). Moving the 3gᵣΦ in the physical density to the left gives the code's positive denominator k²+3gᵣ. The flat background has ℋ′−ℋ² = −g_d−gᵣ. [Ma and Bertschinger, Eqs. 23a,b,d](https://arxiv.org/pdf/astro-ph/9506072v1)

For the dark sector put D = δρ_d/h_d, v = θ_d/k, u = D+3ℋv/k and b = p′/ρ′. Its background pressure p = −ρ c² with ρ proportional to c implies b = −3c². The rest-frame pressure transformation gives P = δp_d/h_d = c²u−3ℋbv/k. The independent equations used in the replay were

    D′ = −kv + 3Φ′ − 3ℋ(P−bD)
    v′ = −(1−3b)ℋv + k(P+Ψ)
    Φ′ = (g_d v + gᵣ θᵣ/k)/k − ℋΨ.

Differentiating u cancels both Ψ terms and gives u′ = −kv+3ℋbu+3gᵣ(Y₁−v)/k. Substituting P in the velocity equation reproduces the note's Euler equation. Using b for the propagating speed would change both the physics and the numerical decision. [Bean and Doré, Eqs. 6–7](https://arxiv.org/pdf/astro-ph/0307100) · [Ma and Bertschinger, Eqs. 23 and 30](https://arxiv.org/pdf/astro-ph/9506072v1)

## Retarded sign and phase

For a drive proportional to exp(−ikcη) turned on with exp(εkη), solve the equation for each direction first. The shifted temperature divided by Φ+Ψ equals −μ/(μ−c−iε). Its angular mean has principal value −1+c atanh(c) for |c|<1. The residue contributes −iπc/2. Equivalently, the finite retarded kernel is −k j₁(kΔη) because ⟨μ exp(−ixμ)⟩ = −i j₁(x). The retarded convention thus fixes the sign of the quadrature response. For positive c near 1/√3 both real and imaginary parts are negative. The reported principal phase is the phase of the curvature *relative to the instantaneous potential sum*. The acceleration history, finite launch and source evolution all enter that ratio. A pole in an individual angular ray leaves a finite angle-averaged susceptibility in the interior. An exit comparison supplies no uniform bound through the interval or near the streaming endpoints.

## Independent ray replay

I used the background specified in note 296, integrated a′ = aℋ back from a(0) = 1 to −W in 256 RK4 steps, and independently implemented the three first-order equations above. The initial conditions were v = i cᵢ, D = 1−3ℋᵢv/k, Φ = −g_d/(k²+3gᵣ), and Θ(μ) = Φ. At each RK stage I computed θᵣ/k = 3i⟨μΘ⟩ and σᵣ = −2⟨P₂Θ⟩ by Gauss–Legendre quadrature, obtained Ψ from the trace-free constraint and evolved each complex Θ along its own ray. I evolved Φ from the momentum constraint and independently checked the comoving-density constraint at exit. No production background, hierarchy, dark evolution or stepper code was imported.

For W = k⁻²ᐟ⁵, base angular order was ceil(kW)+32. Separate repeats used ceil(24kW) then ceil(48kW) time steps and finally doubled the angular order at the finer step. The table gives the fully refined result. The constraint column is the absolute difference between the evolved and density-inferred Φ divided by |Φ| at exit.

| k | Rays / steps | ζᵣ/(Φ+Ψ) | Phase (rad) | Error against χ | (Φ−Ψ)/Φ | Absolute ζᵣ | Constraint |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 512 | 150 / 2027 | −0.746055186−0.771008951i | −2.339747252 | 0.870976% | 1.590736×10⁻⁵−3.966090×10⁻⁶i | 3.914505×10⁻⁶ | 2.16×10⁻¹³ |
| 2048 | 260 / 4657 | −0.694106699−0.815168521i | −2.276153963 | 0.688987% | 1.144804×10⁻⁶−2.044348×10⁻⁷i | 2.516986×10⁻⁷ | 6.08×10⁻¹⁵ |
| 8192 | 510 / 10698 | −0.666150487−0.855770661i | −2.232240608 | 0.219758% | 7.897872×10⁻⁸−7.945608×10⁻⁹i | 1.608335×10⁻⁸ | 8.09×10⁻¹⁵ |

Maximum relative complex change was 5.17×10⁻⁷ under time refinement and 3.79×10⁻¹² under angular refinement. I separately ran the production module at the reviewed revision. It reproduced its table, the largest relative time change of 6.74×10⁻⁸ and zero binary64 angular change in all three runs. Ma and Bertschinger caution that closing a finite hierarchy by setting the next moment to zero can return spurious reflected power. The independent ray result resolves this objection for these exit observables and windows. [Ma and Bertschinger, discussion following Eq. 50](https://arxiv.org/pdf/astro-ph/9506072v1)

## Classification and outstanding objections

- **Empirical viability.** Computed and conditional for this linear initial-value problem. No observation enters. The arbitrary incident normalization, dark material wave band, actual radiation abundance and primordial perturbations remain prerequisites for a cosmological amplitude.
- **Predictive comparison.** Equal-input GR specifies the same expanding background, stress and pressure closure, collisionless species, metric coupling and initial Cauchy data. The ray replay is an implementation of precisely that baseline. Uniqueness of the linear evolution gives equal complex phase, amplitude and slip throughout this finite evolution. The three finite exit tests do not measure a predictive advantage over ΛCDM or prove an all-k asymptote.
- **Explanatory comparison and relevance.** The equal-input comparator obtains the same continuum response by integrating standard collisionless geodesic transport. No independent scale, dynamical law or preparation has been eliminated in this comparison. The established transport and finite interior susceptibility are prior physics. The specific rolling-background replay is a supporting computed corollary worth retaining because the perfect-fluid crossing had a different mode spectrum. A calibrated cosmological contrast or a concrete material principle that fixes a previously supplied input would change the assessment.

Preflight found existing T3 and renderer activity, 8,859,712 kB of available host memory, 10 GiB free disk and 1107 of 2769 tasks in the enclosing app-t3code.slice. Its pids.events max count was 30487153 and all OOM counters were zero at entry and after the serial numerical jobs. Numerical libraries were limited to one thread. The previously deleted primary-fit review was outside this assignment and was preserved in that state.
