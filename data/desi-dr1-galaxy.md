# DESI DR1 GCcomb galaxy growth

Use the [DESI DR1 v1.0 release, paper, license, reference implementation and pinned runtime](desi-dr1-qso.md) with the [five additional file hashes](desi-dr1-galaxy.sha256). The official [archive](https://data.desi.lbl.gov/public/dr1/vac/dr1/full-shape-bao-clustering/v1.0/data/likelihood/) dates each 36,157-byte file 11 February 2026. DESI Collaboration, CC BY 4.0. Retrieve from the repository root with

```sh
mkdir -p /tmp/te-dr1-gal
base=https://data.desi.lbl.gov/public/dr1/vac/dr1/full-shape-bao-clustering/v1.0/data/likelihood
while read -r digest name; do
    curl -fsSL "$base/likelihood_shapefit_spectrum-poles-rotated%2Bbao-recon_syst-rotation-hod-photo_${name%.h5}_thetacut0.05.h5" -o "/tmp/te-dr1-gal/$name" || exit 1
done < data/desi-dr1-galaxy.sha256
(cd /tmp/te-dr1-gal && sha256sum -c -) < data/desi-dr1-galaxy.sha256
```

Use the 620 environment and one thread with python -B -m experiments.desi_dr1_galaxy /path/to/class /tmp/te-dr1-gal --score. Omit --score to run only metadata checks and model controls. Each redshift is the file's zeff attribute. The [protocol](../predictions/desi-dr1-galaxy-growth.md) selects BGS BRIGHT-21.5, three LRG bins and ELG LOPnotqso. All use the combined caps. The driver batches transfer epochs within each CLASS evolution. Use the full linear cb power at the rescaled pivot, not the smoothed spectrum.

The dimensionless collaboration estimates are isotropic distance, radial/transverse ratio and growth amplitude relative to the fiducial model. Marginalize shape by retaining the leading 3×3 covariance, with all within-bin correlations. Rotation, HOD and photometric systematics are included in the selected release product. No separate error split or cross-bin or training covariance used. No independent-tracer likelihood is constructed. Physical comparisons inherit the primary calibration, shared modes and nonlinear tracer assumptions in 620. These products do not change the five-year forecast.

## Fourth coordinate

The [additional registration](../predictions/desi-dr1-shape.md) covers the five files and the [quasar file](desi-dr1-qso.md). With the same environment use python -B -m experiments.desi_dr1_shape /path/to/class /tmp/te-dr1-gal /tmp/te-dr1-qso.h5 --score. Without --score it checks the templates without loading dm. The qso geometry routine rechecks the previously opened pair. With --score the code reads all four coordinates and their full within-tracer covariance after the blinded checks pass. The final Cholesky coordinate is the signed conditional slope residual. The leading three are reused, not separate data.

The trial smoothing cosmology takes the massive density from the final CLASS background row in units of H². The [pinned filter](https://github.com/cosmodesi/cosmoprimo/blob/95124ce76f09c86e0f7a3bded89bf30dc4092744/cosmoprimo/bao_filter.py) uses a smooth Eisenstein–Hu reference to divide and restore the density spectrum. Its [auxiliary implementation](https://github.com/cosmodesi/cosmoprimo/blob/95124ce76f09c86e0f7a3bded89bf30dc4092744/cosmoprimo/eisenstein_hu.py) warns that massive neutrinos are unsupported. The reference shape uses baryons and cold matter. Both full spectra still contain the massive species. This is a convention in the release-style filter, not evidence for the physical accuracy of its slope interpretation. As in 620 the finite CLASS integration range and independent solver differ from running the entire release provider.

## Reused growth residuals

[737](../research/737-growth-pooled-contrast.md) and [740](../research/740-growth-calibration-screen.md) reuse the same six within-bin covariances with [DR16](eboss-qso-transfer.md). They share [643's three theory runs](desi-dr1-amplitude.json) and 668's fixed DR16 vector. The second adds only primary scores from [719's two precision levels](clock-planck-calibration.csv), with the fine primary scores common to both fine DR1 filters. Their separate decisions cannot be multiplied as independent evidence. Neither replay reads a new observation.

[746](../research/746-growth-primary-refinement.md) crosses both fine filters with the two fine primary grids. The [six additional scores](growth-primary-refinement.csv) are project calculations from the same [PR3 release](primary-planck.json) without another lensing likelihood. [748](../research/748-growth-paired-loss.md) returns to fixed centers, scoring all retained coordinates. Its sum of marginal scores needs no estimate of the joint determinant. Its confidence bound explicitly depends on the allowed correlation class. No growth, geometry or shape vector in these checks is a new holdout.

[754](../research/754-growth-conditional-loss.md) reuses exactly the 748 blocks, forecasts and ordering. Only the growth row is scored after within-block whitening. No new data or independence assumption enters the unrestricted calculation.

[756](../research/756-growth-calibrated-loss.md) combines 754's blocks with the two PR3 resolutions of 746. The common prior varies over the same three points. One amplitude is shared across measurements conditional on a model.
