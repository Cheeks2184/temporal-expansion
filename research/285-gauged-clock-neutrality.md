# Can Gauss neutrality fix the density of the rolling clock?

**LV1/D49 and LV2/D42.** Promote the constant clock shift to a compact local U(1) and let independently prepared charged matter source its Maxwell field. Test whether the homogeneous Gauss constraint fixes the rolling energy in ordinary units and whether varying the spatial labels permits two transverse gauge waves. The latter is a prerequisite for identifying this field with ordinary electromagnetism. The comparison grants GR the same induced-volume material, connection, charges and reference winding. The ungauged constrained action and gauging a shift-symmetric charged material have separate primary antecedents. No observational data or finite-wavelength fits enter. [Barvinsky et al.](https://arxiv.org/abs/2011.06521v1) · [Dubovsky et al., section II](https://arxiv.org/abs/1107.0731)

## Vary the gauge potential, lapse and multiplier separately

Use signature −+++, ℏ=c=1 and dimensionless angular clock θ of period 2π. Set u=dθ−qA, F=dA, X=g⁻¹(u,u) and W the oriented, closed product of the three spatial label differentials, with periods normalized so a comoving cell has winding W₀. On a trivial gauge bundle with smooth fields and no defects, θ→θ+qα and A→A+dα leave u invariant. Fix the charge unit, q≠0 an integer, and preserve orientation. Add the following terms to the Einstein and ordinary charged-matter actions:

    S = ∫ λ P(X) vol_g + ∫ (η−λ) u∧W − (1/2e²)∫ F∧*F,
    P(X)=√(1+ℓ²X)/b.

Here ℓ is a physical length, b has dimension length⁴, λ,η are dimensionless, and e>0 is the Maxwell normalization. The η term is optional. At A=0, dθ∧W is locally a total derivative. At nonzero gauge coupling this same metric-independent term sources the gauge potential. The complete integrand is strictly gauge invariant on the smooth sector used here. Global quantization and additional microscopic symmetries can further restrict admissible coefficients. The local field equations alone select no value.

Take an oriented homogeneous torus of proper volume V, comoving spatial winding W₀>0, s=W₀/V and lapse N in an arbitrary time t. The locally measured clock rate is z=(∂ₜθ−q A₀)/N>0. A bare coordinate value of the phase depends on gauge; z can be compared with a specified phase reference or measured by a coupling to u. The clock cell Lagrangian is NV[λP(−z²)+(η−λ)zs]. Variation of λ imposes P=zs, hence

    z=(ℓ²+b²s²)^(−1/2).

The canonical number density is j=∂L/∂(∂ₜθ)/V. Write j₀=λ[∂z P(−z²)−s], so that j=j₀+ηs. On the constraint j₀=−λ(ℓ²+b²s²)/(b²s). The θ equation conserves Vj; since W₀ is fixed, Vj₀ is conserved as well. Independent lapse variation at fixed velocities and A₀ gives ρ=−V⁻¹∂L/∂N=z j₀, while volume variation gives p=λP. Thus p/ρ=−b²s²/(ℓ²+b²s²). In particular the η term shifts the source of Gauss's law with zero direct stress. This distinction would be lost by equating stress to z times the full canonical current.

Let Q_m be the total signed material charge in the same convention, so its coupling varies as −Q_m δA₀. On the homogeneous isotropic electric- and magnetic-field-free branch Gauss's law gives q Vj+Q_m=0. More generally its integral on a closed spatial slice has no surface flux, while the homogeneous energy formula still needs homogeneity. Consequently

    Vρ=z (−Q_m/q−ηW₀).

For η=0 a conserved independently measured compensating charge fixes the homogeneous clock number given its charge unit. It leaves the dilute energy per unit gauge charge 1/(|q|ℓ), b/ℓ, W₀ and the ordinary charge preparation. Fixing ordinary total charge to zero then forces the minimal rolling energy to vanish. For η≠0 one can keep Q_m and W₀ fixed and change the rolling normalization by changing the allowed coupling. Positive rolling density requires the parenthesis to be positive. The charge relation survives a neutral change of ordinary matter history at fixed preparation. A changed net ordinary charge changes the required state, while a neutral vacuum threshold can change the gravitational source without entering Gauss's law. The gauge symmetry allows an independent cosmological constant. A boundary carrying electric flux would supply another input.

## Local spatial equations test the electromagnetic interpretation

Vary each label before imposing homogeneity. With the other two label gradients held fixed the equations are

    d[(η−λ)u] ∧ dφᴶ ∧ dφᴷ = 0,   (J,K) the complementary pair.

In label coordinates on the homogeneous solution u=Nz dt and λ=λ(t), so d[(η−λ)u]=0 on the background. At first order all variations of the complementary pair multiply this zero. For each i the remaining condition is ∂ₜ δ[(η−λ)uᵢ]−∂ᵢ δ[(η−λ)u₀]=0. The transverse Fourier projection at a nonzero comoving wave number implies

    ∂ₜ[(η−λ) δAᵀᵢ]=0.

The gradient of δθ and infinitesimal scalar gauge transformations drop out. Equivalently the spatial curl of (η−λ)δA is conserved, which states the restriction in terms of magnetic flux. No WKB limit, gauge fixing of the Maxwell equations or choice of material velocities was used. On a regular rolling interval with η−λ≠0, a perturbation of the connection thus cannot carry a freely propagating transverse Maxwell wave. Maxwell's field equation still constrains currents, including those induced by the labels. The argument does not count all longitudinal modes or establish their stability. For η=0 and positive rolling energy λ is strictly negative. For fixed nonzero rolling Vj₀ and winding, λ=(Vj₀/W₀)w varies with s during expansion. A constant η cannot annul the coefficient on an open rolling interval. Zero wave number, isolated zeros and defects require separate analysis.

**Judgments.** The minimal classical theory trades one independent homogeneous charge for an ordinary compensating charge when the charge unit, winding and conversion scale are specified. The permitted winding-current term makes that trade depend on the gauged action. Ordinary GR with the same material and charge assignment obtains the same result. The electromagnetic identification fails its Maxwell propagation limit on the regular homogeneous rolling branch. A separate hidden connection avoids identifying it with measured light but adds a gauge field, charges, a coupling and a current whose physical calibration must be justified. The label and metric equations, ℓ, b, q, η, winding/branch, charged state, possible flat holonomies and vacuum coefficient all belong in that comparison. Empirical viability as a hidden cosmology and predictive superiority over ΛCDM remain open. Relative explanatory superiority is unsupported. Reopen with an independently specified matter charge normalization and a dynamical label sector whose transverse response and added stress are carried through the background and perturbations. [Original homogeneous charge](130-covariant-family.md) · [Restricted scalar cone before gauging](131-induced-volume.md)

The [referee at eeb7a64](../reviews/2026-12-09-transfer/gauged-clock-neutrality.md) recovered the independent stress tensor T_μν=λPg_μν−2λP_X u_μu_ν and confirmed that the conserved transverse quantity is the **weighted comoving magnetic two-form** (η−λ)δFᵢⱼ. Ordinary magnetic flux can vary. The zero-field background needs local neutrality and vanishing total spatial current. Alignment restricts a flat holonomy by q∮A=∮dθ. A periodic rotor quantization would constrain Vj, while its energy-bearing momentum is Vj−ηW₀. Relabelling λ as λ′=λ−η moves η into the metric-dependent term ηP vol_g. At the same calibrated matter charge and winding this leaves a physical distinction between gauged actions. Son's equations (24)–(25) give a direct antecedent for the topological contribution to particle number. [Primary construction](https://arxiv.org/abs/cond-mat/0501658v2)

For a neutral massive spectator on the matter metric, a renormalized term −Λ∫vol_g enters neither the gauge equation nor the label equations. Its stress shifts the Friedmann source at fixed Qₘ, W₀ and clock calibration. The existing [threshold calculation](169-restricted-vacuum-threshold.md) also shows why a nonzero constant shift cannot be absorbed into this rolling density curve on an open interval. This limits the state-selection result even when η is supplied independently.
