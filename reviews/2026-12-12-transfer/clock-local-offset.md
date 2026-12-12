# Independent review of 589 · Displaced local origin

**LV2/P1 · Accept as conditional proved-math, supporting corollary.** GPT-6.3 Astra at high effort. I examined [589](../../research/589-clock-local-offset.md) at `0e7645cac2e40ff36358eacb557eab6feb560e2c` against the [registration at 4e9c583](../../predictions/clock-local-offset.md). I tried to force a singularity before a=d, exit on either sign of the logarithmic box, or a failure of the expansion tolerance. None occurs for the registered classical homogeneous family. The result is worth retaining because it removes exact contact with the lower field endpoint as a requirement for this background precision. It leaves P1 open.

## Initial branch and powers

Use proper time τ, t=exp ψ and v=dY/dτ. In the flat expanding [local theory](../../research/576-clock-local-tracker.md), P=a³ρv is conjugate to Y, ρ²=V²+P²/a⁶, and dP/dτ=−a³V_Y V/ρ. Since dY/dψ=√h/H_b and h=rt⁶g, one gets

    Y_t = √r t²√g/H_b,        −V_Y/V = 6√r t³√g H_b,
    Y_a = P/(a⁴ρH),           P_a = 6a²√r t³√g H_b V²/(ρH).

The conversion to a divides both proper-time derivatives by aH. The positive endpoint in [579](../../research/579-clock-local-origin.md) lies in a smooth field chart. Bounded scalar energy forces P(0)=0. Even before using ρ≤ρ⋆, V/ρ≤1 and H≥Hᵣ/a² give P_a=O(a⁴) near this fixed d. Hence P/a³→0 and ρ→V(d). This puts every such solution in the local contraction neighborhood of 579. The positive force gives P>0 for a>0, and conservation gives ρ≤V(d)≤ρ⋆. More precisely, with F₀=−V_Y(Y_b(d))>0,

    P ∼ F₀ a⁵/(5Hᵣ),    v ∼ F₀ a²/(5HᵣV(d)),    Y−Y_b(d) ∼ F₀ a⁴/(20Hᵣ²V(d)).

Thus the velocity statement concerns dY/dτ. On the matched branch v_b∼√r a³. The ratio v/v_b diverges into the past even though the expansion rates agree asymptotically.

## First interval and continuation

Put T=t²H_b(t)/Hᵣ and A=a²H/Hᵣ. Each square is 1+(m/R)u+u⁴ρ_dark/R with its own argument u and density. Since ρ⋆/R≤50000 and u≤4×10⁻⁸ on the bootstrap, both factors lie in [1,1.0001]. Retaining the weaker 1.001 and writing f=ρ/ρ⋆ gives

    Y_t/(Lt⁴) = √g/T,          P_a/(C d a⁴) = 6(t/d)(T/A)g^(5/2)/f.

For .99999<g≤f≤1 these imply a lower field factor >.99899, a force factor ≥6(.99999)^(5/2)/1.001>5.99 and an upper force factor ≤12(1.001)=12.012. The powers a⁴ and t⁴ and both rounded envelopes in 589 hold. Integrating its force bounds gives 1.196 and 2.404. Then Y_a/(Ld a³)≤2.404/.99999<2.41. Thus

    t/d ≤ [1+5(2.41)(a/d)⁴/(4×.998)]^(1/5) < 1.321    for a≤d.

There can be no first contact with 2d. At any proposed positive terminal scale ≤d, t stays in [d,1.33d], Y_t is bounded away from zero for fixed parameters, P is bounded and the radicand (V/ρ)² exceeds .99999². Ordinary continuation applies away from a=0. At a=d, 1≤t/d<1.33 and 1.196≤P/P_b≤2.404/.99999 since P_b=C a⁶g(a). The absolute logs are below .286 and .878 respectively, giving b<.352. The positivity and rapidity argument of [577](../../research/577-clock-local-global.md) also applies from any regular positive scale.

## Entry and expansion

For b≤.36 up to launch, t≤exp(.36)10⁻⁶<1.44×10⁻⁶ on the whole radial log segment. Hence h<3.57×10⁻³⁶. At that field label S/ρ⋆≥.1/t³ and 2E=(3m/t³+4R/t⁴+3hD)/(S+D), so 1.48<E≤2. These estimates use the supplied dust and radiation on the enlarged field interval.

For the exponents A,B of [580](../../research/580-clock-local-basin.md) write y=ln(t/a), w=ln(P/P_b), G=V²/ρ² and Ω=ρ/(ρ+S(a)). At fixed scale,

    d ln ρ = −6hG dy + (1−G)dw,
    dA = −(E+3g)dy + dw − (1+Ω/2)d ln ρ,
    dB = (3g−E−12h)dy − dw − (1+Ω/2)d ln ρ.

This retains the Friedmann response. It gives A_y≤−4.47, |A_w|≤1, |B_y|≤1.53 and B_w≤−1. Integrating from the matched point gives signed exponents ≤−1.97b and ≤−.97b on the respective faces. The weaker inward change for either sign is 1−exp(−|exponent|). At b=.36 the two lower rates in 589 are .50796… and .70739…. Their ratios to b are minimized there by concavity. Both active derivatives therefore satisfy the bound at ties, and the zero state is invariant. D⁺b≤−b in ln a yields b≤.36d/a, hence ≤.0072 at launch. The tube is regular for each fixed r>0.

I also checked the handoff to 580. Inside .04 the early contraction coefficients exceed 1.89 and 2.28, so b(.1)≤4×10⁻¹¹. Inside .001 the later growth coefficients are below 2.99 and 2.05, so using 4 gives b≤4×10⁻⁷ through today. With common spectators |ln(H/H_b)|≤|ln(ρ/D)|/2. The early density estimate follows from 6×1.28+2.5×1.23<11 and gives a log H bound of 8.8×10⁻⁸. The later one gives (6×.29+2.5)×4×10⁻⁷/2=8.48×10⁻⁷. Before launch both dark densities are in [.99999ρ⋆,ρ⋆], giving at worst −ln(.99999)/2<5.001×10⁻⁶. All pass .001.

## Physical limits, prior art and judgments

The field stays above Y_b(d)>0 for each model. This has no uniform canonical clearance as r→0. In the [canonical coordinate of 165](../../research/165-restricted-early-interactions.md), dq=√V dY gives q_t=√(ρ⋆r)t⁴g/(HᵣT). Thus q(d)−q(0)≤√(ρ⋆r)d⁵/(5Hᵣ). At fixed positive parameters the matched radiation limit has V−ρ⋆ proportional at leading order to −[q−q(0)]^(6/5), with fourth derivative asymptotic to −216Hᵣ⁴/(ρ⋆r t¹⁴). Displacement keeps the background away from this singularity. Finiteness alone gives no small-interaction estimate, fluctuation support or controlled past curvature. The compact model's separate causal obstruction is unaffected.

[Shiu and Wasserman, §II B](https://arxiv.org/pdf/hep-th/0205003v5) address initial abundance sensitivity for tachyon matter. [Ali, Sami and Sen, §§I–II](https://arxiv.org/pdf/0904.1070v2) discuss early Hubble damping and thawing tachyon evolution. [Gorini et al.](https://arxiv.org/pdf/astro-ph/0504576v2) examine stability of reconstructed fluid histories and early entry for scalar Chaplygin data, including measure dependence. I found no equivalent uniform two-coordinate entry bound for this reconstructed potential in these sources. The comparison technique and thawing mechanism are familiar.

**Empirical viability.** The displaced branch passes the registered homogeneous precision test against the exact zero-displacement history with the same conserved dust and radiation. There is no absolute data comparison with flat ΛCDM. The changed early enthalpy scaling requires a separate perturbation calculation.

**Predictive superiority.** GR with the identical reconstructed scalar and boundary data gives exactly the same evolution. No withheld prediction distinguishes those descriptions or favors this family over ΛCDM.

**Explanatory superiority.** Unsupported. Both local descriptions supply flat expanding Einstein gravity, minimally coupled dust and radiation, zero vacuum offset, one rolling scalar, the dark normalization and transition calibration, and the potential reconstructed using those same spectator densities. Bounded energy fixes the regular momentum branch. Replacing the zero endpoint by a continuous d in the registered interval leaves an extra initial choice without selecting its value or probability. The equal-input scalar baseline reproduces the entire bound. Flat ΛCDM needs a vacuum density and no rolling state.
