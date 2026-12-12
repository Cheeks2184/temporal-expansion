# 724 · Optimal retention with a finite calibration allowance

**LV3/O2.** Retrospective [protocol f20d692](../predictions/clock-planck-information.md). [723](723-clock-planck-invariant.md) discards nearly all the discrimination in nine lensing bands. Could a better common linear statistic protect half? Keep exactly [719](719-clock-planck-depth.md)'s two centers and four displaced-minus-center vectors a_j. Use each solver precision separately. For the fixed Gaussian conditional experiment squared whitened separation is twice the relative entropy. This argument concerns those two simple predictions only.

## A single direction suffices

Let d denote the unit vector along the center contrast. After a common linear compression, optional independent Gaussian additive noise and true covariance whitening, the signal map B has BBᵀ≤I. Remove redundant zero-variance coordinates first. Projecting onto Bd/‖Bd‖ retains all of ‖Bd‖ and cannot increase any movement. Thus an upper bound follows by maximizing d·u over scalar rows with ‖u‖≤1 and |u·a_j|≤δ. The zero-retention case is immediate. A unit optimizer needs no extra noise.

Use just one displacement with length L, oriented unit direction e so c=e·d≥0. Write d=ce+sf with s=√(1−c²) and f a perpendicular unit vector. For 0≤t=δ/L<c and s>0 the best row for this single constraint is

    u=t e+√(1−t²) f,    d·u=ct+s√(1−t²).

Indeed for fixed e projection the perpendicular contribution is maximized by filling the remaining norm along f. The result increases up to projection c. Conversely for c>1/√2 the least movement along this displacement retaining half of squared separation is L(c−s)/√2, attained by the unit row [(c−s)e+(s+c)f]/√2. Both bounds are sharp for the full problem if their rows respect the three other displacements.

## Primal checks

Run python -m experiments.clock_planck_information. The [driver](../experiments/clock_planck_information.py) compares the single-displacement upper bounds with feasible lower fractions and records the worst movement of each half-retention row. During development using the opposite rotation for the latter row gave excess movement near .635. The row towards f as above attains the lower bound. The vacuum +.01 shift supplies both active constraints, once for each objective, on both grids.

| Precision | L | c | s | Largest squared fraction at .05 | Minimum δ for half |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | .818761 | .994862 | .101240 | .026181 | .517363 |
| Fine | .818679 | .994856 | .101303 | .026203 | .517271 |

On each grid the corresponding upper and lower results agree within 10⁻¹² using unrounded inputs. Even .05 movement, far larger than the residual shifts in 723, permits less than 2.63% of squared discrimination. Achieving half requires over ten times that allowance. This does not bound statistics using additional calibration observations, nonlinear estimators or model-dependent data transformations.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-planck-information.md). The geometry rules out a shared linear repair with these tolerances. It neither validates a calibration prior nor excludes either model. A fixed linear Gaussian experiment with these same mean shifts gives the same bound without reference to the volume premise. No predictive or explanatory advantage follows.
