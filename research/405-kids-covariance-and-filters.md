# 405. Which KiDS covariance rows and angular response would compare the cosmologies?

**LV3/O1.** The [protocol](../predictions/restricted-kids-response.md), committed at `d65d906` before opening the FITS product, tests the same lensing measurement operator for both fixed models. A row mismatch or disagreement between two integrations above the registered tolerance would block a score. The inputs here are covariance and coordinate metadata and a synthetic sky. Published survey summaries are known. The measured `VALUE` column, fit chains and MAP outputs were not accessed by the calculation.

### Fiducial rows and covariance

The native FITS `En` extension has 300 rows. There are fifteen lexicographically ordered source-bin pairs (1≤i≤j≤5), each containing modes 1–20. In the fiducial pipeline `keep_ang_En = 0.5 5.5` selects modes 1–5. The selected zero-based rows are 20p through 20p+4 inclusive in each pair p=0,…,14. Use this index on **both** covariance axes. Taking the leading 75×75 submatrix would attach errors from other modes to the likelihood. The `ANG` values equal the integer `ANGBIN` here, despite the generic `arcmin` FITS unit for that column. The actual angular support of the weights is 0.5–300 arcmin.

The 300×300 `COVMAT` header identifies `NAME_0=En` and `STRT_0=0`. The release's `data_fits/read_data_files.py` assigns this covariance to the same vector. The selected 75×75 covariance is finite with positive diagonal. Its correlation matrix has maximum absolute antisymmetry 0 at machine precision and minimum Cholesky diagonal 0.2255420914. The five source distributions share 119 redshift rows. This checks internal ordering and numerical feasibility. Absolute calibration of a forward cosmology remains open.

The fiducial covariance already includes uncertainty in multiplicative shear calibration, taken to be fully correlated across bins. Sampling another copy would double-count it. The configuration also uses five correlated source-redshift shifts with a separate input named `SOM_cov_multiplied.asc`. The 17.3 MB release tarball examined here does not contain that standalone file. A same-named matrix in the pinned KCAP 3×2pt analysis is a candidate for provenance checking; the filename alone does not establish identity with the cosmic-shear calibration. [Asgari et al., sections 3 and 4.2.1](https://arxiv.org/abs/2007.15633) · [KCAP candidate](https://github.com/KiDS-WL/kcap/blob/36b40c55394caf26021408e71ff74538bfa3d51e/runs/3x2pt/data_iterated_cov/cosmology/multinest_blindC_EE_nE_w/data/KiDS/SOM_cov_multiplied.asc)

### Test of the angular operator

For each logarithmic filter use Tₙ(θ)=normalization × ∏ⱼ[log(θ/θ_min)−rootⱼ], with the pinned collaboration tables. All angular integrations use radians. For the registered pure E Gaussian sky, compute ∫θ dθ Tₙ ξ₊ directly by adaptive quadrature split at the filter roots. Independently integrate Wₙ(ℓ)=∫θ dθ Tₙ J₀(ℓθ) first and then ∫ℓ dℓ C_E Wₙ/(2π). The angular coordinates, spectrum and normalization are shared between these routes. This checks the continuum formula implemented with KCAP's weights. A common normalization mistake would survive the two-route comparison. A released pipeline evaluation at fixed inputs is a separate benchmark.

| Mode | Direct angular projection (shear² rad²) | Harmonic projection (shear² rad²) |
| ---: | ---: | ---: |
| 1 | +2.156207543 × 10⁻⁵ | +2.156207543 × 10⁻⁵ |
| 2 | +1.620315995 × 10⁻⁵ | +1.620315995 × 10⁻⁵ |
| 3 | −5.803510924 × 10⁻⁶ | −5.803510924 × 10⁻⁶ |
| 4 | −9.685768705 × 10⁻⁶ | −9.685768705 × 10⁻⁶ |
| 5 | +3.320617438 × 10⁻⁶ | +3.320617438 × 10⁻⁶ |

The larger of the cross-method discrepancy and the change on doubling both harmonic quadrature grids, plus the analytic Gaussian-tail bound, never exceeded 7.63×10⁻¹³ times the absolute-integrand angular norm. The tolerance was 10⁻⁵. Beyond sℓ=12 the omitted contribution is bounded by exp(−72)∫θ dθ |Tₙ|. This bound exploits the synthetic spectrum. Its transfer to nonlinear cosmological power is unjustified. [KCAP harmonic weights](https://github.com/KiDS-WL/kcap/blob/36b40c55394caf26021408e71ff74538bfa3d51e/cosebis/modules/WnLog.cc) · [KCAP mode normalization](https://github.com/KiDS-WL/kcap/blob/36b40c55394caf26021408e71ff74538bfa3d51e/cosebis/modules/COSEBIs.cc)

### Decision and replay

The fiducial coordinate and synthetic angular tests pass. No absolute agreement or comparative prediction against measured shear was evaluated. The identical operator is available to ΛCDM, with no explanatory saving. Next run a common fixed fiducial spectrum through the released harmonic code, then obtain a fixed tomographic prediction with documented redshift calibration, intrinsic alignments and controlled physical scales. A noninferiority test still needs its own pre-residual loss specification and training uncertainty.

From the repository root, in a temporary Python environment with Astropy, NumPy and SciPy, run the following commands. The [replay](../experiments/kids_response.py) verifies SHA-256 for the archive, native FITS and both calibration tables. The run used Python 3.12, Astropy 8.0.3, NumPy 2.5.5 and SciPy 1.18.1. The release files are fetched from their owners and are not redistributed. Follow the survey's acknowledgment and citation requirements in any publication. [KiDS data terms and references](https://kids.strw.leidenuniv.nl/DR4/KiDS-1000_cosmicshear.php)

```sh
scratch=$(mktemp -d)
release=https://kids.strw.leidenuniv.nl/DR4/data_files/KiDS1000_cosmic_shear_data_release.tgz
tables=https://raw.githubusercontent.com/KiDS-WL/kcap/36b40c55394caf26021408e71ff74538bfa3d51e/cosebis/TLogsRootsAndNorms
curl -fLsS "$release" -o "$scratch/release.tgz"
for file in Root_0.50-300.00.table Normalization_0.50-300.00.table; do
    curl -fLsS "$tables/$file" -o "$scratch/$file"
done
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -m experiments.kids_response \
    "$scratch/release.tgz" "$scratch/Root_0.50-300.00.table" "$scratch/Normalization_0.50-300.00.table"
```

[Independent covariance ordering, angular replay and root-precision audit](../reviews/2026-12-09-transfer/kids-covariance-and-angular-response.md)

The [compiled native replay](408-native-kids-harmonic.md) subsequently tested the collaboration harmonic module and identified the redshift-shift covariance shipped with its shear likelihood.
