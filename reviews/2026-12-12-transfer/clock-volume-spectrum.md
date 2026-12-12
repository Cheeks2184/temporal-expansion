# Independent review of the fixed-volume clock spectrum

**LV2/P2–P3 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [560](../../research/560-clock-volume-spectrum.md) at `cedc8b849ff8ec192f14175804ccf74001735d6d` against [registration 571ab90](../../predictions/clock-volume-spectrum.md), an ancestor with unchanged protocol. **Accept as a conditional computed supporting corollary.** Worth recording because it calibrates a specific global constraint and tests which fluid and slice enter it. The result is a quadratic coefficient at fixed total volume. A small value gives no bound on the change of that volume at fixed clock reading.

## Slice, measure and normalization

On the regular connected torus of [170](../../research/170-restricted-charge-variance.md), write dV=v dU for proper and oriented label volume. Then W=∫dU and Q=∫Nρv dU. Since Nvρ=−λ(1+Av²/b²) with spatially constant λ, dividing by the homogeneous solution at common Q,W,V gives

    λ/λ_hom = (1+x)/(1+x⟨u²⟩),   x=A(V/W)²/b²,   u=vW/V.

Here ⟨u⟩=1 in dU/W. Using dV/V in the exact identity would change the moment. For u=1+εU+o(ε) in label L², the deficit coefficient is h⟨U²⟩ with h=x/(1+x) evaluated on the background. A perturbed Jacobian multiplying an already quadratic integrand does not enter this coefficient. In homogeneous Cartesian background coordinates the normalized label measure is uniform. A first-order change of spatial threading acts on a spatial constant and drops out. These statements do not identify the label Jacobian with the spatial metric determinant in arbitrary coordinates.

At fixed clock the nonzero modes of δ ln ρ follow by differentiating ln|λ|+½ ln(1+Av²/b²) at uniform v. The derivative with respect to ln v is h, and both λ and the normalization V/W have only a zero mode there. The dark velocity is normal to that slice. With ρ′/ρ=−3ℋh a shift T=θ/k² sets θ−k²T to zero and gives δ_rest=δ+3ℋhT. Thus U=δ_rest/h for h>0. Neither the vacuum endpoint nor the homogeneous mode permits this inversion.

I traced the [patched CLASS](../../experiments/class-v3.3.4-lapse.patch) v3.3.4 source. In `source/perturbations.c` 5793–5794 the transformed internal density variable shifts by −3ℋα while θ shifts by k²α. Lines 7230–7234 multiply both internal variables by ρh. Lines 7854–7862, 7911–7912 and 8028–8031 export the first source divided by ρ and the second by ρh. The N-body shifts default to zero here (`source/input.c` 5775). Thus `d_fld` needs one division by h and `t_fld` none. The CLASS-format header in `source/output.c` 1114–1125 and unit `curvature_ini` in `include/precisions.h` 316 agree. For q in h₀/Mpc, h₀=H₀/(100 km s⁻¹ Mpc⁻¹), use the comoving wavenumber k=h₀q in inverse Mpc in the velocity correction and at the primordial pivot. ℋ=aH in the same inverse-length units.

## Power and checks

The dimensional primordial power divided by the comoving box volume gives 2π² A_s (k/0.05)^(n_s−1)/(1000q)³ in these units. Multiply by the squared real transfer to obtain w. Each independent complex mode has exponential squared modulus with mean w and variance w². The opposite mode contributes the very same draw. On a half-lattice the coefficient therefore has mean 2hΣw and standard deviation 2h√Σw², equivalent to the two signed sums in the [driver](../../experiments/clock_volume_spectrum.py). Fixed amplitudes with random phases alone would have zero scatter.

The executable and both patch hashes matched the [manifest](../../data/class-growth.json), including binary SHA-256 `5d1c5ed64e620195068c38e94a03e6fc52f2bc2c16bd0e60a66566a95a5db727`. The [input routine](../../experiments/boss_primary_growth.py) checked the refined calibration hash. No sky data were accessed. I ran

    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
    /home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python -B -m experiments.clock_volume_spectrum /tmp/temporal-class-334/class_public-3.3.4/class

| z | h | Fine Newtonian rms U | Mean | Standard deviation | Fine synchronous mean |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | .00264031285 | 4.74827988×10⁻⁶ | 5.95289209×10⁻¹⁴ | 8.87375661×10⁻¹⁶ | 5.95482686×10⁻¹⁴ |
| 0 | .144880622 | 4.51862341×10⁻⁶ | 2.95816638×10⁻¹² | 4.40966179×10⁻¹⁴ | 2.95689711×10⁻¹² |

Maximum absolute fractional changes of the mean were 4.75638×10⁻⁶ or less for coarse/fine and 4.29073×10⁻⁴ or less for synchronous/Newtonian. Both pass .01. All eight means are positive and below 10⁻⁶. Gauge drift dominates mesh drift and remains unexplained. Neither provides an absolute accuracy guarantee.

**Retrospective challenge.** I enumerated lexicographically positive integer triples in [−31,31]³ with squared length 64 through 1013, obtaining 66,470 independent pairs on 793 radii. In both fine gauges I formed w=P_cb(q)(U/M_cb)²/1000³ at common native knots from `*_pk_cb.dat` and `*_tk.dat`, using the physical-density-weighted comoving b and cdm transfer M_cb and zero synchronous cdm velocity. I interpolated ln w cubically in ln q on .04<q<.25, used H interpolated in a, and summed the half-lattice with `math.fsum`. This bypasses the explicit primordial normalization and shell counts but shares the solver. Both means and scatters agreed with the respective fine runs within 1.3×10⁻⁷ fractionally. Direct Newtonian cb power gave rms .409547690 and .668190570. Omitting the velocity term gave synchronous/Newtonian mean ratios 1.556 and 3.505, and reversing its sign gave 12.19 and 22.47. Thus the gauge comparison catches both errors even though a Newtonian-only check against the ppm scale would miss them.

## Prior art and judgments

[Barvinsky, Kolganov and Vikman](https://arxiv.org/pdf/2011.06521) give the normal fluid velocity and constrained description. [Nesterov](https://arxiv.org/pdf/2505.13548) treats spatial averaging and the global constraint. [Sapone and Kunz](https://arxiv.org/pdf/0909.0007) use the comoving density combination and discuss subhorizon dark-energy suppression. The useful addition is the finite-band calibration of [170](../../research/170-restricted-charge-variance.md) with [555](../../research/555-cold-crossing-risk.md)'s ensemble. I found no basis for a priority claim for the ingredients.

- **Empirical viability remains open.** The rolling calculation clears a synthetic diagnostic on .05–.20 h₀/Mpc at z=1 and 0. Flat ΛCDM has no corresponding multiplier. No measured stress, full-volume history, nonlinear remainder or survey error was tested.
- **Predictive superiority is untested against ΛCDM.** There is no withheld observation. GR with the identical constrained sector ties on this coefficient. The stated scatter describes the Gaussian box at fixed calibration and excludes fit and model uncertainty.
- **Explanatory superiority is unsupported here.** Both descriptions receive Einstein gravity, ordinary matter, the adiabatic spectrum, fitted background inputs and the periodic band. The rolling calculation additionally uses the clock law, transition, charge and label normalization, regular branch and fixed-volume comparison. A GR fluid supplied with the same charge constraint and stress recovers the result directly. A vacuum density in ΛCDM requires no rolling mode. This calculation derives neither the premise nor its scales.
