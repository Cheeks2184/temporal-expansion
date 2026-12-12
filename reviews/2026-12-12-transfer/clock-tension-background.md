# Independent review of 763 · Expansion and the fixed-drag ruler

**LV3/O1 and LV2/P1 · Accept as a conditional supporting corollary.** GPT-6.3 Astra, high effort, reviewing [763](../../research/763-clock-tension-background.md) at `25aa29e1a8642e280e07371a9c32f14daac8127a` against [registration 152ec60](../../predictions/clock-tension-background.md). I checked whether the divergent past density invalidates the BBN bound or moves the archived geometry decision. Neither occurs under the stated hypotheses. The envelope is proved-math and the score check is computed. Only [618's archived geometry](../../research/618-desi-dr1-qso.md) entered the survey calculation. No new survey data, fit or solver run.

## Density and units

With [761's](../../research/761-clock-tension-release.md) unit cell and dimensionless a, ρ⋆=Q/(bW), r=A/(b²W²), T=ρ⋆/(1+x_m) and J²/(AT²)=x_m²/r=r a_m¹²=a_c⁶. Hence ρ₋²=T²[1+(a_c/a)⁶]. For u=(a/a_m)⁶ in (0,1], the squared density ratio to rolling minus one is x_m(1−u)²/[u(1+x_m)²]. It vanishes at release and is positive earlier. Since ρ_roll≥T, the excess is bounded by T times √(1+z)−1≤min(√z,z/2), with z=(a_c/a)⁶.

Using [167's conversion](../../research/167-restricted-bbn-expansion.md) in ℏ=c=1 units gives 3(2.435×10²⁷ × 2.13312×10⁻³³ h)²=3.6509631×10⁻¹¹ eV⁴. At the [refined point](../../data/induced-primary-fits.json), ρ⋆≤3.948154×10⁻¹¹ eV⁴, r=0.16942736 and a_c=7.438704×10⁻¹⁷. The maximum of min(t,1/(2t²)) for t=a/a_c is 2^(−1/3). With the registered radiation floor this gives Δρ/ρ_rad<9.60×10⁻⁶⁰, inside the stated 5×10⁻⁵⁹. The early dust divergence loses to radiation as a→0.

## Entropy and expansion

An independent lower bound uses only the maximum entropy degrees of freedom of [622](../../research/622-clock-thermal-rate.md). At decoupling g_s,γe≤5.5 implies d=a_D T_D≥(4/11)^(1/3) T₀=1.676389×10⁻⁴ eV for T₀=2.7255 K. After decoupling aTν=d. Before it, entropy conservation gives

    (aT)³ = (2T₀³ + 5.25 d³)/g_s,total ≥ (4/11) T₀³,

since g_s,total≤10.75. Even using 1.6×10⁻⁴ eV, neutrinos alone supply a⁴ρν≥1.1319×10⁻¹⁵ eV⁴ on both sides. This argument assumes the ideal species list and instantaneous decoupling. Keep the radiation floor explicit for other histories, including any extrapolation of the archived solver history.

For equal ordinary states the positive Friedmann root costs at most half the fractional density excess. Against a vacuum matched to the same present dark density, bound the rolling excess by 5×10⁻¹¹ eV⁴ and the additional early excess separately relative to radiation. Dividing their sum by twice the vacuum model's total density gives at most 3.79955×10⁻²⁷ + 2.5×10⁻⁵⁹ at Tγ≥10 keV, using blackbody photons for the first term. This avoids imposing a false constant ceiling on ρ₋. The matched vacuum here is distinct from 618's separately calibrated ΛCDM point.

## Fixed-drag transfer

For ε=2.5×10⁻⁵⁹ the positive common sound-speed weight gives 1/(1+ε)≤r_d,new/r_d,roll≤1. Thus |Δ ln r_d|≤ln(1+ε)≤ε and 0≤Δqiso≤0.99396244 ε at printed precision. The late path lies wholly after release, so qap stays fixed. The radiation floor also ensures integrability at zero for bounded sound speed.

With the printed marginal covariance C=[[v,c],[c,w]], det C=1.21951373×10⁻⁶ and √(w/det C)=51.04309454. The reverse triangle inequality bounds the change in √χ² by this factor times |Δqiso|, below 1.54×10⁻⁵⁷ even using 3×10⁻⁵⁹. For residuals (x,y), (wx²−2cxy+vy²)/det C gives 0.04168093 and 0.07406167 from the rounded rolling and vacuum entries. These agree at quoted precision with the [archived full-precision replay](desi-dr1-qso.md). The tiny increment is an analytic bound at fixed inputs. Rounding and solver uncertainty dwarf it and leave ample margin to 5.991.

## Prior art, relevance and judgments

[Kamenshchik, Moschella and Pasquier, Eq. 5](https://arxiv.org/pdf/gr-qc/0103004) give the Chaplygin density and past dust limit. [Eisenstein and Hu, Eq. 6](https://arxiv.org/pdf/astro-ph/9709112) define the comoving drag horizon. [Mangano et al.](https://arxiv.org/abs/hep-ph/0506164) address non-instantaneous neutrino reheating. The contribution worth recording is the uniform bound tied to this release normalization and its application to the existing test. It resolves a specific objection to carrying 167 and 618 over to the modified branch.

- **Empirical viability.** The direct BBN source passes 10⁻⁶, as does the log-ruler shift. Both calibrated histories pass the two-coordinate DR1 screen. Abundances, a moving drag endpoint, perturbations and tracer response remain open.
- **Predictive superiority.** None established over flat ΛCDM. The check reuses DR1 geometry overlapping DR2 training. Registration of the transfer does not make those data independent.
- **Explanatory superiority.** Unsupported. Both sides use Einstein gravity, the same ordinary physics and externally calibrated inputs. Flat ΛCDM supplies a constant vacuum density. The extension retains a rolling clock, charge and reference volume and adds a phase rule and release ratio or equivalent incoming data. GR given the same two stresses and matching prescription recovers the bound. No calibration follows from it.
