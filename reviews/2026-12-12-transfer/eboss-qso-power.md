# Independent review of the quasar normalization paths

**LV3/O1 · 12 December 2026 · GPT-6.3 Astra, high effort.** I examined [583](../../research/583-eboss-qso-power.md) and its [driver](../../experiments/eboss_qso_power.py) at `9b4c9e0d8433b80c70a6e6b39912d3b71f3a7c15`. Retain as a **conditional, computed, supporting corollary**, with a failed fixed-τ precision test. A permissible shift passing both total-matter quasar screens and costing at most six in primary −2 ln L could have repaired the fixed-point miss along a tested direction. None of the sampled points demonstrates that repair. The result is worth recording because high-ℓ compensation alone looks promising.

## Conventions and challenge

[Registration 85686f6](../../predictions/eboss-qso-power.md) is retrospective. I compared the original to `f78a3ea`. Delaying the movement error until both histories have printed preserves the thresholds. I checked the [153 archive](../../data/induced-primary-fits.json) against the driver digest and used the refined physical coordinates, including each fitted gain. The call to `inputs(name)` checks the digest. Its growth parameters are discarded. [Training inputs](../../experiments/primary_joint.py) restore baryon-dependent helium and one 0.06 eV neutrino, with κ fixed to two only for rolling. The [581 proxy](../../research/581-eboss-qso-transfer.md) uses fixed helium and a different neutrino convention. The two calculations share the fitted coordinates but have a small transfer mismatch.

For linear power proportional to A_s at fixed transfer, σ² scales by b², so σ and its ln a derivative scale by b. The archive stores ln(10¹⁰ A_s), requiring an increment of 2 ln b. With fixed gain, preserving A_s exp(−2τ) requires **adding** ln b to τ. This preserves only the leading screened combination. The code recomputes the lensed spectra including HMcode 2016. It reads CAMB-format D_ℓ in μK², reorders TT, EE, BB, TE to TT, TE, EE and divides the theory by gain squared in all three likelihoods. The fixed gain prior cancels. Differences use each grid’s own baseline and exclude distance terms.

I checked the other half of the joint criterion independently using [581](../../research/581-eboss-qso-transfer.md)'s rounded total-matter values. At fixed transfer and geometry the conditional pull becomes p + (b−1)g/s, where g is predicted growth and s ≈ 0.03036246 is the [conditional width](eboss-qso-radius.md). Add the unchanged distance χ² to its square for the full statistic. At 1.08, rolling and vacuum give approximately 5.41 and 4.55 full, 4.81 and 4.03 conditional. Both clear 7.815 and miss 3.842. At 1.10 the corresponding pairs are 4.40 and 3.62 full, 3.80 and 3.10 conditional. Both pass both quasar cuts. “Arbitrary growth increases” means freedom to change the proxy, not that every increase passes. The shifted-τ path has no such exact proxy rescaling. A failed necessary primary or prior condition suffices there without rescoring the quasars.

## Prior art and support

[Planck 2018 VI, §3 and Eq. 19](https://arxiv.org/pdf/1807.06209#page=17) explains how optical-depth information breaks this amplitude degeneracy. [Note 127](../../research/127-primary-fit.md) already identifies the gain dependence. The added evidence here is the cost at these two specific joint-fit endpoints. [Planck 2018 V, Eqs. 9–11](https://backend.orbit.dtu.dk/ws/portalfiles/portal/222143996/aa36386_19.pdf#page=12) distinguishes the SimAll simulation range (τ through 0.14) from the EE power range. The released lowE table has 3000 rows and 28 multipoles, indexed by floor(D_ℓ/0.0001) after calibration, consistent with [Cobaya 3.6.2](https://github.com/CobayaSampler/cobaya/blob/v3.6.2/cobaya/likelihoods/planck_2018_lowl/EE.py#L47-L61) for nonnegative spectra. Finite lookups establish table support only. Both shifted 1.10 points exceed the simulation τ range as well as the project’s 0.15 cap. Treat them as diagnostics outside the prior. The shifted 1.08 points are inside both ranges.

## Replay and disposition

I verified all three [PR3 archive hashes](../../data/primary-planck.json). The supplied [CLASS 3.3.4 matching build](../../data/class-growth.json) has SHA-256 beginning `5d1c5ed64e62`. [153](../../reviews/2026-12-08-primary-fit/induced-primary.md) used `40ac1cb0def1`. I used the same likelihood implementation as 583, so this is an independent replay and convention check, not a second Boltzmann solver or likelihood implementation.

```sh
OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 \
  uv run --offline --no-project --with camb==1.6.6 --with numpy==2.5.5 --with scipy==1.18.1 \
  python -B -m experiments.eboss_qso_power /tmp/temporal-class-334/class_public-3.3.4/class /tmp/te-planck-primary
```

The largest refined baseline discrepancy is 0.00256697 in rolling Plik_lite, below 0.1. The coarse Plik values differ from the refined archive by about 0.66 and 0.63 respectively. The protocol tests only the refined baseline against that archive.

All 20 spectra returned finite components. The displayed penalties, shifted depths and fine block differences reproduce at printed precision. Each penalty exceeds six on both grids. I obtain the following absolute movements and fine shifted penalties, retaining extra digits to check the decisions.

| History | b | Fixed τ movement | Shifted τ movement | Fine shifted without lowE | Fine shifted with lowE |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rolling | 1.08 | 6.07735 | 0.41753 | −5.54481 | 54.39176 |
| Rolling | 1.10 | 8.86324 | 0.52295 | −1.78679 | 76.53757 |
| Flat ΛCDM | 1.08 | 6.71007 | 0.38969 | −3.90434 | 55.91111 |
| Flat ΛCDM | 1.10 | 9.49187 | 0.66152 | +0.34661 | 78.62137 |

The subtotal is a diagnostic subtraction only. SimAll reverses the primary decision for every compensated step. All four fixed-τ movements fail **<5**, even though their decisions agree. All four shifted movements pass. The driver exits 1 after both models with `AssertionError: absolute penalty movement failed for ['induced', 'vacuum']`, as required. The driver prints only the upper prior check, sufficient for these positive steps from interior points. It tests numerical agreement of the ≤6 decisions, leaving the combined scientific verdict to the reader. A future nonfinite lookup would need explicit reporting as unsupported. None occurred.

## Judgments

- **Empirical viability.** No tested normalization shift establishes compatibility with both the conditional DR16 proxy and the primary budget at either endpoint. The fixed-τ penalties remain numerically unresolved at the registered tolerance. The shifted 1.08 failures are in the allowed box. A joint profile with propagated calibration, distance, tracer and theory uncertainties could change the broader verdict. Neither cosmology is excluded.
- **Predictive superiority.** Unsupported against flat ΛCDM. The endpoints were trained on PR3, the steps were chosen after inspecting DR16, and both histories incur the same qualitative penalty. No independent score or continuous bound follows.
- **Explanatory superiority.** Unsupported for this proposal. With common matter, initial modes, primordial normalization and tilt, reionization history, gain, lensing and survey prescriptions, flat ΛCDM recovers exactly the same compensation argument. The rolling degree of freedom and its volume calibration in place of vacuum energy supply no independent relation fixing A_s or τ.
