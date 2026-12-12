# Independent review of note 580 at 056363a7ddcb58704a182101036aec8847366a3e

GPT-6.3 Astra, high effort. **LV2/P1 · Accept as conditional proved-math, supporting corollary.** I tried to falsify [580](../../research/580-clock-local-basin.md) by testing endpoint preparations, the least favorable signs on both faces, the Friedmann response and the conversion to density at small r. I find no violation of the [retrospective test at ca619c3](../../predictions/clock-local-basin.md). The uniform bound on |ln(H/H_b)| is at most 8.48×10⁻⁷ through today. P1 remains open.

## Domain qualification

At fixed n=ln a the reference and perturbed solutions must share the same spectator history. S(1) in scale-factor notation is S(0) in n. The quoted g today gives r=1/g−1≈.16943, inside the registered range. The launch rectangle is exactly b≤.04 with positive momentum conjugate to Y of [578](../../research/578-clock-local-asymptotic-data.md). Momentum conjugate to ψ would give a different rectangle.

The action of [576](../../research/576-clock-local-tracker.md) samples S at ψ even when ψ lies outside the physical time interval. The note explicitly assumes the slope bounds on the enlarged interval. Keep that qualification with the result. If only the physical interval is supplied, a sufficient extension is to continue ln S by its tangent at each end. This is C¹, enough for the homogeneous equations and the segment estimates. A smooth extension preserving the same closed slope bounds is not automatic. For example, a slope −(ln S)′=3−n near n=0 from the left would fall below 3 just to the right under any differentiable continuation of that slope. This issue does not affect smooth dust plus radiation or the theorem as stated. Arbitrary off-interval continuations are untested.

## Independent evolution check

Write t=r a⁶ and U=P/a³. On the orbit P_b=ρ⋆√r a⁶/(1+t), so (ln P_b)′=6g(n). The Y equation gives ψ′=U H_b(ψ)/(ρ√h H), while −V_Y/V=6√h H_b(ψ) gives P′=6a³√h H_b(ψ)V²/(ρH). Both normalized rates equal one on the orbit. At fixed n,

    d ln ρ = −6hG dy + (1−G) dw,     d ln H = (Ω/2) d ln ρ,
    dA = dw − (E+3g) dy − (1+Ω/2) d ln ρ,
    dB = −dw + (3g−E−12h) dy − (1+Ω/2) d ln ρ.

This reproduces all four partials, in particular B_y=3−E−15h+(6+3Ω)hG. With k=−S′/S evaluated at ψ, 2E=(kS+3hD)/(S+D). No derivative of k enters.

* Through a=.1, S/ρ⋆≥100 exp(−.12)>88 and h≤.4×10⁻⁶ exp(.24). Thus E≥1.5×88/89>1.48, E≤2, A_y≤−4.47 and |B_y|≤1.53. Integrating on the radial segment and taking the active sign gives upper bounds −1.97b and −.97b on the respective signed exponents. The weaker inward response is 1−exp(−d) for either face at magnitude d. After dividing by b the two inward rates exceed 1.89 and 2.28, including the factor 6g(n)/2.5 on the momentum face. The upper right derivative uses the larger signed rate at a tie, so both faces contract even at the launch corners. The zero state is invariant. Over ln(10⁵) the weaker rate 1.8 gives b≤4×10⁻¹¹ at the switch.
* From a=.1 to 1, b≤.001 implies h≤.4 exp(.006)/(1+.4 exp(.006))<.29. Then A_y≤−3+12h and 1−15h≤B_y≤3. The signed exponents are bounded above by 2.98b and .85b. For outward excursions either sign costs at most d exp(d) for the corresponding bound d. The growth coefficients are below 2.99 and 2.05. Even using 4 over ln 10 gives b≤4×10⁻⁷, excluding first exit. For each fixed r>0 the finite tube keeps P,V,h,H positive and the vector field regular. No extension to r=0 or to infinite time follows.

## Physical size and interpretation

Independently, the exact density ratio obeys

    (ρ/D(n))² = (1+t)/(1+t exp(6y))² + t exp(2w)/(1+t).

Thus small density error alone cannot select the two launch coordinates. Along the early segment h≤exp(.24)t and (U/V)²≤t exp(.2)(1+.4×10⁻⁶ exp(.24))²<1.23t. Integration of d ln ρ costs at most (6×1.28+2.5×1.23)tb<11tb for b>0. At launch |ρ−D|≤D[exp(.44r×10⁻³⁶)−1], below 1.77×10⁻³⁷ρ⋆ across the range. This bounds the image of the allowed rectangle. It is neither a necessary tuning threshold for all successful launches nor a sufficient test on density alone.

At fixed n, d ln H/d ln ρ=Ω/2≤1/2. The coarse early bound thus gives 8.8×10⁻⁸ for |ln(H/H_b)| and the late bound gives (6×.29+2.5)×4×10⁻⁷/2=8.48×10⁻⁷. The sub-10⁻⁶ claim applies to expansion. The late log-density estimate itself is 1.696×10⁻⁶.

## Prior art and decisions

[Padmanabhan](https://arxiv.org/abs/hep-th/0204150v1) reconstructs tachyon potentials from an expansion history. [Gorini et al., §§2–3](https://arxiv.org/pdf/astro-ph/0504576) study stability of matched fluid trajectories and a larger set of scalar Chaplygin preparations. [Abramo and Finelli](https://arxiv.org/abs/astro-ph/0307208v1) study inverse-power tachyon dynamics including an ordinary fluid. I found no identical finite two-coordinate uniform expansion bound for this spectator-dependent reconstruction in these sources. Record it as a useful application of comparison estimates, without a general priority or attractor claim.

**Empirical viability.** The classical local scalar tracks its supplied background within the registered .001 tolerance for these homogeneous preparations. This tests internal sensitivity only. Early effective theory control, perturbations and absolute agreement with data remain open.

**Predictive superiority.** Equal-input GR with the reconstructed scalar gives exactly the same bound. No held-out observation or preference over flat ΛCDM follows. The compact winding theory has different homogeneous dynamics.

**Explanatory superiority.** Unsupported. Both local descriptions use the expanding flat Einstein constraint, the same minimally coupled spectator state and the same zero offset. They supply one rolling degree of freedom, the reconstructed coupling containing S, the dark density and transition relative to the chosen scale convention, and a restricted field and momentum preparation. GR with those inputs reproduces the contraction directly. No law selects that preparation, the spectator match or either dark scale here. Flat ΛCDM has a vacuum density and needs no such rolling state.
