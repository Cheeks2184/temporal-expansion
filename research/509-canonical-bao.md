# 509 · Does the exact canonical obstruction matter for a measured distance shape?

**LV3/O1.** [Registered at bf24aad](../predictions/annular-canonical-bao.md). Retrospective use of the full 13-entry DESI DR2 Gaussian distance product and covariance from [132](132-induced-distances.md). The [manifest](../data/desi-dr2-radial.json) pins and hashes both complete files. Ignore the two-row selection used by that manifest's earlier radial test. DESI Collaboration [DR2 Results II](https://doi.org/10.1103/tr6y-kpc6), 2025, CC BY 4.0 data. The estimates are compressed tracer distances relative to the sound horizon under the collaboration's analysis assumptions. Use each once. No new measurements, cross-calibration or independent validation.

## One smooth continuation

After the [local scalar match](508-annular-canonical-transfer.md) the enthalpy x required for identical expansion goes negative. Set ε=x(0)/10 in redshift coordinates. Use g=x above ε and g=x+t exp(−ε/t) below, t=ε−x. All derivatives agree at the join. Since exp(−u)>1−u for positive u, g>0. Integrate

    ρφ′=3g/(1+z),   E²=m*(1+z)³+ρφ,   χ′=1/E

with ρφ(0)=1−m*, χ(0)=0 and E=H/H₀. This defines a real monotone scalar by dφ/dz=−√g/[(1+z)H] and V=ρφ−g/2 in 508 units. It agrees locally to all background orders and preserves the two prepared pressure ratios. Smoothing introduces a functional choice and a fixed width, neither learned from observations. The free ruler absorbs all early calibration.

## Results

Run python -m experiments.annular_canonical_bao with NumPy and SciPy. [Code](../experiments/annular_canonical_bao.py) uses DOP853 and the [existing distance likelihood](../experiments/mixed_bao.py). For each dimensionless shape s whitened by the covariance Cholesky factor, minimize squared residual over A=c/(H₀r_d)>0. Separately project the best-scaled rolling shape onto the comparison ray and report the residual norm L. This second scale is fitted to the template alone.

| Calibration | History | χ² | A | L |
| --- | --- | ---: | ---: | ---: |
| Shared | κ=2 | 8.87726 | 30.17397 | 0 |
| Shared | ΛCDM | 11.23322 | 29.72014 | 1.30743 |
| Shared | Scalar | 18.96049 | 30.52456 | 3.25206 |
| Split | κ=2 | 9.72623 | 29.75118 | 0 |
| Split | ΛCDM | 10.27634 | 29.53904 | 0.24302 |
| Split | Scalar | 10.13566 | 29.79516 | 0.48397 |

The 100-fold tolerance tightening and 48→96 quadrature refinement change scores and separations by less than 1.4×10⁻⁷. Rounded input coordinates explain small shifts from optimized 132. All scores fall below the nominal 12-dof 21.0261 warning threshold. Only the split comparisons have L<1. The norm measures template separation, not observed evidence.

**Judgments.** Conditional computed supporting comparison. [Independent integration](../reviews/2026-12-11-transfer/canonical-bao.md) confirmed all scores and separations within 6×10⁻¹⁰. These trained histories clear this descriptive absolute screen. The shared scalar continuation fits worse despite identical local coefficients. Its excess cannot be assigned to all canonical potentials. No prediction was withheld. Neither prescribing a smoothing and reconstructing V nor supplying the rolling volume constraint explains the physical ruler. The next test permits arbitrary smooth potentials and checks the low-redshift distance integral explicitly.
