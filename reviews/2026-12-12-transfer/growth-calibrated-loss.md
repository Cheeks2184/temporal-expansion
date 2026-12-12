# Independent review of 756 · Shared growth calibration

**Revision** `6a487c470389fd7fb6f60dff6120aba7591445e7` · GPT-6.3 Astra, high effort · 2026-12-12. I tried to reverse [756](../../research/756-growth-calibrated-loss.md)'s LV3/O2 decision by finding an overlooked interior extremum, a sign or normalization error, or a numerical crossing of the half-nat threshold. The [retrospective protocol](../../predictions/growth-calibrated-loss.md) at ancestor `464c326` predates this calculation. The measurements were already known.

**Disposition and relevance.** Accept as a conditional, computed, supporting corollary. Worth recording because even the most favorable common prior misses the DR16 allowance, and checking only the three pure calibrations would overstate the miss. The sign and threshold decisions survive all four grid combinations. O2 remains open.

## Independent reconstruction

I checked the [five galaxy hashes](../../data/desi-dr1-galaxy.sha256), [DR1 quasar hash](../../data/desi-dr1-qso.md) and [two DR16 hashes](../../data/eboss-qso-transfer.md). I ran the driver and an independent in-memory calculation with the same interpreter and thread limits.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
/home/joshua/.cache/uv/archive-v0/6ysOlNv2bNzZyIG6/bin/python -B -m experiments.growth_calibrated_loss /tmp/te-dr1-gal /tmp/te-dr1-qso.h5 /tmp/te-dr16q
```

I read [668's inputs](../../research/668-growth-common-null.md) directly, sorted the six HDF5 files by effective redshift, checked identity windows and covariance order (qiso, qap, df, dm), and symmetrized the covariance at roundoff. I used the upper two [DR1 filters](../../data/desi-dr1-amplitude.json), the rounded [649 density derivatives and distances](../../research/649-clock-growth-conventions.md), and only plik, lowT and lowE from [719 fine](../../data/clock-planck-calibration.csv) and [746](../../data/growth-primary-refinement.csv). No new observations or transfer solves entered.

With 48-digit decimal arithmetic I solved Cov(x) b = Cov(x,g) for the retained nongrowth coordinates x and growth g. I formed S = Var(g) − bᵀ Cov(x,g) and u = g − bᵀ(x − μx) separately for each prediction. The likelihood factor is exp[−(u − μg exp(Δτ))²/(2S)]. Omitting slope removes it before the solve. The Gaussian normalization cancels because S is common to both models and all shifts. The likelihood of x is constant across shifts within each model and cancels in conditioning. Each training weight is exp[−(χ² − χ²₀)/2] with its own model's center. Normalizing the resulting prior times training weights once per model and then averaging the product preserves the shared calibration.

## Extremum challenge

At any proposed interior optimum fix the rolling predictive density to its value there. Cross multiplication gives a linear constraint on the prior. On its chord the vacuum density is a weighted average of its endpoint values with positive denominator weights. If the constraint is vacuous, the same argument holds on any chord through the point. Thus an equally good or better point exists on the boundary for either objective. The note's subdivision bound also holds because each of the three denominator coefficients is positive.

I bypassed subdivision. On edge i,j use unnormalized prior weights 1,t with t ≥ 0. Write the ratio of predictive densities as (a + bt + ct²)/(d + et + ft²). The sign of its derivative is the sign of

    (bd − ae) + 2(cd − af)t + (ce − bf)t².

I evaluated all positive real roots and the vertices, including the t → ∞ limits. The doubled filter and refined primary grid give the following extrema in nats. The last column is the largest movement of either endpoint across the four combinations.

| Blocks | Minimum | Maximum | Movement |
|---|---:|---:|---:|
| DR16 | .5020505262 | .5317412793 | .0000047054 |
| DR1 with slope | .1400622552 | .2547155539 | .0001315458 |
| Seven with slope | .6422165495 | .7864568332 | .0001315458 |
| DR1 without slope | .0935792406 | .1798671521 | 0 |
| Seven without slope | .5957335348 | .7116084314 | 0 |

DR16 alone has one positive stationary root across the three edges on each grid. In increasing Δτ order the minimizing prior is (.0978083432, 0, .9021916568) with refined training and (.0955291265, 0, .9044708735) with 719 fine. The latter minimum is .5020552316. Pure +.01 gives .5021542942, missing the refined optimum by .0001037681 nat, just beyond the requested .0001 precision. All other minima use pure +.01 and all maxima use pure −.01. Comparing the analytic extrema to the driver's outer bounds on the independently reconstructed inputs gave differences below 2×10⁻¹⁰ nat. These are numerical checks, without directed rounding.

Both named priors reproduce every reported score and difference. Read the difference as **separate minus shared** excess loss. For example, seven blocks with slope and equal prior give .703628372 separately versus .689007867 shared. Pointwise scoring is a different target. It cannot substitute for the registered joint density.

**Rounding challenge.** DR16 gives b ≈ (.03705764, −.03572770), S ≈ .000921879 and absolute growth residuals below .099 before standardization. If the printed predictions were rounded to nearest, their last digits can move each residual by at most q = 5×10⁻⁷(.037058 + .035728) + 5×10⁻⁹ exp(.01). Each log mixture changes by at most the largest absolute change in its component log likelihoods, since the training weights stay fixed. Thus the excess moves by at most (2 × .099 q + q²)/S < .000009 nat uniformly in the prior. This cannot erase the .002050526 nat miss. The bound covers only rounding of the quoted DR16 predictions. Solver bias, the growth proxy, primary calibration choices and overlap are outside it.

## Prior art and judgments

I searched for rational Bernstein enclosures, joint versus pointwise log predictive density and DESI–SDSS growth comparisons under common amplitude calibration. [Hamadneh et al., §4](https://arxiv.org/pdf/1906.11037#page=6) treat Bernstein bounds for ratios on a simplex. [Cooper et al., Eqs. 2.4–2.6](https://researchmgt.monash.edu/ws/files/711471820/700766109-oa.pdf#page=7) distinguish joint and pointwise scoring. [DESI V, §7.3](https://arxiv.org/pdf/2411.12021#page=58) discusses the quasar comparison with SDSS. I found no previous evaluation of this specific common-prior range for the two fixed histories.

- **Empirical viability.** Open for both histories. The conditional relative score does not test absolute fit. Both retain [746's DR16 discrepancy](../../research/746-growth-primary-refinement.md) under its separate test. The physical estimator response and overlap remain unvalidated.
- **Predictive superiority.** Every common prior on these three points descriptively favors flat ΛCDM. Only DR1 alone stays below .5 nat. The retrospective observations, conditional independence assumption and restricted calibration path supply no held-out victory, expected-loss bound or noninferiority certification.
- **Explanatory superiority.** Unsupported. Both sides supply gravity, ordinary matter, trained centers, the shift law and prior, survey compression, covariance and conditional noise assumptions. Flat ΛCDM with a vacuum density recovers the same conditioning and calibration argument. The rolling degree of freedom, charge and transition scale derive neither the shared calibration nor the missing response and covariance.
