# 454. How much does finite dark gravity change the clock in a collisionless radiation bath?

**LV2/P2.** Compare the same regular adiabatic state at equal scale factor with and without dark stress in the Einstein equations. Throughout the registered radiation band the finite correction to the rest-density reading is at most 10(R+x) times the initial temporal potential amplitude. This is at most 0.002 against the registered 0.005 allowance. The estimate includes anisotropic stress for every massless collisionless fraction. It controls a linear perturbation at finite dark density. [Registration](../predictions/finite-collisionless-clock.md) · [Leading state](450-collisionless-clock-margin.md) · [Ideal-fluid comparison](443-adiabatic-clock-margin.md)

## Constraints and a common clock reading

Use the expanding flat minimally coupled branch in note 409 with an ideal radiation fraction 1−f and a collisionless massless fraction f. There are no independent angular, relative velocity or composition modes. In the Newtonian-gauge conventions of Ma and Bertschinger, N=ln a, u=k/(aHᵣ)∝a, x∝a⁶, R=ρ⋆/ρᵣ∝a⁴, s=1/(1+x), β=R√s/(1+R√s), α=3βxs and e=2β−α/2. Set K=u√(1−β); primes denote d/dN. Compare 0<u≤1 and 0<x,R≤0.0001 with the leading system at the same u, normalized by Ψᵢ=1. The limit x=R=0 in the comparator is taken *after* forming the rolling rest-density observable. [Einstein and Boltzmann equations](https://arxiv.org/abs/astro-ph/9506072) · [Rest-frame perturbation conventions](https://arxiv.org/abs/1004.5509)

For each radiation species j, let Dⱼ=δⱼ/4−Φ, Vⱼ=ℋθⱼ/k², and let V̄=(1−f)Vγ+fVν. For ℓ≥2 write Tℓ=Fℓ/u², where Fℓ is the ordinary massless brightness moment. The Einstein shear relation gives S=Φ−Ψ=3fT₂ exactly because the radiation fraction in the shear source cancels the same factor in K². With v=ℋθ_d/k², y=δρ_d/(ρ_d+p_d)+4v, the momentum constraint and conservation give

    Φ′ = −Φ+S+2(1−β)V̄+αv/2
    Dⱼ′ = −K²Vⱼ/3
    Vⱼ′ = (−1+e)Vⱼ+Dⱼ+2Φ−S−1_{j=ν}u²T₂/2
    T₂′ = −2T₂+(8/15)(1−β)Vν−3KT₃/5
    Tℓ′ = −2Tℓ+K[ℓTℓ₋₁−(ℓ+1)Tℓ₊₁]/(2ℓ+1), ℓ≥3
    v′ = (−2+e−s)v+s y+Φ−S
    y′ = [8(s−1)+4e−K²+3α/2]v−8sy+Φ−S+6(1−β)V̄.

The last equation substitutes the momentum constraint into dark energy conservation. The finite and leading systems use the same transformation to the material rest slice, whose reading is I=y−v. At a finite early launch copy the leading state and change both radiation densities by the same amount to enforce the Hamiltonian constraint. Its residual before the shift is αI₀: the gravitational-gradient and radiation terms are exactly (1−β) times the leading constraint, leaving the dark comoving density. Thus shift both Dⱼ by −αI₀/[12(1−β)]. Momentum evolution with species conservation and the shear constraint propagates the energy constraint (equivalently differentiate it). Use the limit of these matched launches as u tends to zero. This specifies the early branch; admitting another incoming state changes the problem.

## A uniform comparison for the infinite hierarchy

Let Q=R+x, so Q′≥4Q. Denote the finite-minus-leading difference by Δ. Bounds in the table are in units of |Ψᵢ|. Column two gives the proposed component radius divided by Q. Column three bounds the source |(A−A₀)Z₀|/Q obtained by inserting the leading state in the finite matrix. The final column bounds the outward derivative divided by Q at contact, using the signed diagonal damping and the absolute off-diagonal couplings. For ℓ≥3 include T₂ with its own radius in the streaming row.

| Component | Radius c | Source bound | Outward bound (<4c) |
| --- | ---: | ---: | ---: |
| Φ | 4 | 2.69 | 9.10 |
| Vγ,Vν | 4 | 2.68 | 10.09 |
| Dγ,Dν | 0.6 | 0.45 | 1.79 |
| T₂ | 0.8 | 1.40 | 2.18 |
| All Tℓ, ℓ≥3 | 0.4 | 1.12 | 1.13 |
| v | 4 | 2.34 | 2.75 |
| y | 6 | 19 | 5.44 |

Here are bounds sufficient to reconstruct the source column. In note 450 the even Taylor coefficients of the leading hierarchy and dark clock have common maxima M₂=1/3, Mₙ≤Mₙ₋₂/2 for even n≥4. Include the two photon moments in the same maximum: their order-two coefficients satisfy the same base estimate and their two-step streaming estimate is no larger. Each following odd step has magnitude at most 5Mₙ/(n+1). With F₁=(4/3)uVν on the leading solution (and the same identity for photons), the first dipole coefficient is 2/3. Hence |Vⱼ₀|≤1/2+(3/4)(5/3)(2/3)<1.34. Even and odd multipoles each have only their own parity; for all ℓ≥2, |Tℓ₀|≤max(2/3,10/9)<1.12. Both |v₀| and |y₀| are ≤1/2+2/3=7/6. Use β≤R, e≤2R, α≤3Rx, 1−s≤x, |K−u|≤R and |K²−u²|≤R. For example, in the y row the source is bounded by (8x+9R+3α/2)(7/6)+8x(7/6)+6R(1.34)≤19Q. The T₂ source is at most [(8/15)1.34+(3/5)1.12]R. The higher angular streaming rows have absolute coefficient sum one.

As an example of the last column, at contact in the neutrino velocity the bound is (−1+0.0002)4+0.6+8+2.4+0.4+2.68<10.09. All bounds are strict against the growth 4c. The bounded streaming operator on angular sequences permits the same upper right norm derivative for a supremum approached along a sequence of angular orders. Equivalently the homogeneous propagator in this weighted supremum norm grows at exponent at most 4−ε for a common ε>0 by the uniform row slack. The launch shift fits the D radii since α≤3Rx and |I₀|≤7/3. The boxes therefore propagate forward from every matched launch. Comparing two launches at the later starting slice gives O(Q) discrepancy there, which vanishes at any fixed final a as the starts approach zero by the strict exponent gap and Q=O(a⁴). This constructs the common regular limit without an angular cutoff. In particular

    |I−I₀| ≤ 10(R+x)|Ψᵢ|,       |I| ≤ [0.140u²+10(R+x)]|Ψᵢ|.

At three imposed real potential cosines of amplitude 0.00005 each, the combined linear reading stays below 0.0000213 on their common band (non-strict at the rounded bound). The centered fixed-charge material completion in note 443 has label amplitude at most twice this; it describes a construction on each slice. Evolving a full nonlinear constrained state remains a separate problem.

## Replay and judgments

The [physical-variable replay](../experiments/finite_collisionless_clock.py) uses unshifted photon/neutrino densities, physical dark density in enthalpy units, and the momentum constraint; it checks the Hamiltonian residual throughout. Run `python3 -m experiments.finite_collisionless_clock`. With u=1, x=R=0.0001 at the endpoint the finite I values for f=0, 0.41 and 1 are −0.0579656497, −0.0640943192 and −0.0729141851. Changes against its own leading integrations are −1.94, −2.20 and −2.57 times 10⁻⁷. Changing angular order 8 to 12 and step count 800 to 1600 moves each finite endpoint by less than 3×10⁻⁹. Maximum dimensionless Hamiltonian residual is below 2×10⁻⁹. The integrations are regression checks; the comparison inequality covers the continuous input ranges.

Empirical viability gains a conditional radiation-era consistency domain at linear order. An independent physical initial-state prescription and survey-scale nonlinear evolution are still missing. Predictive superiority over flat ΛCDM remains untested. For explanation, common inputs are Einstein gravity, minimal coupling, radiation density, free-streaming fraction and regular scalar state. Both constrained-material descriptions additionally supply the same clock action, normalization, charge and transition; neither needs an adjustable shear function. Flat ΛCDM has a vacuum density and no rolling-clock reading. The calculation supplies no independent reduction in inputs. Supporting corollary, pending independent scientific challenge. Next test the sensitivity to a regular relative-radiation entropy mode with a specified amplitude or propagate a constrained nonlinear state.

[Independent scientific review at 738b360](../reviews/2026-12-10-transfer/finite-clock-and-weyl-sources.md). The reviewer verifies the uniform angular estimate, source constants and propagation of the Hamiltonian constraint.
