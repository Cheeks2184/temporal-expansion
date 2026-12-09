# D40 Pantheon+ event membership

**Assignment and disposition.** GPT-6.2 Sol, high reasoning effort, reviewed the identity phase of [the registered transfer](../../predictions/pantheon-event-transfer.md) at `cc7065779001fa17880c390519cce5d8cf1ae25f`. The branch and local main resolved to that revision at intake. This is a computed, decisive prerequisite for testing the nominal common-magnitude PR3 lapse, vacuum and CPL fits on new events. Propose 1,197 Pantheon+ rows covering 1,116 physical events. Independent review and a committed membership are still required before scoring. This pass used only identity metadata, redshifts and uncertainty structure. Empirical viability and predictive superiority of the archived cosmologies on this target remain open. The identity result carries no explanatory verdict.

## Releases and order

The [proposal](../../data/pantheon-membership.json) records normalized row-key checksums, all exclusion indices, the retained indices and per-survey counts. Local input and review files are in `/tmp/te-pantheon-transfer`. The [input manifest](/tmp/te-pantheon-transfer/sources.json) gives the full paths relative to that directory, commit-pinned download URLs, bytes, SHA-256 and Git blob IDs. Every raw source was checked against its pinned Git blob and size. The raw inputs are local scratch files.

| Product | File in the input directory | Release |
| --- | --- | --- |
| Original Pantheon+ cosmology table | `Pantheon+SH0ES.dat` | [Pantheon+ release `82af144`](https://github.com/PantheonPlusSH0ES/DataRelease/tree/82af1443540fa9e046c317545c9b93cbbad573f8/Pantheon%2B_Data/4_DISTANCES_AND_COVAR) |
| Pantheon+ full covariance | `Pantheon+SH0ES_STAT+SYS.cov` | Same release, 33,284,960 bytes |
| Hoyt et al. corrected table | `Pantheon+SH0ES_HoytFixLowZbiasCorr.dat` | [Author release `59ccc4b`](https://github.com/tjhoyt/panplus_CorrectedLowZ/tree/59ccc4bbee7764094840477f5fee7b00d44ed645) |
| Pantheon+ aliases and hosts | `all_redshifts_PVs.csv` | [Carr et al.](https://doi.org/10.1017/pasa.2022.41) companion catalog in Pantheon+ release `82af144` |
| Training Hubble diagram and fit metadata | `DES-Dovekie_HD.csv`, `DES-Dovekie_Metadata.csv` | [DES `c9a4fca`](https://github.com/des-science/DES-SN5YR/tree/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT) |
| Transient positions and discovery epochs | `DES-SN5YR_DES_HEAD.FITS.gz`, `DES-SN5YR_Foundation_HEAD.FITS.gz`, `DES-SN5YR_LOWZ_HEAD.FITS.gz` | [DES `c9a4fca` photometry headers](https://github.com/des-science/DES-SN5YR/tree/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/0_DATA) |
| Pre-Dovekie comparison diagram | `DES-SN5YR-v1.3-HD.csv` | [Original DES-SN5YR tag `1.3`](https://github.com/des-science/DES-SN5YR/releases/tag/1.3), with an identical HD blob in `v1.2` |

The original DES-SN5YR archive is CC BY 4.0. Credit Sánchez et al. and the DES cosmology collaboration. No data-specific license was found in the pinned Pantheon+, Hoyt or Dovekie Git trees. [Original DES data archive and citation instructions](https://doi.org/10.5281/zenodo.12720778)

The original Pantheon+ `(CID, IDSURVEY)` keys are unique. Hoyt's accompanying original copy has identical bytes. The corrected table has the same 1,701 rows in the same positional order with agreement in survey, sky position, fit peak, both redshifts, calibrator flag, Cepheid distance and tabulated uncertainty. Three corrected CIDs change. Zero-based rows 4, 16 and 123 rename `1994DRichmond` to `1994D`, `2005df_ANU` to `2005df`, and `2008fv_comb` to `2008fv`. Rows 15 and 16 consequently share the corrected key `(2005df,50)`. Use the original row index to align the full matrices and both magnitude tables. Hoyt's appendix and release also document reuse of the covariance. [Hoyt et al., Appendix F](https://arxiv.org/abs/2601.19424)

The covariance declares dimension 1,701 and has exactly 2,893,401 finite entries in consecutive row-major order, as used by the release CosmoSIS code. The maximum antisymmetric difference is `3.0e-8 mag²`. The median covariance correlation among 201 same-event row pairs is 0.4013, versus 0.0074 after a circular 97-row shift of both indices. The table's display uncertainty does not reproduce the full matrix diagonal. Its correlation with the matrix diagonal standard deviations is 0.783 and the maximum absolute discrepancy is 1.338 mag. The matrix and author loading convention supply the covariance. The 1,197-square retained covariance passed a Cholesky check after roundoff symmetrization. [Pantheon+ covariance and reference loading code](https://github.com/PantheonPlusSH0ES/DataRelease/tree/82af1443540fa9e046c317545c9b93cbbad573f8/Pantheon%2B_Data)

## Physical coverage

All 1,820 training keys match exactly one Dovekie metadata row with identical `zHD` and `zHEL`. All 1,820 also match exactly one real-object transient position in the corresponding DES, Foundation or LOWZ HEAD table. Dovekie metadata are reordered relative to the training HD. The code joins on `(CID, IDSURVEY)` and uses the Dovekie fitted `PKMJD` for comparison. HEAD supplies first detection MJD for 1,620 training rows. Historical peak seeds in HEAD can differ from Dovekie seeds by up to 45.84 days. The classification table covers all 1,623 DES-discovered training rows. The remaining 197 span six external survey IDs. All 1,701 target rows have usable transient sky coordinates, heliocentric redshift and fitted epoch. The match tests every target survey against every training survey.

The proposed core criteria are within 3 arcsec, 10 days in fitted peak and 0.005 in heliocentric redshift. The broader audit covers all supported name and IAUC/IAU aliases plus every pair within 60 arcsec and 120 days. The only rejected pair in that rectangle, Pantheon+ `1259412` versus Dovekie `1248084`, is separated by 30.75 arcsec and 69.11 days, with `|ΔzHEL|=0.02416`. Pantheon+ `1259412` matches Dovekie's `1259412` separately. The only strong astrometric match outside the redshift tolerance is DES `1304442`. Its DES3YR photometry header has exactly the DES HEAD sky position and gives both the SN redshift 0.225 used by Pantheon+ and the host redshift 0.21760 used by Dovekie. The fitted peaks agree to 0.111 day. The documented exception removes row 1013.

| Pantheon+ CID | Dovekie CID | Separation in arcsec | Fit peak difference in days | Evidence |
| --- | --- | ---: | ---: | --- |
| `7876` | `2005ir` | 0.107 | 0.191 | Carr's SDSS–IAUC alias. Pantheon+ also has a CSP row named `2005ir`. |
| `580104` | `1261579` | 0.043 | 0.152 | PS1 and DES photometry headers agree in sky position and redshift. Pantheon+ also has a DES row named `1261579`. |
| `580276` | `1262131` | 0.337 | 0.772 | PS1 discovery header and DES HEAD support the positions and epochs. |
| `560121` | `1255735` | 0.202 | 1.070 | PS1 discovery header and DES HEAD support the positions and epochs. |
| `580275` | `1262135` | 0.149 | 0.807 | PS1 discovery header and DES HEAD support the positions and epochs. |

The five pairs add five Pantheon+ rows and three training event IDs to the name-only overlap. The [pair audit](/tmp/te-pantheon-transfer/cross-candidates.tsv) gives counterpart rows, fitted peak differences and sky separations. The [shared-event list](/tmp/te-pantheon-transfer/shared-events.tsv) contains 342 training IDs and their 383 Pantheon+ rows. Among the earliest cuts, 111 rows have `zHD <= 0.01` and 77 have the positive Cepheid distance and calibrator flag. These two exclusions share 67 rows. The 77 flagged rows represent 42 events, including the two names for 2005df. Carr gives 37 normalized host names for the 42 event names after the documented alias substitutions. An exact normalized host-name search added zero sibling exclusions. No near-match ambiguity reaches the retained target. Inside the training file, `1336693` and `1339102` are separate DES CIDs in the same listed host, 5.21 arcsec and 16.79 fitted days apart. Both training rows were searched separately and neither has a near target counterpart. Resolving whether the training detections are related would require reviewing their discovery records or light curves. This has no effect on target membership.

There are 1,580 target rows after the redshift and calibrator cuts. The remaining subtraction of 383 shared rows leaves 1,197 rows. The retained multiplicities are 1,046 singletons, 60 pairs, nine triples and one quadruple. Keep all these rows, including their within-event covariances. The [proposal](../../data/pantheon-membership.json) gives the survey breakdown for all 20 release `IDSURVEY` values and absolute membership, in original order.

## Independent published domains

| Source | Published domain | Identity-only replay |
| --- | --- | --- |
| [Roy Choudhury, §II.3](https://doi.org/10.3847/2041-8213/ae9d80) | Dovekie Hubble-flow cut `0.0232 <= zHD <= 0.151`, 220 rows and 196 overlaps with corrected Pantheon+ | 220 rows and 196 physical overlaps, including five DES-discovered and 191 external matches. The full training list is much wider. |
| [Notari, Redi and Tesi, Table 2](https://doi.org/10.1088/1475-7516/2025/04/048) | Original DES-SN5YR and full Pantheon+, 335 shared SNe and 375 Pantheon+ rows | Exact CID joins reproduce both figures. Three additional PS1 aliases in this audit have DES CIDs already present in the original DES release. The historical tally matches the narrower join and is a lower bound on physical matches. |
| [Efstathiou, Table 1](https://doi.org/10.1093/mnras/staf301) and [Camilleri et al., §2.3](https://arxiv.org/html/2609.05053v2#S2.SS3) | Original DES-SN5YR with the corresponding source surveys in Pantheon+. The latter study counts 145 of the 203 Pantheon+ DES-SN3YR events | All seven common source-survey counts in Efstathiou's table replay, giving 145 DES and 187 low-z events. Three more old CfA3K CIDs are present only as CSP rows in Pantheon+ (`2005hj`, `2005ir`, `2006ev`). Vincenzi et al. quote 184 external matches. Their total alone cannot specify membership. [Vincenzi et al.](https://doi.org/10.1093/mnras/staf943) |
| [Popovic et al., §6.1](https://doi.org/10.1093/mnras/stag632) | 1,718 shared events between the two DES releases | The Dovekie–original DES key intersection is 1,718. The 145 old-release DES matches cannot be used as a cap for Dovekie. |
| [Scolnic et al., §3.2](https://doi.org/10.3847/1538-4357/ac8b7a) and [Sah et al., §2](https://doi.org/10.1140/epjc/s10052-025-14222-w) | Pantheon+ collaboration light-curve and duplicates counts, plus an independent 1,533-event catalog tally | The exact release has 1,701 rows, 1,543 literal CIDs and ten differently named components after position/epoch matching, yielding 1,533 components. The collaboration's published aggregate count is 1,550. |

The searched Roy Choudhury and Unite sources provide published counts but did not provide a full event-level Dovekie–Pantheon+ mapping to replay. Unite v2 states that its key products will appear on acceptance. The Carr alias table and frozen transient metadata support the extra matches directly. Historic counts probe distinct cuts, survey subsets and releases. Prior work already uses event exclusion for both-original-release comparisons. The contribution here is the alias-aware mask for this specific frozen Dovekie training list. Follow-up can change the mask if a collaboration crosswalk or corrected transient position/epoch identifies a further match. Shared calibration, light-curve training and velocity inputs remain possible between distinct events.

## Replay and handoff

Run [the identity helper](../../experiments/pantheon_membership.py) with Python 3.12, Astropy 7.2.0 and NumPy 2.5.5. It reads the pinned files identified by `sources.json` and emits the proposal and sidecars.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  /tmp/te-pantheon-transfer/venv/bin/python -B experiments/pantheon_membership.py \
  /tmp/te-pantheon-transfer /tmp/te-pantheon-transfer/replayed-membership.json
```

An independent implementation within this cell unpacked FITS binary headers directly and used 3-D chord distances in a brute-force search. It reproduced all 383 shared rows and the exact retained indices. The code audit used a single pinned CPU and about 140 MiB peak RSS. This second implementation is a reproducibility check. The lead should arrange the separate review and commit the accepted row list before opening corrected magnitudes or computing scores. The covariance should be marginalized on the same ordered index list for both versions of the target vector.
