# Conserved Einstein exchange and the forced radiation response in the four-wave channel

**LV2/P1, revision `c64afb4852f77f2a812246edd12d05e033273d8b`.** Independent review by GPT-6.2 Astra at high effort. A longitudinal or trace term comparable to the growing dark contact, or a radiation pole at one of the three exchanged momenta, would change the early-domain assessment. Neither occurs for the leading conserved kinetic source. I obtain a signed Einstein amplitude of +9E²/(2M_P²) and a finite radiation density response, including in both static channels. The rolling theory's normalized cubic readout remains open. [Quartet and hierarchy](../../research/401-early-tensor-exchange.md) · [Claim ledger](../../ledgers/claims.md)

## Direct exchange

Use a locally orthonormal matter frame, the reduced Planck mass M_P⁻²=8πG, and canonical massless scalar legs. Write the metric as η+2γ/M_P with canonically normalized γ. In the mostly-minus convention take all momenta incoming, with energies (E,E,−E,−E) and spatial parts (k₁,k₂,−k₃,−k₄) as in note 401. Here E=√2 k₀. Write s=(p₁+p₂)², t=(p₁+p₃)², u=(p₁+p₄)². For each pair the vertex, apart from its common factor i/M_P and an immaterial common vertex sign, is

    Vᵃᵇ(p,q) = pᵃqᵇ + qᵃpᵇ − ηᵃᵇ(p·q).

Masslessness gives (p+q)ₐVᵃᵇ=0, while its trace is −2p·q. For the s pairing the de Donder numerator is V₁₂:V₃₄−tr(V₁₂)tr(V₃₄)/2=(t²+u²−s²)/2=−tu. In the amplitude convention where a potential term λq⁴/4! contributes −λ, the two vertices and the propagator give −1/(M_P²s) times that numerator. Crossing gives the following three contributions. The entries carry signed proper frequencies and spatial momenta in the original frame.

| Source pair | ω/k₀ | K²/k₀² | Einstein denominator (ω²−K²)/k₀² | (ω²−K²/3)/k₀² | Direct amplitude in k₀²/M_P² |
| --- | ---: | ---: | ---: | ---: | ---: |
| 12 | 2√2 | 4 | 4 | 20/3 | 1 |
| 1 conjugate 3 | 0 | 2 | −2 | −2/3 | 4 |
| 2 conjugate 3 | 0 | 2 | −2 | −2/3 | 4 |

The last source pair carries the negative of the four-vector in the usual u-channel pairing 14. Both have the same invariant denominator. The massless dark inverse propagators also give (2,−1,−1) in units E². The gravitational result is

    M_Ein = (tu/s + su/t + st/u)/M_P² = 9 k₀²/M_P².
    M_Ein / (216 H⁴/F) = h² F/(48 M_P² H²),    h = E/H.

Both the direct amplitude and −T'''' are positive in this convention. With the rounded note 401 inputs the ratio is 1.26×10⁻⁸¹. Inserting the three spatial TT contractions from the independent tensor calculation, multiplying each by four for the two symmetrized vertices, and using the same overall minus sign gives −3 k₀²/M_P². The remaining constraint contributions sum to +12 k₀²/M_P² in this decomposition. Adding the isolated TT exchange to the covariant result would count it twice. The invariant rational function and its 8πG normalization appear in equation (2.1) of Caron-Huot et al. The application here is its ratio to the rolling contact in the specified quartet. [Caron-Huot et al.](https://arxiv.org/pdf/2102.08951v2) · [Spatial TT calculation](viability-gates-and-exchange.md)

This identity uses exact on-shell conservation for the flat canonical control. At finite x=ra⁶, taking c_d≠1 in the momenta while keeping the same relativistic vertex violates the Ward identity. The actual finite-x stress, induced scalar solution, background gradients and metric perturbations must be expanded together. For the specified kinematics the s-channel graviton pole would require c_d²=1/2 and the radiation pole c_d²=1/6, both separated from the early limit. All spatial inverse Laplacians have K²≥2k₀².

## Radiation density and velocity forced by this stress

Use Newtonian gauge with ds²=(1+2Ψ)dt²−(1−2Φ)d𝐱² for the scalar potentials, a perfect radiation fluid with p=ρ/3, zero incoming vorticity and frozen proper wave number K. For a Fourier component exp(iK·x−iωt), let D=T₀₀, S=ΣᵢTᵢᵢ and L=K̂ᵢK̂ⱼTᵢⱼ denote the quadratic dark wave stress alone. For zero background scalar velocity this is its first perturbed stress. At leading local order conservation gives L=ω²D/K². The Hamiltonian and trace-free spatial Einstein constraints give

    Φ = −D/(2M_P²K²),       Ψ = Φ+(3L−S)/(2M_P²K²).

These relations keep the scalar anisotropic stress of the dark waves. For δᵣ=δρᵣ/ρᵣ and longitudinal velocity divergence θᵣ, conservation gives δ̇ᵣ=−4θᵣ/3+4Φ̇ and θ̇ᵣ=K²(δᵣ/4+Ψ). Hence the particular solution obeys

    (ω²−K²/3)δᵣ = 4ω²Φ+(4/3)K²Ψ = −2(D+S)/(3M_P²).
    θᵣ = (3iω/4)(δᵣ−4Φ).

Independently, the linear Ricci equation −K²Ψ+3Φ̈=(D+S)/(2M_P²) gives precisely the same forced oscillator. For canonical kinetic stress D+S=2q̇². Write the real wave as a sum of complex components Qⱼ exp(i kⱼ·x−iEt) and their conjugates. Let A=Q₁Q₂, Q₁Q₃* or Q₂Q₃* in row order. The Fourier derivatives give the physical stress pair a minus sign relative to the momentum tensor V above. The following coefficients include both cross terms.

| Pair | (D,L,S)/(k₀² A) | Φ/(A/M_P²) | Ψ/(A/M_P²) | δᵣ/(A/M_P²) | (δᵣ/4−Φ)/(A/M_P²) |
| --- | --- | ---: | ---: | ---: | ---: |
| 12 | (−2,−4,−6) | 1/4 | −1/2 | 4/5 | −1/20 |
| 1 conjugate 3 | (3,0,5) | −3/4 | −2 | 8 | 11/4 |
| 2 conjugate 3 | (3,0,5) | −3/4 | −2 | 8 | 11/4 |

In the first row θᵣ=−3iωA/(20M_P²). In each static particular solution θᵣ=0 and δᵣ=−4Ψ. Thus δρᵣ=O(ρᵣ A/M_P²). The perturbed radiation stress, including pressure, momentum and background-stress metric terms in coordinate components, is O(ρᵣ A/M_P²) on these hard momenta. Its contribution to the metric at these driving frequencies is O(ρᵣ A/(M_P⁴ K²)), a fraction O(H²/K²) of the direct metric scale when ρᵣ=O(M_P²H²). Feeding this metric into a third canonical dark leg costs O(H²/M_P²) in the dimensionless four-leg kernel. This is an order estimate for one feedback term. The radiative source and acoustic equations have direct primary antecedents. [Ma and Bertschinger, equations (23), (63)–(64)](https://arxiv.org/pdf/astro-ph/9506072v1) · [Durrer, Gangui and Sakellariadou, equations (4)–(5)](https://arxiv.org/pdf/astro-ph/9507035v2) · [Project Ricci-equation control](../../research/254-radiation-beat-source.md)

**Retarded data.** For the frozen oscillator y=δᵣ with particular solution B exp(−iωτ), τ=t−tᵢ, the solution with y(0)=ẏ(0)=0 is B[exp(−iωτ)−cos(Ωτ)+i(ω/Ω)sin(Ωτ)], Ω=K/√3. Even the static pair gives B[1−cos(Ωτ)]. These freely propagating acoustic terms have nonzero spatial momentum. The spatial zero-mode argument in note 401 does not remove them. The formula specifies data on y and ẏ. Specifying zero initial fluid velocity instead fixes ẏ(0) through Φ̇(0). Other acoustic data add a homogeneous solution with independent size. Starting or stopping an envelope requires the retarded integral with its actual time dependence. Free TT waves also require metric data. An independently imposed vortical mode lies outside the irrotational preparation.

**Scope and next test.** The scale estimates require the separated frequencies above, x≪1, E≪E₂, h≫1, xh⁴≪1 and E⁻¹≪Δτ≪(14H)⁻¹ with subcurvature spatial support. The radiation feedback estimate isolates its dependence on the radiation density. Expansion introduces separate terms in the equations and phases. For a finite train a frozen carrier phase needs control of frequency drift, or evolution with the time-dependent eikonal. A narrow Fourier band must stay away from the three exchanged poles. Free streaming or a viscous plasma requires its own response.

In the rolling background q̇₀≈√F, a *linear* external leg already sources the metric and radiation. At second order the full Einstein source includes the dark stress linear in the induced q⁽²⁾, potential and derivative interactions, G⁽²⁾[g⁽¹⁾,g⁽¹⁾] and products involving first-order fluid and metric fields. The cubic scalar equation further contains δ□[g⁽¹⁾]q⁽²⁾, δ□[g⁽²⁾]q⁽¹⁾, higher metric variations on q₀ and q⁽¹⁾, and the potential and derivative forces on the coupled solutions. In a density-form equation, expanding √|g|V′ gives an explicit mixed term proportional to the linear metric trace times V'''(q₀)(δq)². Rewriting the equation covariantly moves such terms between vertices. Only their sum with compatible external modes and data can enter a readout. The present calculation covers the kinetic-stress part of g⁽²⁾ and its first forced-fluid correction. Next impose the compact charge and momentum constraints on the initial modes, compute these remaining sources, and integrate the normalized outgoing dark mode over the same packet interval. Its carrier is on shell, so none of the hard *internal* denominators bounds that final integration. [Rolling induced-stress example](../../research/263-moving-clock-acoustic-source.md) · [Compact-data requirements](viability-first-early-domain.md)

**Disposition.** Accept the two frozen calculations as conditional mathematics, supporting relevance, corollary novelty. Empirical thermal viability relative to flat ΛCDM remains open pending controlled propagation to the relevant epochs and modes. Predictive superiority has no observational test in this channel. A canonical Einstein scalar and the same radiation supply identical leading kinetic and acoustic responses, while flat ΛCDM has no rolling external dark leg. Explanatory superiority is unsupported here. Both calculations use the Einstein coupling, the matter action, the prepared waves and the radiation equation of state. Neither fixes a dark scale or reduces the initial-data prescription.
