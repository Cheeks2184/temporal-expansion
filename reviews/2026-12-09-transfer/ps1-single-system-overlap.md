**The published Jones et al. Foundation + Medium Deep sample fails the LV3 event-disjointness requirement.** I independently matched all 117 distinct Foundation events in the Dovekie science selection to the 180-object Foundation DR1 parent. Every matched pair also agrees in sky position to within 0.327 arcseconds. I examined metadata only and calculated no transfer score. [Foundation DR1 release](https://github.com/djones1040/Foundation_DR1/tree/3ad68999ea2b5360dbe8617281c1947e9dbd05e9) · [Dovekie science release](https://github.com/des-science/DES-SN5YR/tree/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT)

### What the overlap count establishes

Only 63 of the 180 parent events fall outside the 117 matches. Any selection of \(m\) distinct events from that parent therefore contains at least \(\max(0,m-63)\) training events. The published paper gives two different Foundation counts. [Jones et al., §§2 and 6](https://par.nsf.gov/servlets/purl/10169713)

| Selection | Foundation events | Guaranteed Dovekie overlap |
|---|---:|---:|
| Jones §2, after the stated cuts | 175 | At least 112 |
| Jones §6, combined with 1,164 Medium Deep events | 174 | At least 111 |
| Individual BBC, PSBEAMS or systematic-variation likelihood | Membership unverified | Depends on its actual Foundation count |

**There is also a positive international-name witness.** I joined the 117 science CIDs to the Dovekie FITS `SNID` and `IAUC` fields. Of 84 populated international designations, 81 match distinct IAU names in Foley et al. Table 1 exactly. At least 75 of those 81 named objects must occur in the reported 174-event selection. A compact witness is the set **SN 2016grz, 2017cii, 2017cjv, 2017ckx, 2017coa, 2017cpu and 2017hn**. All seven appear on both sides of the parent crosswalk, so six omissions cannot remove them all. Which individual members entered each final Jones likelihood remains unverified. [Foley et al. Table 1](https://academic.oup.com/view-large/108124042) · [Dovekie Foundation headers](https://github.com/des-science/DES-SN5YR/tree/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/0_DATA/DES-SN5YR_Foundation)

Two checks matter for reproducing that result. The CID `AT2016aj` resolves to **2016ajl** in the Dovekie `IAUC` field and in the corrected Foundation filename. Also, all 180 current Foundation FITRES rows have `CUTFLAG_SNANA=3`. Applying the current `zHD > 0.015` cut alone removes seven, while Jones §2 attributes three exclusions to redshift. The repository records a post-publication redshift update. Its present FITRES cannot certify the original final roster. [Foundation correction](https://github.com/djones1040/Foundation_DR1/commit/f7fcd266b3b5) · [FITRES history](https://github.com/djones1040/Foundation_DR1/commits/master/Foundation_DR1.FITRES.TEXT)

### Likelihood and release audit

The DOI attached to the 2019 article leads to a real versioned archive. Its own Jones v1 README identifies the cosmology products as the **2018 analysis**. The archived statistics-plus-systematics vector and covariance are 4,436 and 7,763 bytes, respectively, for the earlier compressed product. I found no verified 2019 Foundation + Medium Deep joint vector and covariance, final event roster, or reproducible event-deleted compression in the paper source, cited archive or author repositories. The public BEAMS implementation includes a simulated example. Jones used BBC for the headline result, fitted shared nuisance parameters and repeated the analysis for systematic variations. Dropping bins cannot certify event removal across that fit. [MAST release README](https://archive.stsci.edu/hlsps/ps1cosmo/jones/hlsp_ps1cosmo_panstarrs_gpc1_all_multi_v1_readme.txt) · [BEAMS implementation](https://github.com/djones1040/BEAMS/tree/a3dbc24d91474e86db64ec7a7302fcd411b3ebf2) · [Jones et al.](https://arxiv.org/abs/1811.09286)

The headline cosmological constraint also includes Planck 2015. Other reported combinations add BAO and a local \(H_0\) constraint. None supplies the registered supernova-only comparison of the two frozen histories. [Jones et al., §4 and Table 2](https://par.nsf.gov/servlets/purl/10169713)

| Identity artifact | Bytes | SHA-256 |
|---|---:|---|
| Dovekie science table | 148,002 | `2f57019d783eaa976df80a41b0054171a2d994ee9808d715ce850c2df5720aaf` |
| Dovekie Foundation FITS header, compressed | 19,307 | `ea94aec20cc181d8972a5974d8fd01eeb81a00ebaf4ac1e5dd6dc12569799ff1` |
| Foundation DR1 FITRES | 56,775 | `c4134333e42af96998e2eb90fe0746672396ac95628dc8f2449748e90714f94b` |
| Foley Table 1 source, `sample.tex` | 41,836 | `af4c38e7afafcbe99d6c7f268be184b6bc0313008f6352cf6e78aad430aa0432` |

I found no express data-specific license in the inspected Foundation and Dovekie GitHub releases. Foundation requests citation of Foley and Jones. Crossref records CC BY 3.0 for the Jones article. The MAST collection DOI has an empty rights list, and MAST publishes separate general guidance on attribution for community products. [Foundation README](https://github.com/djones1040/Foundation_DR1/blob/3ad68999ea2b5360dbe8617281c1947e9dbd05e9/README.md) · [Article metadata](https://api.crossref.org/works/10.3847/1538-4357/ab2bec) · [Collection metadata](https://api.datacite.org/dois/10.17909/T95Q4X) · [MAST data-use guidance](https://archive.stsci.edu/publishing/data-use)

**Review disposition:** record the crosswalk as a computed, supporting LV3 result. It establishes sample reuse and leaves empirical adequacy, predictive preference and explanatory superiority open. Reopening requires a verified disjoint target or a reproducible subset-specific likelihood that propagates selection, classification, calibration and covariance. I sent the report to [Temporal Expansion and Emergent Causality](t3-thread://v2/4f1f7e98-643d-48c8-8792-8b64632dce69/4af2abd4-8d9d-4f9f-bd3f-eb60fddd6f25). No files were edited. The enclosing slice recorded no new process denial or OOM kill.
