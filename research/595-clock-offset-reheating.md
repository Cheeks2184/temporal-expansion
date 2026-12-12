# 595 · Does the field margin leave room at a low reheating scale?

**LV2/P1 and LV3.** [Retrospective protocol 7c8cca9](../predictions/clock-offset-reheating.md). [Published analysis](https://arxiv.org/pdf/2501.01369v2), equations 1–3 and 9, [summary manifest](../data/clock-offset-reheating.json). The authors infer T_RH>5.96 MeV at 95% for electromagnetic reheating with BBN, Planck, lensing and DESI in their reference ΛCDM analysis, including a flat effective-species prior. This is a comparison scale for an assumed decay history. It is sensitive to the decay products and prior. There is overlap with the primary calibration, so no joint probability is assigned.

Use Γ=3√(π²×10.75/90) T_RH²/M, M=2.4×10²⁷ eV, converting MeV to eV. This defines a rate parameter, without instantaneous thermalization. The unstable reheating species is additional to the local dark scalar and to either late-time cosmology. Introduce c=H_I/Γ as a separate input. No equation in [576](576-clock-local-tracker.md) fixes c or guarantees preservation of spectator power. Impose the [590](590-clock-offset-interactions.md) geometrical Taylor margin at t=d and test the [594](594-clock-offset-noise.md) postulated noise at launch.

Write D=.198 B d⁵. If 300H_I≤D then ν≤1.178/(600π). Both failure terms in the refined probability estimate increase with ν, so the failure bound is below 2.89×10⁻¹⁰ over that range. This result is conditional on the later idealized background and linear launch. It does not cover evolution through decay. The sufficient upper temperature is √[D/(300 c Γ₁)] MeV, where Γ₁ denotes the rate at 1 MeV. Replacing .198 by .2 gives a necessary upper limit for the radius test because of the real cusp. These brackets are deterministic, not observational error bars.

| d | c | Sufficient ceiling in MeV, rounded down | Necessary ceiling, rounded up |
| --- | --- | ---: | ---: |
| 10⁻⁸ | 3 | 1.607 | 1.616 |
| 10⁻⁸ | 10 | .880 | .885 |
| 2×10⁻⁸ | 3 | 9.094 | 9.141 |
| 2×10⁻⁸ | 10 | 4.981 | 5.007 |

[Replay](../experiments/clock_offset_reheating.py) with python3 -m experiments.clock_offset_reheating. Values below the registered interval are algebraic extrapolations of the rate convention only. Only the larger displacement with c=3 guarantees overlap, including 6–9 MeV. In the other three cases the necessary radius margin fails above 5.96 MeV. The factor 300 is an adopted fluctuation requirement. It is not an experimentally measured separation of scales.

**Judgments.** Conditional computed supporting corollary. A viable scale ordering at one preparation is weaker than viability of the thermal history. The rate conversion neither accounts for the nonthermal neutrino solution nor establishes inflationary dynamics, mode transfer, or a posterior for the local scalar. The reheating benchmark is already formulated for ΛCDM. The [review](../reviews/2026-12-12-transfer/clock-offset-reheating.md) checks the alternative uniform temperature prior, which raises the reference limit to 6.76 MeV and retains only part of the illustrative 6–9 interval. No predictive or explanatory advantage follows.
