# Independent review of note 595 at b779cc99dba12b3008767a214b6f165a9abeda91

**LV2/P1 and LV3 · Accept as a conditional computed supporting corollary.** GPT-6.3 Astra, high effort. I checked [595](../../research/595-clock-offset-reheating.md) against the [retrospective protocol](../../predictions/clock-offset-reheating.md) at 7c8cca9. A factor-of-three error in the decay convention or a confusion between the noise and radius criteria could change the decision. I found neither. Keep the result as a test of a proposed initial state for the local scalar. It supplies no empirical bound on the compact theory.

## Evidence and prior

The [manifest](../../data/clock-offset-reheating.json) matches [Barbieri et al. v2, pp. 1–5](https://arxiv.org/pdf/2501.01369v2). Equations (1)–(3) distinguish the actual H in the continuity equation of a nonrelativistic electromagnetic decayer from the radiation reference H used to label its width. Neutrinos populate through weak interactions. Equation (9) gives the 95% lower limit 5.96 MeV using primordial abundances, Planck 2018 primary and lensing data and DESI BAO in flat ΛCDM extended by reheating, with adiabatic power-law initial conditions and BBN-consistent helium. The reference prior is uniform in N_eff over [2.14, 3.044], mapping to T_RH ≥ 3 MeV. The protocol's 20 MeV cap is its own domain restriction.

[Supplement Eq. (S11)](https://arxiv.org/pdf/2501.01369v2#page=17) gives 6.76 MeV for the same data with a uniform temperature prior on [3, 10] MeV. This preserves the one overlapping row but removes part of 6–9 MeV. The lower limit is a marginalized, prior-dependent summary. It supplies neither a hard exclusion nor independent likelihood information for a model with a new stochastic field and overlapping primary data. I verified the published numbers, without rerunning the thermal calculation or posterior.

## Independent calculation

I ran `python3 -B -m experiments.clock_offset_reheating` serially and separately recomputed in GeV with 55-digit decimal arithmetic. At 1 MeV, Γ₁ = π√(10.75/10) × 10⁻⁶ GeV²/(2.4 × 10¹⁸ GeV) = 1.35719691285854 × 10⁻¹⁵ eV. Converting the rate to inverse seconds gives the coefficient 0.6964 MeV in Eq. (3), consistent with its rounded 0.7. The [590](../../research/590-clock-offset-interactions.md) inputs give B = 1.59446638138841 × 10²⁹ eV. The cusp at q = 0 enforces the upper radius even if other complex singularities occur closer.

For A = .198 and .2 I obtain the following pairs of √[A B d⁵/(300 c Γ₁)] in MeV.

| d | c | Guaranteed through | Cannot exceed |
| --- | ---: | ---: | ---: |
| 10⁻⁸ | 3 | 1.60767253 | 1.61577169 |
| 10⁻⁸ | 10 | 0.88055851 | 0.88499460 |
| 2 × 10⁻⁸ | 3 | 9.09436921 | 9.14018496 |
| 2 × 10⁻⁸ | 10 | 4.98119116 | 5.00628548 |

All outward roundings in 595 hold. At the 5.96 MeV boundary even the closest rejected row needs 1.417 times the cusp upper bound, increasing as T². The smaller temperatures in the table carry only the stipulated rate convention.

Taking [594](../../research/594-clock-offset-noise.md)'s linear envelopes as inputs, the maximum ν is 0.000624948410 rounded up. Both the initial Gaussian tail and the product of the speed bound with the motion exponential are nondecreasing. Even replacing the initial erfc by twice the Gaussian Chernoff exponential gives total failure ≤ 2.879 × 10⁻¹⁰ after the 10²⁷ union factor. This applies per fixed preparation over the later idealized interval.

**Challenge to a stronger reading.** At d = 2 × 10⁻⁸, c = 10 and 6 MeV, D/H_I = 206.769 and ν ≤ .000906735. The radius requirement fails, yet the .99 noise criterion alone can still pass. Use the [593 review](clock-offset-box.md)'s sharper covering. By [Bernstein's inequality](https://arxiv.org/pdf/1903.10801v1), each unit-period coordinate derivative is bounded by 2π × 32 times the spatial maximum. With 3200 sites per side the retained fraction is at least 1 − 3π × 32/3200 > .905. Thus .05 still implies a .045 grid crossing. Substituting this ν and 3200³ sites in 594 gives failure below 6.3 × 10⁻¹². This is a retrospective check of interpretation. It leaves the registered conjunction unchanged.

## Prior art, relevance and judgments

[Kawasaki, Kohri and Sugiyama, Eq. (1)](https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevD.62.023506/fulltext#page=2) already use Γ = 3H_rad. [De Salas et al.](https://arxiv.org/abs/1511.00672) studied low reheating with neutrino oscillations and Planck. [Akita et al.](https://arxiv.org/abs/2610.36062v1) show why direct neutrino channels can change the thermal inference substantially. The useful contribution here is the application to the displaced field's d⁵ margin. Retain it to distinguish a possible scale ordering from a mechanism.

**Empirical viability remains open.** Passing the imposed pair of tests does not propagate the scalar, its velocity, radiation compensation or neutrino spectra through decay to the launch at a = 10⁻¹⁰. A calculation of that transfer for a specified decayer and inflationary history could change P1.

**Predictive superiority is unsupported.** No held-out observation was predicted. GR with the identical reconstructed scalar and launch reproduces both tests. Flat ΛCDM needs no rolling-field excursion bound.

**Explanatory superiority is unsupported.** Both late-time descriptions can share Einstein gravity, ordinary matter and the electromagnetic decay model with its width. The local proposal additionally supplies the spectator-dependent reconstructed action, its scales, displacement, H_I/Γ, Gaussian band and velocity preparation, and factor 300. The identical GR scalar derives the same ceilings with these inputs. Neither derivation selects those inputs or explains the vacuum scale.
