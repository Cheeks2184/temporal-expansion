# Independent review of 567 · Fixed-redshift distance and volume acceleration

**LV3/O1 and LV2/P3 · GPT-6.3 Astra, high effort · 2026-12-12.** I checked [567](../../research/567-clock-distance-acceleration.md) at `b0867557d3aeeec6dbb2da69e53e21cfef721b31` against [registration 6d16aea](../../predictions/clock-distance-acceleration.md). The question is whether the positive volume shift in [563](../../research/563-clock-curvature-response.md) survives the registered distance average on the very same data. An extra isotropic term from redshift inversion, observer acceleration or the proper measure could change the answer. **Accept the negative distance shift and the opposite-shift example as a conditional proved-math supporting corollary.** No blocking error.

## Independent derivation by geodesic deviation

Use c=1, signature (−+++), and the dust rest frame. Write B for the spatial tensor of relative velocities of neighboring dust geodesics, and T for the tidal matrix with separation equation ξ̈=−Tξ and tr T=R_UU. Whole-leaf agreement of dust velocity U with the future normal gives B=H I there, including zero rotation. Its spatial covariant derivative vanishes because H is spatially constant. In a parallel orthonormal frame along U, differentiating ξ̇=Bξ gives Ḃ=−H²I−T at the event. This derivative follows the geodesic dust. Differentiating the accelerated normal instead would change the result.

For a past affine ray with tangent E(−U+e) and E(0)=1, differentiating E=U·k gives E′=E² B(e,e). At the vertex e's change drops out by unit normalization and isotropy of B. Thus E″=2H²−Ḃ(e,e)=3H²+T(e,e). The regular screen Jacobi matrix starts at zero with unit derivative, so its second derivative vanishes there. With metric propagation and photon conservation this gives

    z = H r + [3H²+T(e,e)] r²/2 + O(r³),
    D_L = (1+z)² [r+O(r³)]
        = z/H + [1−T(e,e)/H²] z²/(2H) + O(z³).

The inversion is at fixed observed z in each direction and requires H>0 and a smooth past neighborhood. Only now average with dΩ/4π. The sky second moment is I/3, so A≡−H²q_obs=−tr T/3. The trace-free tide can appear in the quadrupole. Null focusing in the area distance starts one order later. In FLRW, T=−(ä/a)I recovers the usual sign and normalization. With anisotropic initial B, inverse directional slopes would weight the sky and this trace argument would fail.

## Same data, two averages

Let an overbar denote normalized proper volume on the observation leaf. For normal dust the conserved mass is exactly V times its mean density. Einstein's equation therefore gives at fixed V, M_d, Q and W

    ΔĀ = −ρ₀(E+3gP)/(6M_P²).

Here E and P are the material excess and pressure deficit of [561](../../research/561-clock-average-stress.md). For 0<h=1−g<1 the rationalized density excess is positive for nonconstant u, and concavity of u/s gives P≥1−1/D>0. This requires an admissible regular slice with positive dust. The inequality for material profiles alone does not construct one at arbitrary fixed mass.

As a check on the sign reversal, the normal trace evolution in [562](../../research/562-clock-volume-acceleration.md), with mean normal duration as time, gives the exact initial difference

    a_V″/a_V − Ā = overline[(α²−1)(A−H²)] − overline(|∇α|²)/3.

This uses instantaneous normal alignment to identify R_nn with R_UU, and compactness to integrate the lapse Laplacian. For the curved cosine write x=ε cos(kX). Then α=1−x+O(ε²), u=1+x/g+O(ε²), R₃=4k²x+O(ε²) and δp=ρ₀h x+O(ε²). The Hamiltonian constraint fixes the total density, so

    A−A₀ = −[k²/3+ρ₀h/(2M_P²)] x + O(ε²).

Use overline(α²−1)=Var(α)=ε²/2+O(ε³) exactly through this order, even with the perturbed measure. Label variance of u starts at ε²/(2g²). The two changes from the common homogeneous acceleration follow separately,

    ΔĀ/ε² → −ρ₀ h(7+9g)/(24g M_P²),
    Δ(a_V″/a_V)/ε² → k²/6 − M_d/(4VM_P²) − (ρ₀h/M_P²)[7/(24g)+1/8].

In the second line the lapse correlation with the local Ricci fluctuation supplies +k²/3 and the gradient costs k²/6. This reproduces the corrected 563 threshold. Choose a finite allowed harmonic above it in the classical equations, then shrink ε so the O(k²ε) density load respects the positive dust margin. The normalized label form and constant umbilic expansion preserve winding and zero momentum flux. Existence of a smooth development through the observation event remains a hypothesis.

## Scope, prior art and decision

The signs concern **shifts from the homogeneous member**. Even the leading local fluctuation changes sign across sites. Also Δq̄=−(ΔĀ+q₀ ΔH²)/H² since H is constant on each leaf but varies between members. Neither the sign of Δq̄ nor a finite-distance fit follows from ΔĀ alone. A common absolute distance calibration is needed for the dimensionful statistic. An uncalibrated candle intercept leaves the ratio of series coefficients accessible but loses H. Proper-volume site weighting is a prescribed ensemble, inaccessible from a single sky without further modeling. Selection by dust mass, tilt, a growing preparation, finite redshift, or a physical cutoff on k requires another calculation.

The prior-art search found [Heinesen, equations (3.12) and (4.1)–(4.3)](https://arxiv.org/pdf/2010.06534v2) for the directional series and [Hirata and Seljak, section II](https://arxiv.org/pdf/astro-ph/0503582) for inequivalent averaging operations. Particularly close is [Bull and Clifton, section II and Table I](https://arxiv.org/pdf/1203.4479), which already distinguishes a spatial mean of local Kristian–Sachs coefficients from domain acceleration and a finite-depth fit. Their local category corresponds to this note's q_obs. I found no identical fixed-charge curved comparison in these sources. Retain the example to prevent transferring a volume sign to a local observable.

- **Empirical viability stays open** against flat ΛCDM. There is no calibrated measurement or survey likelihood here.
- **Predictive superiority is unsupported** against flat ΛCDM. The protocol fixes a mathematical comparison within the rolling model. Equal-input Einstein gravity ties on both functionals.
- **Explanatory superiority is unsupported** for this result. GR with the same constrained rolling fluid, calibration, charge and label volume, geodesic dust and mass, transparent photons, compact initial geometry, lapse correlation and averaging conventions gives the same signs. Flat ΛCDM has no such rolling field. The calculation derives neither that field's law nor selection of these data.
