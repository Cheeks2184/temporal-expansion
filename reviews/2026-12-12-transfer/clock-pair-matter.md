# Independent review of 744 · Matter through the ideal thermal split

**LV2/P1 and P2 · Retain as a conditional computed supporting corollary.** GPT-6.3 Astra, high effort. I reviewed [744](../../research/744-clock-pair-matter.md), [the extended solver](../../experiments/clock_pair_band.py) and [the matter driver](../../experiments/clock_pair_matter.py) at `e14d150dfe3ddef523fd562a6ec01deed10b90ad` against the [registration](../../predictions/clock-pair-matter.md) at `6111fde`. The registered decisions survive an independent integration. I recommend one wording correction at decoupling and keeping the fixed-horizon qualification prominent. No sky data used.

## Baryon inertia and the split

With conserved baryon number per unit coupled entropy, write ρ_b = βs on each side of release. The constant β changes when neutrinos leave the bath, because the entropy counted in s changes. The baryon density itself is continuous. At zero thermal chemical potentials, dp/dT = s and T ds/dT = C. Hence

    d(ρ_th + ρ_b)/dT = C(1 + ρ_b/(Ts)),
    dp/d(ρ_th + ρ_b) = (s/C)/(1 + ρ_b/(Ts)).

Rest mass adds inertia and no pressure. Its separate dilution as a⁻³ cancels its contribution to the temperature evolution, giving d ln a/d ln(3 MeV/T) = C/(3s). Neutrinos enter both C and s before release. In the photon limit this gives c² = 1/[3(1 + 3ρ_b/(4ρ_γ))]. The solver implements both limits, counts free neutrino energy only once and keeps CDM out of the acoustic inertia.

**Wording correction.** The matched quantity is the **density perturbation in enthalpy units** Aᵢ = δρᵢ/(ρᵢ+pᵢ). A literal fractional enthalpy perturbation would be (1+cᵢ²)Aᵢ for each outgoing barotrope, generally different across daughters. On the local 3 MeV surface the parent bath, the locked baryon number and both daughter densities are uniform. CDM need not be uniform there. Under a common conformal time shift α with δρ → δρ − ρ̇α, Aᵢ shifts by 3ℋα on the corresponding conserved branch and Φ by ℋα. Thus dᵢ = Aᵢ − 3(1+Φ) is invariant and both daughters inherit the parent d. This does not require continuing the pre-split energy-exchanging neutrino contrast at fixed coordinate time. The shared velocity follows from tight locking and release without impulse. Uniform density alone would not fix it. Isotropy in the parent rest frame sets the higher moments to zero at linear order. The code copies the correct variables, preserving the total momentum and all five readings.

The identity −Φ+Aᵢ/3 = 1+dᵢ/3 gives unit curvature at leading order. At the reset the finite compensation fixes d_fluid = x²/q_fluid, d_c = d_ν = 0. There is a determined relative entropy at order x² even without a free CDM amplitude. The longitudinal velocity is a gauge-fixed reading. V is a velocity difference and I = δρ_d/(ρ_d+p_d)+3w_d is the rest-frame density in the passive limit. The added pressureless Euler row gives w_c′ = −(1+r)w_c+Ψ, equivalent to the code's v_c′ = −(1+r)v_c+M. The cold weight is 3ρ_c/(2ρ), the free weight 2ρ_ν/ρ and the remaining weight is the coupled enthalpy. They sum to 1+r.

## Physical units and numerical challenge

The archived refined entries 1 and 2 (zero-based) are ω_b and ω_c. With H₁₀₀ = ℏ(100 km s⁻¹)/(3.0856775814913673×10¹⁹ km), 3H₁₀₀²/(8πG) = 8.09589845×10⁻³⁵ MeV⁴. An SI conversion using SciPy constants and multiplying the mass density by c²(ℏc)³ gives 8.09589755×10⁻³⁵ MeV⁴ after unit conversion. The small difference is consistent with rounding of constants. No additional fitted h² belongs here. I obtain a_D = 5.59169398×10⁻¹¹ and a final neutrino fraction **within radiation** of 0.40587340782. At a = 10⁻⁶ the matter/radiation ratios are 0.00336043 and 0.00337291. The slip uses the neutrino fraction of the **total**, as required.

I ran `/home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python -B -m experiments.clock_pair_matter` with one numerical thread. The training checksum, decoupling continuity and zero-matter checks passed. Peak accepted-step constraint residual was 4.77049×10⁻¹⁷ and grid movement 8.43770×10⁻¹⁵. The pinned band driver separately gave residual 4.59702×10⁻¹⁷ and movement 6.71685×10⁻¹⁴ with 743's decisions intact.

I also integrated in N = ln(a/a_D) using fixed RK4 steps 0.01 and 0.005. I tabulated energy and pressure by trapezoids in ln(p/T) from −18 to 4.6 at spacing 0.05, inverted the entropy history by cubic splines on a log-temperature grid of spacing 0.001, and used −(d ln T/dN)/3 for s/C. I started the incoming and matched branches 16 e-folds before release and endpoint respectively. I evolved unshifted velocities and Uℓ = 3f Fℓ/x² through ℓ = 12 with the next moment zero. The common damping of Uℓ is −2Uℓ. For the metric I used the energy constraint

    W = −[Σqᵢ(dᵢ+3+3Φ)+x²Φ]/3,    Φ′ = W−Ψ,

and checked Σqᵢwᵢ against W independently. The finest endpoint momentum residual was below 2.7×10⁻¹⁴ and maximum movement of the differences below 7.1×10⁻¹⁴. These checks establish numerical reproducibility without a rigorous error enclosure.

| Independent absolute maxima over the five readings and three endpoint x values | Same bath incoming | Matched with matter | Incoming without matter | Signed ΔI at .07 for omission |
|---|---:|---:|---:|---:|
| Rolling inputs | 5.0350×10⁻¹¹ | 2.334918×10⁻⁹ | 1.714296×10⁻⁴ | +1.477024×10⁻⁸ |
| Vacuum inputs | 5.0351×10⁻¹¹ | 2.334926×10⁻⁹ | 1.720648×10⁻⁴ | +1.482450×10⁻⁸ |

Both matter-retaining comparisons pass at each x. Omission fails at each x, with the largest discrepancy in the total velocity. Only the same-bath comparison isolates the reset.

**Retrospective normalization check.** At x = .07 the rolling, vacuum and matter-free wavenumbers are 0.15089547, 0.15089641 and 0.15064257 Mpc⁻¹. To challenge the omission decision I repeated the radiation-only incoming calculation at each full model's k, multiplying its endpoint x by √(1+ρ_m/ρ_rad). Omission still fails at every mode. At the largest mode reset minus radiation gives ΔI = −6.43631×10⁻⁷ and −6.46021×10⁻⁷, respectively, with maximum movement under step halving below 1.2×10⁻¹³. The sign and size of this individual reading are sensitive to the comparison convention. The registered values apply only at fixed x. This check supplies no new validation criterion.

## Prior art, relevance and judgments

[Ma and Bertschinger, §§5.7 and 5.3](https://arxiv.org/pdf/astro-ph/9506072) give tight coupling and the massless hierarchy. [Hu and Dodelson, §3](https://arxiv.org/pdf/astro-ph/0110414) give the photon-baryon sound-speed limit. [Deruelle and Mukhanov](https://arxiv.org/pdf/gr-qc/9503050) explain physical matching surfaces, and [Bennett et al., §3](https://arxiv.org/pdf/1911.04504) treat finite electron mass in the instantaneous split. The established mechanisms matter here because dropping ordinary matter would dominate the specified transfer budget. The project-specific result concerns the chosen compensated launch and two calibrations at three endpoints.

- **Empirical viability remains open.** The ideal approximation with matter passes the internal endpoint test against its incoming and matched controls. This tests no absolute sky agreement, continuous band, finite drag, realistic heating, nonlinear evolution or finite dark backreaction.
- **Predictive superiority is tied** with GR at identical passive inputs. The two density sets came from prior fits. No new fit or withheld observation enters this 10⁻⁸ approximation test. A vacuum model has no intrinsic rolling clock.
- **Explanatory superiority is unsupported here.** GR recovers the metric from the same species, densities, equilibrium law, split temperature, initial partition and free hierarchy. Adding the same passive scalar with its initial data recovers V and I. The restricted premise supplies none of the plasma inputs. A finite gravitational response with controlled matching errors would change the scope of this comparison.
