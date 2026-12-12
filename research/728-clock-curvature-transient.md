# 728 · Which radiation mode does the curvature reset excite?

**LV2/P1 and P2.** [Protocol 0c3aaf1](../predictions/clock-curvature-transient.md). Take the derivative in the scalar seed of [725](725-clock-curvature-constraint.md) at zero clock noise, in the linear perfect-radiation test-material limit of [450](450-collisionless-clock-margin.md). Keep the enthalpy-normalized perturbations before sending the dark abundance and rolling speed to zero. Use x=kη, u=x at launch, primes d/d ln x, and the sign in which the spatial conformal perturbation is +2ζ. Set ζ=1 by linearity. Compare the regular radiation branch with that same initial long-wave curvature. See [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) for the synchronous transformation and [Weinberg](https://arxiv.org/abs/astro-ph/0302326) on adiabatic modes.

## The launch is not the regular solution

The scalar spatial gauge term in γ has vanishing time derivative at launch since L=0. The shift vanishes, so the time displacement to longitudinal gauge is initially zero even though its derivative need not vanish. Thus Φ(u)=−1 and w(u)=0 for radiation velocity w=ℋθᵣ/k². Radiation has no anisotropic stress. The two constraints are

    Φ′+Φ=2w,    δᵣ=−4w−(2/3)x²Φ.

The resulting δᵣ(u)=2u²/3 agrees with 725's e★. With B=Y=J=1 and zero tilt the dark velocity v and rest contrast I vanish at launch. In contrast the regular Φ tends to −2/3 and w to −1/3, since Φ+w=−1 at the regular origin. The potential and radiation velocity therefore miss any uniform 10⁻⁸ error target including launch. This discrepancy exists in ordinary GR with ideal radiation alone.

## Decaying solution and surviving normalization

Put y=x/√3 and h=u/√3. The radiation equation Φ″+3Φ′+y²Φ=0 has basis

    F(y)=3(sin y−y cos y)/y³,    G(y)=(cos y+y sin y)/y³.

The Wronskian in log time is −3/y³. Solving the two launch equations gives

    Φ=A F+B_d G,   A=−(2/3)[cos h+h sin h−h² cos h/2],
    B_d=−h³(F(h)+F′(h))/3.

Here and below F′ denotes its log derivative. The bracket in A starts at one with ordinary derivative h² sin h/2. Thus the permanent fractional amplitude error is at most h⁴/8. In particular order u² cancels when the velocity and density constraints are both used. The regular solution is −2F/3.

For y≤1/√3, F=3∫₀¹ r² sinc(yr) dr has |F|≤1 and |F+F′|≤1 by differentiation. Also y³|G|≤1+y² and y³|G+G′|≤2+3y². Hence for differences from the regular solution

    |ΔΦ|, |Δw| ≤ 2(u/x)³,         u≤x≤1.

In this inequality the permanent term is covered since h⁴/8≤u³/72. At launch |F(h)−1|≤h²/10 by the integral and (F+F′)(h)≥1−3h²/10. Both initial errors exceed .33.

## Dark response without a resonant estimate

Use V=v−w and I=d+3v, with d the normalized Newtonian dark density perturbation. From 450 and w′=−2w+Φ−x²Φ/6,

    V′=−2V+I+x²Φ/6,
    I′=−9I−(6+x²)V−x²w.

Subtracting the radiation velocity removes the undifferentiated decaying metric forcing. The regular V,I at u have magnitudes below u² each by [443](443-adiabatic-clock-margin.md)'s limiting estimates and the integral for F+F′. For Z=u³/x use the moving barriers

    |ΔV|≤8Z,    |ΔI|≤7.5Z.

They hold initially. On their respective boundaries the outward derivatives in units of Z are at most −16+7.5+2/6 and −67.5+56+2, strictly below −8 and −7.5. This works for complex amplitudes by taking real projections on the direction of the error.

At x=10000u the potential and radiation velocity errors are at most 2·10⁻¹² per unit seed, and both dark errors at most 3.92·10⁻¹⁴. The bounds decrease through x=1. All four endpoint requirements pass. The horizon statement extrapolates the same ideal linear system only. It does not extend the nonlinear time interval of 726.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-curvature-transient.md). The fourth-power normalization error uses the same primordial seed, without rematching a finite-time potential. The finite reset produces a substantial launch transient but a very small late transfer error in this one direction. The independent clock fluctuations, nonlinear mixed terms, collisionless stress and real plasma are outside the comparison. GR with the same initial geometry has the identical radiation transient and with the same test scalar has the identical dark response. No observational, predictive or explanatory advantage follows.
