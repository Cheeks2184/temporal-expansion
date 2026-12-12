# 727 · The value and limits of an independent calibration measurement

**LV3/O2.** Retrospective [protocol a5aa0a2](../predictions/clock-planck-external.md). Use [719](719-clock-planck-depth.md)'s refined training points and the four optical-depth displacements in [724](724-clock-planck-information.md). Add an ideal independent measurement of the common calibration offset Δτ with Gaussian standard deviation σ. Its nominal mean is zero for both histories. The error standard deviation is a design variable. No such measurement is claimed. Compare the general nuisance projection of [Alsing and Wandelt](https://arxiv.org/abs/1903.01473).

## Necessary and sufficient precision on the archive

Append a zero coordinate to the unit center contrast d. Each displacement a becomes A=(a,±.01/σ) in the whitened coordinates of the augmented experiment. Orient each separately so its projection b on d is positive. Let c be the norm of the original nine-dimensional component perpendicular to d. A common normalized scalar row u with u·d≥1/√2 satisfies

    u·A ≥ [b−√(c²+(.01/σ)²)]/√2.

This follows by Cauchy–Schwarz and the unit ball bound in 724. Thus (.01/σ)² must exceed or equal the maximum of (b−.05√2)₊²−c² across the four shifts. At the positive maximum choose u=(d−f)/√2 with f the oriented maximizing A's normalized perpendicular component. Check all four absolute movements explicitly. If feasible this gives the exact threshold. A more precise channel can simulate this one by adding independent noise as allowed in 724.

Run `python -m experiments.clock_planck_external` on [the same archive](../data/clock-planck-calibration.csv). The [driver](../experiments/clock_planck_external.py) verifies the row norm, nominal contrast and all four responses. The active shift is ΛCDM +.01 at both resolutions.

| Grid | Largest σ | Rolling − / + | Vacuum − / + | Retained distance | Power |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | .01352795 | .03270 / .04545 | .03763 / .05000 | .236571 | .63698 |
| Fine | .01352964 | .03270 / .04419 | .03774 / .05000 | .236415 | .63753 |

The two test precisions .005 and .02 therefore pass and fail respectively for half retention. The power column is an **upper** bound up to rounding for the [708](708-clock-planck-paired.md) loss test among all half-retaining designs, including with a perfect channel. Its normal argument .5/D−D/2−Φ⁻¹(.95) decreases with the retained distance D. This uses the refined training contrast in 718, distinct from the nominal 708 points. Greater separation helps to distinguish the two fixed histories and makes it harder to certify a small loss under vacuum truth. The .80 design criterion and half retention are incompatible here.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-planck-external.md). The review also tested a fixed row across both grids. The base optimum passes both, while applying the fine optimum to the base grid retains .499983 at movement .050046, narrowly missing both thresholds. The extra measurement has no model discrimination at the centers by construction. An absolute τ measurement with unequal predicted centers adds its own contrast and needs a new joint likelihood, including any shared training sky. Endpoint checks imply no continuous interpolation. This design validates neither the physical calibration nor absolute empirical agreement. Neither model earns a predictive or explanatory advantage from the shared extra information.
