# 560 · The quadratic global correction on a calibrated clock slice

**LV2/P2–P3.** [Registration 571ab90](../predictions/clock-volume-spectrum.md). Use the [compact charge identity](170-restricted-charge-variance.md) in the regular sector. See [Barvinsky et al.](https://arxiv.org/abs/2011.06521) for the fluid formulation and [Nesterov](https://arxiv.org/abs/2505.13548) for the spatially integrated constraint. Compare each slice with a homogeneous one at the same physical volume, winding W and charge Q. This removes the separate mean-volume change at fixed clock reading.

Let v be proper volume per label volume, u=v/⟨v⟩ in label average, h=1+w=A⟨v⟩²/(b²+A⟨v⟩²). Then λ/λ_hom=1/(1+h Var u). The density is proportional to |λ|√(1+Av²/b²). At linear order each nonzero Fourier mode of the relative volume is the clock-slice dark density contrast divided by h. Changes of spatial threading about the homogeneous state make no first-order difference to this scalar. The clock gradient defines the dark rest frame. In CLASS velocity-divergence conventions the required transfer is

    U=d_fld/h+3ℋ t_fld/k².

A time shift changing θ by −k²T changes δ by 3ℋhT, so U is invariant. Here d_fld is the exported fractional density, even though the patched solver internally evolves the density divided by h. The source and output conversion are in the [pinned patch](../experiments/class-v3.3.4-lapse.patch) and CLASS perturbations.c. The N-body gauge output correction is off.

## A coefficient, without a finite-amplitude extrapolation

Scale the initial curvature by ε. For a differentiable growing family with only nonzero linear modes, the coefficient of ε² in 1−λ/λ_hom is h times the spatial mean of the squared first variation of u. Evaluate for the [555 Gaussian cube](555-cold-crossing-risk.md) at the fixed rolling point with U replacing M in the signed-mode variance w_k. The expectation is h Σw_k and its standard deviation is h √(2Σw_k²) because each independent complex Gaussian power is exponential and occurs twice. These are variations over synthetic phases and amplitudes, without parameter or model uncertainty.

Run python -m experiments.clock_volume_spectrum /path/to/class using the [542 setup](542-acoustic-class-transfer.md) and [driver](../experiments/clock_volume_spectrum.py). Interpolate U after forming it at transfer knots. The results below use the fine Newtonian integration. The last column shows the erroneous rms from treating the comoving cb contrast itself as the volume fluctuation.

| z | h | rms U with primordial power | Mean coefficient | Standard deviation | cb rms |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | .00264031 | 4.74828×10⁻⁶ | 5.95289×10⁻¹⁴ | 8.87376×10⁻¹⁶ | .409548 |
| 0 | .144881 | 4.51862×10⁻⁶ | 2.95817×10⁻¹² | 4.40966×10⁻¹⁴ | .668191 |

The maximum relative movement of the mean under grid refinement is below .0000048 and under a change of integration gauge below .000430. Both clear .01. Both mean coefficients fall below the registered ppm scale. The gauge discrepancy exceeds refinement drift. Neither comparison establishes absolute solver precision.

**Judgments.** Conditional computed supporting corollary after [independent replay](../reviews/2026-12-12-transfer/clock-volume-spectrum.md). The small coefficient addresses a band-limited perturbative contribution to a uniform multiplier. It cannot certify clock invertibility, bound higher orders after matter crossing, or replace the Einstein evolution of mean volume. Flat ΛCDM lacks the multiplier. GR supplied with the identical constrained fluid recovers this result. No observable superiority or reduced set of physical inputs follows.
