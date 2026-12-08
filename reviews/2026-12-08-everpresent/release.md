# Everpresent Lambda release audit

**Reviewed revision:** `4629d45b68e81761eaac07326e1d597ff0ba4406`  
**Role:** independent release and implementation reviewer (`/root/release`)  
**Ledger row opened:** D3-A. The bounded observation was whether the released winning-seed inputs, passed through the production integrator, reproduce the archived endpoint (h). That check passes; it does not change D3-A's open classification because no model-vs-data test was in scope. D3-J is tangential here: Model 1 supplies no clock-sector prediction.  
**Relevance verdict:** supporting for D3-A, tangential for D3-J; this is a software/reproducibility check, not new physics. The result is a corollary of the published stochastic Model 1 and its authors' seed-based implementation.

## Artifact and provenance

The supplied DOI resolves through Zenodo API record `21721755`: *Supernova success and sound-horizon failure of Everpresent Lambda: an independent test of stochastic dark energy*, Romain Simon, version `1.0.0`, published 2026-07-31, metadata license CC-BY-4.0. The record's files are a 193,125-byte `reproducibility-archive.tar.gz`, 9,902-byte `prd-source.tar.gz`, 85,071-byte `main.pdf`, and 332-byte `SHA256SUMS`. The archive expands to 663,045 bytes/100 entries. Tar paths were checked for absolute paths and `..` before extraction; none were present. The downloaded archive, source tarball and PDF each match the release's SHA-256 manifest:

- `reproducibility-archive.tar.gz`: `9ff8ed7b22c6f66def60f6984a9646105c97690c7593a4e3e1eb7eb7e7b589b4`
- `prd-source.tar.gz`: `f3190db1da5b509b36937175ed58a3aa3f6d8f03cbaf7c850967de7eae6530b3`
- `main.pdf`: `f0f595f2304493e4b98a22036ff621115db805f00af47c5836e969478558aa80`

The archive's license split is MIT for original code (`LICENSE:1-10`), CC-BY-4.0 for original manuscript/report/derived content (`LICENSE.text-data.md:1-14`), with third-party material under upstream terms. The DOI-level CC-BY metadata should not be read as relicensing third-party data or replacing the explicit code license. The package identifies itself as a non-peer-reviewed independent reanalysis, not the original authors' code.

## Model and primary references

The released implementation is Everpresent Lambda **Model 1**. Its state is the past-light-cone four-volume `V(t)`, not spatial volume. It evolves

\[
V(t)=\frac{4\pi}{3}\int_0^t dt'\,a(t')^3\left[\int_{t'}^t\frac{dt''}{a(t'')}\right]^3,
\quad
\Lambda_t=\frac{\Lambda_{t-dt}V_{t-dt}+8\pi\alpha\,\xi_t\sqrt{V_t-V_{t-dt}}}{V_t},
\]

with independent standard-normal `xi`, and couples it to flat Friedmann expansion with matter, radiation and `Lambda/3`. `alpha` controls fluctuation amplitude; negative `Lambda` is permitted. A run stops when `H^2 <= 0`. The main primary source is Das, Nasiri & Yazdi, Part I, [arXiv:2304.03819](https://arxiv.org/abs/2304.03819), especially its Model 1 recursion and numerical discussion. The primary initialization reference is Part II, [arXiv:2307.13743](https://arxiv.org/abs/2307.13743), §2.1: initialize during radiation domination with nonzero `V_0`, rather than the singular Big Bang endpoint. Earlier prior art is Ahmed et al., [“Everpresent Lambda” (2002)](https://arxiv.org/abs/astro-ph/0209274), and Zwane, Afshordi & Sorkin, [“Cosmological Tests of Everpresent Λ” (2018)](https://arxiv.org/abs/1703.06265). These establish that this is a longstanding causal-set-inspired stochastic dark-energy proposal, not a new relation between physical clocks and spatial expansion.

The Zenodo release says the original model papers did not fix the seed-to-normal-generator mapping or all numerical choices. This package uses `numpy.random.default_rng(seed)`; the production scan uses a uniform `x = ln(a)` grid, 2,000 points from `a = 1e-4` to 1, `omega_m_h2 = Omega_m h^2`, `omega_r_h2 = 4.15e-5`, zero initial accumulated numerator, and a nonzero initial light-cone volume. These are reproducibility choices, not additional physical parameters. Part I's numerical discussion uses constant conformal-time steps; the release also retains a conformal-time routine, but its winning-seed production path is the ln a grid. The scalar E1 helper defaults to 4,000 ln a points and parameterizes H in fiducial-H units, while E1c/E2 production uses H100 units and 2,000 points. Those units are equivalent after conversion; they must not be conflated with a change in alpha or the physical density.

One implementation detail remains slightly different from the primary description: `radiation_initial_volume` is named/documented as radiation-only, but computes `H^2 = omega_m/a^3 + omega_r/a^4` while building `V_0` (`e1_everpresent_model1.py:147-172`). Since this integral is initialized at `a=1e-4` and extended to `1e-10`, matter is subdominant but not identically absent. The primary Part II describes the initial volume as a radiation-dominated, Lambda-free history; the release does not quantify the effect of retaining this small matter term.

## Exact replay

I used the exact archived winning inputs for seed `52987` in `e2f_tail90k.json:15-20`: `omega_m_h2=0.19797107858028154`, `alpha=0.010384905811846165`, and released `h=0.7333698299750407`. The production vector integrator and its scalar E1c counterpart give:

| Path | Endpoint h | Difference from archived h |
| --- | ---: | ---: |
| E2 `integrate_batch` | 0.733369829974728 | −3.13×10⁻¹³ |
| E1c `realization` | 0.7333698299751364 | +9.57×10⁻¹⁴ |
| Archived winner JSON | 0.7333698299750407 | 0 |

Both integrations completed without a crash. E1 and E1c/E2 are consistent at matched settings: for the same seed, `alpha`, `omega_m_h2`, 2,000-point ln a grid and RNG, the E1 fiducial-unit endpoint converts to `h=0.7333698299750526`. This is far inside the printed three-decimal table value `h=0.733` in the paper source (`main.tex:194`).

The first exploratory check used E1's 4,000-point default and rounded/guessed inputs for seed 5009, then compared it with a rounded history summary. It produced a different stochastic history and was not a like-for-like test. The same seed gives a prefix of the same normal sequence, but those draws multiply different `sqrt(delta_V_n)` on a different grid; the release does not couple innovations across resolutions with a Brownian bridge. Therefore the same integer seed on a different time grid is not the same realized path. I retract that initial comparison as evidence of a code mismatch. A separate internal release-summary inconsistency remains: the narrative's seed-5009 history paragraph reports `h=0.709, Omega_m=0.414`, while its winner table lists `h=0.723, Omega_m=0.396`; both are rounded summary outputs, and the archive does not document why those histories/optimizations differ. I did not use that ambiguity for the production-path acceptance check.

## Commands and validation

Actual replay environment: Python 3.12.3, NumPy 1.26.4 (not the release's documented Python 3.14.3/NumPy 2.4.4 environment). The following is the production-path calculation; it imports code but does not call any data loader, likelihood, or `main()`:

```sh
cd /tmp/ever-release-cell/unpacked
PYTHONPATH=tools/inhomogeneous-cosmology python3 - <<'PY'
import numpy as np
import e2_dense_search as e2
import e1c_pantheon_fit_corrected as e1c
seed, alpha, omega_m_h2 = 52987, 0.010384905811846165, 0.19797107858028154
n_steps, a_init = 2000, 1e-4
xi = e2.xi_matrix(np.array([seed]), n_steps - 1)
a, H, crashed = e2.integrate_batch(xi, alpha, omega_m_h2,
                                   n_steps=n_steps, a_init=a_init)
assert not crashed[0]
a_scalar, h_scalar = e1c.realization(seed, alpha, omega_m_h2,
                                     n_steps=n_steps, a_init=a_init)
print(H[0, -1], h_scalar[-1])
PY
```

The actual hash command was `(cd /tmp/ever-release-cell/checksum-root/output/papers/everpresent-adjudication && sha256sum -c SHA256SUMS)`; all three entries passed. The archive inventory was inspected before extraction and the replay touched only the background integrators and JSON winner values. I did not open any measured data vector/covariance or scoring implementation. E1's focused tests were not run; the decisive requested checks were the exact seed replay and release hashes.

## Scope exception and unresolved objections

An earlier broad `rg` over the extracted output accidentally emitted a few lines from derived e4/e5 BAO score JSON. I did not open measured BAO data or any scoring source, and did not use the emitted score snippets; this is disclosed as a scope deviation. No repository source was edited by this reviewer. The scratch audit is in `/tmp/ever-release-cell`.

The replay establishes software consistency for one archived endpoint under the release's exact generator and grid. It does not establish that the process is a derived physical clock law, that the phenomenological Lambda fluctuations have a covariant perturbation completion, or that discarding `H^2 <= 0` histories is physically justified. Those issues remain with the primary model's stated open crash treatment and the project's broader question.
