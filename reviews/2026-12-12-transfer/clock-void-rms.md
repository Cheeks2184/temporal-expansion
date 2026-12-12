# Independent review of 697 · Equal rms after spherical averaging

GPT-6.3 Astra, high effort · 2026-12-12 · examined `cfcaf0b18a1ad3b1f9ac7e34d065bd037e37b9f0`.

**LV2/P2 · Accept as conditional proved-math, supporting corollary.** [697](../../research/697-clock-void-rms.md) defeats the uniform .01 event-probability guarantee under the [retrospective specification](../../predictions/clock-void-rms.md), unchanged since ancestor `2565a4d`. The witness uses the full mass and angular law. It leaves [696](../../research/696-clock-void-smoothing.md)'s Gaussian guarantee intact. I checked the map difference, realizability, phase averaging and order of limits. No survey data were accessed.

## Can the maps coincide?

Write N = ln a and h = Ca³. In [693](../../research/693-clock-void-shell.md) the growing solution satisfies
`f_N = 3m/2 − f[f + 1/2 + 3x(1−m)/2]`. Substitution of f = 1 + Fh gives (3 + 5/2)F = −3, hence λ = 3/2 + 3h/22 + O(h²). At fixed seed, differentiating w = 1 + b(a)u + O(u²) contributes **both** b_N and fb at order u. Thus b_N = f[2/3 − (λ+2)b]. The regular value is 4/21 and its fractional correction coefficient is −(3/22)/(3+7/2) = −3/143. The linearized seed response is u_d = D at d = 0. Equivalently, b is the ratio of the first variations w_d and u_d there. The regular growing expansion and analytic ODE continuation at positive a justify the identity argument.

The two values of C differ, so b cannot agree on the entire open interval. With common rolling f, the leading map difference is f(b₁−b₂)u²/3. At one such epoch take u₀ small and fixed before taking n large. L′(0) = f/3 ≤ 1/3 leaves room for the stated derivative bound. No sign or lower bound uniform in epoch is needed.

As a numerical cross-check I integrated the displayed f and b equations by classical RK4 in N from a = 10⁻⁵ with (1,4/21) to z = .60, using [693's background functions](../../experiments/clock_void_shell.py) and one numerical thread. With 4096 and 8192 equal steps, rolling minus vacuum b was −.000127209457008 and −.000127209456956. The existence proof is analytic.

## Does the oscillatory mass profile come from growing data?

Put ρ = 1−u−u_{ln r}/3. On the cutoff support it is at least 1−u₀−.4−O(1/n), and the decreasing outer taper adds a nonnegative derivative contribution. The integral of 3r²ρ is exactly one by the endpoint values of q³. At evaluation d ln r/d ln q = (1−u)/ρ > 0. The center and exterior are regular, with the oscillation extended by zero near the origin. Smooth inversion for each history follows from the positive seed derivative, including its limit at zero.

Specifically, at fixed q with d>0 the earlier slope is 1 + A(τ,d) d ln d/d ln q in [695](../../research/695-clock-void-wall.md)'s notation. The linear variation equation has positive source λ(1−u)A while A is positive, so its integrating factor keeps A′ positive from the growing launch. A downward seed slope is therefore safest to check at the final time, and an upward slope gives at least one throughout. The argument is local in q and allows alternating signs. The **final profile** is common. The inferred seeds can differ. The transferred prescription uses vacuum w with rolling f, so it is a calibration comparison rather than a second self-consistent vacuum sky.

## Can angle averaging or finite smoothing erase the witness?

For either cold map, s/r lies between 1/l₁ and 1.02 for all sufficiently large n by uniform smallness of u. Thus the observed window samples only the plateau of χ. The weight after replacing its moving endpoints and averaging in ln r is (.8³−.3³) exp(−3Bᵢ) times the complex period mean. Endpoint shifts contribute O(1/n) in bounded mass density. A bounded periodic primitive controls the other radial remainder uniformly in μ. For k = l₂²/l₁²−1 ≠ 0, B₂′ = kμ/(1+kμ²). The inverse derivative has only an integrable inverse square-root singularity at B₂ = 0 for fixed k. Riemann–Lebesgue applies on either half. There is no uniform rate as k tends to zero. The statistic uses only observed P and Z with a fixed l₁, and the same test is applied to both laws.

An independent check gives extra margin. Write angle brackets for a uniform phase average, c = c₁ and a₀ = 1−u₀. Reflection t ↦ π−t kills terms odd in cos t, leaving the real mean

    −a₀ ⟨sin t sin(c sin t)⟩ − .4 ⟨cos²t cos(c sin t)⟩
    ≤ −.2 + .025 c² ≤ −.19559.

The first term is nonpositive for 0 ≤ c ≤ .42. The second bound uses cos x ≥ 1−x²/2 and ⟨cos²t sin²t⟩ = 1/8. The limiting absolute expectation gap is at least .09486115. This independently confirms the weaker margin in 697.

Fix a **finite** n with gap above .09. At fixed r either the boundary equation selects finitely many μ or s=r for all μ, in which case only two radii matter. The cold laws thus give the boundary zero mass. Coupling the central noise as ε times a standard normal yields a central gap above .09 for some positive ε < .05 by bounded convergence. Adding the symmetric satellites gives variance ε² + .001 times the squared displacement of a satellite center, exactly .05². Even adversarial satellite contributions leave TV at least (.999 × .09 − .002)/2 = .043955, using the event convention for TV. This selects one smooth common noise density after fixing the profile. No singular law, limit interchange or observed inverse is needed.

**Qualification.** The gradient to constrain is that of the local density or a comparable higher derivative of u. The first derivative of the enclosed deficit is already uniformly bounded here. A specified smoothing floor or fixed coarse windows could suppress the phase test. Their quantitative sufficiency for a .01 guarantee would require a separate bound. The argument gives no attainable wavelength or instrumental width.

## Prior art, relevance and judgments

[Nadkarni-Ghosh](https://arxiv.org/abs/1207.2294) studies growing spherical velocity–density relations and weak cosmology dependence. [Scoccimarro](https://arxiv.org/abs/astro-ph/0407214v2) relates redshift statistics to the full pairwise velocity distribution. [Chae and Walker](https://doi.org/10.1016/j.spl.2020.108771) give Wasserstein-to-TV bounds with density regularity costs. These precedents explain the concern. I found no equivalent full spherical witness with the prescribed growing profiles and shared rms in those sources. Retain the result to delimit the transfer assumption. It does not close P2 or validate a survey likelihood.

- **Empirical viability remains open** for both smooth histories. The rejected claim is uniform event control from rms alone in ideal, unselected Newtonian dust. No observed tracer law, resolution or absolute residual enters.
- **Predictive superiority is unsupported.** The test and profile exploit a known difference of maps at fixed rolling geometry and linear growth. Neither history predicts the profile or wins a withheld comparison.
- **Explanatory superiority is unsupported.** Both use gravity, conserved spherical dust, growing data, adjustable radial seeds, a prescribed expansion and an independent error law. Vacuum uses its constant density and rolling uses a charge and reference-volume calibration. Exchanging which nonlinear map defines the phase works with the same inputs and a common positive growth factor obeying the same bound. Neither side derives a response law, physical cutoff or cosmological scale.
