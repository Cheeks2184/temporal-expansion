# DESI DR1 GCcomb QSO ShapeFit

DESI Collaboration, [DR1](https://data.desi.lbl.gov/doc/releases/) (19 March 2025), [Full Shape and BAO clustering VAC](https://data.desi.lbl.gov/doc/releases/dr1/vac/full-shape-bao-clustering/), archive directory v1.0, default clustering catalog v1.5. The directory index dates this 36,157-byte file 11 February 2026. [DESI 2024 V, arXiv:2411.12021v5](https://arxiv.org/pdf/2411.12021v5), 24 November 2025, Eqs. 4.5–11 and Table 11. Inspected paper SHA-256 ab76aa1638b3a6cf5acdd2004dd06f40594764207e99617472043756c7388067. Data CC BY 4.0. Follow DESI's [citation and acknowledgement requirements](https://data.desi.lbl.gov/doc/releases/) for publication. Project transformations comprise coordinate selection, fiducial normalization and whitening. No raw binary copied into the repository.

```sh
curl -fsSL 'https://data.desi.lbl.gov/public/dr1/vac/dr1/full-shape-bao-clustering/v1.0/data/likelihood/likelihood_shapefit_spectrum-poles-rotated%2Bbao-recon_syst-rotation-hod-photo_QSO_GCcomb_z0.8-2.1_thetacut0.05.h5' -o dr1-qso.h5
sha256sum dr1-qso.h5
```

Expected bb76db24aa1659eedbccb794ab48a73cef26239eace8147019c737ba18ec67d7. QSO 0.8–2.1, combined caps, θ cut .05, rotated spectrum and reconstructed BAO, rotation, HOD and photometric systematics. Use the packaged covariance once, without adding a mock correction or treating component analyses as independent. Separate statistical and systematic arrays are not present in this file. Coordinates are dimensionless model-dependent compressed measurements. The identity window and order qiso, qap, df, dm are checked in the reader. For geometry use only observable/shapefit/{qiso,qap}/value and covariance/value[:2,:2]. Effective redshift 1.4905017757527006 and fiducial DV/rd 26.02780038908044 are file attributes. The fiducial DH/DM .4228 is from Table 11. No overlap covariance with eBOSS, DR2 or training parameters is used.

Use the [CLASS build](class-growth.json), single thread, and the following invocation.

```sh
uv run --no-project --with h5py==3.16.0 --with numpy==2.5.5 --with scipy==1.18.1 --with camb==2.0.5 python -B -m experiments.desi_dr1_qso /path/to/class dr1-qso.h5
```

## Theory filters and pivot

Use [cosmoprimo](https://github.com/cosmodesi/cosmoprimo/tree/95124ce76f09c86e0f7a3bded89bf30dc4092744) with the above environment. Download https://codeload.github.com/cosmodesi/cosmoprimo/tar.gz/95124ce76f09c86e0f7a3bded89bf30dc4092744 into te-cpr.tar.gz and verify SHA-256 c885b0c24efb24489741af0fa82f277c0faf548370f69dac5cea669ee24e4de8. Add --with /absolute/path/te-cpr.tar.gz to the uv command before python. Use module experiments.desi_dr1_shapefit with only the CLASS path for the blinded smooth test. [desilike extractor](https://github.com/cosmodesi/desilike/blob/4c77845a48fe444b1e8f7f4ce406072071b0ed01/desilike/theories/galaxy_clustering/power_template.py#L653-L693) and [release likelihood](https://github.com/cosmodesi/desi-kp-cosmological-likelihoods/blob/7d51f4f86dc3bee6bf10f1a684913c943a89a844/dr1/cobaya/desi_shapefit_bao_all.py#L147-L196) use different pivot conventions. The latter Python source has SHA-256 f492d1fdfe44ed1bf331a8801b93af728c067b746cd53e5ef813f3c58bb39431.

## Growth block for 620

Use the same pinned environment with module experiments.desi_dr1_full_pivot, CLASS binary and dr1-qso.h5. Omitting the file runs only the theory controls. After the controls pass read observable/shapefit/df/value and covariance/value[:3,:3] in the already verified order. The packaged dimensionless df is 1.11164288 with total variance .0128781873. Its covariances with qiso and qap are .000656801870 and −.00377621250. Use full file precision. It is the ratio of the velocity-to-density rms times the square root of rescaled linear cb power at the dilated pivot to that same product in the fiducial cosmology. It is neither f alone nor a direct velocity observation. The shape coordinate dm is marginalized and its value is never read.

[763](../research/763-clock-tension-background.md) uses only the released marginal geometry block from 618. The analytic bound transfers the fixed-drag comparison without a new likelihood evaluation or new measurements.
