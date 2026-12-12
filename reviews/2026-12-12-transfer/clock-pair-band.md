# Independent review of 743 · Finite wavelengths through the pair transition

**LV2/P1 · Accept as a conditional computed supporting corollary.** GPT-6.3 Astra, high effort, independent derivation and numerical challenge at `efd938cc682728b13bbd0eb79364d0a7937abde7`. I checked [743](../../research/743-clock-pair-band.md) against the [registration](../../predictions/clock-pair-band.md) at `ac61fe0`. A wrong pressure or shear term, an unresolved energy constraint, or a changed endpoint decision under refinement would defeat this pass. All three checks survive. The result is worth recording because the fraction error persists at finite wavelength and reaches one of the passive readings. P1 stays open.

## Independent equations

Take derivatives in ln a, use the spatial potential Φ and lapse potential Ψ, and let Eᵢ=δρᵢ/(ρᵢ+pᵢ). With wᵢ=ℋθᵢ/k², x′=rx and q=1+r, the Newtonian gauge momentum and energy equations are

    Φ′+Ψ = Σqᵢwᵢ = M−qh,
    x²Φ + 3(Φ′+Ψ) = −ΣqᵢEᵢ.

For each separately conserved barotrope, (ln(ρᵢ+pᵢ))′=−3(1+cᵢ²) cancels the local pressure dilution in Eᵢ′. Thus Eᵢ′=3Φ′−x²wᵢ and wᵢ′=−(q−3cᵢ²)wᵢ+cᵢ²Eᵢ+Ψ−σᵢ. With h=1+Φ, dᵢ=Eᵢ−3h and vᵢ=wᵢ+h this gives

    h′=1−(1+q)h+S+M,    dᵢ′=−x²(vᵢ−h),
    vᵢ′=−(q−3cᵢ²)vᵢ+cᵢ²dᵢ+M−σᵢ.

Only the neutrinos carry shear, with σν=F₂/2 and S=3fF₂/x². The dipole F₁=4xwν/3 gives G₂′=8wν/15−3xG₃/5−2rG₂. The same rescaling adds −2rGℓ to each higher streaming row. At the instantaneous split the common E and w preserve both weighted sums since the component enthalpies add. Isotropic emission gives zero slip there. The incoming and outgoing five readings therefore agree under this specified matching. The equilibrium derivatives give c²=s/(dρ/dT) and d ln a/d ln(T_D/T)=(dρ/dT)/(3s) for the coupled sector. Only the background expansion includes the decoupled gas in addition.

For the passive rolling component let H_d=ρ_d+p_d and D=δρ_d/H_d. Since H_d′=6H_d and ρ_d′=−3H_d, the adiabatic pressure derivative is −3. Transforming unit rest sound speed back to Newtonian gauge gives δp_d/H_d=D+3[1−(−3)]w_d. Energy and momentum conservation then give

    D′=−12D−(36+x²)w_d+3Φ′,    w_d′=(2−r)w_d+D+Ψ.
    v_d′=−qv_d+I+M,    I′=−9I+3(M−qv_d)−x²(v_d−h).

The last line follows by differentiating v_d=w_d+h and I=D+3w_d. Relative velocity is V=w_d−Σqᵢwᵢ/q=v_d−M/q. These rows require a rolling limit with nonzero enthalpy before normalization. A vacuum has no such clock reading.

## Failed run and corrected controls

The strongest check is independent of the integrator. Set A=Σqᵢdᵢ, B=Σqᵢcᵢ²dᵢ and C=3M+A+x²Φ. Using qᵢ′/qᵢ=2q−3−3cᵢ² and Σqᵢσᵢ=x²S/3 gives

    M′=(2q−3)M+B−x²S/3,
    A′=(2q−3)A−3B−x²(M−qh),
    C′=(2r−1)C.

In pure radiation a missing initial density with vᵢ=0 therefore gives C_final=−x_final²(1−h_initial) exp(−hot). At .07, hot=12 and f=.4058734078203, this predicts −2.10511912981·10⁻⁸. I suppressed only the two incoming density assignments in an in-memory copy of the pinned driver and retained the separate reset. The coarse matched control gave −2.10511913001·10⁻⁸ and the assertion rejected it. The same-bath incoming residual reached 1.122·10⁻¹². The matched Φ difference at .07 changed from +2.89313840·10⁻⁹ to +1.04904108·10⁻⁹ on restoring the density. At zero shifted velocities the constraint fixes the weighted sum. Equal dᵢ is an additional adiabatic choice.

I ran `/home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python -B -m experiments.clock_pair_band` with one numerical thread and checked the pinned source again in memory during concurrent work. Maximum accepted-step |C| was 2.776·10⁻¹⁷ and maximum movement across all 45 differences was 6.717·10⁻¹⁴. Both clear 10⁻¹⁰. The split continuity assertion passed. Fine-grid maximum absolute differences over the five readings per unit seed at a=10⁻⁶ were

| Reset minus control | .01 | .04 | .07 |
|---|---:|---:|---:|
| Regular, matched f | 2.332724·10⁻⁹ | 2.332586·10⁻⁹ | 2.332283·10⁻⁹ |
| Regular, f=.40 | 8.513657·10⁻⁴ | 8.512946·10⁻⁴ | 8.511381·10⁻⁴ |
| Incoming, same bath | 4.205547·10⁻¹¹ | 4.461209·10⁻¹¹ | 5.023482·10⁻¹¹ |

At the registered 10⁻⁸ threshold the .40 control fails Φ, Ψ and weighted velocity at all three points. Its V differences are −7.095·10⁻⁹, −1.135·10⁻⁷ and −3.475·10⁻⁷. Its I passes everywhere. Both other controls pass every reading.

I also solved in ln a with RK45 (maximum step .013, relative tolerance 2·10⁻¹³, absolute 10⁻¹⁶), evolving ln T by −3s/(dρ/dT), with the same 192-node equilibrium integrals and ℓ=10 closure. I eliminated M using C=0, evolved U=wν−wγ by U′=−rU+(1−3cγ²)vγ+dν/3−cγ²dγ−F₂/2, reconstructed vγ=(M−2fU)/q, and integrated the unshifted D,w_d rows above. This independent evolution agreed with the pinned differences within 3.41·10⁻¹⁴. It shares the thermodynamics and closure. Neither this check nor joint refinement bounds the infinite tail, the exact regular-start remainder or intermediate wavelengths.

## Prior art and judgments

The search covered Newtonian neutrino hierarchies, superhorizon fraction dependence and rest-frame pressure transformations. [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) supply the Einstein and free hierarchy conventions. [Bashinsky and Seljak](https://arxiv.org/abs/astro-ph/0310198) treat shifted density variables and the neutrino dependence of radiation potentials. [Bean and Doré](https://arxiv.org/abs/astro-ph/0307100) give the rest-frame sound-speed prescription. I found no exact precedent for the three particular reset comparisons with these passive readings. The underlying dynamics and sensitivity to free fraction are established.

- **Empirical viability remains open.** The .40 substitution fails the ideal-bath comparison. No sky measurement enters, and neither the .40 solution on its own assumptions nor κ=2 is thereby excluded.
- **Predictive superiority is unsupported.** Equal-input GR has identical visible transfer here. Adding the same test material reproduces V and I. Pure ΛCDM has no corresponding rolling measurement. No held-out observation was scored.
- **Explanatory superiority is unsupported for this test.** Both descriptions receive the gravity law, thermal normalization, species, instantaneous split, free hierarchy, seed and compensation. The passive rows additionally use the supplied rolling enthalpy law, rest speed and initial state. No scale or partition is derived by this comparison. Physical heating, matter loading and finite dark backreaction require separate tests before extending the conclusion.
