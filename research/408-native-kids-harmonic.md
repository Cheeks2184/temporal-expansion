# 408. Does the collaboration's compiled harmonic code reproduce the synthetic shear?

**LV3/O1.** [Note 405](405-kids-covariance-and-filters.md) used the published filter definition in two integrations. A normalization shared between both routes could have escaped detection. The [compiled comparison](../predictions/restricted-kids-response.md) was frozen at `0e84ba6` before evaluating the native predictions. Use the same Gaussian E spectrum in a single synthetic bin pair and the same five angular references. This calculation reads no measured shear, fits no parameters and has no dependence on the model's matter transfer.

**Implementation.** Build the unmodified harmonic modules from KCAP revision `36b40c55394caf26021408e71ff74538bfa3d51e`. The collaboration likelihood points to tables distributed in MontePython v3.6.0 at `7eae7dc49a50d8b3b27e7e4ced6f06fd25671aff`. All five native tables have 1,000,000 points. Their combined size is about 241 MB. The [driver](../experiments/kids_native_filter.cc) calls `COSEBIs::setPower_single` and `calEn` with zero extrapolation, the fiducial angular range and the two registered spectral grids. The native operator loads the tabulated weights, interpolates the spectrum and performs its finite-range multipole integration. This exercises those implementation choices that the continuum calculation bypassed. The parent likelihood, source-redshift projection and intrinsic alignments are outside this one-bin test. [KCAP implementation](https://github.com/KiDS-WL/kcap/blob/36b40c55394caf26021408e71ff74538bfa3d51e/cosebis/modules/COSEBIs.cc) · [Released weight tables](https://github.com/brinckmann/montepython_public/tree/7eae7dc49a50d8b3b27e7e4ced6f06fd25671aff/data/KiDS-1000/weight_functions)

| Mode | Native projection, fine grid (shear² rad²) | Absolute difference from continuum / angular absolute-integrand norm |
| ---: | ---: | ---: |
| 1 | +2.15621449586 × 10⁻⁵ | 3.22462 × 10⁻⁶ |
| 2 | +1.62031308749 × 10⁻⁵ | 1.53494 × 10⁻⁶ |
| 3 | −5.80350400044 × 10⁻⁶ | 5.53854 × 10⁻⁷ |
| 4 | −9.68576588805 × 10⁻⁶ | 1.87466 × 10⁻⁷ |
| 5 | +3.32061147411 × 10⁻⁶ | 4.59088 × 10⁻⁷ |

The error column is rounded upward. The largest normalized change between 4,097 and 8,193 input spectrum samples was below 8.95×10⁻¹³. Both checks pass the predeclared 10⁻⁵ tolerance on all five modes. The compiled response differs measurably from the continuum integral even after input-grid refinement. The test does not identify one numerical choice as the cause.

**Redshift calibration provenance.** The standalone file absent from the small survey tarball is distributed with the K1K COSEBIs likelihood in MontePython v3.6.0. Its configuration names the file and its data directory. The 295-byte file has SHA-256 `7a0a36040e065f43131f4a208fbda8f8290868eb9867bd2704a86b00f1cad5f1`; its Git blob `de046f930fdaf987313428c66de3308547f6f5d1` is identical to the 3×2pt candidate from note 405. This resolves the provenance of this calibration matrix for the distributed shear likelihood. Applying the redshift shifts with their documented signs and priors remains a tomographic test. [Likelihood configuration](https://github.com/brinckmann/montepython_public/blob/7eae7dc49a50d8b3b27e7e4ced6f06fd25671aff/montepython/likelihoods/K1K_COSEBIs/K1K_COSEBIs.data) · [Calibration matrix](https://github.com/brinckmann/montepython_public/blob/7eae7dc49a50d8b3b27e7e4ced6f06fd25671aff/data/KiDS-1000/SOM_cov_multiplied.asc)

**Next decision.** Obtain a common fixed ΛCDM tomographic prediction with the five released source distributions and identical intrinsic-alignment and redshift inputs in two forward calculations. Compare in the selected covariance before admitting controlled κ=2 transfer. No measured-shear adequacy, comparative performance or explanatory advantage follows. Relevance supporting, novelty corollary. [Survey data terms](https://kids.strw.leidenuniv.nl/acknowledgements.php)

### Replay

Use a C++17 compiler and GSL development files (tested with g++ 13 and GSL 2.7.1). In the commands below, `scratch` is the temporary directory holding note 405's pinned roots and normalizations. Start at the project root. No upstream source or large weight table is redistributed.

```bash
set -e
repo=$(pwd)
native="$scratch/kcap-native"
mkdir -p "$native/weights"
cd "$native"
kcap=https://raw.githubusercontent.com/KiDS-WL/kcap/36b40c55394caf26021408e71ff74538bfa3d51e/cosebis/modules
mp=https://raw.githubusercontent.com/brinckmann/montepython_public/7eae7dc49a50d8b3b27e7e4ced6f06fd25671aff/data/KiDS-1000/weight_functions
modules=(COSEBIs WnLog TpnLogRadian Integrate function_cosebis globaldef matrix nrutil ticker timestamp tolower tostring)
for module in "${modules[@]}"; do
    for ext in cc h; do curl -fLsS "$kcap/$module.$ext" -o "$module.$ext"; done
done
curl -fLsS "$kcap/besselzero04.h" -o besselzero04.h
for n in 1 2 3 4 5; do
    file="WnLog$n-0.50-300.00.table"
    curl -fLsS "$mp/$file" -o "weights/$file"
done
(cd weights && sha256sum -c "$repo/experiments/kids-native-weights.sha256")
g++ -std=gnu++17 -O2 -I. "$repo/experiments/kids_native_filter.cc" \
    "${modules[@]/%/.cc}" -lgsl -lgslcblas -lm -o kids_native_filter
./kids_native_filter "$native/weights" "$scratch"
```

**Independent verification.** The [compiled replay review](../reviews/2026-12-09-transfer/kids-compiled-harmonic.md) rebuilt the driver, audited transitive headers and reproduced all five error ratios. It also checked that the released redshift matrix is a covariance with non-unit diagonal. The likelihood applies its Cholesky factor to independent nuisance coordinates before shifting the source distributions. The signs, input priors, source projection and transfer through the full likelihood remain part of the next benchmark.
