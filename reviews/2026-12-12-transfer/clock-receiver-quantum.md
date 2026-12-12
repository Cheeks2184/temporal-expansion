# Independent review of 665–666 · Local discrimination and squeezing

**LV2/P4 · GPT-6.3 Astra, high effort.** Reviewed [665](../../research/665-clock-receiver-quantum.md) and [666](../../research/666-clock-receiver-squeezing.md) at `88643bf6c38e482da07d8aefd7bf5713a59e1255` against the [upper-bound protocol](../../predictions/clock-receiver-quantum.md) at `fb5c986` and [witness protocol](../../predictions/clock-receiver-squeezing.md) at `8f877f5`. No survey inputs.

**Accept both as conditional proved-math, supporting corollaries.** Three registered settings rule out .99 success in one use. In the fourth, even a displacement reduced by twenty orders of magnitude can be read with the stipulated state preparation. The upper and lower tests agree on the energy scaling. The most important restriction is that the alternatives translate the entire joint local state with an untouched ancilla. An equal covariance and a difference of means alone would be insufficient.

## Attempt to extract the zero mode or use an entangled ancilla

Use the regular free massless representation on the full finite torus, with a Schrödinger zero mode and a normal joint input. Write Q for the cube. For smooth real h supported inside Q, the Weyl relation gives

    U† exp(iΠ(h)) U = exp(iΔ∫h) exp(iΠ(h)),    U = exp(iΔY(F)).

It holds after tensoring each observable with any bounded ancilla operator. Products and normal limits give the specified joint restriction, including conditional processing. The inaccessible lobe leaves every such expectation unchanged relative to the desired translation. An overall common offset can be removed by relabeling both readings. No partial trace across a sharp spatial boundary or factorization of the field vacuum is needed. The energy assumption is on the common input, so the auxiliary extension need not meet a sender energy budget. Equal ancilla marginals alone would allow extra information in the correlations.

With physical-volume normalization, the translation difference has zero mean, squared norm 2L³ and inverse-Laplacian quadratic form at most L²‖1_Q‖² = L⁵ by the Fourier multiplier bound. Cauchy–Schwarz gives the inverse-frequency form at most √2 L⁴. Thus F is admissible for Y(F) even though a sharp indicator need not be admissible for Π. For any purification ψ the vector Cauchy–Schwarz bound on Aψ uses Σ k_j‖a_jψ‖² ≤ E. It gives ‖Aψ‖² ≤ EL⁵/2 and the creation term adds at most L⁴/√2 to the squared norm by the commutator. These bounds on tails give convergence on the finite mean-energy domain. The zero coordinate never acts on ψ.

For z = ⟨ψ,Uψ⟩ the squared pure-state trace distance is 1−|z|² ≤ 2−2 Re z ≤ Δ²‖Y(F)ψ‖². Restriction can only decrease the operational distance. The equal-prior excess is at most half this distance, giving exactly 665's factor with N = EL/2. No Gaussian or independent-mode hypothesis enters. An ancilla holding a very accurate zero-momentum reference cannot evade the local bound.

**A failed extension.** A hard finite Fourier truncation on this torus would invalidate that last argument. The restrictions of the retained real harmonics, including the constant, to any open subcube are linearly independent by analyticity. Their Gram matrix with a smooth positive interior weight is invertible. Multiplying the weight by the appropriate linear combination gives a local test function projecting exactly onto p₀. A uniform displacement then shifts that reading by Δ√Vol, while a normalizable packet can have arbitrarily narrow p₀ at arbitrarily low mean kinetic cost. The projected compensating lobe leaks into Q. This counterexample requires exact band limitation and unrestricted precision. It does not refute 665's continuum algebra. A physical cutoff must specify the measurement algebra and noise again.

## Attempt to overrun the preparation budget

The zero extension of the product sine is in H¹₀(Q) before extension and H¹ on the torus afterwards. Smooth interior approximants converge also in the momentum smearing norm. Its integral is cL^(3/2), c = 0.7297689184, and the gradient norm squared is 3π²/L². For torus volume V, w₀² = c²L³/V ≤ c²/64. The nonconstant part gives 0 < S ≤ √3π/L. With v_j = √k_j w_j/√S and n = sinh²r, the diagonal occupations of the squeezed state are n|v_j|². Hence

    ⟨H_exc⟩ = n Σ k_j |v_j|² = n 3π²/(L² S) = E/4,
    Var P_osc = S/[2(√(n+1)+√n)²] ≤ S/(8n) = 3π²/(2EL²).

The independent zero packet costs 1/(2EL²) ≤ E/4 when EL ≥ √2 and contributes w₀²/(EL²) to the measured variance. Thus even the half-budget condition holds. The centered input has no mean cross term with a classical ±Δ/2 kick, whose additional cost on Q is Δ²L³/8. The preparation bounds concern expectation values. They impose neither a hard energy cap on each realization nor a bound on the work or timing precision required to prepare the state.

In fact the exact sine witness at r > 0 need not have finite energy variance. A nonzero jump of its normal derivative across a face prevents H^(3/2) regularity, since the derivative's H^(1/2) seminorm diverges across the jump. Thus Σ k_j³ w_j² diverges. The free energy squared dominates Σ k_j² a_j†a_j, whose expectation is (n/S)Σ k_j³ w_j². This distinction leaves the registered mean intact. A smooth interior approximation with the squeezing mode and n recomputed preserves the strict success margin by convergence of the integral and gradient norm.

## Independent numbers

I ran `python3 -B -m experiments.clock_receiver_quantum` single-threaded and separately evaluated the formulas with [534](../../research/534-acoustic-phase-band.md)'s rounded M/H = 2.435×10²⁷/(1.44×10⁻³³). With R = EL = 3(M/H)²x⁴ and d = |Δ|L² = 3.1√6 (M/H)x⁶ f at the ceiling, the uncapped excess is d[√(R/2)+√(R/2+1/√2)]/2.

| HL | f = 1 | f = (HL)³ |
| --- | ---: | ---: |
| 10⁻¹⁶ | 2.6592299624×10⁻⁷ | 2.6592299624×10⁻⁵⁵ |
| 10⁻¹² | 2.6592299624×10²⁵ | 2.6592299624×10⁻¹¹ |

The threshold is .49 excess. In the sole inconclusive cell, after multiplying d by 10⁻²⁰, I obtain R = 8.578161169×10⁷², d = 1.284025925×10⁻³¹ and d²/(8R) = 2.4025×10⁻¹³⁶ for the kick cost relative to E. The midpoint test has standard-normal argument at least c d√R/(2√(1+3π²/2)) ≈ 34517.33. Even the rounded lower inputs give 31152.47. For .99 success at large R the necessary asymptotic coefficient in d√R is at least .49√2 ≈ .693, while 25.346 suffices by the Gaussian construction. The optimal constant remains open.

## Prior art, relevance and judgments

[Colafranceschi et al.](https://arxiv.org/abs/2003.08153v2) in 665 concern objectivity of observables. [Becker et al.](https://arxiv.org/abs/2006.06659) are a closer reference for energy-constrained unitary discrimination. [Zhuang, Zhang and Shapiro](https://arxiv.org/abs/1711.10459) use a shared squeezed mode for distributed quadrature displacement estimation. [Pye, Donnelly and Kempf](https://arxiv.org/abs/1508.05953) discuss the change in locality under band limitation. I found no identical compensated-cube bound with this zero mode and frequency-weighted preparation in those works. The discrimination and squeezing principles are established. Retain the pair for the local energy scale and for demonstrating why a loose bound in the undiluted case warrants a constructive check.

- **Empirical viability remains open** against flat ΛCDM. Twice [664](../../research/664-clock-receiver-duration.md)'s rounded linear coefficient is 3.084 < 3.1. Converting a weak clock ratio into a canonical translation on common geometry still requires an independent model, including finite amplitude, noise and backreaction. There is no measured exclusion.
- **Predictive superiority is unsupported.** Any baseline supplied the same free channel and preparation ties on the stated domain. A causal local control with identical exterior data has no pre-contact displacement. The f = 1 witness supplies no spacelike source geometry or held-out detection.
- **Explanatory superiority is unsupported.** Both descriptions receive the torus, free field, excitation allowance, common state, mask, phase, readout and prescribed shift. GR with these inputs recovers both bounds. The compact law additionally needs the calibrated volume, charge, winding, references and driving operation to motivate a shift. Neither note derives these inputs or a cosmological scale. The next discriminant is a joint output law derived for the actual finite receiver and matched local control with a realizable bandwidth and preparation.
