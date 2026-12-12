# 638 · Quantum resolution of the early clock

**LV2/P1 and P4.** [Protocol b0cf0f3](../predictions/clock-resolution.md). Hold the metric fixed and use the homogeneous resting preparation of [626](626-clock-thermal-development.md) with the supplied thermal envelope. Ask whether the probability of a future timelike gradient can be at least .99 at **each** location separately, at one time. There is no assumption of joint measurement across different locations. Use linear scalar quadratures and a Gaussian state with zero perturbation means, with arbitrary correlations. For Gaussian covariance and measurement conventions see [Weedbrook et al.](https://doi.org/10.1103/RevModPhys.84.621). Use ℏ=1 and canonical commutator i.

## A local joint measurement and a spatial constraint

At the chosen instant scale the physical Y field by the constant √V evaluated on the background there, and denote the perturbation by q. Use that same constant for the derivative, without differentiating the normalization. Background rate μ=√V v. The quadratic action has velocity Hessian Z=(1−v²)^(-3/2) from differentiating V v/√(1−v²). Any mixed q times velocity term only shifts the momentum by a multiple of q. In a real basis orthonormal for the spatial **average**, the mode commutator is

    [q_j,u_k]=i δ_jk/(ℓ³ Z),

where u is the normal rate perturbation and ℓ the physical box length. Retain the homogeneous rate as supplied. A fluctuating homogeneous mode would only add to the spatially averaged variance below.

Use the same real even filter W on u and each physical derivative of q, giving point operators u_W and G_i. Their mixed commutator vanishes since the coincident derivative of the even autocorrelation kernel is zero. Equivalently the cosine and sine contributions cancel in pairs. The three gradients also commute. These finite linear quadratures therefore have a joint Gaussian law at the chosen point. Future timelikeness implies μ+u_W±G_i>0 for each of the six signs and axes. If the variance of even one such fluctuation is at least S², success there is at most Φ(μ/S).

Average the six variances equally and integrate over position with normalized volume. The opposite signs remove all cross terms. Orthogonality then gives

    Σ_j W_j² [Var u_j + k_j² Var q_j/3] ≥ Σ_j W_j² k_j/(√3 ℓ³ Z).

Here k_j is physical. The inequality uses the mode uncertainty relation and arithmetic-geometric mean separately. No stationarity, isotropy of the state, mode independence or estimator of a renormalized stress tensor is required. At least one position and direction has variance at least this right side. The real-mode count equals the signed lattice count for filters with both signs.

## A finite torus estimate

Use [590](590-clock-offset-interactions.md)'s illustrative scales, x in [1.25,1.5] and the 593 torus. Write H for the instantaneous physical rate. The [624](624-clock-thermal-recovery.md) early momentum bound applies starting later at .6b with rest and t=d, since integrating the same positive upper force for less time preserves the barrier. Thus μ≤2.68√(ρ⋆r)d a²<2.654×10⁻³³ eV² and 1/Z>.999. Also H≥5.52×10⁻¹⁶ eV, ℓ>2.908×10²² eV⁻¹. These are local linear diagnostics for the stated homogeneous solution. The constant plateau used for the reference gauge in 626 differs from the rolling energy by a negligible amount within the rate envelope.

For both windows take just H/2≤k≤H. The lattice cell half-diagonal in H units is √3π/(ℓH)<10⁻⁶. Every point of the annulus shrunk by 10⁻⁶ on each boundary belongs to a cell with center in the retained shell. Thus the mode count divided by (ℓH)³ is at least

    C=[(1−10⁻⁶)³−(.5+10⁻⁶)³]/(6π²).

Use S²=.999 C H⁴ min_shell W²/(2√3). The sharp cap has W=1 inside H. The Gaussian filter exp[−k²/(2H²)] truncated at 4H has W²≥exp(−1) in the shell. The [offline replay](../experiments/clock_resolution.py), python -m experiments.clock_resolution, gives success somewhere at most .55307 and .58705 respectively at every such time. Both fail the .99 requirement.

For the original narrow nonzero band of [637](637-clock-thermal-uncertainty.md) the right side's square root is at most √[132940×200/(√3 ℓ⁴)]. In units √(ρ⋆r)d b² its conservative bound is 1.053×10⁻⁸. An exploratory assertion below 10⁻¹⁰ for this upper estimate failed. No such cutoff was registered. This uncertainty test alone leaves that narrow band undecided.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-resolution.md). The spatially smoothed gradient criterion fails for Gaussian linear fields at the two specified resolutions. A subtraction of vacuum energy does not subtract the variance of a quadrature measurement. A detector with temporal averaging or a distinct classical coarse graining defines a different observable. The calculation neither proves physical instability nor quantizes the compact constraint or the metric. Requiring a usable clock at this resolution is stronger than requiring an acceptable mean cosmological stress. A GR scalar with the same state has the same limitation. No observational exclusion, predictive preference or explanatory saving follows.
