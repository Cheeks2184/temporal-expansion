# Independent review of 727 · External calibration and paired lensing loss

GPT-6.3 Astra, high effort. I reviewed [727](../../research/727-clock-planck-external.md) and its [driver](../../experiments/clock_planck_external.py) at `ed66421829e89b87948a99bd30d219d7cc10e39b` against the [retrospective protocol](../../predictions/clock-planck-external.md) in its parent `a5aa0a2`. For the LV3/O2 calibration projection row I looked for a feasible common linear statistic beyond the claimed precision limit and for a way to retain half the squared center separation while reaching .80 power.

**Accept as a conditional, computed, supporting corollary.** An independent offset channel with σ=.005 restores half retention. One with σ=.02 fails. Even perfect offset information cannot meet the separate .80 power requirement at half retention for the nominal [708](../../research/708-clock-planck-paired.md) loss test applied to [718](../../research/718-clock-planck-controls.md)'s refined training pair. The two precision grids have slightly different optimal rows.

## Independent certificate

I replayed `python -B -m experiments.clock_planck_external` with one numerical thread, NumPy 2.5.5 and SciPy 1.18.1. Separately I read the named w1–w9 columns of the [derived archive](../../data/clock-planck-calibration.csv) with mpmath 1.3.0 at 65 decimal digits. SHA-256 was `729897ae3c0006b531176847d1b1181899d486e408a88dd2fb81ce7a36d0f243`. I found 16 distinct keys and used the 12 rolling and vacuum rows. No survey data or CLASS entered. The archived residuals are data minus prediction. I reversed their differences to work in prediction coordinates and appended Δτ/σ. This reflects the first nine axes relative to the driver, preserving every inner product. A physical implementation must use a consistent sign for the auxiliary observation and sky weights.

For a common whitened linear map B with independent added Gaussian noise, BBᵀ≤I. Pulling the unit output contrast direction back through B gives a row of norm at most one with the same retained separation and no larger movements. This extends [724](../../research/724-clock-planck-information.md) directly to ten inputs. Let d be the unit center contrast with zero last component and h=1/√2. For each augmented shift A oriented toward d, I minimized the row norm subject to d·u≥h and A·u≤.05, temporarily dropping the opposite sign and three other shifts.

With K having rows dᵀ and Aᵀ, solve (KKᵀ)λ=(h,.05)ᵀ and set u=Kᵀλ. The multipliers had λ₁>0 and λ₂<0. Thus for any feasible v, u·(v−u)≥0, proving minimum norm for this relaxation. I bisected σ in [.001,.1] for norm one separately for each shift. Increasing σ weakens the channel since a noisier measurement can be simulated from a more precise one. The smallest limit is necessary. Its row meets all four absolute caps, proving sufficiency.

| Grid | Rolling − | Rolling + | Vacuum − | Vacuum + | Closest inactive movement |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | .013994098389 | .013647508184 | .013857885397 | .013527953790 | .045449709271 |
| Fine | .013995859787 | .013682649203 | .013856773821 | .013529642081 | .044192824183 |

The first four numerical columns are single-shift σ limits. Vacuum +.01 binds on both grids. All four movements agree with the note to displayed precision. At σ=.005 the minimum norms for that shift are .75435019 and .75433943. The rows meet all four caps and adding independent variance 1−‖u‖² normalizes the output. At σ=.02 the minimum norms are 1.25578852 and 1.25567638. Even the one-sided relaxation is impossible.

**Cross-grid challenge.** Holding the base row and its unrounded σ fixed on the fine grid gives squared retention .500016645 and maximum movement .049953954. The reverse transfer gives .499982685 and .050046171, missing both thresholds. The base optimum therefore also works if one requires a single row on both archived grids. This extra check gives no bound on intermediate optical depths or further solver errors. Use the unrounded row for boundary tests.

## Power and scope

Under fixed nominal vacuum truth, the compressed rolling excess loss is D²/2 + DZ with Z standard normal. Integrating the normal density up to (.5−D²/2)/D−Φ⁻¹(.95) gives .6369760444 and .6375284168 at D=.2365714005 and .2364153997. These are sharp ceilings because the cutoff decreases strictly with D and the witness attains half retention. Inverting the same test, .80 power requires D≤√(q²+1)−q=.193554474 for q=Φ⁻¹(.95)+Φ⁻¹(.80). At most .3346971 and .3351390 of the original squared separations could then remain. This incompatibility already follows from the two nominal distances, independently of the four nuisance caps.

The ceiling concerns certification of a small expected loss under nominal vacuum truth. It does not bound power for detecting distinct histories, recalibrated pairs or a different test. The extra observation has equal central means by assumption. An absolute τ measurement with differing predictions, correlated calibration errors or a shared training sky requires a new joint mean and covariance. The endpoint constraints cover only [719](../../research/719-clock-planck-depth.md)'s discrete screened-amplitude path.

## Prior art, relevance and judgments

[Alsing and Wandelt](https://arxiv.org/abs/1903.01473) project leading nuisance sensitivity from summaries. [Abylkairov et al.](https://arxiv.org/abs/2012.04032) constrain finite foreground leakage while minimizing CMB estimator variance. [Bridle et al.](https://academic.oup.com/mnras/article/335/4/1193/963423) marginalize calibration uncertainty with a Gaussian prior. Here an independent noisy observation enters a fixed two-mean experiment. The useful result is the precision cost for these archived directions and the separate limit of the chosen loss criterion. Retain it to guide O2 design.

**Empirical viability.** No new absolute check of κ=2 or flat ΛCDM follows. The earlier conditional PR4 passes retain their original scope. The hypothetical channel has no measured precision or demonstrated independence.

**Predictive superiority.** Neither history earns it. There is no new holdout. Missing the .80 design target at half retention establishes insufficient power for this certificate, leaving comparative adequacy open.

**Explanatory superiority.** Unsupported here. Both histories receive gravity, ordinary matter, primordial and reionization calibration, fixed training points, conditional covariance, the offset law and its independent noise scale. The rolling history supplies its volume prescription, charge and reference state. Flat ΛCDM supplies a constant vacuum density. An ordinary Gaussian experiment given the same vectors and extra channel reproduces every bound. No scale, state or calibration law is derived.
