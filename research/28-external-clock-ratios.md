# Which Boulder clock ratios recur at other laboratories?

This retrospective check uses the signed log ratio outside Boulder minus the same ratio in each Boulder campaign. The papers already discuss campaign discrepancies. The test is whether separately realized transitions and transfer links reproduce either published value within two combined standard uncertainties, assuming a constant underlying ratio across the dates. These are comparisons of fitted clock ratios. The [two-coordinate alpha projection](26-boulder-ratios.md) uses some of the same Boulder inputs. We do not combine its statistic with these four residuals.

| External measurement | Boulder comparison | Difference in 10⁻¹⁸ | Standard uncertainties, independent errors | Minimum absolute standardized difference, any correlation |
| --- | --- | ---: | ---: | ---: |
| PTB Al⁺/Sr | 2017–18 | −136.69 | −8.57 | 6.26 |
| PTB Al⁺/Sr | 2025 | −16.12 | −1.15 | 1.01 |
| Wuhan–Shanghai Yb/Sr | 2017–18 | −108.82 | −15.33 | 12.28 |
| Wuhan–Shanghai Yb/Sr | 2025 | −5.13 | −1.39 | 1.00 |

For log difference d and marginal standard uncertainties u and v, the last column is |d|/(u+v). A large unknown positive correlation can *reduce* the difference uncertainty, so the late-campaign agreement within two standard uncertainties depends on the error assumption. Both comparisons favor the later central values. Each pair of rows reuses one external observation. The [replay](../experiments/external_clock_ratios.py) uses absolute decimal digits and the [versioned inputs](../data/external-clock-ratios.json).

**PTB.** Dawel et al. give 2.611701431781462668(36) in Eq. 2. Figure 3a places the four measurement days at MJD 60765–60768, March 31 through April 3, 2025, after the Boulder run. The text gives a conflicting end date. The same laboratory operated its own Al⁺ and Sr clocks. The retrospective Sr clock-laser offset correction dominates the uncertainty. The ratio measurement's aluminum budget was 3.5 parts in 10¹⁸. The headline 1.6 describes a different operating evaluation. Only the local ratio enters here. [PTB author manuscript v2](https://arxiv.org/pdf/2606.23151v2)

**Wuhan–Shanghai.** Hou et al. give 1.2075070393433377168(25) in v2 Eq. 1. Its abstract metadata retains the earlier digits. Sixteen segments in June–August 2026 provide 274 hours on a stabilized 1,350 km fiber link. The corrected comparison includes a static geopotential difference and a tidal correction. The paper identifies the permanent-tide convention as a remaining geodetic check. The v2 table gives 2.08 parts in 10¹⁸ total standard uncertainty. The rounded absolute digits give 2.07 in the replay. The Shanghai Sr calibration draws on JILA's revised dynamic blackbody correction, so separate apparatus still allows common calibration error. [Revised paper and supplement](https://arxiv.org/pdf/2610.34250v2) · [Shanghai Sr evaluation](https://arxiv.org/html/2509.13991v1)

These external measurements provide evidence for reproducibility of the later Sr ratios under independent errors. None overlaps the Boulder campaign in time. They cannot locate an early clock bias or distinguish it from a varying ratio history. Reopen that question with matched dates, separately constrained offsets, or same-species transfer comparisons with explicit covariance.
