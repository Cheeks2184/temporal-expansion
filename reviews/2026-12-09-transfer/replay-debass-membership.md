# Independent audit: DEBASS anchor membership and Dovekie overlap

**Examined revision:** `b2c2082356e503d8fb932294da4765de63fc2a5f`  
**Decision row:** LV3, especially the prospective independent low-redshift anchor.  
**Question that could change the assessment:** Can the Sherman et al. published 62-event cosmology subset be recovered from the pinned DEBASS DR0.5 release, and is it disjoint from the 1,820 DES-Dovekie training rows under the registered identity/sky/time rule? A verified list and disjointness can open an external-calibration candidate; unresolved membership blocks a 62-event transfer.

## Verdict

The registered metadata gate passes for the paper-defined 62-event list and the pinned catalogs. The 77 paper rows map one-to-one to the 77 released DEBASS light-curve headers by position. The 62 rows selected by nonblank Table 5 columns 8 and 9 all appear in `FITOPT000.FITRES.gz`; none has a Dovekie event within 10 arcsec, and all 62 have fit-peak metadata for the 30-day check. The nearest sky pair is 907.582 arcsec apart. No normalized Table 5 designation matches a populated Dovekie IAUC field.

This is a retrospective metadata and identity result, not a distance or cosmology test. It does not establish a shared photometric system, common SALT training, selection-function transfer, host-correction compatibility, peculiar-velocity treatment, or cross-release covariance. LV3 remains open; no predictive classification changes here.

## Membership reconciliation

The cached Sherman et al. 2508.10878v1 Table 5 has 77 event rows. Using only whether both designated distance columns are nonblank recovers 62 rows, as captioned. The DEBASS snapshot at commit `cf0a4f097965f2c88592e5602b20981d1e8498f5` contains 77 `DataFiles/*.dat` headers. Each paper coordinate has a unique nearest released header within 1.202 arcsec; the smallest gap from a row's nearest to its second-nearest header is 2,692.568 arcsec. Thus the IAU-name-to-numeric-SNID correspondence is independently supported by a unique positional crosswalk rather than a count match.

The release's two FITRES products are different populations and neither should be silently equated with the paper's 62 or with the companion selection-bias study's subset:

| Pinned file | Rows | Paper 62 recovered by input SNID crosswalk | Difference from paper inventory |
| --- | ---: | ---: | --- |
| `DEBASS.FITRES` | 55 | 55/62 | Missing `2021jad`, `2022abic`, `2022abid`, `2023ndf`, `2023oho`, `2023qov`, `2023zbo`; no Table 5 nonmember appears. |
| `FITOPT000.FITRES.gz` | 66 | 62/62 | Also contains the four Table 5 nonmembers `2022ywf`, `2023abjs`, `2023ngb`, `2024xal`. The other 11 Table 5 nonmembers are absent: `2021aaga`, `2021aclv`, `2021acxb`, `2023mkg`, `2023ono`, `2023pwl`, `2023snj`, `2023tfg`, `2024adzv`, `2024uns`. |

The local snapshot readme identifies the repository as the DEBASS DR0.5 companion repository but does not explain why these two output row sets differ or establish their correspondence to the companion selection-bias study. I therefore report their observed membership separately and do not assign either set the paper's or companion study's denominator by implication. The 55-row output is wholly within the paper's 62; the 66-row output contains the full 62 plus four other inventory rows.

## Dovekie identity, alias, position and epoch audit

I replayed `experiments/pantheon_membership.py` with `/tmp/te-pantheon-transfer/venv/bin/python` against a fresh scratch copy of its supplied inputs. Its output matched the staged `replayed-membership.json` byte-for-byte. The pinned Dovekie training and metadata tables each supply 1,820 rows, joined on `(CID, IDSURVEY)`; DES/FITS header sky positions and metadata peak epochs were used for the overlap check. Only 197/1,820 Dovekie FITS headers have a nonblank IAUC alias, and none of the 77 Table 5 names matches a populated alias after the project's year-name normalization. Since alias coverage is incomplete, that negative name check is supporting evidence only.

For all 62 Table 5 members, `FITOPT000.FITRES.gz` supplies peak epochs. Across the 62 × 1,820 position/time comparisons, zero pairs meet both registered windows (10 arcsec and 30 observer days). The minimum angular separation is 907.582282 arcsec (0.252106 degrees), between `2021zfr` and Dovekie's `AT2017lm`; their peak epochs differ by 1,714.1797 days. This leaves an angular margin of 897.582282 arcsec beyond the registered radius.

The minimum peak-epoch difference over all 62 × 1,820 pairs is 1,118.2071 days, between `2021clw` and Dovekie CID `1968046`; those positions are 125,621.798 arcsec apart. It leaves 1,088.2071 days beyond the registered time window. The time-nearest pair is not a plausible positional match. No pair is close on both coordinates of the registered screen.

There are two equal numeric CID strings between the full 77-event DEBASS input inventory and Dovekie, illustrating why numeric IDs alone do not establish identity:

- `1370113`: DEBASS Table 5 event `2021aefx` (not in the paper's 62) and Dovekie CID `1370113` are 135,605.852 arcsec apart. Dovekie's IAUC field is blank. The DEBASS input has no usable `OBS` timestamp and neither FITRES file contains this CID, so its epoch comparison is unresolved; this does not affect the 62-event overlap screen.
- `1380034`: DEBASS event `2022wxo` is in the paper's 62 and appears in both FITRES files. Its DEBASS peak epoch is MJD 59,866.5977; the Dovekie peak epoch is MJD 57,637.3516, a difference of 2,229.2461 days. Their sky positions are 31,295.820 arcsec (8.693283 degrees) apart. Dovekie's IAUC field is blank; the DEBASS FITRES schema has no IAU-alias column. It is not the same transient.

The closest sky pair and minimum-time pair above are catalog-wide extrema, not observed residuals or fitted cosmological quantities. No distance modulus, apparent magnitude, residual, cosmological fit, or likelihood was evaluated. Peak epoch was used only as transient-time metadata under the registered screen.

## Provenance and replay

- Sherman survey paper: cached `2508.10878v1` HTML, 446,810 bytes, SHA-256 `c1ccd4f513897aedbe5b734aacf0b519baf0803116e212fcc161aadfb8e18300`. Table 5 was parsed for event name, RA, Dec, and the boolean presence of its two designated columns; the values in those columns were not retained.
- DEBASS DR0.5 archive: pinned commit `cf0a4f097965f2c88592e5602b20981d1e8498f5`, 354,579 bytes, SHA-256 `8aac40ad645e03023c3a53c9e0c34a663829126dae74b0ea0425fb47ebc92c66`. `DEBASS.FITRES` is 28,900 bytes, SHA-256 `d5601d27994bb2d75740d4a9a1e9cedd09fa75a817e078bebfd3d892f1f29377`; `FITOPT000.FITRES.gz` is 9,945 bytes, SHA-256 `924f865ea50641259236a4b7c6e57df8a13fbf0009806c436c0ff7ce836c76f8`. Only CID and peak-epoch columns were used from the FITRES rows.
- Dovekie source manifest and row hashes were validated by the existing replay. Relevant files: `DES-Dovekie_HD.csv` (148,002 bytes; `2f57019d783eaa976df80a41b0054171a2d994ee9808d715ce850c2df5720aaf`), `DES-Dovekie_Metadata.csv` (1,269,831 bytes; `45ad71f8470eaecfe2b386699ef66b26b0717c50f445d5f32941988d32c75388`), DES HEAD (3,249,096 bytes; `4396d427c1a1f064be4f9cb81669d0179bbbbaacca0b009391ab2e0aaccdbfb5`), Foundation HEAD (19,307 bytes; `ea94aec20cc181d8972a5974d8fd01eeb81a00ebaf4ac1e5dd6dc12569799ff1`), and LOWZ HEAD (36,819 bytes; `ffac027fdab606fe5a0a34cd42abd22d749e70edf62b9e22f777315900aa3e4f`).
- Project criteria and local prior-art search: `predictions/debass-anchor-membership.md` and `reviews/2026-12-08-primary-fit/foreground-frontier.md`. This review rechecks that note's identified numeric-CID problem by sky/time metadata and independently confirms the warning that the two release outputs are not the paper's 62 by count alone. No network contact or cosmological scoring was performed.

## Independent-review assessment

- **Result:** computed, conditional on the pinned release and the registered 10-arcsec/30-day screen; historical membership audit.
- **Relevance:** supporting. It opens the event-disjoint metadata gate for a possible external calibration, while leaving calibration transfer and predictive superiority open.
- **Novelty:** new release crosswalk and independent overlap replay for this registered branch; no new physical result.
- **Prior-art disposition:** consistent with the Sherman Table 5 scope, the pinned DEBASS release, the registered project criteria, and the earlier local foreground review. No contrary identity evidence was found in the supplied snapshot. The unexplained 55/66 FITRES population semantics and the absent epoch for nonmember CID 1370113 remain qualifications.
