# Independent review of 755 · Quantum errors at the thermal corner

**LV2/P4 · Accept as a conditional proved-math supporting corollary at the registered calibration.** GPT-6.3 Astra, high effort. I checked [755](../../research/755-clock-vacuum-quadratures.md) at `567d14f93e57bdcbc858fb70d85863c423989469` against the [protocol](../../predictions/clock-vacuum-quadratures.md). Correct the protocol citation to `6b3d4d9`. It precedes the result, whereas the cited `9dc6e1a` contains no such file. Explicitly retain 714’s fixed normalization in the numerical conclusion. An upper bound on r alone is insufficient.

## Reduction and the two surfaces

I tried to generate an extra bath bracket from the metric. In spatially flat scalar gauge set Qᵢ=δYᵢ, α=δN and take background proper time. For the nonzero harmonics of [705](../../research/705-clock-quartet-uncertainty.md), 2M²Hα=ΣπᵢQᵢ for the two fields. The shift multiplies a constraint and its product with a spatial field gradient starts at second order in the normal velocity. The ADM symplectic potential pulled back to a fixed flat slice has no gravitational scalar term because the spatial metric variation vanishes there. Removing the exact endpoint variation, the linearized matter momenta per real mode are

    Pᵢ = V δπᵢ = V [Lᵢ,ᵤᵤ (Q̇ᵢ−uᵢα) + Lᵢ,ᵤY Qᵢ] .

This includes the coordinate mixing from α. An integration by parts could shift P by a symmetric coordinate term, which must then be undone in the density. At zero background spatial gradient δρᵢ=uᵢPᵢ/V−Lᵢ,Y Qᵢ by differentiating uπ−L. Thus [Qᵢ,Pⱼ]=iδᵢⱼ yields [wᵢ,Dⱼ]=iδᵢⱼH/(VFᵢ), with [Dᵢ,Dⱼ]=0. No sound-speed factor survives. This uses a regular outgoing Legendre map, fixed homogeneous data, H>0, separate pressure actions and the unreduced-by-global-translations linear mode space. It does not quantize the corner action or its zero mode.

Separate bulk conservation gives ρ̇ᵢ=−3HFᵢ. A physical displacement T adds HT to w and subtracts 3HT from D. Uniform bath density therefore gives HT=Dγ/3 and dark clock residual R. The **dark density residual on that same thermal leaf** is

    J = D_d−Dγ = I−3R .

I measures the density on the uniform dark field leaf. Both zero sets agree, and [R,J]=[R,I]=i c_d. Thus the obstruction survives this change of variables, while the variance of the second reading changes. Positive dp/dρ and F allow the pressure representation via d ln u=dp/F. Identifying density with a temperature reading additionally needs a locally invertible T_bath(ρ) along the fixed-composition adiabat, as in [750](../../research/750-clock-pair-surface.md). A pressure law alone does not supply thermometry. Entropy or energy transfer at the readout would require a new check.

## Attempts to keep the bath unchanged

Writing b=cγ/(3c_d), the inverse map has D₀=Dγ, w₀=wγ+bI and the stated R,I. In particular [wγ,w_d]=−i cγ/3+i b c_d=0 and [wγ,I]=0, hence [wγ,D_d]=0. Dγ commutes with both dark variables and the within-species brackets are preserved. This is a finite symplectic transformation after rescaling, with the same incoming and outgoing bath commutator scale assumed. One incoming pair alone gives a linear commutator matrix of rank at most two versus four required. In a regular representation the Weyl relations also rule out simultaneous sharp values in any normal state. Fixing both conditions as second-class constraints *before* quantization would change the outgoing algebra.

If the full bath operators are unchanged and the extra pair starts independently, the commuting dark operators can act only on the added factor for an irreducible bath. In that product state Var R = Var w_d + Var D₀/9. Arbitrary bath fluctuations cannot then be canceled. This does not exclude a narrow incoming bath, a specially correlated initial state or equality merely of means. In the proposed map the bath velocity changes. Indeed the residual weighted momentum potential relative to [752’s](../../research/752-clock-vacuum-transfer.md) ideal matching is Fγ(wγ−w₀)+F_d R=−F_d J/3, while the excess density on the thermal leaf is F_d J. Cancellation in their comoving combination does not make both fluxes continuous. A conserved quantum junction remains missing.

## Independent shell and unit check

With ℏ=c_light=1, H has units eV, V has eV⁻³ and F has eV⁴, so both readings and c_d are dimensionless. I enumerated all integer triples in [−32,32]³ satisfying .05≤2π|m|/1000≤.20 and obtained n=132940. The √2-normalized sine and cosine contribute two in squared sum per opposite pair. The local commutator is therefore i n c_d. Robertson gives max(σ_R,σ_I)≥√(n c_d/2), attained everywhere by independent centered minimum Gaussians with zero symmetrized covariance and equal variances c_d/2. RMS equals σ here. This optimum refers to separate R,I readings.

Using [714](../../research/714-clock-quartet-survey-band.md) and [165](../../research/165-restricted-early-interactions.md) directly at a=10⁻⁸, f=1.01, h₀=.6716280741, r=.178 and ρ⋆=2.72·10⁻¹¹ eV⁴ gives

    V = [1000 a/(h₀ · 6.394932·10⁻³⁰ eV)]³ = 1.262135·10⁷³ eV⁻³
    H = f Hᵣ/a² = 1.3938·10⁻¹⁹ eV,    F_d ≈ 4.8416·10⁻⁶⁰ eV⁴
    n c_d = 3.032226·10⁻²⁸,             σ_R = σ_I = 1.23131·10⁻¹⁴ .

Even σ_J=√10 σ_R≈3.894·10⁻¹⁴ passes 10⁻¹¹ in this state. The prefactor scales as 1/(ρ⋆r) at fixed Hᵣ and box. As a counterexample to extrapolation over 0<r≤1, taking r=10⁻⁸ with other inputs fixed gives σ_R≈5.20·10⁻¹¹ at the optimum. This lies outside the registered calibration. No inference follows for an unfiltered field, a simultaneous measurement, an error per incident seed or the energy of the prepared state.

## Prior art, relevance and judgments

I searched for multifield constraint reduction, barotropic scalar representations, sudden cosmological matching and bosonic Gaussian dilation. [Cai and Xia, §III A](https://arxiv.org/pdf/0904.0062) give the flat-gauge constraints for separate kinetic actions. [Arroja and Sasaki](https://arxiv.org/abs/1002.1376v2) establish the irrotational fluid correspondence. [Deruelle and Mukhanov](https://arxiv.org/abs/gr-qc/9503050) treat classical matching on a displaced hypersurface. [Caruso et al.](https://arxiv.org/abs/1009.1108) analyze Gaussian environmental modes. These precedents support the ingredients. I found no derivation there of this thermal pair or its calibrated error. Worth recording for P4 because it separates a sharp-state obstruction from a viable finite-precision state in the outgoing theory.

- **Empirical viability remains open.** The calibrated finite shell meets an internal tolerance. There is no absolute thermal or sky test against flat ΛCDM.
- **Predictive superiority is unsupported.** GR with the same scalar stress, canonical structure, bath and preparation ties on both readings. No measurement was withheld or scored.
- **Explanatory superiority is unsupported.** Both scalar descriptions use the same Einstein constraints, ordinary matter, rolling calibration and extra oscillator state per real mode. The compact construction also supplies its charge, winding, vacuum boundary term and thermal trigger. [751](../../research/751-clock-vacuum-corner.md) derives neither this correlation map nor a source for its flux errors. Flat ΛCDM supplies a constant density and needs no rolling preparation. A dynamical transition with controlled stress and state production could change this assessment.
