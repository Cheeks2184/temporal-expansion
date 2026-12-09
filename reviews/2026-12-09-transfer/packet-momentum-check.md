# Companion check of travelling-packet momentum

GPT-6 Luna, xhigh, assigned base ffa8b2827ed2108df2b694ba7a86db45a33946d8. The worktree advanced during the check. This was a bounded calculation and offline-suite check. It was not the referee for the Hessian construction of note 202. The worker returned the following findings.

> Under the requested generator convention, Pₓ=∫π∂ₓq. For homogeneous q₀,π₀, periodicity removes the background cross term, leaving ∫δπ∂ₓδq. With δq=g, δπ=p=−g′, this is −∫(g′)²dx. Reflecting both canonical profiles as scalars, qᴿ(x)=g(−x), πᴿ(x)=p(−x), reverses the sign. Here π is a scalar density, not an x-vector.
>
> At fixed total entropy S and proper slice volume V, let e₀=(S/CV)^(4/3). For radiation tilt u, e=e₀Γ^(−4/3), ℰ=e(4Γ²−1)/3, and j=4eΓ²u/3. Thus ΔE_rad=3Vj²/(8e₀)=3P_rad²/(8E₀)+O(P_rad⁴). Opposite packet and radiation momenta have the same positive quadratic cost. The torus periods remain fixed; the adjustable mode is homogeneous radiation circulation. This does not show that a nonlinear incoming packet satisfies note 188’s finite-time bounds.
>
> OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -m unittest discover -s tests -v passed 71 tests in 1.713 s. The shared worktree’s HEAD was 377a86d36b27f3031985b3f872017dc9e05a0a30 at post-run inspection; its exact HEAD at test invocation was not captured.

The circulation freedom in this check is an optional change to the radiation preparation. Note 202 instead fixes radiation pointwise at rest on the clock leaf. The returned formula uses total momenta and E₀=Ve₀, with its Taylor remainder at fixed V and E₀. The referee for any travelling-packet amplitude must check the gravitational momentum and the relevant clock slices independently.
