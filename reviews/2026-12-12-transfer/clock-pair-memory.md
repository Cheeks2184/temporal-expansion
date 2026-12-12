# Independent review of 742 · Pair disappearance and the radiation reset

**LV2/P1 · Retain as a conditional computed supporting corollary.** GPT-6.3 Astra, high effort, independent falsification of [742](../../research/742-clock-pair-memory.md) and its [driver](../../experiments/clock_pair_memory.py) at `09d1568142ebb473cddd30f4e5faa1e03415a4bc`. The [protocol](../../predictions/clock-pair-memory.md) is in the immediate parent `e910a23`. I tested whether a change of normalization, transition matching or numerical cancellation could reverse any endpoint decision. All three survive under local adiabatic decoupling. Clarify the matching surface and the meaning of thermal normalization before publication. No sky data used.

## Constraints and matching

For a nonzero mode taken to long wavelength, let Aᵢ = δρᵢ/(ρᵢ+pᵢ). In the sign convention of 728 the curvature on a uniform species density slice is −Φ+Aᵢ/3. The reset has Φ=−1 and both Aᵢ vanish at leading order, even though the order-k² compensation is uneven. The post-split barotropes conserve this curvature separately. With unit curvature, Aᵢ=3h and the energy and momentum equations give Φ′+Ψ=−(1+r)h=(1+r)w. Substitution of wᵢ=−h in each Euler equation cancels the individual sound speeds. Thus h′=1−(2+r)h+S.

With F₂=2σν the traceless constraint gives S=3fQ for Q=F₂/x², using the **energy** fraction f, while w uses enthalpy weights. The hierarchy gives Q′=−8h/15−2rQ. Conservation gives f′=(2r−2)f, hence S′=−2S−8fh/5. The stationary r=1 solution has Ψ=−2h and Φ=h−1 with h=1/(3+0.8f). This fixes the sign and factor of two of the large control discrepancy independently of the integration. The pre-split homogeneous h error decays at rate 2+r in ln a over more than 14 e-folds. After release the maximum-norm logarithmic matrix bound is max(−1−r,−2+1.6f)<0.

**Matching qualification.** Read “match the adiabatic density” as continuity of total density and common velocity with isotropy in the fluid frame on the local T=3 MeV surface. In equilibrium this is a uniform-density surface. Both outgoing densities are uniform there, so both outgoing curvatures equal the incoming one. The two species were exchanging energy before release. Their separate Newtonian-gauge δρᵢ need not be continuous at the unperturbed coordinate time.

As a falsification test, imposing the latter continuity would give δT/T=3h s_total/C_total just before release, where C=dρ/dT. I obtain 3s_total/C_total=0.9993191291 and h=0.3333780884. Carrying those densities unchanged across a fixed coordinate time gives Aν−3h=−0.00068096 and Aγe−3h=+0.00065131. The resulting conserved relative entropy would shift the late total curvature by about +3.69×10⁻⁵ after reweighting with the final fractions. This alternative violates the outgoing adiabatic assumption. The code implements the local adiabatic case correctly.

## Timing and precision

Three massless neutrino pairs give ρν/Tν⁴=7π²/40. The photon plus pair bath gives a_D³sγe(3 MeV)=4π²T₀³/45. Entropy conservation implies d ln a/d ln(3 MeV/T)=C/(3s) with neutrinos included only before release in this ratio. They remain in the Friedmann density and pressure throughout. I find a_D=5.59169397813×10⁻¹¹, Tγ at launch 1.6799509473 MeV and at the endpoint 0.0002348654181 MeV. Thus the reset occurs after release, at f=0.48800756. The final Tν/Tγ=0.7142423126 and f=0.40587340782077. The latter requires the thermal content, electron mass and split temperature. T₀ cancels from the asymptotic fraction, though it locates the transition relative to the specified scale factors.

I ran `/home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python -B -m experiments.clock_pair_memory` with one numerical thread. The maximum change of the nine differences was 6.75016×10⁻¹⁴ between the registered resolutions. All component decisions repeated.

I also integrated in N=ln(a/a_D) from −16 by fixed-step RK4, solving comoving entropy for T at each stage. I evaluated ρ and p independently by trapezoidal quadrature in ln(particle momentum/T) from −18 to 4.5, avoiding the heat-capacity routine. I evolved (h,Q) relative to the final stationary solution and separately evolved the homogeneous reset-minus-incoming difference from launch to avoid subtracting two order-one outputs. Paired N and log-momentum steps were (0.01,0.08), (0.005,0.04) and (0.0025,0.02). The finest launch values were (h,S)=(0.31590063274,−0.08704904381).

| Reset minus control at a=10⁻⁶ | ΔΦ | ΔΨ | Δw | Each below 10⁻⁸ in magnitude |
|---|---:|---:|---:|---|
| Final fraction, regular | +1.051125×10⁻⁹ | −2.332733×10⁻⁹ | −1.051125×10⁻⁹ | Yes |
| 0.40, regular | −0.00042568534 | +0.00085137044 | +0.00042568534 | No |
| Same bath, incoming | −4.188494×10⁻¹¹ | −3.890831×10⁻¹¹ | +4.188494×10⁻¹¹ | Yes |

These are convergence checks, without a certified error enclosure. The first row contains both the changing-bath transient and the reset effect. Only the third isolates the reset. The endpoint result supplies no uniform-in-time or finite-k guarantee.

## Prior art, relevance and judgments

The prior-art search found the [Ma and Bertschinger hierarchy](https://arxiv.org/pdf/astro-ph/9506072), [Bashinsky and Seljak, equations 66–67](https://arxiv.org/pdf/astro-ph/0310198) on common superhorizon velocity and neutrino stress, [Deruelle and Mukhanov](https://arxiv.org/pdf/gr-qc/9503050) on physical matching hypersurfaces, and [Bennett et al., section 3](https://arxiv.org/pdf/1911.04504) on finite electron mass under instantaneous decoupling. The value here is the registered separation of two approximation errors for the project launch. The underlying transfer and thermal effects are established.

- **Empirical viability remains open.** The fixed 0.40 approximation fails this internal metric budget against the ideal changing bath. The calculation tests neither 736 within its own bath nor absolute agreement with observed radiation or structure.
- **Predictive superiority is tied** with GR given the same passive limit, species, curvature and release history. No parameters were fitted or independent observations withheld. The threshold judges the endpoint approximation alone.
- **Explanatory superiority is unsupported here.** Ordinary Einstein gravity with the same equilibrium equation of state, entropy normalization, split, free hierarchy and initial data recovers all three readings. The extra induced material is passive and selects none of these inputs. A finite-band test with controlled thermal transport and matter would advance P1.
