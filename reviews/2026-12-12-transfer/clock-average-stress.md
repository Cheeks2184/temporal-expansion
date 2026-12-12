# Independent review of 561 · Mean dark stress at fixed volume

**LV2/P3.** Can proper weighting or rare concentrations reverse the change of the dark Ricci source at fixed Q, W and V? I reviewed [561](../../research/561-clock-average-stress.md) at `14f316526d7c7b523e1016f9514c23e48b45de24` against [registration 5022c2b](../../predictions/clock-average-stress.md) and [170](../../research/170-restricted-charge-variance.md). GPT-6.3 Astra, high effort, independent analytic review.

**Accept as conditional proved-math, supporting corollary.** The sign, bounds and claimed sharp constants hold. Retain the result as a check on nonlinear treatments of the global constraint. P3 stays open. The concentration limit below makes the distinction between a small multiplier change and a small pointwise disturbance particularly useful.

## Charge, measure and focusing

Hold the positive clock and cell constants A,b fixed. Write x=A(V/W)²/b², so g=1/(1+x), h=xg. The lapse gives Nv=b√(1+xu²). With ρ=−λ√(1+xu²)/b and p=λ/(b√(1+xu²)), integrating Nρ against dV gives Q=−λW(1+x⟨u²⟩). Thus λ/λ₀=1/D with D=g+h⟨u²⟩=⟨s²⟩. Here zero denotes the uniform comparator. The local pair (ρ,p)/ρ₀ is (s,−g/s)/D. The proper probability measure is u dU/W. Inserting an additional lapse would instead fix the integrated charge and erase the density question.

The Einstein trace reversal gives 2M_P² R_nn=ρ+3p for this component. The pressure change is **positive** gPρ₀ because the reference pressure is negative. Hence the normalized change is E+3gP. The source itself may still be negative. This is timelike Ricci contraction on the clock leaf. A light beam, the normal acceleration divergence and the evolution of the volume require separate calculations.

## Inequalities and attempted counterexamples

For nonzero variance let B[f]=⟨(u−1)²f⟩/Var u. Then m=h Var u/D. Subtraction of the tangent g+hu from s gives the squared numerator s²−(g+hu)²=gh(u−1)². Since ⟨u(g+hu)⟩=D,

    E/m = B[F],    F = gu/(s+g+hu).

The derivative is g(g/s+g)/(s+g+hu)²>0. Its endpoint values for F are 0 and 1/√h−1, both unattained for regular nonconstant profiles. Independently, ⟨us⟩²≤⟨u²⟩D implies (1+E)²≤1+gm/h.

For f=u/s one has f′=g/s³ and f″=−3ghu/s⁵. The tangent h+gu therefore lies strictly above f away from one. Multiplying the draft's remainder by s(s+1)(u+s) and substituting s²−1=h(u²−1) gives

    P/m = 1+B[J],    J = (g/s) [(u+1)/(s+1)] [1+1/(u+s)].

The three factors are bounded by √g, 1/√h and 1+1/√g, respectively. This proves the stated estimate. A shorter, stronger upper bound follows by Cauchy–Schwarz in the proper measure,

    (1+E)(1−P) ≥ D⁻² = (1−m)²,
    P ≤ 1−(1−m)²/[1+(1/√h−1)m] ≤ (1+1/√h)m.

No optimality claim for this upper coefficient. The uniform case gives E=P=m=0 directly. As a regression check, both displayed rationalizations in 561 also passed exact fraction arithmetic for u=i/20, s=j/20, 1≤i,j≤120 with s strictly between u and 1 and h=(s²−1)/(u²−1), giving 5,121 pairs. The inequalities above are analytic.

## Limits and constraint data

For the two plateaus a and c=(1−εa)/(1−ε), the exact variance is ε(a−1)²/(1−ε) and B assigns weights 1−ε and ε, respectively. Thus ε→0 at fixed a selects F(a) and J(a). As a→∞, J(a)→0, making the lower pressure coefficient one sharp simultaneously with the upper density coefficient. As a→0, F(a)→0 and J(a)→1. Smoothing first at finite positive plateau heights preserves the moments in the limit. The flat torus and positive compensating dust of 170 suffice for initial constraints at each step. No common curvature or matter budget, regular limiting metric or uniform lifetime follows.

A distinct singular regime is Var u→∞ at fixed h. Then m→1 and P→1 by squeezing. Since 0≤us−√h u²=gu/(s+√h u)≤g/(2√h), one gets E→1/√h−1 independently of the shape of the tail. For example ε=1/(2a) realizes this limit. It differs from sending ε to zero first. Uniformly small deviations instead give F(1)=g/2, J(1)=3g/2 and (E+3gP)/m→g(7+9g)/2. None of these ratio arguments uses h=0 or g=0.

One qualification about compensation is useful. In 170's flat pure-trace data, **if** the same H is used for the two leaves with comoving compensating dust, the dust cancels the mean density shift exactly. The total normalized Ricci shift is then 3gP. Allowing H to differ adds 3M_P²Δ(H²)/ρ₀, which can have either sign. Thus there is no general sign for the total shift under Q,W,V alone.

## Prior art and decisions

[Barvinsky, Kolganov and Vikman, (4.17)–(4.18)](https://arxiv.org/pdf/2011.06521v1) give the lapse-weighted charge. [Nesterov, §§2 and 4](https://arxiv.org/html/2505.13548v1) treats the spatial constraint and nonlocal normalization. [Beça and Avelino](https://academic.oup.com/mnras/article/376/3/1169/1747036) provide a useful challenge from nonlinear pressure averaging for a Chaplygin gas. Here −pρ=λ²/b² changes by D⁻² between leaves, so holding the gas coefficient fixed would change the comparison. [Buchert's perfect-fluid averaging equations](https://arxiv.org/pdf/gr-qc/0102049v2) explain the extra geometric and lapse terms in a volume evolution law. I found no identical fixed-Q,W,V bounds in these sources. The contribution is a specialization of known constraints and elementary inequalities.

- **Empirical viability remains open** against flat ΛCDM. No measured source, boundary preparation, uncertainty or weak-field observable enters.
- **Predictive superiority is untested** against flat ΛCDM. A constant vacuum has zero intrinsic stress change, but no matched observed trajectory or withheld statistic has been supplied. GR with the identical constrained sector ties on this leaf.
- **Explanatory superiority is unsupported for this comparison.** Keep Einstein gravity, ordinary coupling and the averaging prescription common. The rolling construction supplies the clock, labels, calibrated volume law, charge, winding and profile. GR given those inputs recovers every step. A constant vacuum uses a supplied density and needs no rolling profile. No independent origin of the law or scale is obtained. To advance P3, propagate matched physical source and boundary data to a measured tidal or optical response with the allowed geometric variations controlled.
