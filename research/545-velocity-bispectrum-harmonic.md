# 545 · An angular cancellation amplifies the velocity shortcut

**LV3/O1.** [Registration 0f08b76](../predictions/velocity-bispectrum-harmonic.md). Use the [544](544-smooth-redshift-kernel.md) smooth single-stream comparison, Gaussian linear fields and the tree-level galaxy bispectrum. No survey measurements enter. Compare [Scoccimarro et al.](https://arxiv.org/abs/astro-ph/9808305) and the [general bias and selection expansion](https://arxiv.org/abs/1806.04015).

## Orientation harmonic

Take a closed equilateral triangle with line of sight in its plane. Let u,v,w be the three direction cosines cos(θ+2πj/3) in cyclic order and P_L the common linear matter power at that epoch. Write Z₁(u)=b₁+fu². Since the input angle cosine is −1/2 and u+v=−w, the symmetrized redshift kernel is

    Z₂(u,v) = constant + w² [G + f(b₁+fuv)/2],
    G=f/14+3e/4.

Here the constant includes b₁(2/7+3δ/4), independent local quadratic bias and tidal bias. The displacement follows from f(u+v)[u Z₁(v)+v Z₁(u)]/2. In the EdS shortcut set e=δ=0 but retain the actual linear f. This distinction matters.

The bispectrum divided by P_L² is 2Σ_cyclic Z₁(u)Z₁(v)Z₂(u,v). Its polynomial degree is at most eight. Permutation, simultaneous reversal and reflection give period π/3 and evenness, so only a constant and a sixth cosine survive. Half the difference between the values at (1,−1/2,−1/2) and (√3/2,−√3/2,0) gives the coefficient

    B₆/P_L² = 3 f² (G−f²/8)/16,       ΔB₆/P_L²=9 f²e/64.

In particular b₁ cancels even in the displacement term. The EdS harmonic vanishes at f=4/7. Dividing by a small full harmonic can magnify an otherwise small absolute discrepancy. This in-plane Fourier coefficient is not a full-sky spherical multipole.

## Numerical and selection challenges

Run python -m experiments.velocity_bispectrum_harmonic. The [replay](../experiments/velocity_bispectrum_harmonic.py) uses the refined 544 trajectories and 96 equally spaced angles. Direct projection agrees within 10⁻¹⁰ for both biases, with changed quadratic and tidal biases. Values below are in units of P_L², with relative error |ΔB₆/B₆|.

| Model | z | Full | Full minus shortcut | Relative error |
| --- | ---: | ---: | ---: | ---: |
| Rolling | 0 | +.00036882 | .00020203 | 54.78% |
| Rolling | .44 | −.00110167 | .00024934 | 22.63% |
| Rolling | .60 | −.00200638 | .00023818 | 11.87% |
| Rolling | .73 | −.00277563 | .00022297 | 8.03% |
| ΛCDM | 0 | +.00035769 | .00019379 | 54.18% |
| ΛCDM | .44 | −.00129574 | .00024647 | 19.02% |
| ΛCDM | .60 | −.00225273 | .00023305 | 10.35% |
| ΛCDM | .73 | −.00304569 | .00021643 | 7.11% |

An additional selection response S times density times the line-of-sight trace-free tidal component adds S[(u²+v²)/2−1/3]=S(5/12−w²/2) to the kernel. A shortcut model with S=−3e/2 exactly copies this harmonic of the full model with S=0. The remaining constant can be absorbed by an independent local quadratic coefficient at this shape. This is a counterexample to isolation with unrestricted selection, not an inferred selection effect.

**Judgments.** Conditional proved-math and computed supporting corollary. Both models fail the relative 1% shortcut rule at all four epochs and both biases. Retain exact second-order time dependence for this statistic. This is a failure of an approximation. No observational precision, discrimination against ΛCDM or explanatory advantage is established. The linear growth and power, bias and selection calibration, triangle geometry and survey window would need separate control.
