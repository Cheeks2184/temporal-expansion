# 413. Does the transient Weyl discrepancy survive on a fixed photon-density surface?

**LV2/P1.** The [registration](../predictions/finite-start-photon-events.md) at 7521ca6 fixes two relational readouts before computing them. Both models start with the same background photon abundance and dark data. The comparator replaces collisionless neutrinos by a second perfect radiation fluid with the same background abundance and common initial fractional density and velocity. In the linear equations this is equivalent to setting the shear weight to zero and evolving the total radiation as a perfect fluid. A disagreement with that approximation on the [Weyl trajectory](411-compensated-neutrino-transfer.md) does not by itself give the size of a clock or curvature discrepancy.

## Readouts

Let a passive ideal clock follow the timelike energy frame of the perfect photon fluid. For each specified target a, the event occurs when the local rest energy density of the photons equals the homogeneous photon density at a. This construction samples a chosen nonzero Fourier mode in linear response. Its clock, event definition and density standards are common inputs. Assume smooth monotonic background dilution and sufficiently small perturbation for a unique local crossing. Individual photons follow null paths. An ideal clock attached to the fluid is a thought experiment.

Use cosmic-time Newtonian gauge, spatial metric a²(1−2Φ)δᵢⱼ and lapse 1+Ψ. The event displacement is Δt=δγ/(4H) because the background density has logarithmic rate −4H. The induced spatial curvature amplitude is Z=−Φ+HΔt. Its intrinsic three-Ricci scalar is 4k²Z/a² to first order on the spatially flat background. Photon continuity gives Z_N=−K²vγ/3. This equation retains velocity gradients through horizon entry. The [uniform-density curvature construction](https://arxiv.org/abs/astro-ph/0003278v2) and [photon conservation equations](https://arxiv.org/abs/astro-ph/9506072v1) are prior art.

The perturbation of the proper time elapsed between two such events is

    δτ = Δt_f − Δt_i + ∫ Ψ dt.

The unperturbed tag has constant spatial coordinates. Its first-order peculiar motion changes the line element and sampling of the perturbations only at second order. Under a passive time change t̃=t+T, Δt changes by +T, Ψ by −∂tT and Φ by +HT in the spatial curvature convention. Both readings are invariant. A lapse integral with coordinate endpoints alone would retain a boundary gauge term. Proper-time observables at fixed observed redshift have a related endpoint construction with different physical selection. [Jeong and Schmidt](https://doi.org/10.1103/PhysRevD.89.043519)

For the numerical integration write h=(ln H)_N=−2+e, and I=H(∫Ψdt−Δt_i)/α₀. Then I_N=(h−10)I+Ψ/α₀ with I_i=−δγᵢ/(4α₀ᵢ). The two reported quantities are Z/α₀ and I+δγ/(4α₀). Taking the difference at common photon density includes all event shifts at the order being computed. Linearity gives a row of two signed column differences for each sampled output. Its Euclidean length is the exact largest difference over the unit Euclidean launch ball at that sample. This ball describes two input amplitudes and carries no primordial probability or observational calibration.

## Registered results

| Unit launch (v,y) | Max abs(ΔZ)/α₀ (a) | Final ΔZ/α₀ | Max H abs(Δτ)/α₀ (a) | Final HΔτ/α₀ |
|---|---:|---:|---:|---:|
| (1,0) | 2.62628×10⁻⁶ (0.33131) | +2.43657×10⁻⁷ | 5.55313×10⁻⁹ (0.42045) | +4.23538×10⁻⁹ |
| (0,1) | 9.16739×10⁻⁸ (0.36721) | +4.59207×10⁻⁸ | 7.52814×10⁻¹⁰ (1.00000) | +7.52814×10⁻¹⁰ |

For the real Euclidean unit ball the respective maximum row lengths are 2.62736×10⁻⁶ and 5.55740×10⁻⁹. Both meet 0.002 at all 257 samples. Doubling the number of steps changed individual readings by at most 3.14×10⁻¹¹. Raising the last multipole from 8 to 12 left both readings identical at the printed precision. The independently evolved photon-continuity curvature and the Einstein constraint both met 10⁻⁸. The recombination of density, curvature and clock endpoints matters even where the Weyl constraint contains a sizeable instantaneous shear term. Reproduce with `python3 -m experiments.photon_density_events`.

**Judgments.** Empirical adequacy for the CMB or another measured probe remains open. Predictive performance against flat ΛCDM is unscored. GR with the identical material, scales, radiation content, initial momenta, higher moments, background and spectator clock gives the same events. Explanatory saving against that baseline is unsupported. Both event thresholds concern two linearly independent prepared columns at a single k on a specified finite slice. A physically allowed initial-state norm, thermal collisions, baryons and propagation to measured anisotropies remain open.

The [independent discrete-ordinates replay](../reviews/2026-12-10-transfer/photon-events-replay.md) reconstructs the clock time from an unscaled lapse integral and displaced endpoints and reproduces all four event maxima. It also checks an explicit nonzero time-gauge transformation and the independent continuity and Hamiltonian constraints.
