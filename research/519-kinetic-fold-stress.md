# 519 · A regular collisionless flow with a nonsmooth fourth density derivative

**LV2/P2.** [Question 14c37b6](../predictions/kinetic-fold-stress.md). The [moving frame](517-moving-momentum-cusp.md) is useful only while its central geodesics form a graph. Test whether crossing can leave a trace even after velocity integration. Compare [Mohayaee and Shandarin](https://arxiv.org/abs/astro-ph/0503163) on finite dispersion near caustics. Here the velocity distribution has finite width and a specific radial cusp. We ask about differentiability, not infinite density.

## An isolated fold with regular phase flow

Use Minkowski space with c=1, all lengths and times in the same fixed unit. Let the initial spacelike graph be t=f(ξ)=cos ξ/2, with ξ the longitudinal inertial position, homogeneous in both transverse directions. The bounded graph with |f′|≤1/2 is Cauchy. Let w=f′ be its normal velocity and launch collisionless particles of fixed mass m>0 with occupation F(q)=1/(exp(q/T)+1), q the normal-frame spatial momentum magnitude, T>0. At t₀=7/2 the normal geodesics are at

    X(ξ)=ξ+w(ξ)[t₀−f(ξ)],     X′=(2 cos ξ−1)(cos ξ−3)/4.

At ξ₀=π/3 there is a minimum x₀=π/3−13√3/16 with β=X″(ξ₀)/2=5√3/16. The maxima at −ξ₀ modulo 2π have distinct critical values, as do all other minima. At fixed x and longitudinal particle velocity v the past intersection solves x=ξ+v(t₀−f). Its derivative in ξ at fixed v is 1−vw≥1/2 for physical velocities. Thus phase flow remains regular even at the spatial fold.

## Exact transverse integration

Use inertial ρ=∫p⁰ F(q)d³p without spin or phase-volume factors. Write r for transverse momentum magnitude, γ_v=(1−v²)^(−1/2) and

    v=(x−ξ)/(t₀−f),      |v_ξ|=(1−vw)/(t₀−f),
    a=γ_w γ_v(v−w)=α(x,ξ)[x−X(ξ)],      α=γ_w γ_v/(t₀−f).

A longitudinal boost gives q²=m²a²+(1+a²)r². Since p⁰=γ_v√(m²+r²) and longitudinal momentum is v p⁰, integration in r converts the energy density exactly to

    ρ(x)=∫_{|v|<1} [2π γ_v⁴ |v_ξ|/(1+a²)²]
                      ∫_{m|a|}^∞ (m²+q²) q F(q) dq dξ.

Near |v|=1 the lower limit grows proportionally to γ_v and exponential decay controls all derivatives. Away from a=0 the integrand is smooth. Near simple zeros one can change variables from ξ to a with smooth Jacobian and a local smooth cutoff, so those branches also integrate smoothly.

## First nonsmooth term

F(q)=1/2−q/(4T)+O(q³) near zero. The lower-limit subtraction contributes a smooth quadratic and then **+m⁵|a|³/(12T)**. The exact small-a expansion consists of smooth even terms and |a|³ times a smooth function of a² by analyticity at zero. Thus the singular integrand has the form C(x,ξ)|x−X|³ with smooth coefficient and

    C₀ = 2π γ_w₀⁴ |v_ξ|₀ m⁵ α₀³/(12T),
    γ_w₀²=16/13,   |v_ξ|₀=1/4,    α₀=64/169.

Use a smooth local coordinate u with X=x₀+βu² and dξ/du=1 at zero, obtained by factoring the double root. Subtract the smooth continuation from x<x₀, replacing |x−X|³ by (X−x)³. For h=x−x₀>0 the remainder integrates twice (h−βu²)³ times the smooth weight on |u|<√(h/β). Rescale u=√(h/β)t. Only the even part of the weight contributes, smooth in h at zero. Since ∫₋₁¹(1−t²)³dt=32/35,

    ρ(x)=ρ_smooth(x)+(h₊)^(7/2) [64 C₀/(35√β)+O(h)].

The bracket has a smooth one-sided extension. The density is C³ and its fourth derivative diverges from above as a positive multiple of h^(−1/2). A smooth-in-energy thermal occupation F̃(√(m²+q²)) with exponential decay and correspondingly decaying derivatives gives a smooth integrand after the lower-limit substitution q²→y. It has no such term.

**Judgments.** Conditional proved-math supporting corollary. [Independent check](../reviews/2026-12-11-transfer/kinetic-fold-stress.md). The effect is a stress regularity obstruction for a supplied collisionless test distribution and geometry. Neither infinite density nor ill-defined particle trajectories occur. It applies equally on the same test spacetime in either theory. It supplies no observed likelihood, predictive preference or explanation of the volume law. No Einstein backreaction, probability of such a fold or breakdown of a finite-regularity Cauchy solution follows.
