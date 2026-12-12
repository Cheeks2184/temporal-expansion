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
