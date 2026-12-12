# 588 · The finite-energy short-wave limit carries directional pressure

**LV2/P2.** [Registration bd5a3d2](../predictions/clock-shear-limit.md). Use [587](587-clock-shear-uniform.md)'s regular finite interval and fixed sufficiently small nonzero s, then let λ=2|k| grow along admissible torus modes. The effective appearance of null dust in high-frequency gravity is well established, for example [Touati](https://arxiv.org/abs/2206.12318). Here a closed ODE limit distinguishes two counterpropagating beams from an isotropic fluid in both dark theories.

## Integrated estimate

Let q=ξ̇, F=J−3q²=β̇²+W and D=β̇²−W. On the fixed interval β=O(1/λ) and all slow variables ξ,q,J and their first n derivatives are bounded independently of λ. The same holds for H by the constraint and the regular matter equations. The virial identity of 587 gives

    D=H(ββ̇)′+3Hββ̇+O(λ⁻²).

Thus for every weight w with uniformly bounded value and first n derivative, ∫₀ⁿ wD du=O(1/λ) uniformly in the upper endpoint by integration by parts. This includes w=1 and 1/H along the actual solutions. The exact equations become

    ξ′=q/H,       q′=−3q−F/(3H)+D/(3H),
    J′=−4J−6q²−2D.

Use the same positive Friedmann root 3H²=(ρ_m+ρ_d)/M²+J and the same dark state equations in n. Set D to zero **only in the integrated slow system**, keeping initial q=ξ=0, J=s². On the regular domain the slow right sides without D are Lipschitz. The integrated residual just bounded and Gronwall give uniform O(1/λ) convergence of ξ,q,J, H and the matter state. For existence of the limiting orbit, F′=(−4+2q/H)F in that system. Thus F stays positive and J≤s², giving the same continuation argument as 587. The spatial metrics converge uniformly since β tends to zero. The result gives no uniform convergence of β̇ or Riemann curvature.

## Which source reproduces the limit?

The limiting metric has transverse axes exp(n+ξ) and longitudinal axis exp(n−2ξ). Put energy density M²F in two equal counterpropagating null beams along the third axis. The net flux vanishes and the principal pressures are (0,0,M²F). Conservation gives F=s² exp(−4n+2ξ), equivalently inverse volume times inverse longitudinal length. The transverse shear is sourced by the transverse pressure minus the mean, giving q̇+3Hq=−F/3 exactly. The beams and 3q² supply the full J. This identifies the limiting geometry's Einstein source. There is no additional radiation contribution to add.

Compare equal initial density isotropic radiation in an initially isotropic geometry. It supplies J_iso=s²exp(−4n). Since q becomes strictly negative,

    J−J_iso=−6 exp(−4n) ∫₀ⁿ exp(4u) q(u)² du < 0.

For the compact law the homogeneous dark density is determined by volume alone, hence H² is strictly smaller in the beam limit at every positive n. Here “compact” refers to the winding law for the dark component, separate from ordinary dust. For the local scalar the dark orbit itself responds. Near launch q=−s²n/(3H_i)+O(n²), so J−J_iso=−2s⁴n³/(9H_i²)+O(n⁴). The smooth local matter state difference is O(n⁴) by its common initial data and the integral equation with this J difference. In both theories H²−H_iso² therefore begins at −2s⁴n³/(27H_i²). This compares the already taken limit to radiation. Taking time derivatives at launch before the high-frequency limit would retain the initial oscillation phase.

**Judgments.** Conditional proved-math supporting corollary. [Lukash](https://www.jetp.ras.ru/cgi-bin/dn/e_040_05_0792.pdf#page=3) already identifies the two streams. The point here is controlled convergence and the equal-energy comparison. For this directed wave family isotropic radiation captures the leading averaged expansion source in s² but misses the finite-energy response. This is a model of a coherent classical excitation, without a measured wave population or an effective-theory guarantee as λ grows. The direction and energy are independent inputs, and neither dark law earns a predictive or explanatory advantage from the common beam effect. [Independent review](../reviews/2026-12-12-transfer/clock-shear-limit.md)
