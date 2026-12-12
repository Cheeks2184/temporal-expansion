# 577 · Future regularity and surviving density memory beyond linear order

**LV2/P3.** [Registration a242054](../predictions/clock-local-global.md). Keep the local replacement of [576](576-clock-local-tracker.md), dust m>0, radiation R≥0, zero vacuum, flat expansion. The dust limit for steep inverse powers has [prior art](https://arxiv.org/abs/astro-ph/0307208). Here the potential approaches that form and the target is the normalization as well as the limiting equation of state. This is a classical homogeneous result. It cannot authorize a future extrapolation of the derivative expansion.

## Monotone branch

Let Y be the field of 576 with origin at ψ=−∞. The defining integral converges there since dY/dψ=√h/H_b tends to zero exponentially. The potential V(Y)=ρ⋆g(ψ(Y)) is smooth, positive and strictly decreasing on Y>0. Put C_b=ρ⋆/√r, H_c=√[(m+C_b)/(3M²)]. At large ψ,

    Y ∼ 2 exp(3ψ/2)/(3H_c),      V ∼ V₄ Y⁻⁴,
    V₄ = (ρ⋆/r)[2/(3H_c)]⁴,     λ=−V_Y/V=6√h H_b ∼ 4/Y.

Set v=dY/dt with proper time t, G=1−v², ρ=V/√G and C=a³ρ. For any finite initial a,Y>0 and 0<v<1 the homogeneous equations are

    dv/dt = G(λ−3Hv),       d ln ρ/dt=−3Hv²,
    d ln C/d ln a = 3G,      3M²H²=m/a³+R/a⁴+ρ.

The vector field points toward positive v at zero. The rapidity arctanh v has bounded derivative on each finite interval since Y is increasing at speed below one, ρ is nonincreasing and H≤H_initial. This excludes finite-time escape or a vanishing radicand. The dust term makes a unbounded with time. If Y were bounded, λ would have a positive lower bound on the traversed compact range. The velocity would then enter and stay above a sufficiently small positive constant by the rapidity equation. Thus Y tends to infinity.

## Exact dust asymptotics

The ratio H²/ρ=(1+m/C+R/(aC))/(3M²) is bounded above by its initial value. For each fixed 0<v_*<1, when v≤v_* we have ρ≤V/√(1−v_*²) and hence H=O(Y⁻²). At sufficiently large Y in this region the rapidity derivative is at least 2/Y. Since Y grows at most linearly this forces an upward crossing if needed and forbids subsequent downward crossing. Therefore v→1 and Y/t→1.

Differentiate the Friedmann equation. The radiation fraction vanishes by m>0, and the total pressure divided by total density tends to zero. Hence d(1/H)/dt→3/2, Ht→2/3. The bounded H²/ρ gives ρ bounded below by a positive multiple of t⁻². It follows that G=(V/ρ)²=O(t⁻⁴). The integral of 3HG converges, so C rises to a finite C_∞>C_initial. Moreover

    a³/t² → 3(m+C_∞)/(4M²),      t⁴G → [3V₄(m+C_∞)/(4M²C_∞)]²,
    exp(3(ψ−ln a)) → (m+C_b)/(m+C_∞).

The last identity follows from the asymptote for Y. These formulas reproduce G∼1/(ra⁶) on the matched orbit. The total pressure law tends to dust for every such state, while H²/H_b(ln a)² tends to (m+C_∞)/(m+C_b). Compare at equal ordinary density, since an arbitrary shift in the normalization of a would hide this distinction.

At any finite launch choose Y at the matched value and take v sufficiently near one to give C_initial>C_b. The limiting density normalization then exceeds C_b, with an unbounded range across regular data. Even an arbitrarily small neighborhood at a sufficiently late *variable* launch admits a miss because the matched C approaches C_b and the necessary fractional density change tends to zero. This last argument alone gives no uniform lower derivative at an earlier fixed launch. Very large densities or very small G may leave the effective domain already at launch.

**Judgments.** Conditional proved-math supporting corollary. The [independent basin review](../reviews/2026-12-12-transfer/clock-local-global.md) confirms both asymptotes. Classical homogeneous regularity does not imply stability of spatial gradients, uniform hyperbolicity at infinity, or attraction to the calibrated dust abundance. The same supplied matter constants and orbit choice as in 576 remain. There is no observational score, withheld prediction or demonstrated explanation of the normalization.
