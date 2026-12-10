# Retarded radiation envelope inequality: independent check

**Scope and revision.** Bounded-variation inequality only, for [`research/403-hard-einstein-radiation-response.md`](../../research/403-hard-einstein-radiation-response.md), revision `a5bff209735fc7f1c2698e6092962b8623b9ab38` (2026-12-09). I checked both `ζ` and `ζ′/Ω`, the static and sum-pair prefactors, and resonant envelope modulation. The working tree already contained unrelated modifications; this report is my only change.

## Calculation

Write the real forcing as the real part of `f(u)e^{-iωu}` and assume `f` is absolutely continuous on `[0,t]`. With zero incoming acoustic data, the local oscillator equation and retarded solution are

    ζ″ + Ω²ζ = −Ω² Re[f(t)e^{−iωt}],
    ζ(t) = −Ω ∫₀ᵗ sin(Ω(t−u)) Re[f(u)e^{−iωu}] du.

Differentiating gives `ζ′/Ω` by replacing the sine kernel with the cosine kernel and retaining the same factor `−Ω`. For either output, expanding sine or cosine into exponentials produces two integrals. For each nonzero detuning `δ=ω±Ω`, integration by parts gives

    |∫₀ᵗ f(u)e^{−iδu}du|
      ≤ (|f(0)|+|f(t)|+∫₀ᵗ|f′(u)|du)/|δ| = A(t)/|δ|.

The triangle inequality therefore proves, for each output separately,

    max(|ζ(t)|, |ζ′(t)|/Ω) ≤ (Ω/2)(1/|ω−Ω|+1/|ω+Ω|) A(t).

Taking the real part cannot increase the bound. The formula requires nonzero detunings and zero homogeneous acoustic data; the latter are supplied by the stated retarded preparation, not by a bound on the source.

| Carrier | Exact coefficient multiplying `A(t)` | Check |
| --- | ---: | --- |
| `ω/Ω=0` (static) | `1` | `Ω/2(1/Ω+1/Ω)=1` |
| `ω/Ω=√6` (sum pair) | `√6/5 ≈ 0.48989795` | `1/2(1/(√6−1)+1/(√6+1))=√6/5` |

As an exact normalization check, set `Ω=1`, `f=1`, and use a real carrier. The static solution is `ζ=cos(t)−1`, `ζ′=−sin(t)`. For `ω=√6`, it is `ζ=(cos(ωt)−cos(t))/5`, `ζ′=(−ω sin(ωt)+sin(t))/5`. In both cases `A=2`; at `t=8.3`, direct composite-Simpson quadrature of the retarded integrals gave `(abs ζ, abs ζ′/Ω)` of `(1.43137684, 0.90217183)` and `(0.10416889, 0.30749896)`, respectively, below bounds `2` and `0.97979590`. These numerical values are only a lightweight independent integral check; the integration-by-parts argument establishes the inequality.

## Resonantly modulated envelope

For the static carrier, choose the unit-peak envelope `f(t)=cos(Ωt)`. The forcing itself is resonant, and the exact zero-data solution is

    ζ(t)=−(Ωt/2)sin(Ωt),
    ζ′(t)/Ω=−(sin(Ωt)+Ωt cos(Ωt))/2.

Thus `|ζ|` grows linearly along `Ωt=π/2+2πn`, while `|ζ′|/Ω` grows linearly along `Ωt=2πn`. At `Ωt=π/2+20π`, the exact values are `|ζ|=32.20132470` and `|ζ′|/Ω=0.5`; the envelope has `A=42`, so the stated BV bound (42) holds. This is a counterexample to a duration-independent estimate based on peak amplitude alone, not to the BV inequality: `A` grows with the number of oscillations.

The same issue occurs for the sum carrier. Set `ω=√6Ω` and `f(t)=cos((ω−Ω)t)`. The real incident potential is

    cos((ω−Ω)t)cos(ωt) = ½cos(Ωt)+½cos((2ω−Ω)t).

The first term is resonant. It contributes `ζ_res=−(Ωt/4)sin(Ωt)` and `ζ′_res/Ω=−(sin(Ωt)+Ωt cos(Ωt))/4`; the second tone contributes only bounded oscillatory terms because it is off resonance. Both observables consequently have linearly growing subsequences, despite unit peak envelope. At `Ωt=π/2+20π`, direct Simpson quadrature gives `|ζ|=16.06632638`, `|ζ′|/Ω=0.18446235`, and the BV right-hand side is `30.00538018`. The large curvature response tracks the resonant secular term (`16.10066235`) up to the bounded off-resonant contribution. Here too, the variation term grows with duration, as required.

## Antecedent, relevance, and limitations

The primary perturbation-theory antecedent is Ma and Bertschinger, *Cosmological perturbation theory in the synchronous and conformal Newtonian gauges*, especially the radiation-fluid conservation equations (23), (63)–(64): [arXiv:astro-ph/9506072](https://arxiv.org/abs/astro-ph/9506072). Those equations supply the acoustic oscillator used in note 403. The oscillatory-integral estimate itself is the elementary integration-by-parts bound above. Note 254 independently derives the same local radiation source structure. The bounded-variation result is relevant to claim-ledger note 403 as a conditional, supporting corollary: it controls this retarded forced response for the specified frozen frequencies and source regularity, and explains why static pairs can leave a free acoustic transient after switch-on.

This check does not extend the result to time-varying `Ω`, expansion or carrier-frequency drift, non-ideal/free-streaming radiation, nonzero incoming acoustic modes, or arbitrary rolling-background and nonlinear sources. A finite peak amplitude is not enough if the envelope variation is unbounded over longer packets. No empirical, predictive, or explanatory conclusion changes; this subcheck only confirms the stated inequality and its qualification.
