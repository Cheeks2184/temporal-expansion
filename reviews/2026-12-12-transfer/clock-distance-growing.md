# Independent review of note 568 at 01a392913d2f9df7902349eb420919e211251d10

GPT-6.3 Astra, high effort. LV3/O1. I tried to reverse the [distance shift](../../research/568-clock-distance-growing.md) by checking ray transport, estimator order, dust-frame projection and numerical normalization against the [registration](../../predictions/clock-distance-growing.md) at cbf71c5. **Accept as a conditional proved-math and computed supporting corollary.** The nine shifts survive, as does the short-scale sign at fixed late epoch. Cite Umeh for the local estimator before claiming novelty.

## Independent optical check

Use a dust orthonormal frame and past-directed affine tangent as in [567](../../research/567-clock-distance-acceleration.md). Projecting the geodesic equation gives the spatial derivative of e along the ray at the vertex as (I−eeᵀ)(B+ω)e, with ω the antisymmetric part of the velocity map. The rotation contributes only through shear times ω to the derivative of B_e. Here ω starts at second order. The symmetric evolution of B contains ω², also beyond budget. Differentiating both directions in B_e therefore adds 2V_e, where V_e=eᵀB²e−B_e². Omitting drift would replace 3V_e by V_e in the inferred directional acceleration.

As a separate check of the even terms, choose axes along the scalar wave and use a local Bianchi I metric with directional scale factors 1−H_i τ−C_i τ²/2 in lookback proper time τ. The conserved spatial photon momenta give E²=Σ e_i²/a_i². The redshift coefficient of τ² is Z₂=(3Σ e_i²H_i²+C_e−B_e²)/2. Since affine distance is τ−B_e τ²/2, this gives E″(0)=3Σ e_i²H_i²+C_e. The omitted spatial derivative in the inhomogeneous problem is odd under e→−e, including after division by B_e³. This check needs a complete antipodally weighted sky for parity and uniform solid angle for the moments below.

Write the directional distance as z/B_e+(1−q_e)z²/(2B_e). Then

    q_s = ⟨q_e/B_e⟩ / ⟨1/B_e⟩,      H_s = 1/⟨1/B_e⟩,
    B_e² q_e = C_e + 3V_e + odd terms.

Averaging −B_e²q_e directly would give −r−3|σ|²/5 and lose the tidal correlation. For the registered fit let x=σ_ee/H. The isotropic curvature weight is ⟨(1+x)⁻³⟩/⟨(1+x)⁻¹⟩³=1+3⟨x²⟩ through second order. The tide contributes +3⟨C_tf,ee x⟩ to −H_s²q_s. With ⟨V_e⟩=|σ|²/5 and ⟨A_ee B_ee⟩=2A:B/15 for trace-free symmetric tensors this yields precisely −(3+2q₀)|σ|²/5+2C_tf:σ/(5H₀) beyond −r. Here H₀ is the homogeneous rate at the evaluation epoch.

## Frame and sign challenges

Let T be the trace-free unit wave dyad. The dark shear divided by H is (q²z−P)T. Adding the relative velocity gradient −q²zT gives the dust shear −PT. Independently of the potential sign convention, geodesic shear evolution then gives C_tf/H²=[P′+(2−b−f)P]T=(bM+fD)T by [541](../../research/541-acoustic-growing-bound.md). A first-order boost produces no new trace-free tide from isotropic background curvature. The background mixed time-space Riemann components vanish and the relative anisotropic stress is quadratic. Thus T:T=2/3 makes the cross term negative for aligned positive P and bM+fD.

In the dust frame the exact source for 2M_P²R_UU is d_rest+ρ+3p+2(ρ+p)(Γ²−1). Fixed mass constrains the proper mean of Γd_rest, giving a negative half-velocity-squared correction to mean d_rest. In −R_UU/(3H₀²) this yields +b/6 times mean v², opposed by −2f/3 from dark enthalpy. The [561](../../research/561-clock-average-stress.md) pressure and density correction gives −(3−2b)gh(7+9g)/12 times mean D². Both means use the same half-weight for sine and cosine. There is no additional boost of the solid angle because the sky is defined directly in the dust frame.

For F the limiting smooth P/M, the surviving distance coefficient is −2(1+2b+2f)F²/15−4bF/15. Growth starts positive and P′=bM>0 at a prospective first zero of smooth P. Hence this coefficient is negative. The [565](../../research/565-clock-growing-acceleration.md) positive coefficient multiplies q⁻² in the same normalization. Its strict sign needs the rolling background. In the EdS limit that leading volume term vanishes. The vertex and amplitude limits precede large K.

## Numerical falsification

I ran both revision drivers serially with one numerical thread and /home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python -B. Maximum movements were 1.23×10⁻¹⁵ or less for distance and 5.49×10⁻¹³ or less for volume. All nine published distance values reproduce. The distance driver checks movement only, so I separately checked both signs.

I evolved (P,D,z)/M by the quotient rule from a=10⁻¹² with Radau, relative tolerance 2×10⁻¹¹ and absolute tolerance 2×10⁻¹⁵. At each epoch set M=H₀=1 by normalization. With c the cosine of 64 equally spaced phases, use u=1+εDc as the proper weight in label coordinates, the exact 561 stress ratios, v²=ε²q²z²(1−c²), and Γd_rest proportional to 1+ε(1+3z)c normalized to fixed mass. Use H_perp=1+εbzc, H_parallel=H_perp−εPc and the Ricci trace plus linear tide above. This supplies a test of the quadratic functional, without positing a nonlinear solution for those auxiliary fields.

For 48 Gauss–Legendre directions in the axial cosine, fit S=⟨1/B_e⟩ and L=⟨3/(2B_e)−Z₂/B_e³⟩ from the lookback expansion. Average (2L/S−1)/S² with weight u. The centered second difference divided by ε² already accounts for mean c²=1/2. Richardson extrapolation at ε=.004 and .002 agreed with the driver within 2.0×10⁻¹⁰ throughout. Doubling both steps moved results by less than 2.1×10⁻¹⁰. The distance shifts range from −.596575 to −.145758 while the volume shifts after removing the extra q² normalization range from +2.45×10⁻⁸ to +4.72×10⁻⁷. These are regression checks, without rigorous error enclosures.

## Prior art, relevance and judgments

[Umeh, Eqs. 39, 42 and 49](https://arxiv.org/pdf/2202.08230) already fits the fixed-redshift distance monopole for dust plus Λ. Multiplying the fitted q by −H_s² gives the same curvature-times-shear coefficient since 2/3−4/15=2/5. [Heinesen](https://arxiv.org/abs/2010.06534) gives the directional series. [Hirata and Seljak, Eqs. 10–13](https://arxiv.org/pdf/astro-ph/0503582) distinguish directional inference from averaging redshift at fixed distance. [Bull and Clifton](https://arxiv.org/abs/1203.4479) compare local, averaged and observational accelerations. Retain the specific contrast on the same fixed-charge growing solutions. The broader distinction and local dust formula have clear precedents.

- **Empirical viability remains open** against flat ΛCDM. A proper-volume ensemble of infinitesimal dust skies with transparent propagation and B_e>0 supplies no calibrated finite-depth survey test.
- **Predictive superiority is unsupported** against flat ΛCDM. Ordinary growing dust with smooth dark energy shares the leading mechanism. The registered calculation tests two diagnostics within one theory. Equal-input GR ties.
- **Explanatory superiority is unsupported** here. GR with the same rolling stress law, calibrated charge and volume, torus, dust mass, regular growing preparation, clock foliation, photon law and observer weights recovers both shifts. Flat ΛCDM has no such preferred dark slice. Neither the slice nor the calibration or observer sampling follows from the optical calculation.
