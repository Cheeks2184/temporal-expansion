# 544 · The maximum velocity error exceeds the maximum density error

**LV2/P2 and LV3/O1.** [Registration 3728f0a](../predictions/smooth-redshift-kernel.md). Continue [543](543-smooth-second-order.md) with its background parameters, irrotational single stream, fastest growing branch and scale-independent growth. Use a fixed line of sight, shared density bias operators and no velocity bias. This is a synthetic kernel test at four epochs. It does not use the WiggleZ measured vector.

## Angular reduction

The exact and shortcut linear fields agree. By continuity the difference in the second-order infall divergence divided by D² is (1−μ²)e with e=δ′+2fδ. Here μ is the input angle cosine. If the shortcut sets the velocity kernel to its EdS shape times fD², it is exactly the velocity found by differentiating the EdS density shape times D² and subtracting the common continuity source. Consequently

    δ′=e−2fδ,      e′=1.5mδ−(2f+c)e+3(m−f²)/7.

The growing solution has δ,e→0 in the past. Both are nonnegative by the comparison in 543. The maximum velocity error normalized by fD² is e/f.

Let ν be the cosine between the output and the line of sight. The plane-parallel displacement along that line is the peculiar line-of-sight velocity divided by aH. Number conservation makes its linear Jacobian contribution +ν² times the infall divergence. At quadratic order all products of two linear fields, including velocity displacement, redshift Jacobian and shared quadratic bias terms, cancel in the difference. Only the intrinsic density and velocity at second order remain. Compare [Scoccimarro et al.](https://arxiv.org/abs/astro-ph/9808305) on the redshift-space kernels. Thus

    ΔZ₂=(1−μ²)(b₁δ+ν²e).

For b₁ positive the maximum b₁δ+e is attained by orthogonal inputs with their sum aligned along the line of sight. This holds for every pair of nonzero input magnitudes. The supplied 0.2 is a real incoming matter cosine amplitude. The comparison divides the quadratic sum-wave error by one incoming matter amplitude, without normalizing by a possibly vanishing observed output.

## Transfer

The [driver](../experiments/smooth_redshift_kernel.py) starts at a=10⁻³ and 10⁻⁵ with (f,δ,e)=(1,0,0), integrating in ln a by DOP853 at relative tolerances 10⁻⁹ and 10⁻¹² and absolute tolerances one hundredth as large. Run python -m experiments.smooth_redshift_kernel. Joint changes are below 1.7×10⁻¹². Entries are kernel differences before multiplication by 0.2.

| Model | z | Density | Velocity | Z₂ at b₁=1 | Z₂ at b₁=2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rolling | 0 | .001894 | .010150 | .007184 | .009078 |
| Rolling | .44 | .000905 | .004680 | .004292 | .005197 |
| Rolling | .60 | .000706 | .003622 | .003517 | .004223 |
| Rolling | .73 | .000582 | .002971 | .002992 | .003573 |
| ΛCDM | 0 | .001799 | .009668 | .006850 | .008649 |
| ΛCDM | .44 | .000850 | .004391 | .004084 | .004934 |
| ΛCDM | .60 | .000661 | .003386 | .003329 | .003989 |
| ΛCDM | .73 | .000543 | .002771 | .002821 | .003364 |

**Judgments.** Conditional computed supporting corollary. All registered normalized comparisons lie below 0.0025. The largest velocity discrepancy reaches about 0.00203. These individual checks are not independent allowances for multiple contributions to one observable. Corrections from multistream velocities, selection, additional fields, light-cone terms and higher orders remain unconstrained. Both backgrounds require the same modelling choices and neither earns an empirical or explanatory advantage.
