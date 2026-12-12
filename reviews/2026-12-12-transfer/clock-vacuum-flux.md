# Independent review of 757 · Normal stress at kinetic onset

**LV2/P4 · Accept as a conditional proved-math supporting corollary for total stress alone.** GPT-6.3 Astra, high effort. I checked [757](../../research/757-clock-vacuum-flux.md) at `e06f9d6ee309584352523dd73a98d123642d8f0a` against the [protocol](../../predictions/clock-vacuum-flux.md) present at ancestor `f4dff86`. I tried to preserve the classical incident response by changing the relative pair, and to impose a separately conserved ordinary current. The first attempt fails in the registered algebra. The second exposes a restriction worth stating explicitly before applying the map to the baryon-loaded bath.

## Projecting onto the incident leaf

Use a future unit normal n, signature −+++ and a tangential basis eₐ. For a perfect component, T(n,n)=ρ+F(Γ²−1) with Γ=−u·n. The linear correction from Γ vanishes. Projecting T(n,eₐ) retains the velocity relative to n. With t=Hδτ, the trace of the energy perturbation is F(D−3t) by bulk conservation, and the momentum potential is F(w+t) up to a common gradient and normalization. Both combinations are invariant under shifting the reference slice. The pre-transition vacuum contributes no perturbed flux. Its density cancels the outgoing homogeneous dark density by [751](../../research/751-clock-vacuum-corner.md). No continuity of pressure is needed.

At t=D₀/3 the incoming bath contributes zero perturbed energy and momentum potential Fγ U, where U=w₀+D₀/3. Dividing by Fγ, the outgoing equations are therefore

    (Dγ−D₀) + η(D_d−D₀) = 0,
    (wγ+t) + η(w_d+t) = U.

This gives the stated minus sign in wγ+ηw_d. Removing the gradient requires a nonzero mode. If both bath traces survive unchanged, w_d=−D₀/3 and D_d=D₀ commute, in conflict with [755](../../research/755-clock-vacuum-quadratures.md). Even the dark cross bracket with wγ fails. These are necessary stress conditions for a layer-free match. Sufficiency for the full variational problem does not follow.

## Can the extra pair hide the incident velocity?

Write L=1+η, W=wγ+ηw_d and E=Dγ+ηD_d. In units of i, their bracket is cγ+η²c_d=L cγ. The incident values W=w₀−ηD₀/3 and E=L D₀ have exactly that bracket and recover both incident variables. The nontrivial cross terms of y=w_d−wγ and j=D_d−Dγ with these totals are proportional to ηc_d−cγ=0. For any linear combination a w₀+b D₀ plus an independent operator, commuting first with E forces a=0 and then with W forces b=0. This excludes an incident-dependent shear of either relative variable with the prescribed totals fixed.

Conversely, transforming back with (W−ηy,W+y)/L for the velocities and (E−ηj,E+j)/L for the densities gives the cross numerator L cγ−η(c_d+cγ)=0. The diagonal numerators are L cγ+η²(c_d+cγ)=L²cγ and L cγ+c_d+cγ=L²c_d. The pure velocity and pure density brackets vanish. I also checked the full commutator matrix with exact rational arithmetic at η=10⁻⁵⁰, 1/7, 1 and 9/2. The argument assumes equal incoming and outgoing bath normalization, fixed homogeneous H and V, and a regular pair per real mode. It gives no continuum implementation theorem.

The readings obey

    w_d+t = (U+y)/L,       I = (3U+3y+j)/L,
    w_d+Dγ/3 = (U+y−ηj/3)/L.

Thus recentering y can cancel one incident mean, and j must also be centered to recover the full classical match. Two inputs with distinct mean U give different mean w_d+t for any fixed ancillary state. The last expression uses the outgoing uniform-temperature slicing extrapolated from its own bulk solution. That slice generally misses the transition event.

## Size of the response

The [743](../../research/743-clock-pair-band.md) combination vγ+dγ/3 equals U because h cancels. The lower barrier of [753](../../research/753-clock-vacuum-entropy.md) gives xU>x³/13 for the unit cosine at finite x. The [750](../../research/750-clock-pair-surface.md) upper barriers apply with the vacuum dark rows deleted. I obtain x≤.07/100^.994<.00073 and U≤(30+5/3)(.00073)²<1.688·10⁻⁵. The speed amplitude is xU, distinct from the velocity potential U.

Against [752](../../research/752-clock-vacuum-transfer.md) on the same event, a centered extra pair changes the means by B=U/L, A=ΔI=3B, Δvγ=−ηB and Δdγ=0. The weighted momentum and density differences vanish, so the same metric and spectator data can be used in [749](../../research/749-clock-pair-restart.md). In particular A−3B=0. Scaling its largest endpoint bound by linearity gives

    5.27·10⁻⁹ × (3 × 1.69·10⁻⁵ / .001) = 2.67189·10⁻¹⁰.

This is an additional error bound per unit seed at a=10⁻⁶ after the a=10⁻⁸ switch. It carries no bound on a quantum covariance or second-order stress.

## A separate ordinary-current obstruction

For [744’s bath](../../research/744-clock-pair-matter.md) at fixed baryon number per entropy, dρ=Fγ d ln n_b follows from dρ_thermal=T ds and ρ_b proportional to n_b. With the same homogeneous bath on both sides, the fractional jump in normal baryon flux n_b Γ on the incident leaf is consequently

    [δ(n_b Γ)] / n_b = Dγ−D₀ = −ηj/L.

A separately conserved baryon current with no surface store or source would force j=0 as an operator, impossible since [y,j]=i(c_d+cγ). The same issue arises for a separately conserved entropy current on that adiabat. A centered state passes the first-moment test. A zero integral for a nonzero harmonic still permits a local jump. This objection leaves the registered stress-only result intact. A physical extension must account for this jump or revisit the fixed-composition algebra, for example by admitting a relative entropy perturbation and deriving its matching. The compact clock and spatial label variations of 751 remain additional requirements.

## Prior art, relevance and judgments

I searched for sudden cosmological junctions, relativistic flux discontinuities and symplectic dilations. [Deruelle and Mukhanov, §III](https://arxiv.org/pdf/gr-qc/9503050#page=6) give displaced-slice junction conditions. [Copeland and Wands, §V](https://arxiv.org/pdf/hep-th/0609183#page=8) distinguish incoming data from outgoing perturbations with possible surface stress. [Bugaev, Gorenstein and Greiner, Eq. 12](https://arxiv.org/pdf/nucl-th/9906088#page=5) impose separate stress and baryon flux conditions. [Caruso et al.](https://arxiv.org/abs/1009.1108) study environmental modes in bosonic Gaussian dilations. I found no derivation there of this specific incident coefficient. Worth recording because it isolates a compulsory response and locates a further physical consistency test. LV2 and P4 remain open.

- **Empirical viability remains open.** The ideal linear means clear an internal tolerance. Absolute agreement with thermal observations or sky data relative to flat ΛCDM was not tested.
- **Predictive superiority is unsupported.** GR with the same two outgoing stresses, brackets, incoming thermometer and fixed added state gives the same response. No independent observation was withheld or scored.
- **Explanatory superiority is unsupported.** Both scalar accounts use Einstein gravity, the same ordinary history, background calibration and an extra canonical pair with a supplied state and exchange rule. The compact proposal also invokes winding, charge, the relative boundary term and a selected volume. Conservation fixes the incident coefficient in either account. It supplies neither the new mode nor its production law. Flat ΛCDM needs a vacuum density and no such onset. A dynamical derivation respecting the ordinary and label currents could change this judgment.
