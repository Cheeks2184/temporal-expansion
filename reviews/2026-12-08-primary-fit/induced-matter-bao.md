# Independent DESI DR2 replay for pressureless matter on the induced metric

GPT-6.2 Sol, high effort. Examined protocol commit `97a36ef` and the specified split-coupling homogeneous background. This retrospective replay uses measured coordinates already examined elsewhere in the project. No survey block was withheld. [Frozen protocol](../../predictions/induced-matter-bao.md)

### Geometry and measurement

In the oriented reference coordinates `φ⁰=t` and `φᵃ=xᵃ`, the induced matter metric has lapse `n=b/a³` and the Einstein metric has lapse `N=√(A+n²)`. The two have equal spatial metric. A comoving matter clock measures `dτₕ=n dt`. Photons use the induced metric and their physical redshift is `1+z=1/a`. With `C=0` and separately conserved dust, `3M²Hₕ²=Rρₕ`, `R=N/n=√(1+A a⁶/b²)` and `ρₕ∝a⁻³`. Thus `E=Hₕ/Hₕ₀=[1+s((1+z)⁶−1)]¹ᐟ⁴` with `s=R₀⁻²`. The proper-time deceleration today is `q₀=−1+3s/2`. The test compares `0≤s≤2/3` to the same interval for `Ωm` in flat vacuum-plus-dust GR, where `E=[1+Ωm((1+z)³−1)]¹ᐟ²`. The zero endpoints are limiting histories.

For a constant positive comoving acoustic ruler the distance shapes are `f_H=1/E`, `f_M=∫dz/E` and `f_V=(z f_H f_M²)¹ᐟ³`. A single profiled scale multiplies all 13 shapes, with `S=c/(Hₕ₀r_d)` in the split model. I verified both files against their SHA-256 hashes and byte lengths in the pinned manifest and used every coordinate once. I solved the covariance system for the precision and checked that the covariance eigenvalues are positive. The release includes systematic errors and derives tracer-specific distances from fitted acoustic templates. [DESI DR2 II, §III and Table IV](https://arxiv.org/html/2503.14738v3) · [Pinned release manifest](../../data/desi-dr2-radial.json)

### Absolute result

| Model | Shape | Profiled S | q₀ | Minimum χ² | 11-dof lower tail | 11-dof upper tail |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| C=0 split metric, pressureless | 0.084277231 | 27.23978362 | −0.87358415 | 60.15927619 | 0.99999999134 | 8.66142×10⁻⁹ |
| Accelerating flat ΛCDM | 0.297461820 | 29.52463342 | −0.55380727 | 10.27104100 | 0.49381568 | 0.50618432 |

Both optima are interior. The split optimum exceeds the frozen 11-dof threshold of 24.72497031 and the 13-dof sensitivity threshold of 27.68824961. Its 13-dof upper-tail probability is 4.91991×10⁻⁸. The endpoints at zero give χ²=14606.34481 for both histories. At the coasting endpoint, the split history gives 1120.83227 and flat ΛCDM gives 691.39819. A 401-point scan found one minimum in each model, refined by bounded minimization on its grid bracket. Gauss–Legendre quadrature at 32, 64 and 128 nodes changes the refitted χ² totals by less than 6×10⁻¹³. The ΛCDM score and shape recover the previously documented DESI-only fit. [Existing control](../../research/103-mixed-bao.md)

The measured-minus-predicted marginal residuals of the split optimum include +3.06 standard deviations for the BGS isotropic coordinate, +3.20 and −3.02 for the transverse and radial LRG1 coordinates, −3.76 for the radial LRG2 coordinate and +3.25 for the radial Lyα coordinate. These standardized residuals share covariance and are descriptive. The Gaussian tail uses the released distance compression and a two-parameter effective degrees-of-freedom count. No primary acoustic-ruler prediction enters. The fitted split history has a tensor-to-light speed ratio of 3.44465 today and 1.00398 at z=2.33, from its homogeneous evolution. Those numbers are implications of a rejected fit.

### Transfer and baseline challenge

The survey validation tested changes in fiducial distances, the power-spectrum template and reconstruction, including a thawing dark-energy cosmology. Those tests support standard geometry transfer, but the split model's perturbation and tracer dynamics were outside the tested template family. The screen assumes that any altered pre-drag evolution supplies a single common comoving ruler and that late-time growth preserves the fitted acoustic feature. The isotropic BGS coordinate and resolved anisotropic residuals across several bins imply different distortions would be needed across the sample. Any correction that rescued the model under the same covariance and threshold would have to shift at least one model distance vector by 2.78 in covariance-weighted norm, by the triangle inequality `√60.15927619−√24.72497031`. The model requires a separate raw-catalog and reconstruction transfer test if its predicted oscillation phase, nonlinear shifts or covariance differ materially from the release. [DESI galaxy and quasar validation, §VII](https://arxiv.org/html/2503.14742v3) · [Lyα likelihood construction](https://arxiv.org/abs/2503.14739)

A conventional flat GR universe sourced by a single Chaplygin fluid has exactly the same dimensionless expansion. Its law is `p=−B/ρ_eff` with `ρ_eff=ρ_eff,0√(1−s+s a⁻⁶)` and `B=(1−s)ρ_eff,0²`. Conservation gives this expression directly and the Friedmann equation gives the same fourth-root expansion. The standard Chaplygin gas supplies the same background and any distance statistic built from it, with a different physical stress, perturbation law and tensor cone. Its bare-fluid limit contains the whole effective density, without a separately retained baryon component in this algebraic comparator. This background is textbook prior art. The split model's physical input is the four-volume constraint plus distinct gravitational and ordinary-matter metric couplings. Its sharp rejection on the specified distance likelihood is a supporting empirical result for B2 and D3-E. There is a tie with the matched Chaplygin background on the distances, and no new held-out predictive verdict. The split mechanism supplies an exact acceleration–cone link. Its nonzero charge and other matter contents are different hypotheses. [Kamenshchik, Moschella and Pasquier, Eqs. 1–5](https://arxiv.org/html/gr-qc/0103004v2)

### Independent calculation

Run from the repository root with Python 3.12, NumPy 2.5.5, SciPy 1.18.1 and `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`. I ran the following using `taskset -c 0 /tmp/d42-camb-review/bin/python -` and the data committed in the worktree.

```python
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import chi2

manifest = json.loads(Path("data/desi-dr2-radial.json").read_text())
directory = Path("data/desi-dr2")
paths = []
for name, (checksum, size) in manifest["inputs"].items():
    path = directory / name
    raw = path.read_bytes()
    assert len(raw) == size and hashlib.sha256(raw).hexdigest() == checksum
    paths.append(path)
rows = np.loadtxt(paths[0], dtype=str)
redshift, measured = rows[:, :2].T.astype(float)
kinds = rows[:, 2]
cov = np.loadtxt(paths[1])
precision = np.linalg.solve(cov, np.eye(len(measured)))
assert np.all(np.linalg.eigvalsh(cov) > 0)
grid = np.linspace(0, 2/3, 401)
for n in (32, 64, 128):
    nodes, weights = np.polynomial.legendre.leggauss(n)
    sample_z = redshift[:, None] * (1 + nodes) / 2
    for name, power in (("split", 4), ("flat LCDM", 2)):
        def fit_at(parameter):
            def inverse_expansion(z):
                return (1 + parameter * ((1 + z)**(3 * power / 2) - 1))**(-1/power)
            radial = inverse_expansion(redshift)
            transverse = redshift / 2 * (inverse_expansion(sample_z) @ weights)
            isotropic = (redshift * radial * transverse**2)**(1/3)
            shape = np.select(
                [kinds == "DV_over_rs", kinds == "DM_over_rs", kinds == "DH_over_rs"],
                [isotropic, transverse, radial], np.nan)
            scale = shape @ precision @ measured / (shape @ precision @ shape)
            assert scale > 0
            residual = measured - scale * shape
            return residual @ precision @ residual, scale, residual
        scores = [fit_at(x)[0] for x in grid]
        minima = [minimize_scalar(lambda x: fit_at(x)[0], method="bounded",
                                  bounds=(grid[i-1], grid[i+1]), options={"xatol": 1e-14}).x
                  for i in range(1, len(grid)-1)
                  if scores[i] <= min(scores[i-1], scores[i+1])]
        best = min([grid[0], grid[-1], *minima], key=lambda x: fit_at(x)[0])
        score, scale, residual = fit_at(best)
        print(n, name, "grid minima", len(minima), "endpoints", scores[0], scores[-1])
        print("shape, scale, chi^2", best, scale, score)
        print("thresholds", chi2.isf(.01, 11), chi2.isf(.01, 13))
        print("tails dof11", chi2.cdf(score, 11), chi2.sf(score, 11))
        print("tails dof13", chi2.cdf(score, 13), chi2.sf(score, 13))
        print("standardized marginal residuals", residual / np.sqrt(cov.diagonal()))
        print("q0", (1.5 * best - 1))
        if power == 4:
            z2 = redshift[-1]
            cone = (1 + ((1 / best) - 1)/(1 + z2)**6)**0.5
            print("R0 and R(z=2.33)", best**-.5, cone)
```
