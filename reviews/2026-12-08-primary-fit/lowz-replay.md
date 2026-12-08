# Independent D40 low-redshift calibration replay

Reviewed revision `128af0ca8881252e4e3983e16bcbfa70e828bc44`, 8 December 2026, GPT-6.2 Astra at high effort. With an unconstrained relative magnitude below z_HD=0.1, the best nominal lapse candidate among the tested points is its exact vacuum endpoint. The best distinct lapse candidate costs 0.00265 in joint χ². The registered six-unit improvement seen with a common SN calibration disappears within the precision of the search. [Registered test](../../predictions/primary-lowz.md) · [Common-calibration review](primary-decision.md)

**Independent replay.** I used the parameters in the vacuum-lowz2, lapse-lowz-face6, lapse-lowz2 and cpl-lowz logs, respectively. I reran the patched CLASS binary with separately constructed inputs and evaluated its lensed spectra through the three native Cobaya likelihoods. Each gain contributes a single Gaussian calibration penalty. The BAO test uses CLASS's physical drag ruler and all thirteen correlated DR2 measurements. I integrated an interpolant of c/H to obtain distances. For DES-Dovekie I restored the full released 1,820-by-1,820 precision P and retained both redshift columns. With residual r=25+5 log₁₀[(1+z_HEL)D_M(z_HD)/Mpc]−μ and X=(1, 1[z_HD<0.1]), the additive correction is β=−(XᵀPX)⁻¹XᵀPr. The scored residual is r+Xβ. The sign convention adds the reported corrections to the theoretical distance modulus. Scratch replay script SHA256 was `0a11a317a3aa44ebb6c365ae6b31dcbbdc0e86004a12d07cdf579269966941ca`. [Data, likelihood and solver identification](joint.md) · [Independent check of the offset projection](lowz.md)

| Independent −2 log likelihood or penalty | Best vacuum | Lapse y₀=0.975, κ=6 | Nested y₀=1, κ=2 at its own fitted point | CPL |
|---|---:|---:|---:|---:|
| Plik_lite TTTEEE | 587.677011 | 587.677693 | 587.631134 | 583.366368 |
| Commander TT | 22.272501 | 22.284273 | 22.285888 | 22.832881 |
| SimAll EE | 396.344912 | 396.385535 | 396.363728 | 395.907326 |
| Shared Planck gain penalty | 0.098407 | 0.097652 | 0.098568 | 0.065197 |
| DESI DR2 BAO | 11.471767 | 11.414526 | 11.491093 | 9.800942 |
| DES-Dovekie | 1626.892569 | 1626.900142 | 1626.892556 | 1628.830689 |
| **Joint** | **2644.75716823** | **2644.75982033** | **2644.76296618** | **2640.80340324** |
| Planck gain | 1.000784249 | 1.000781232 | 1.000784888 | 1.000638343 |
| SN correction, z_HD≥0.1 (mag) | −0.06541145 | −0.06524658 | −0.06524408 | −0.05466194 |
| SN correction, z_HD<0.1 (mag) | −0.03052569 | −0.03187492 | −0.03036035 | −0.04631438 |
| Low minus high (mag) | +0.03488576 | +0.03337166 | +0.03488373 | +0.00834756 |

Each replayed total agrees with the corresponding search log within 5.2×10⁻⁷. The independent vacuum and distinct lapse solutions have r_drag=147.579113 and 147.564729 Mpc and q₀=−0.54919 and −0.52195. With cosmology fixed, moving from one SN intercept to two improves χ² by 8.506178 and 7.783840, respectively. Both equal β₂²/[(XᵀPX)⁻¹]₂₂ to 10⁻¹¹. The common conditional standard error is 0.01196137 mag. This internal calibration contrast uses the same events as the cosmological fit.

**Nesting and search precision.** The independent nominal gain χ²(vacuum)−χ²(distinct lapse) is −0.00265210. At y₀=1 the model has the exact vacuum spectrum and distances for any allowed κ. Running a cosmological constant at the lapse-lowz2 coordinates reproduced its logged total to 3×10⁻⁹. Those cosmological coordinates differ from the best vacuum coordinates, which are themselves admissible in the lapse family. The best tested nested gain is therefore zero. The exact globally optimized gain is nonnegative by set inclusion. Nesting alone gives no upper bound. The two vacuum starts agree to 0.00580. The near-endpoint lapse starts reaching y₀=0.99728, κ=3.10 and y₀=0.975, κ=6 agree to 0.00850. Another interior initialization stopped 0.266 above the best endpoint. The converging near-endpoint starts satisfy the registered 0.1 test while leaving a global optimum uncertified.

**CLASS precision.** At the same nominal coordinates and gains, finer multipole and wavenumber integration and accurate lens remapping give vacuum 2645.41809710 and distinct lapse 2645.40319790. The distinct-point gain becomes +0.01489920, a change of +0.01755130 and a reversal of its tiny nominal sign. The six-unit screen is insensitive to this replay. The independent fixed-point test bounds neither the search over other coordinates nor nonlinear modeling errors.

**Comparison and relevance.** The replayed CPL point improves on vacuum by 3.953765. Its two original starts differ by 0.117545, outside the 0.1 agreement rule. Further optimization must establish any stronger CPL ranking. The lapse comparison is decisive for calibration dependence of this data combination. It establishes neither a population calibration error nor a separate clock observable. DES-Dovekie and Efstathiou are primary prior art on calibration sensitivity. Their data do not supply an independent prior on this fitted contrast. Geometry-only fits with a free ruler answer a different numerical question. [DES-Dovekie](https://arxiv.org/abs/2511.07517v3) · [Efstathiou](https://arxiv.org/abs/2611.37391v1) · [Planck likelihoods](https://doi.org/10.1051/0004-6361/201936386) · [Geometry-only replay](lowz.md)
