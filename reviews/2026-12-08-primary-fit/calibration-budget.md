# D39 independent audit of the DES-Dovekie calibration budget

Examined `7858eb86f6d9c57a5d8425fe39cde5049d88e51d` with GPT-6.2 Sol at high effort. **The released `CAL_SALT3` product already contains the CALSPEC response.** Its excess over the statistical product has ten resolved covariance modes, including the sole CALSPEC mode. Subtracting CALSPEC leaves nine. The published total budget carries both named calibration effects, and the fixed low-redshift contrast gives a 4.6262 mmag excess for the combined calibration product. Applying that number as a new prior on top of the total would duplicate the existing calibration budget. [Registration](../../predictions/dovekie-calibration-budget.md) · [DES-Dovekie release](https://github.com/des-science/DES-SN5YR/tree/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT)

## What the files contain

All four arrays are packed upper triangles of **precision matrices**, with float32 entries on disk and 1,820 rows in the released Hubble-diagram order. The metadata table uses a different order. `STATONLY` is exactly diagonal and $1/\sqrt{P_{ii}}$ agrees with `MUERR` to $2.8\times10^{-8}$ relative in every row. Each calibration file is consistent with the same statistical background plus the selected coherent shift modes. The release README specifies the inverse convention and the authors' evaluator reconstructs the triangle. The nearby SNANA source adds the nominal statistical diagonal to each selected systematic covariance before inversion and performs the float32 cast when writing the archive. This is a documented algorithm for the file convention. The exact production executable and options for these arrays were unavailable. [Release README](https://github.com/des-science/DES-SN5YR/blob/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT/README.md) · [Author likelihood](https://github.com/des-science/DES-SN5YR/blob/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT/DES-Dovekie-SN_Likelihood.py#L58-L88) · [SNANA inversion](https://github.com/RickKessler/SNANA/blob/c78bfaa9133b9ff4df6c7ba32e95a3e2ef979a3d/util/create_covariance.py#L1522-L1588) · [SNANA packing](https://github.com/RickKessler/SNANA/blob/c78bfaa9133b9ff4df6c7ba32e95a3e2ef979a3d/util/create_covariance.py#L2219-L2244)

The Dovekie calibration paper distinguishes uncertainty in the CALSPEC standards' absolute colour scale from uncertainty in tying individual surveys to those standards. The DES analysis §7.1 assigns CALSPEC a 5 mmag/7000 Å flux-calibration tilt and describes nine realizations of the SALT3 surfaces and zero points drawn from the cross-calibration covariance. Equation (9) builds systematic covariance from outer products of the resulting SN-distance shifts. Section 9 and Table 7 explicitly carry both calibration effects into the stated uncertainty budget. Table 6 lists ten surface/zero-point realizations with a 1/10 weight, whereas §7.1 states nine with an amplitude weight $1/\sqrt{9}$. The numerical rank observation below is independent of that discrepancy. It cannot determine the exact production weights. The same pinned repository's earlier DES-SN5YR YAML uses `[+cal,=DEFAULT]` for the broad calibration selector and `[=CALSPEC,=DEFAULT]` for CALSPEC. SNANA's case-insensitive substring matching makes the broad selector include CALSPEC in that configuration. The earlier configuration supports the observed nesting, while the released arrays establish it for this Dovekie revision. [Dovekie calibration methods](https://arxiv.org/html/2506.05471) · [DES-Dovekie §§3, 7.1 and 9](https://arxiv.org/html/2511.07517#S7.SS1) · [Prior DES-SN5YR YAML](https://github.com/des-science/DES-SN5YR/blob/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/7_PIPPIN_FILES/D5yr_analysis.yml#L346-L367) · [SNANA selector](https://github.com/RickKessler/SNANA/blob/c78bfaa9133b9ff4df6c7ba32e95a3e2ef979a3d/util/create_covariance.py#L1392-L1406)

## Fixed contrast

In release order define the two-column design $X=(1,t)$, where $t$ selects the 201 rows with $z_{\rm HD}<0.1$. This numerical threshold differs from the 197-event historical survey anchor in the paper. Compute $a=P_{\rm total}X(X^T P_{\rm total}X)^{-1}e_2$ and keep these weights for all four products. Then $a^T1=-1.37\times10^{-16}$, $a^Tt=1$ to displayed precision, and $a^TC_{\rm total}a$ agrees with $[(X^TP_{\rm total}X)^{-1}]_{22}$ at $2.7\times10^{-20}$ mag² absolute. The one-thread SciPy 1.18.1 Cholesky solves give:

| Input | Variance (mag²) | RMS (mmag) | Variance above STATONLY (mag²) | Square root of excess (mmag) |
| --- | ---: | ---: | ---: | ---: |
| STATONLY | 1.06534069634e−4 | 10.3215343 | 0 | 0 |
| CALSPEC | 1.06559962450e−4 | 10.3227885 | 2.58928164330e−8 | 0.1609124 |
| CAL_SALT3 | 1.27935583253e−4 | 11.3108613 | 2.14015136189e−5 | 4.6261770 |
| STAT+SYS | 1.43074352967e−4 | 11.9613692 | 3.65402833332e−5 | 6.0448559 |

The pure SALT/calibration remainder after removing CALSPEC from the broad calibration selection contributes $2.13756208\times10^{-5}$ mag², with a 4.62338 mmag square root. All matrices are positive definite. The smallest precision eigenvalues are near $4.5655\times10^{-6}$ mag⁻². Their raw 2-norm condition numbers in table order are $1.3094,1.3029,1.2812,0.5954$ times $10^8$. Relative solve residuals are below $1.5\times10^{-15}$. The statistical direct diagonal calculation agrees at displayed precision. The calibration RMS is below the independently replayed extra-width crossing of 6.40625–6.484375 mmag in the D39 finite-width study. These calculations answer different questions. The contrast variance already present in the catalogue does not set the uncertainty of an omitted mode. [Extra-width registration](../../predictions/dovekie-offset-width.md) · [Contrast and sample definition](../../research/124-lowz-calibration.md)

## Overlap and non-additivity

To compare covariance modes despite very large variation in per-event scale, let $D=\operatorname{diag}(\sqrt{(P_{\rm stat})_{ii}})$ and diagonalize covariance differences after the congruence $C\mapsto DCD$. Both single-systematic precisions have 2-norm condition numbers below five in this representation. Above the float32 error floor, $D(C_{\rm CALSPEC}-C_{\rm stat})D$ has rank one with eigenvalue 0.565125. The CALSPEC unit eigenvector projects onto the ten positive-mode eigenspace of $D(C_{\rm CAL\_SALT3}-C_{\rm stat})D$ with norm 0.999999999999996. Subtracting the CALSPEC contribution leaves nine positive modes, the least 0.08694. The most negative residual eigenvalue is $-1.09\times10^{-7}$, within the conservative float32 spectral error bound $6.92\times10^{-6}$. These checks support CALSPEC's inclusion in the broad calibration selection and show which difference can serve as the SALT-only diagnostic. Adding the two separate excesses would count CALSPEC twice, even though the particular relative-magnitude contrast sees little of that mode.

The total export is a separate covariance check. Its difference from the statistical covariance has minimum scaled eigenvalue $-0.0379941$. Subtracting the broad calibration covariance instead gives $-0.0391211$. Subtracting both selections as though disjoint gives $-0.4540935$. The respective conservative bounds for entrywise float32 rounding propagated through the inverse are about 0.01644. Thus the author-level inclusion of the named calibration effects in the budget does not certify a strict positive-semidefinite residual obtained by subtracting the released matrices. A difference in the statistical base or in the assembly of selected matrices could contribute. Identifying the source requires exact generation inputs or unrounded intermediates. The projected contrasts are well-defined on each product. Keep the full supplied covariance for the main fit and reserve any additional independent calibration variance for an external residual measurement.

This qualification concerns matrix algebra. The paper separately notes that cosmological parameter uncertainty changes inferred by removing one systematic at a time are also non-additive. Efstathiou and Holme–Appleby already identify the influence of the nearby SN sample and motivate a relative redshift step. They do not provide an independent prior on the remaining step in this catalogue. This check adds a projected uncertainty budget and a release-level overlap result for the specific D39 contrast. **Relevance is supporting for D39 and informs the D40 low-redshift sensitivity.** [DES-Dovekie §9](https://arxiv.org/html/2511.07517#S9) · [Efstathiou 2026](https://arxiv.org/abs/2611.37391v1) · [Holme and Appleby 2026, §V](https://arxiv.org/html/2612.06929v1#S5)

## Replay and input fingerprints

Use the public source cache. Run the block below with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1` and pass the cache directory as the script's first argument. Its upper-triangle NPZ format, checksums and Hubble-diagram ordering follow the release. No redistribution grant beyond public access was identified.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| DES-Dovekie_HD.csv | 148002 | `2f57019d783eaa976df80a41b0054171a2d994ee9808d715ce850c2df5720aaf` |
| STAT+SYS.npz | 6244951 | `ffd3124b32148b1372bd95fda9299269f0352a9f8eee02d416c610e38495463b` |
| STATONLY.npz | 19366 | `ba596d4f035530e53bf5bf2c24359e2dc00ef6449661a30c83bdbe50ae26f6b2` |
| SingleSYS_CovMatrix/CALSPEC.npz | 6257566 | `1b02810041724665462f5482a7d3560a471669424696fb5f27736ef02db84999` |
| SingleSYS_CovMatrix/CAL_SALT3.npz | 6242310 | `dd26f9003b9402b57543cae7c291452ef259a437a8a6f13dc1a4e64ea4cc803d` |

~~~python
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve, eigh, eigvalsh

root = Path(sys.argv[1])
rows = (root / "DES-Dovekie_HD.csv").read_text().splitlines()
fields = next(line.split() for line in rows if line.startswith("VARNAMES:"))
z_index = fields.index("zHD")
low = np.array([float(s.split()[z_index]) < .1 for s in rows if s.startswith("SN:")])
n = len(low)
assert n == 1820 and low.sum() == 201
upper = np.triu_indices(n)
labels = ["STATONLY", "STAT+SYS", "SingleSYS_CovMatrix/CALSPEC",
          "SingleSYS_CovMatrix/CAL_SALT3"]
paths = [root / (label + ".npz") for label in labels]

def precision(path):
    with np.load(path, allow_pickle=False) as release:
        assert release["nsn"].item() == n
        packed = release["cov"]
    assert packed.dtype == np.float32 and len(packed) == n * (n + 1) // 2
    matrix = np.empty((n, n))
    matrix[upper] = packed
    matrix[upper[::-1]] = packed
    return matrix

design = np.column_stack((np.ones(n), low))
P_times_design = precision(paths[1]) @ design
fit_column = np.linalg.solve(design.T @ P_times_design, [0., 1.])
a = P_times_design @ fit_column
assert np.allclose(a @ design, [0., 1.], atol=1e-13, rtol=0.)
scale = np.sqrt(precision(paths[0]).diagonal())
scaled_covariances = []
bounds = []
for label, path in zip(labels, paths):
    P = precision(path)
    x = cho_solve(cho_factor(P, lower=True), a)
    variance = a @ x
    residual = np.linalg.norm(P @ x - a) / np.linalg.norm(a)
    print(label, variance, np.sqrt(variance) * 1000, residual)
    if label == "STAT+SYS":
        assert abs(variance - fit_column[1]) < 1e-16
    Q = P / scale[:, None] / scale[None, :]
    scaled = cho_solve(cho_factor(Q, lower=True), np.eye(n))
    scaled_covariances.append((scaled + scaled.T) * .5)
    # For relative entrywise rounding u, max absolute row sum bounds ||δQ||₂.
    minimum = eigvalsh(Q, subset_by_index=(0, 0))[0]
    u = 2**-24
    eta = np.linalg.norm(Q, np.inf) * u/(1-u)
    bounds.append(eta/(minimum*(minimum-eta)))

stat, total, calspec, salt = scaled_covariances
vectors = []
for label, difference, bound in [
    ("CALSPEC-stat", calspec - stat, bounds[2] + bounds[0]),
    ("CAL_SALT3-stat", salt - stat, bounds[3] + bounds[0]),
    ("CAL_SALT3-CALSPEC", salt - calspec, bounds[3] + bounds[2]),
    ("full-stat", total - stat, bounds[1] + bounds[0]),
    ("full-CAL_SALT3", total - salt, bounds[1] + bounds[3]),
]:
    values, basis = eigh(difference)
    vectors.append(basis[:, values > bound])
    print(label, values[0], values[-1], bound, vectors[-1].shape[1])
print("CALSPEC subspace overlap", np.linalg.norm(vectors[1].T @ vectors[0]))
~~~
