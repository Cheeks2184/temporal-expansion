# 555 · Global single-stream survival with a calibrated linear band

**LV2/P2 and LV3/O1.** [Protocol 3d57fc0](../predictions/cold-crossing-risk.md). Apply [554](554-cold-focusing.md) to a synthetic Gaussian growing boundary with linear variance calibrated from [542](542-acoustic-class-transfer.md). This is a conditional model calculation, without observed Fourier phases. It tests whether a proof assuming a globally smooth cold map can cover typical boxes. No collapse fraction is estimated.

## Correlated exceedances

Write d for linear density extrapolated to evaluation. In a periodic cube L=1000 Mpc/h include all 132940 nonzero signed lattice vectors with .05≤k_h≤.2 in h/Mpc. Use the real-field condition and independent circular Gaussian coefficients on one half. For k=h k_h in inverse Mpc each signed coefficient has variance

    w_k=2π² A_s (k/.05)^(n_s−1) M(k,z)² / (L k_h)³.

M is 542's linear comoving cb contrast transfer per curvature perturbation. This uses the native cubic interpolation in log wavenumber. Sums run over both signs. Then σ²=Σw and the spatial correlation ρ has zero mean and mean square 1/N_eff=Σw²/(Σw)² by Parseval. This effective count describes the spectrum, with no independent-pixel approximation.

Let V be the fraction of label volume where d>δc. The mean p is the upper Gaussian tail at t=δc/σ. The centered indicator of exceedance for one standard normal has linear Hermite coefficient φ(t), the standard normal density by integration. This first-order term integrates to zero exactly. In an orthonormal Hermite expansion the remaining squared coefficients sum to p(1−p)−φ(t)². For correlated standard normals, the cross expectation of degrees j,l equals the Kronecker delta times ρʲ, by expanding the Gaussian generating functions. Therefore

    Var V ≤ [p(1−p)−φ(t)²]/N_eff,
    Pr(no global smooth continuation) ≥ Pr(V>0) ≥ p²/(p²+Var V).

The last step is Cauchy–Schwarz. Negative correlations are allowed. Continuity ensures a strict exceedance persists over positive volume. The volume test gives no converse for subthreshold configurations.

## Replay

Use the [CLASS manifest](../data/class-growth.json), [fixed calibration](../data/induced-primary-fits.json) and 542's settings. Run python -m experiments.cold_crossing_risk /path/to/class with one thread. The [driver](../experiments/cold_crossing_risk.py) holds the fractional k band and cube definition fixed in h units, so physical scales differ slightly. The two epochs are separately normalized surrogate ensembles. We impose the entire extrapolated linear seed as pure growing data for a smooth dust history with λ≥3/2. Neither primordial higher orders nor multi-fluid nonlinear evolution is obtained from the linear solver.

| Calibration | z | σ | N_eff | Mean exceedance | Lower probability bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rolling | 1 | .409548 | 101735 | .00001912 | .66052 |
| Vacuum | 1 | .416194 | 101440 | .00002538 | .72032 |
| Rolling | 0 | .668191 | 101728 | .00580245 | .99839 |
| Vacuum | 0 | .680186 | 101433 | .00657975 | .99859 |

Probability bounds rounded down. Maximum relative refinement movement across σ and effective count was below 6.6×10⁻⁷ against .001. Both z=0 rows clear .95. Both z=1 bounds are inconclusive. Rerunning 542 after sharing the native input routine recovered all six extrema.

**Judgments.** Conditional computed supporting corollary after [independent review](../reviews/2026-12-12-transfer/cold-crossing-risk.md). For both calibrated ensembles the global smooth-cold premise is untenable by today under this rule. Local continuation on a smaller region, weak or kinetic solutions, and accuracy of particular long-wavelength projections are separate questions. This is neither a likelihood nor a comparison of measured failure rates. Both backgrounds require an appropriate nonlinear treatment. No predictive or explanatory preference follows.

**Numerical limitation.** The reviewer also used the direct cb power file and a separate half-lattice enumeration. Changing integration gauge in that check shifted rms by up to 0.0312%, more than mesh refinement, without changing these four decisions. The discrepancy is unresolved. Neither calculation propagates calibration uncertainty.
