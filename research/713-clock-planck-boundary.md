# 713 · How much can the inherited lensing covariance change?

**LV3/O1 and O2.** Retrospective [protocol 43ea7fb](../predictions/clock-planck-boundary.md). Use [444](444-planck-isw-conditional.md)'s TT-conditioned PT residuals, [707](707-clock-planck-pp.md)'s PP data and [708](708-clock-planck-paired.md)'s paired test. No additional sky observations or fits. The [joint analysis](https://arxiv.org/abs/2209.07395) and [release routine](https://github.com/carronj/planck_PR4_lensing/blob/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/iswlens_jtliks/lik.py) supply the calibration. Use 707's external tree, data terms, environment and compatibility patch. Run python -m experiments.clock_planck_boundary with that tree on PYTHONPATH. The [driver](../experiments/clock_planck_boundary.py) calls the wrapper twice, replacing only the inherited PP edges during the second rebin step. The original release files are unchanged.

## Moving L=40

Hold direct PP–TT covariance at zero. Condition on TT, then whiten the PT and PP marginal blocks separately by their lower Cholesky factors. Write x,y for the residuals in those coordinates, R for the resulting PP by PT covariance and L(R) for the Cholesky factor of I−RRᵀ. Thus w=L(R)⁻¹(y−Rx) is exactly the PP residual in 707 by uniqueness of triangular whitening. Reconstruct y=L(R)w+Rx. Changing inherited edges from [8,40,84] to [8,41,84] moves L=40 into the first bin, with the release weights and multiplicative corrections recomputed. Only the PT cross terms with the first two PP bands change above 10⁻¹². Both full matrices remain positive definite. This aligns the boundaries without establishing equality of the joint and native estimator windows.

The operator norm changes from .103680 to .089956 and the norm of the difference is .021923 rounded up. The original refined marginal scores reproduce within .0001. Replacing R by S gives

| History | Original conditional χ² | Shifted χ² | Shifted tail | Whitened movement |
| --- | ---: | ---: | ---: | ---: |
| Rolling | 10.03661 | 10.00508 | .35007 | .01452 |
| Flat ΛCDM | 9.28349 | 9.24961 | .41456 | .01541 |

Both pass the absolute and movement checks. The shifted distance is .368624, the .95 upper limit .984069 nat and power .318188. Neither comparison target passes. For rounding, assign 5.01×10⁻⁶ per printed PT coordinate and 2×10⁻¹¹ norm error to w. Inverse whitening of the printed PT units into x (solving with its lower covariance factor) bounds the x error by .00002575, hence y error below .00000267. The shifted w error uses L(S)⁻¹(R−S) on the x error and is below .00000057. Thus each score changes by less than .000004 under rounding and the upper limit by less than .000006 using twice the vector error for distance. These are print tolerances only.

## Arbitrary inherited cross terms

Allow all nine rows to vary while keeping both marginals and TT treatment fixed. Positive definiteness is equivalent to ‖R‖<1. For ‖R‖≤r<1 the largest possible conditional score is

    (‖y‖+r‖x‖)²/(1−r²).

The triangle and singular value bounds are simultaneous equalities for R=−r ŷ x̂ᵀ using unit directions. This is an adversarial completion for a single point, not an estimated joint covariance. At r=.25 the worst scores are below 13.039 and 12.128 including rounding. Both pass the .025 upper-tail rule. Solving for equality with the nine-degree .975 quantile and propagating both norm errors gives respective critical radii in [.47939,.47941] and [.51156,.51159].

For any one common R the joint squared separation after TT conditioning equals ‖Δx‖²+d² by factoring PT first, and is at least ‖Δy‖² by factoring PP first. The rounded bounds ‖Δx‖<.072357 and ‖Δy‖>.367438 give d>.36024. This lower bound using exact norms is attainable by choosing RᵀΔy=Δx with a rank-one contraction. The [708](708-clock-planck-paired.md) power decreases with d for positive margins, so even the best such covariance gives power below .332 at .5 nat. No claim of uniform observed upper-limit failure over that whole class is needed.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-planck-boundary.md). The absolute PR4 passes are stable to this specific rebinning and to a stated correlation envelope. The envelope is a sensitivity parameter, without survey calibration. Cross terms alone cannot make this a well-powered comparative test. Primary training overlap, nonlinear transfer and marginal covariance remain limitations. No predictive preference, independent mechanism or explanatory saving follows from changing the common estimator calibration.
