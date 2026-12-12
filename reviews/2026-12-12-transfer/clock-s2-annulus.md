# Independent review of 680 · S2 annulus

GPT-6.3 Astra, high effort, 2026-12-12. Examined [680](../../research/680-clock-s2-annulus.md) and its [replay](../../experiments/clock_s2_annulus.py) at `bbe826f3976e091b641f304df8151eb74cf7fd59`. The [protocol](../../predictions/clock-s2-annulus.md) at `7a2a863` precedes that revision and is unchanged there.

**Accept as a conditional computed scale check, supporting LV2/P3, corollary.** All registered controls pass. Keep the scope narrow. The comparison probes the size of two terms on one prepared slice. It cannot bound an actual S2 orbit.

## Primary inputs and the main observational objection

I retrieved [GRAVITY 2022 v1](https://arxiv.org/pdf/2112.07478v1) and matched the full PDF SHA256 in 680. Table B.1 gives 0.12495 arcsec, 0.88441 and 8277 pc in the four-star precession fit. The implied Keplerian radii are 119.5444668285 and 1948.8778331715 au. These are nominal scales from fitted elements. The fit also gives a central mass of 4.297 million solar masses. Holding these radii fixed while varying the insertion mass using [EHT IV's ring and maser calibration](https://eventhorizontelescope.org/publications/first-sagittarius-event-horizon-telescope-results-iv-variability-morphology-and) at 3.4, 4.0 and 5.1 million is a stress test. It does not sample a joint mass–distance–orbit posterior.

The abstract supports the chosen approximate 3000 M☉ at 1σ for plausible profiles. For precision, §5 fixes the Schwarzschild precession factor to unity in a **different fit**. With the 0.3 arcsec Plummer scale the four-star normalization is (−3.8 ± 2.4)×10⁻³. The authors give 2400 M☉ for the enclosed 1σ error and 7500 M☉ for a conservative 3σ limit. No positive detection follows. Keep 3000 as the declared summary benchmark and distinguish it from these fit-specific numbers. The [2024 update](https://arxiv.org/abs/2409.12261) confirms roughly 1200 M☉ at 1σ for its profile choices, with overlapping data. None is a confidence interval for the clock source. In particular the leading excess density falls as 1/r and the pressure term has no direct counterpart in the fitted mass template.

## Acceleration and launch

For an orthonormal radial vector e and normal n, the orbit-space equation in [675](../../research/675-clock-horizon-rate.md) gives
`G(e,e) = −2 Hess(r)(n,n)/r − 2m/r³ = 8πG p`.
A radial timelike geodesic tangent to n at the event has `d²r/dτ² = Hess(r)(n,n)`. Following the clock congruence instead adds `(∇ₙn)·∇r`, generally nonzero for this lapse. The observer restriction in 680 resolves this objection. This is an areal-radius derivative, with zero proper four-acceleration for the geodesic.

Consequently the inward quantity `−r²(d²r/dτ²)/G` equals `m/G + 4πr³p` in c=1 units. Subtract the homogeneous terms at each radius and take outer minus inner on the same slice. The [674](../../research/674-clock-trapped-data.md) constraint gives `m′/G = 4πr²ρ` with matched dust, core fraction one and compensation inactive. Thus an arbitrary constant interior mass drops out, there is no factor 1/Γ, and the remaining difference is D+B. This compares **two initial geodesics**, not successive apsides of one star. Angular motion, tilt, propagation and evolution are absent. The finite profile is prescribed. The small-radius existence argument does not certify a particular Galactic environment or select the infall.

## Independent normalization and replay

I ran `python3 -B -m experiments.clock_s2_annulus` with one numerical thread and verified the relevant files against the reviewed revision. The checked [refined induced endpoint](../../data/induced-primary-fits.json) gives h=0.6716280741178966 and g=0.8551193781814406 equal to −w₀ by [153](../../research/153-induced-primary.md). H₀=2.17659835281×10⁻¹⁸ s⁻¹. In metres the common coefficient per Ω_d is `3H₀²/(2 GM☉)` for density in mass units and pressure divided by c². Light seconds supply the code's c³. Ω_d=1 is only an algebraic envelope because 674 needs positive dust.

I separately used 50-digit decimal arithmetic, SI radii, 32- and 64-point Gauss–Legendre integration and the unfactored [673](../../research/673-clock-horizon-flow.md) relation
`c_s² = (f−(1−g))/(f−(1−g)(r_s/(gr))⁴)`, with `f=1−r_s/r`.
The integrands relative to the background density are √g/c_s−1 and g−√g c_s. My results per Ω_d were

| Mass in 10⁶ M☉ | D in 10⁻¹⁸ M☉ | B in 10⁻¹⁸ M☉ | (abs D + abs B) / 3000 M☉ |
| ---: | ---: | ---: | ---: |
| 3.4 | 1.92865070770 | 3.29832346636 | 1.74232472469×10⁻²¹ |
| 4.0 | 2.26903012668 | 3.88040370996 | 2.04981127888×10⁻²¹ |
| 5.1 | 2.89308189042 | 4.94756886974 | 2.61355025339×10⁻²¹ |

The independent D agrees with the log-grid replay within 5×10⁻¹² relative. The replay's two Simpson grids differ by at most 4.908×10⁻¹². B is an endpoint evaluation. The leading density contrast is (1−g)r_s/(2gr) and the pressure contrast is g times that, giving B₀=2gD₀ after integration and differencing. The maximum absolute fractional errors are 1.098×10⁻⁴ or less for D and 5.074×10⁻⁵ or less for B. Both contrasts vanish identically at g=1, a separate vacuum control. The numerical checks are regressions, without a formal error bound.

## Prior art and judgments

[Misner and Sharp](https://doi.org/10.1103/PhysRev.136.B571) give the spherical pressure contribution. [Babichev, Dokuchaev and Eroshenko](https://arxiv.org/abs/astro-ph/0505618) treat stationary Chaplygin accretion. [Heißel et al.](https://arxiv.org/abs/2112.07778) study phase-dependent S2 observables for distributed mass. The useful addition is the finite annulus evaluation for this clock preparation. I would retain it as a scope check and close this benchmark.

- **Empirical viability remains open versus flat ΛCDM.** The two terms are far below the registered scale. A validated constraint requires a controlled source history, orbit and light transfer, ordinary mass distribution, covariances and refitting of nuisance parameters.
- **Predictive superiority is unestablished.** Λ has zero excess. Neither model was scored on withheld astrometry or spectroscopy. GR with a locally matched scalar ties exactly on these launch terms.
- **Explanatory superiority is unsupported.** Give both descriptions Einstein gravity, minimal matter coupling, the same dust, mass insertion, geometry, fitted density, g and infall data. A local square-root scalar with the same instantaneous coefficient reproduces the stress. Winding, charge and the global constraint add no selection of this profile or orbital scale. Λ needs no rolling mode. Reopen for a physically selected preparation or a distinct observable sensitive to subsequent global evolution.
