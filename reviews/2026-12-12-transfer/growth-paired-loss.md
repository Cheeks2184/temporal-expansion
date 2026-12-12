# Independent review of 748 · Paired growth loss

**Revision** `23a774e8f6bee831138e8e6650df8acc06ac3710` · GPT-6.3 Astra, high effort · 2026-12-12. I challenged [748](../../research/748-growth-paired-loss.md) against the [retrospective protocol](../../predictions/growth-paired-loss.md) at ancestor `e9ef60c`, including the common cutoff, sharp covariance bounds, grid and margin decisions, and the interpretation of power.

**Disposition and relevance.** Accept as a conditional, computed, supporting corollary for LV3/O2. Worth recording because even the independence case fails, and because the completion giving the widest interval can give a misleadingly optimistic power estimate. No allowed cap passes both requirements. O2 remains open. A minor endpoint caveat in the driver has no effect here.

## Replay and independent reconstruction

I verified the five galaxy hashes, DR1 quasar hash and both DR16 hashes against the manifests and ran the requested replay with one numerical thread. No native solver or new sky product was used.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
/home/joshua/.cache/uv/archive-v0/6ysOlNv2bNzZyIG6/bin/python -B -m experiments.growth_paired_loss /tmp/te-dr1-gal /tmp/te-dr1-qso.h5 /tmp/te-dr16q
```

Separately I read the HDF5 blocks in increasing effective redshift, checked qiso, qap, df, dm order and paired [643's three grids](../../data/desi-dr1-amplitude.json) with [649's rounded fine density derivatives and distances](../../research/649-clock-growth-conventions.md) in DR16 file order. I solved against each covariance directly, differencing the two half quadratic forms and computing the norm of the prediction difference in that metric. Dropping dm uses the leading covariance submatrix, including the retained geometry correlations. I used scalar normal quantiles and CDFs for the decision. The following values use the fine standard filter. Paired entries give independence then unrestricted overlap.

| Selection | L | Vacuum mean | Maximum SD | Upper limit | Power at .5 | Power at .125 |
|---|---:|---:|---:|---:|---:|---:|
| Seven with slope | .519162 | .138923 | .527111 / 1.344208 | 1.386183 / 2.730187 | .168567 / 0 | .047334 / 0 |
| Seven without slope | .258837 | .110618 | .470358 / 1.177760 | 1.032506 / 2.196079 | .206961 / 0 | .053234 / 0 |
| DR16 alone | .554000 | .016610 | .182266 | .853801 | .843093 | .146818 |

Every observed upper limit fails both margins. Only DR16 alone at .5 clears .80 power. All decisions repeat on all grids. Largest ranges are .000779599 for limits and .000024317 for power, below .002. DR16 is held fixed, so this checks no DR16 convergence. Subtracting DR16 gives DR1 contributions −.034838 and −.295163. The sign of the seven-block contrast therefore depends on including DR16.

## Common bound and attempted counterexamples

Write δᵢ for the whitened rolling minus vacuum prediction and εᵢ for centered whitened observational noise. The random part of L is −Σ δᵢᵀεᵢ for any fixed true mean. At the vacuum center E L = Σ ‖δᵢ‖²/2 = D²/2. The operator cap bounds each covariance contribution by e dᵢdⱼ. Taking each projected unit error as √e Z + √(1−e) Zᵢ with independent standard normals, and independent noise in every orthogonal direction, realizes the bound simultaneously. The off-block maps have norm e. Thus S² = (1−e)D² + eB² is sharp.

Under the stated joint Gaussian law, L + z₉₅ S covers E L with probability at least .95 for each completion. At vacuum truth, write h = m − z₉₅ S − D²/2. With actual SD s > 0 the pass probability is Φ(h/s). At s = 0 it is the indicator of h > 0. Since S is attainable and positive here, .80 power requires h ≥ z₈₀ S. This makes h positive, so S then minimizes power and the condition suffices. Together with z₉₅ S < m − L this verifies both inequalities, including their different endpoint rules. Even at e = 0 the seven-block power requirements alone need margins at least 1.449571 and 1.280151 on the fine grid. Increasing e cannot rescue either requirement.

**Polygon witness.** At e = 1, h is strictly negative in both seven-block treatments at both margins on every grid. I obtain B − 2 max dᵢ above .83014 with slope and .70252 without. More directly, group the first three DR1 lengths, the last three and DR16 into sums a, b, c. They form a strict triangle on every grid. Use common unit direction u within the first group and v within the second, with u·v = (c²−a²−b²)/(2ab). Give DR16 direction −(au+bv)/c. The weighted vector sum had norm below 10⁻¹⁶ in all six checks. The Gram matrix of these directions gives a valid projected Gaussian covariance. Independent orthogonal coordinates preserve each full block. Mixing this covariance with a fraction t of identity gives a positive definite completion with variance tD², so power approaches zero as t decreases to zero. Strict negativity matters for that limit. At h = 0 the nonsingular probability would be one half.

**Implementation qualification.** In the [driver](../../experiments/growth_paired_loss.py) the numeric cap can represent only a supremum when the observed strict inequality binds. At exact observed equality at e = 0 it could report 0 for an empty feasible set. The text's inequalities are correct and every seven-block cap here returns None with strict slack against passing. The polygon assertion also requires strict closure, which all six examples satisfy.

## Prior art and judgments

I searched for bounds with a known block diagonal, Gaussian joint mixability, composite marginal likelihood and DESI–eBOSS growth comparisons. [Cocci and Plagborg-Møller, Eq. (17)](https://www.mikkelpm.com/files/calibration.pdf#page=35) directly gives the unrestricted block result. [Wang and Wang, Theorem 3.7 and Remark 3.2](https://www.math.uwaterloo.ca/~wang/papers/2015Wang-Wang-MOR.pdf#page=12) covers Gaussian constant-sum coupling. [Varin, Reid and Firth](https://www3.stat.sinica.edu.tw/statistica/j21n1/21-1.html) review composite likelihood. [DESI V](https://arxiv.org/pdf/2411.12021#page=57) compares growth with SDSS. I found no prior evaluation of these particular fixed predictions under the two common-cutoff margins. The general covariance constructions have precedent.

- **Empirical viability.** The composite difference cannot test absolute adequacy. Both histories retain [740's scoped DR16 misses](../../research/740-growth-calibration-screen.md). The observed contrast favors the vacuum point descriptively. Survey-level adequacy remains unresolved.
- **Predictive superiority.** Neither history earns a held-out win. Even comparative adequacy for κ=2 is unestablished. Power here concerns clearing a diagnostic loss allowance under the vacuum center. It gives no optimality result across tests or estimate of actual overlap. Coverage is per fixed prescription under the assumed noise law, with no correction for retrospective selection, shared training dependence or uncertainty in fitted points.
- **Explanatory superiority.** Unsupported. Both sides take the same compressed measurements, template response, supplied covariance blocks, calibration and fixed training procedure. Flat ΛCDM with its vacuum density obtains the entire statistical argument with the same inputs. The rolling mode, charge and transition scale derive neither the calibration nor the DR16 residual. A measured joint covariance could refine uncertainty but would supply no such derivation.
