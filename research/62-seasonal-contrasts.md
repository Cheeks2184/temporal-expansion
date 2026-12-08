# How much stochastic precision buys protection against a seasonal error?

The [noiseless slope threshold](55-seasonal-slope.md) fixes how slowly an annual disturbance could reproduce a solar signal. With the same eleven PTB E3/E2 campaigns, compare two preselected linear contrasts: minimum random variance under diagonal errors, and minimum worst-case seasonal bias. The benchmark residual slopes fixed before the calculation are zero and 10⁻²⁰ in fractional frequency ratio per day. Neither is a measured laboratory limit. This reuses the [DE441 template and published PTB errors](54-orbital-clock.md); it contributes no independent clock observation.

Let a contrast c on the dates cancel the intercept, secular trend, annual sine and annual cosine, with c·g=1 for the unit geocentric potential template g. It measures A=ΔK P k, with the signed sensitivity and potential calibration from the [annual comparison](45-annual-clock-transfer.md). For independent Gaussian errors σᵢ the standard deviation in A is the norm of (cᵢσᵢ). The GLS contrast follows by whitening and projecting the template off the four freely fitted columns.

## An exactly attainable bound for each contrast

Sort the dates by annual phase and let dᵢ be the forward arc lengths in days, including the wraparound arc. Let Fᵢ=∑ⱼ≤ᵢ cⱼ. For any periodic residual f with slope magnitude at most L, summation by parts gives c·f=−∑(Fᵢ−m)Δfᵢ for any m. The sharp bias magnitude is L times D(c)=minₘ∑dᵢ|Fᵢ−m|. A weighted median m minimizes this sum. Use slopes −L sign(Fᵢ−m) away from ties; the weighted-median inequalities guarantee slopes on tied arcs can close the waveform without exceeding L. Linear interpolation attains the bound in the Lipschitz class. [Circular transport prior art](https://arxiv.org/abs/0906.5499v3)

Let S=0.0004852013165/day be the previous optimum for the unit solar template. Subtracting its optimal freely fitted columns leaves a function with slope bound S to which every admissible c has response one. Thus D(c)≥1/S. Each signed active arc of the previous dual solution contributes its signed weight times the end-minus-start observation divided by arc length. Dividing their sum by S gives unit response, cancels all four nuisance columns, and achieves D=1/S since the weights sum to one. This contrast minimizes seasonal bias. Its random variance depends on the weights at individual dates.

| Quantity | Minimum variance | Minimum seasonal bias |
| --- | ---: | ---: |
| Coupling estimate k, units 10⁻⁶ | 0.965 | 0.616 |
| Random standard error, units 10⁻⁶ | 0.912 | 2.057 |
| Slope multiplier D in days | 2929.20 | 2061.00 |
| Largest coupling bias at benchmark L, units 10⁻⁸ | 2.554 | 1.797 |
| Uniform 95% interval half-width at zero L, units 10⁻⁶ | 1.78709 | 4.03257 |
| Uniform 95% interval half-width at benchmark L, units 10⁻⁶ | 1.78779 | 4.03272 |

The minimum-bias contrast reduces worst-case bias by 29.6% and increases random variance by a factor of 5.09. At this illustrative rate the random uncertainty dominates both intervals. For known Gaussian standard error σ and sharp bias magnitude B in coupling units, the least coverage of the symmetric interval of radius r occurs at either endpoint of the bias range and equals Φ((r−B)/σ)+Φ((r+B)/σ)−1. The table solves for coverage 0.95 for each fixed contrast. An unconstrained optimal compromise at general L is a separate problem. [Folded-normal confidence intervals](https://doi.org/10.3982/QE1199) · [Signed contrast replay](../experiments/seasonal_contrasts.py)

The covariance benchmark treats the published combined campaign errors as independent. Actual shared errors, unknown exposure weights or a different seasonal period can change the response and coverage. The derivative bound applies only to residual seasonal variation after the free annual harmonic. These two estimates are correlated reductions of the same data.
