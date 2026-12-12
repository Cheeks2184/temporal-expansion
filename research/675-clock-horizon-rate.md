# 675 · What changes on the marginal sphere at launch?

**LV2/P3.** [Registration f26b0bb](../predictions/clock-horizon-rate.md). Assume a smooth development of [674](674-clock-trapped-data.md) on the regular branch. Only an initially spherical neighborhood is needed. For each actual smooth K(φ), local uniqueness for the prescribed scalar with the same dust gives spherical symmetry locally by rotating the data. No global rotation of the torus is assumed. Use [spherical trapping horizon mechanics](https://arxiv.org/abs/1601.05109) with m=R(1−∇R·∇R)/2 and M²=(8πG)⁻¹.

## A clock-normalized flux law

At launch there is no flux in the normal frame. Let n be its time direction, e the outward unit radial direction, U=nR and Γ=eR. Denote total local normal energy and radial pressure by ρ,p. The spherical Einstein equations give

    n m=−R²p U/(2M²),       e m=R²ρ Γ/(2M²).

For example differentiate m and use the two-dimensional orbit-space Einstein tensor
G_ab=−2∇_a∇_b R/R+g_ab[2□₂R/R−2m/R³].
The derivative of m is R²/(2M²) times (T_a^b−δ_a^b T_c^c)∂_bR with the trace over that two-space. Tilt generated later need not vanish.

On the marginal sphere U=−Γ. Put F=R−2m and D=R²/M². Then eF=Γ(1−Dρ)>0 for small enough r_s because the shell densities there stay bounded. The outgoing expansion has the sign of F nearby since F=R(Γ−U)(Γ+U). The ingoing derivative (n−e)F=−Γ[2+D(p−ρ)] is strictly negative. This is a future outer marginal sphere. The implicit tube has radial tangent n+Ve with

    V=−nF/eF=(1+Dp)/(1−Dρ)>1,     (n+Ve)R=Γ D(ρ+p)/(1−Dρ).

Hence it is spacelike at launch. This is motion of a locus, not a matter velocity. The area derivative is 8πR times the radius derivative in the same parameter.

Normalize the increment of φ by dt∞=dφ/μ, where μ=1/N_bg is the launch rate outside the insertion, not an asymptotic Killing time of the whole universe. Then dR/dt∞ is the last expression multiplied by μN. On the annulus μN=Γ_test, and at the marginal sphere Γ=Γ_test+O((Hr_s)²). There c_s²=g⁴+O((Hr_s)²) and Γ_test²=(1−g)/(1−g⁴)+O((Hr_s)²). Therefore the dark enthalpy contribution to the derivative of the sphere mass R/(2G) is

    4πR² μN Γ (ρ_d+p_d)/(1−Dρ)
      = 4π r_s² (−K/b)(1−g)/g² [1+O((Hr_s)²)].

This agrees with [673](673-clock-horizon-flow.md)'s open-flow flux. Add the dust contribution 4πR² μN Γ ρ_b/(1−Dρ) on the same geometry. The split is linear in the numerator only. It does not describe subtraction between different solutions. All errors refer to fixed g in (0,1), fixed background and shrinking r_s.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-horizon-rate.md). No K derivative enters the instantaneous law. A local scalar supplied with the same initial stress, clock and geometry ties, without needing to imitate later global feedback. Positive absorption is compatible with a changing horizon and rules out freezing the metric exactly. The calculation gives no integrated accretion history, event horizon, empirical validation or explanatory saving.
