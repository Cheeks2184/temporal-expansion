# 549 · An all-order cold growth certificate before shell crossing

**LV2/P2.** [Protocol dd25abc](../predictions/all-order-cold-growth.md). Continue the smooth-background Newtonian closure of [543](543-smooth-second-order.md). This is a three-dimensional periodic irrotational single fluid, before multistreaming. Compare [Rampf, Villone and Frisch](https://arxiv.org/abs/1504.00032) for Lagrangian time analyticity in ΛCDM. Here the expansion is Eulerian in the growing seed amplitude, with a Fourier support cost. No analyticity through a physical caustic is presumed.

## A norm without a small output denominator

Use τ=ln D as time, D the positive growing solution, and U=Θ/f, Θ the infall divergence in 544. For nonzero Fourier vectors let v=(δ,U). The pressureless continuity and Euler equations give

    ∂_τ v = [[0,1],[λ,1−λ]] v + (Σ α(p,q) U_p δ_q, Σ β(p,q) U_p U_q),
    λ=3Ω_m/(2f²),    α=k·p/|p|²,    β=|k|²(p·q)/(2|p|²|q|²),    k=p+q.

These are ordered sums with no factorial. The zero modes vanish by conservation and zero mean gradient velocity. The linear matrix has nonnegative off-diagonals and row sums one, hence propagation norm at most exp(τ−s) in the component maximum norm, also for complex modes. This is why growth time is useful for both histories.

Let the linearly evolved seed coefficients be D d_k for both components, supported on 0<|k|≤K with the reality condition. Put S=Σ K |d_k|/|k|. At total degree n each output has |k|≤nK. Define b_n(D)=Σ K max(|δ_n,k|,|U_n,k|)/|k|. Impose the retarded growing recursion at every n≥2, with no free homogeneous modes. For one ordered pair of orders i,j, the first source after weighting by K/|k| costs at most |q|/K times the product of the weighted inputs. Its partner with exchanged inputs costs at most |p|/K. Average these two *before* taking the component maximum. The second source costs at most |k|/(2K). Both are bounded by n/2, including for i=j. The zero output contributes nothing. Thus even near cancellation of two large momenta no inverse small output remains.

Duhamel integration from τ=−∞ gives the inductive bound b_n≤c_n(DS)ⁿ with

    c₁=1,      (n−1)c_n=(n/2)Σ_{i+j=n} c_i c_j.

For B(t)=Σc_n tⁿ this gives t B′−B=tBB′, hence B exp(−B)=t and c_n=n^(n−1)/n! by Lagrange inversion. The real growing branch has B<1 for t<1/e.

## Solution and continuation

For DS strictly below 1/e the sum converges with any fixed number of spatial derivatives since each costs only nK and unweighting costs at most n. Time differentiation follows from the differential equations and absolutely convergent convolutions on compact interior epochs. The linear mode and retarded integral specify the growing analytic solution. Uniqueness within this series follows recursively. No claim of uniqueness under a singular boundary condition allowing other preparations is needed.

The transport velocity in τ has Fourier amplitudes i k U_k/|k|². Its gradient operator norm is bounded by Σ|U_k|≤tB′(t). Integrated from the formal past this costs at most B(t), and the velocity itself has integrable norm bounded in accumulated displacement by B(t)/K. The periodic flow from the identity therefore has Lipschitz inverse bounded by exp B(t), by applying the separation inequality backward on the covering space. Its Jacobian determinant is at least exp(−B(t)) by the divergence bound. Uniform initial mass remains positive and the map stays one-to-one. This controls every generated harmonic of the mathematical Newtonian system. It assumes the closure at those harmonics and gives no corresponding physical ultraviolet guarantee.

The absolute pointwise error in either δ or U after degree m is bounded by

    Σ_{n>m} n c_n tⁿ = B/(1−B) − Σ_{n≤m} n c_n tⁿ.

For two distinct equal-length cosine seeds of final linear amplitude A each, t=2A. At A=0.1 the certificate applies, B≈0.25917 and the second-order remainder bound is about 0.070. It is too large to certify 0.0025 relative to A. At A=0.2 the majorant exceeds its convergence radius. Neither fact establishes actual crossing or the error at a particular mixed wave.

## Exact planar challenge

For a single plane use the growing map X(q)=q−A sin(kq)/k with A proportional to D. The planar Poisson force depends on the integrated mass excess q−X before crossing, so the displacement obeys the linear growth equation exactly for either smooth history. The Jacobian 1−A cos(kq)>0 for A<1. Pushing forward uniform mass gives the nth real density cosine 2J_n(nA) by Fourier integration. The third harmonic is absent at second order. At A=0.1 and 0.2 its amplitude divided by A exceeds 0.0025: the alternating series gives the lower bound 2(3A/2)³[1−(3A/2)²/4]/(6A). This disproves a blanket bound on *all* omitted density harmonics at those incoming amplitudes. It does not refute the mixed second-order coefficient or assign this error to its sum wave.

**Judgments.** Conditional proved-math supporting corollary. A shared Newtonian approximation has a genuine sufficient smoothness domain and a distinct truncation obstruction. Neither actual structure formation, the full restricted Einstein equations, survey likelihoods nor an explanatory advantage over ΛCDM follows. The next useful check is sharp control of the omitted contribution at the particular mixed wave.

**Prior art and challenge.** [Independent review](../reviews/2026-12-12-transfer/all-order-cold-growth.md) checks the recursion and flow. See [Hartmeier and Garny](https://arxiv.org/abs/2308.06096) for growth-time kernels and [McQuinn and White](https://arxiv.org/abs/1502.07389) for planar single-stream evolution. The extension to two-wave third harmonics in the review is separate from the sum-wave claim.
