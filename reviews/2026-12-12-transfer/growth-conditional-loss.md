# Independent review of 754 · Conditional growth loss

**Revision** `2f101ea92f246f5882fbc7a08ef3e51e2096ac3f` · GPT-6.3 Astra, high effort · 2026-12-12. I tested [754](../../research/754-growth-conditional-loss.md) against the [retrospective protocol](../../predictions/growth-conditional-loss.md) at ancestor `adc0057`, challenging the score decomposition, the apparent DR1 pass and the zero-power claim.

**Disposition and relevance.** Accept as a conditional, computed, supporting corollary for LV3/O2. No numerical or decision error found. Worth recording because DR1 alone favors rolling on the full score but favors vacuum on conditional growth for both slope choices. The geometry contribution masks part of the seven-block growth loss. O2 remains open.

## Independent reconstruction

I verified the five [galaxy hashes](../../data/desi-dr1-galaxy.sha256), [DR1 quasar hash](../../data/desi-dr1-qso.md) and both [DR16 hashes](../../data/eboss-qso-transfer.md). I ran the driver and a separate in-memory calculation with the same single-threaded interpreter. No new survey inputs or model runs entered.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
/home/joshua/.cache/uv/archive-v0/6ysOlNv2bNzZyIG6/bin/python -B -m experiments.growth_conditional_loss /tmp/te-dr1-gal /tmp/te-dr1-qso.h5 /tmp/te-dr16q
```

Independently of the project readers and scoring functions, I sorted the six HDF5 files by effective redshift, verified identity windows and covariance order qiso, qap, df, dm, and used [643's grids](../../data/desi-dr1-amplitude.json) and [649's rounded DR16 density derivative and distances](../../research/649-clock-growth-conventions.md). Omitting slope takes the leading covariance submatrix before conditioning.

Let x denote the retained nongrowth coordinates and g the growth measurement. Solve A b = Cov(x,g) with A = Cov(x). The Schur variance is S = Var(g) − bᵀA b. For each model j compute cⱼ = μgⱼ + bᵀ(x − μxⱼ). The block excess is [(g − cᵣ)² − (g − cᵥ)²]/(2S) and signed separation δ = (cᵣ − cᵥ)/√S. The measured x cancels in δ, while the models' geometry and optional slope differences remain. Thus “growth alone” identifies the scored coordinate. It does not isolate a change in the physical growth law at matched geometry.

Direct covariance solves for the full and marginal quadratic forms gave maximum per-block additivity errors of 2.67×10⁻¹⁵ in loss and 3.86×10⁻¹⁶ in squared separation, rounded up. Fine-grid pairs below give independence then unrestricted overlap. The last two columns use vacuum truth.

| Blocks | Growth loss | Marginal loss | Full loss | Upper 95% | Power at .5 | Power at .125 |
|---|---:|---:|---:|---:|---:|---:|
| DR16 | .517276 | .036724 | .554000 | .798562 | .883652 | .158798 |
| DR1 with slope | .198298 | −.233136 | −.034838 | .631375 / 1.172488 | .548761 / 0 | .096502 / 0 |
| DR1 without slope | .137405 | −.432568 | −.295163 | .493812 / .911802 | .710332 / 0 | .119736 / 0 |
| Seven with slope | .715574 | −.196412 | .519162 | 1.231983 / 1.971050 | .417130 / 0 | .080207 / 0 |
| Seven without slope | .654681 | −.395844 | .258837 | 1.108716 / 1.710365 | .511368 / 0 | .091755 / 0 |

Across all three grids the largest ranges were .000220302 in upper limit and .000061142 in power. All individual decisions repeated. DR16 stayed fixed.

## Attempts to overturn the decision

With jointly Gaussian noise, vacuum truth gives mean loss D²/2 where D² = Σδᵢ². The noise term is −Σδᵢεᵢ with εᵢ the standardized within-block growth innovation. This calculation averages over the observed conditioning variables. Conditioning on all surveys' geometry together could change the law. Write B = Σ|δᵢ|. For cap e the largest variance is T² = (1−e)D² + eB², attained by sharing a signed common normal with loading √e across innovations while keeping the other whitened coordinates independent.

**Closest pass.** DR1 without slope clears the .5 upper limit at independence. Even there, .80 power requires a margin of at least D²/2 + (z₉₅ + z₈₀)D = .562245 nat. Increasing e can only raise this necessary margin by replacing D with T. DR16 alone clears power but misses the observed bound. No cap qualifies.

**Zero power.** At e = 1, h = m − z₉₅ B − D²/2 is strictly negative for all multiblock cases at both margins. The true pass probability Φ(h/s) decreases as the actual standard deviation s decreases. Its minimum attainable s is max(0, 2 max|δᵢ| − B) by the reverse triangle inequality, attained by opposing the largest length to the others or closing a polygon.

I explicitly grouped the absolute lengths into three sums a, b, c using labels `001112` with slope, `010102` without, and `0011002` for either seven-block case, in DR1 redshift order with DR16 last. Each triple forms a strict triangle on every grid. Take unit vectors u, v with u·v = (c²−a²−b²)/(2ab) and w = −(au+bv)/c. Project a common planar standard normal along each group's direction multiplied by sign(δᵢ). The weighted sum had norm below 6×10⁻¹⁷. Independent x noises and the inverse regression restore each released covariance. This valid completion gives zero power for the common cutoff. Mixing with arbitrarily little independent noise makes the covariance nonsingular with power approaching zero. This construction says nothing about the actual overlap.

## Prior art and judgments

I searched for conditional composite likelihood, worst-case uncertainty with known covariance blocks, Gaussian joint mixability and DESI–eBOSS growth comparisons. [Varin, Reid and Firth](https://www3.stat.sinica.edu.tw/statistica/oldpdf/A21n11.pdf#page=2) cover conditional components, [Cocci and Plagborg-Møller, Eq. 17](https://www.mikkelpm.com/files/calibration.pdf#page=35) give the blockwise maximum, and [Wang and Wang, Theorem 3.7 and Remark 3.2](https://www.math.uwaterloo.ca/~wang/papers/2015Wang-Wang-MOR.pdf#page=12) cover Gaussian constant-sum coupling. [DESI V, §7.3](https://arxiv.org/pdf/2411.12021#page=57) compares with SDSS. I found no prior test of these fixed histories at these two margins. The methods have precedent.

- **Empirical viability.** A relative score cannot validate either fixed history. Both retain [746's DR16 discrepancy](../../research/746-growth-primary-refinement.md) under that separate calibration test. Survey response and absolute adequacy remain open.
- **Predictive superiority.** The conditional scores descriptively favor flat ΛCDM. Neither a held-out win nor κ=2 noninferiority follows. Coverage applies per fixed prescription under the assumed noise law, without training uncertainty or retrospective selection adjustment.
- **Explanatory superiority.** Unsupported. Both sides supply the trained centers, compression, template calibration, covariance blocks and noise model. Flat ΛCDM with its vacuum density recovers the entire decomposition from these inputs. The rolling mode, charge and transition scale derive neither the survey response nor the overlap covariance.
