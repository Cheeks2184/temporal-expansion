# 664 · A uniform duration and sensitivity for the linear receiver

**LV2/P3.** [Protocol 7942f7d](../predictions/clock-receiver-duration.md). Use [573](573-clock-local-action.md)'s smooth torus and free references, [131](131-induced-volume.md)'s rolling branch and [661](661-clock-receiver-charge.md)'s exterior detector in the weak-probe limit. The goal is a bound uniform in pulse shape, without unspecified constants in a short-time expansion. Use proper time in launch Hubble units and densities in M²H₀², so H(0)=1. Write g=−p/ρ, h=1−g, W=ρh. Work before light contact and assume a regular background and differentiable response on 0≤t≤.01. The reference fields and rolling matter give

    0≤−H'/H²≤3,   (ln W)'=−3H(1−3g),   (ln g)'=−6hH.

The upper bound uses total p≤ρ as well as the null energy condition. In particular H≤1. A prime means proper-time derivative.

## Closing the response without a small enthalpy denominator

Use U≥0 and I_j of 573. Denote the mean variation of ln a at fixed proper time by y and set Y=y/H. The reference energy variation e including U satisfies (e+6Ey)'=−6H(e+6Ey)+6HU for unperturbed kinetic density E. The linearized Friedmann equation gives 6H²Y'=e+6Ey. Thus

    H Y' = ∫₀ᵗ (a(s)/a(t))⁶ H(s)/H(t) U(s) ds.

Let τ be the mean proper-time shift at fixed dark label φ and F=Y+τ. Then τ'=−3gHF by the mean lapse law. At fixed φ the multiplier varies by −6hHF in logarithm. In the exterior use fixed local proper time. Write u=δ ln a_e, s=δφ/φ', D=F+s. The actual logarithmic multiplier change there is −6hHD since (ln|K|)'=−6hH. Put j=(δρ+3Wu)/W with δρ the exterior dark density perturbation. Since Aφ'²=1−g and pρ=−K²/b²,

    s'=6gHD+g(j−3u)−3gHs,
    u'=(H'/H)u + Wj/(6H).

The second identity follows from the free exterior references and Friedmann equation. Define R=j−3u+3HD. Then D'=Y'+gR. The pressure perturbation is δp=gδρ−12phHD. Substituting in δρ'=−3Wu'−3H(δρ+δp) yields the triangular feedback pair

    j'=−12gH R,
    R'=3H Y'−(9gH−H'/H)R + L j,     L=−H'/H−W/(2H).

Here L is ordinary enthalpy divided by 2H, between zero and 3. All initial variations vanish. The equations have bounded coefficients even for a very small rolling fraction.

## Bounds

One has exp(−.06)I₀≤HY'≤exp(.03)I₀. For any endpoint t in the interval let B=sup over [0,t] of |R|. Then |j(s)|≤12sB and the damped R integral gives B≤3exp(.03)I₁(t)+18t²B. Using the same inequality for the absolute feedback contribution and damping at most 12 gives

    2.49 I₁(t) ≤ [3exp(−.18)−.0018×3.10] I₁(t) ≤ R(t) ≤ 3.10 I₁(t).

Integrating twice more, −u=H(t)∫₀ᵗ W(s)(−j(s))/(6H(s)²) ds. Relative to W(t)g(t)I₃(t) the integrand weights introduce at most exp(±.24) multiplicatively. Indeed H(t)/H(s), W(s)/W(t), g(r)/g(t) and H(r)/H(s) for r≤s≤t have log magnitudes ≤.03,.06,.06,.03 respectively. The remaining factor is the R coefficient divided by three because ∫∫I₁=I₃/6. Hence

    .65 Wg I₃ ≤ −u ≤ 1.32 Wg I₃.

Finally the exterior T shift at fixed proper time is δT/T'=−3∫₀ᵗ (a(t)/a(s))³u(s) ds. Thus u_T=u−HδT/T' at fixed T has the same sign, and the additional magnitude is at most .03 exp(.03+.12)×1.32 Wg I₃ using monotonicity of I₃. The volume Jacobian variation in logarithm is 6u_T. Restoring physical units,

    .65 ≤ δ ln(dVol₄/dT d³X) / [6ph I₃/M⁴] ≤ 1.37

whenever I₃>0. Both sides of the underlying signed comparison vanish before the source.

## Required relative sensitivity

The fractional variation of the weak central reading divided by its unforced nonzero weak coefficient is a positive-weight average of 6u_T over B. For a mean drive bounded by U_max, use I₃≤U_max t⁴/4 and gW≤ρ/4≤3M²H₀²/4. Its absolute logarithmic derivative is at most

    1.542 [U_max/(M²H₀²)] (H₀t)⁴.

For unit mean in those units at .01 this is below 1.543×10⁻⁸ per unit perturbation. A localized drive contributes only its spatial mean. The opposite input comparison has twice the linear coefficient times the small signed amplitude. This is a susceptibility, not a finite-amplitude sensitivity prediction.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-receiver-duration.md). The protocol’s null energy condition alone is insufficient for the upper expansion bound, which uses the specified matter content. The uniform classical signal bound supplies no quantum detector, pulse bandwidth, empirical exclusion or advantage in prediction or explanation. It requires the compact law, reference preparation and matched support. For a local control with common fixed coefficients the remote derivative is identically zero.
