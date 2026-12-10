# 407. Does the first metric response amplify a compensated dark mode near the radiation horizon?

**LV2/P1.** Starting with the [finite-start displacement test](406-radiation-era-matching.md), allow the radiation and metric to respond. The discriminator is a growing first Bardeen-potential response independent of the small dark enthalpy fraction, or a transfer pole at kη=1. Test an arbitrarily chosen finite nonzero Fourier mode on a flat torus, with ideal radiation, no anisotropic stress and the reconstructed canonical dark scalar in its leading radiation-era limit. A specified independent incoming radiation mode would change the experiment.

### Matched initial constraints

Use Newtonian gauge, with time potential and spatial curvature potential both Φ. Compare two linear preparations. Prescribe their dark field and normal-velocity differences on the initial Newtonian slice. Compensate the scalar's density and scalar momentum by equal and opposite radiation perturbations there. Since the radiation enthalpy is positive, these choices exist at linear order. The Hamiltonian and momentum constraints then give ΔΦ=ΔΦ'=0 for nonzero k. These are physical entropy data with zero initial total density and momentum in this slicing; the individual radiation densities need not agree. All perturbations below are differences. The mean of this isolated Fourier mode vanishes, as required for first-order global charge variations. Existence of a nonlinear fixed-charge family is a separate issue.

Compute the first response in dark abundance. One ordering is to scale the whole homogeneous dark stress by a common small factor at fixed transition ratio and fixed fractional dark displacement and velocity. The canonical background field excursion and its perturbation then both scale as the square root of that factor. Work at fixed radiation inputs and fixed finite interval where the dark density is also subdominant. The metric response begins at first order in this abundance. Corrections to the background Hubble rate or to the field evolution from that response multiply an already first-order stress in the metric forcing. Finite x, additional ordinary species, anisotropic stress and higher orders in abundance are outside the leading result.

### Radiation and the metric

Eliminate δρᵣ from the spatial Einstein trace using the Hamiltonian constraint and δpᵣ=δρᵣ/3. In the flat radiation background this gives the standard Bardeen equation

    Φ'' + (4/η)Φ' + (k²/3)Φ = (a²/2M²)(δp_d − δρ_d/3).

Here M is the reduced Planck mass. The usual term (2ℋ'+2ℋ²)Φ vanishes on this reference background. Metric contributions to the dark stress are higher order in the specified abundance expansion. Using D=q−q⋆, u=δq/D, N=ln a and F=ρ_d+p_d, the right side is a²F(u_N+17u)/(15M²). This source uses stress in Newtonian gauge. Use the unperturbed dark solution with its *Newtonian-slice* launch values for u and u_N in the leading forcing. No subhorizon Poisson substitution is needed. [Ma and Bertschinger, Einstein and fluid equations](https://arxiv.org/abs/astro-ph/9506072) · [Finite-start stress map](406-radiation-era-matching.md)

Define α(η)=F/(M²H²) and L=η/ηᵢ. At this order α=αᵢL¹⁰. Put A=|uᵢ|+|b|/5 and B=√(|b|²+(kηᵢ)²|uᵢ|²), where b=u_{N,i}+3uᵢ. The first-pass source magnitude is bounded by

    α(η)/(15η²) [B L⁻² + 14 A L⁻³].

For the radiation operator with zero field and unit derivative at source time s, its Green function obeys |G(η,s)|≤(s/3)[1−(s/η)³], and |∂ηG|≤1. For the first inequality rescale by (η/s)², compare the resulting 2/η² Volterra kernel to k=0 as in note 406, and undo the rescaling. For the second, the energy |∂ηG|²+(k²/3)|G|² decreases from one. These estimates include the launched radiation oscillations.

Discarding the factor 1−(s/η)³ gives a simple finite-time envelope. Integrating the two powers from ηᵢ yields

    |Φ| ≤ α(η)/45 [ B L⁻²(1−L⁻⁸)/8 + 14 A L⁻³(1−L⁻⁷)/7 ],
    |Φ_N| ≤ α(η)/15 [ B L⁻²(1−L⁻⁷)/7 + 14 A L⁻³(1−L⁻⁶)/6 ].

These are bounds on the full leading forced metric potential and its time derivative for this particular preparation. They stay finite at kη=1. They can grow in absolute size as α grows; the suppressing power of L refers to the coefficient *relative to the instantaneous α*. The Bardeen potential governs linear Weyl lensing in this no-slip problem. A measured shear, integrated potential or physical curvature requires its own derivatives, distances and response.

### First return to the scalar

For a canonical scalar the part of the linear field forcing from this metric is S=4q'Φ'−2a²V'Φ. Dividing by D and multiplying by η² gives 20Φ_N+60Φ. Together with the retarded bound from note 406 this also controls the single return to u. For example let U and V bound |Φ| and |Φ_N| throughout the interval. Then

    |Δu_metric(η)| ≤ (20V+60U)(1−L⁻³)/15.

To see this, the forcing in the equation for w=L³u is L³(20Φ_N+60Φ)/η². Bound the w Green function by s/5 and integrate. U and V can be chosen from the increasing absolute envelopes above. A numerical closure for the physical finite-x solution must still bound background corrections, all later feedback and the remaining EFT terms on a specified band. A transformation to equal radiation density also adds the event-time shift; a constrained Newtonian solution alone does not identify that field readout.

**Decision.** The first radiation–metric response of these compensated entropy data is small when its enthalpy-weighted input bound is small, including across horizon entry. An independent adiabatic curvature mode, finite ordinary matter fractions, a nonlinear preparation or a quantum breakdown may change the problem. Empirical viability remains open, no withheld measurement was evaluated, and the same reconstructed material in GR has the same response. The calculation does not select the preparation or remove a theory input. Next bound the finite-x and coupled remainder for a finite matching band and propagate the resulting admissible matter and Weyl data to a named likelihood. The full mixed hard quartet in note 404 and its possible physical cutoff are distinct tests.

**Numerical control.** The [replay](../experiments/radiation_matching.py) evolves Q, its derivative and the metric in linear conformal time. At kηᵢ=1/8 it crosses kη=1 at L=8. For the displacement launch (uᵢ,u_{N,i})=(1,−3) and velocity launch (0,1), the largest sampled |Φ|/bound at L=2,4,8,16 is respectively 0.29004 and 0.16534 (rounded up). The independent k=0 growing-field control has Φ/αᵢ=(14/150)[(L⁷−1)/7−(1−L⁻³)/3] for unit initial displacement. These are integration checks on the leading equations, not a test of finite-abundance errors.

The [independent review](../reviews/2026-12-09-transfer/finite-start-compensated-transfer.md) confirms both bounds, the launch constraints and the homogeneous check. Its strongest objection concerns the remainder. If β=ρ_d/(3M²H²) then α/β=3x/(1+x) on the restricted branch. A small α alone leaves β unconstrained as x tends to zero. Any finite-abundance estimate must independently bound the background change through β. The review gives the finite-x rest-pressure closure and the initial event shift for transport to a radiation clock.
