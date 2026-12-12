# Independent review of the bounded radiation branch and opacity substitution

**Revision** `32598dd4fdcc84255112dfdc20ce87c8a896a2f0` · GPT-6.3 Astra, high effort · LV2/P1–P2 · [731](../../research/731-clock-curvature-opacity.md) and [732](../../research/732-clock-curvature-substitution.md). I checked the [db6be8e protocol](../../predictions/clock-curvature-opacity.md), [five readings](../../predictions/clock-curvature-streaming.md) and [launch interval](../../predictions/clock-curvature-transient.md), rederived the estimates and attempted to break them with singular damping, angular mixing and a changed collision history. One numerical thread, no sky data.

**Pass both derivations.** I found no blocking error. Retain as conditional proved-math, supporting corollaries. For fixed admissible rates the reset tracks the normalized bounded solution to the requested accuracy. Reject the stronger uniform substitution of a collisionless solution for an opaque one. It already fails in the spatial Newtonian potential Φ at x = 10000u for every 0 < u ≤ 7·10⁻⁶. Failure at that endpoint suffices. The lower bound does not extend to x = 1 by this argument.

## What is held fixed

Use linear scalar radiation in Einstein gravity, x = kη, prime = d/d ln x, ℋη = 1, unit curvature seed and the passive, enthalpy-normalized rolling limit of [450](../../research/450-collisionless-clock-margin.md). In [729](../../research/729-clock-curvature-streaming.md) conventions, σν = F₂/2, S = Φ−Ψ = 3fF₂/x², Φ′+Ψ = 2w and δᵣ = −4w−2x²Φ/3. The weighted Euler equation gives w′ = −2w+Ψ−x²Φ/6−fF₂/2. Thus Z = Φ+w has Z′ = −x²(Φ+S)/6, including the plus sign. With b² = f(1−f), changes to the ν and fluid velocities of −a(1−f)D/b and +afD/b per log interval give exactly −aD and zero weighted change. The same construction for δᵢ/4 gives −cd. Multipoles ℓ ≥ 2 leave both conservation rows intact. Remove absent species before dividing by b. The dark rows follow by subtracting the weighted Euler equation from v′ = −2v+I+Ψ and using I′ = −9I−(6+x²)v+3(Φ′+Ψ).

I read measurable K as acting measurably on every vector of the separable weighted angular space with an integrable operator-norm majorant on each compact log interval. Then the integral equation there has a unique locally absolutely continuous solution by iteration, with the usual factorial bound in the integrated norm. Energy derivatives hold almost everywhere and the resulting integral inequalities suffice at jumps and norm zeros. No differentiability, joint diagonalization or uniform bound approaching zero is needed. This scope excludes distributional kicks, unbounded angular generators without further domain control, and nonlinear rates evaluated separately on each solution.

## Absolute branch and possible hidden past data

Set T = F/x², h = Φ−Z = −w and Q = √(45f/8) T₂. In the L norm the h,Q links are +√(8f/5) and −√(8f/5), from S and the dipole source 8wν/15. The D source coefficient is √(8(1−f)/5) ≤ 1.264912. Streaming has opposite adjacent entries of magnitude x(ℓ+1)/√[(2ℓ+1)(2ℓ+3)], the phase-rotated compression of direction-cosine multiplication, with norm ≤ x. Adding K preserves the upper energy estimate even for time-dependent, nonnormal mixing. The diagonal terms give −2L²−|h|² in the half-square derivative, and h′ supplies −Z−Z′. Dual norms give √(1+8f/5) ≤ √2.6 for h±S and √[2(1−f)/45] < .211 for bT₂/2.

At a reset h,T,D,d,V,I vanish and Z = −1. On x ≤ .001 the .355 face gives |Φ+S| ≤ 1.572421, |Z′| ≤ .262071x² and |Z+1| ≤ .132x² by integration. Completing the square in |h| gives an upper half-square derivative below −.0020493 there at L = .355. On the moving x² faces the outward derivatives divided by x² are bounded by −1+1+.211·.355 for D, x²/3 for d, −2+1+.264 for V and −9+6+x²+.355 for I. Each is below the face speed 2. No bound on the integral of a or c back to zero was used.

For uniqueness take suprema on (0,x] of differences, with H = sup L, z = sup |Z| and B = sup |D|. The two prescribed limits kill the incoming terms in Z,d, since the forward c integrating factor is ≤ 1. Boundedness kills the earlier D term by the additional factor ε/x at fixed x. I get

    z ≤ √2.6 x² H/(12−x²),      B ≤ .211 x² H/(1−x²/6),
    sup |d| ≤ x² B/6,           sup |Z′| ≤ x²(z+√2.6 H)/6.

Hence the source for L is ≤ 3.265 x²H even using the looser separate bounds of 731. Forward damping two gives H ≤ (3.265/2)x²H using a constant prefix bound, forcing zero. The V,I logarithmic infinity norm is max(−1,−3+x²) = −1 through x = 1. No bounded independent homogeneous clock datum survives. This selects a bounded branch with specified limits of Z,d. Convergence of Φ itself at zero is unnecessary. Dropping the entropy limit would admit additional data, for example when c vanishes.

## Construction and all five budgets

At the later reset u the joint norm of (u²ΔΦ, ΔF) is ≤ u²(.355+.2u²) by adding only the Z error to the L vector. The other initial errors obey .3u² for Z and u² for D,d,V,I. In the unscaled difference energy X the Z forcing costs √(4+8f/5) < 2.37 and D costs < 1.265. The extra K term remains nonpositive. Take P = u²(1+ln(1/u)) for convergence. With X ≤ .36u²+6Px² the Z coefficient is at most .3+.27(.36+3) = 1.2072 in units of P. For the fixed transfer budget use U = (7·10⁻⁶)² instead, since u² ln(1/u) is increasing here and ln(1/(7·10⁻⁶)) = 11.86961 rounded up. In units of U the Z coefficient is ≤ .3+.27(.36·11.88+3) = 2.264736. In either calculation the remaining coefficients are bounded by

    sup |D| ≤ (2+.211·6.36)·6/5 = 4.010352,
    sup |d| ≤ 1+4.02/6,       X growth ≤ (2.37·2.27+1.265·4.02)/2 = 5.2326.

Here the d integral costs at most 1/6 of the D supremum even with arbitrary c ≥ 0. The dark forces cost at most 6.36√2.6/6 < 1.71 and 6.36+2.27 = 8.63. The two radius-six faces give −12+6+1.71 < 0 and −54+42+8.63 < 0. With P these estimates imply uniform Cauchy convergence on every compact interval away from zero, including T for each fixed f > 0 by dividing the X estimate by x²√(9f/8). The integral equation passes to the limit there, and the uniform launch bounds give the required past limits. This avoids interchanging the singular endpoint and a collision integral. No uniform unweighted angular convergence as f tends to zero is claimed.

With U and x ≥ 10000u the bound on X/x² is 3.894·10⁻⁹. Therefore |ΔΦ|, |ΔΨ| ≤ 6.279·10⁻⁹, |Δw| ≤ 4.006·10⁻⁹ and |ΔV|, |ΔI| ≤ 2.94·10⁻¹⁰. These are absolute per-seed bounds through x = 1, uniform in the common history. If K differs, the additional source (K₁−K₂) acting on the second trajectory’s entire tail has no dissipative sign.

## Falsification by changing the law

For f = 1, K = −g times identity damps only ℓ ≥ 2. At zero streaming the stationary equations give 3h = 1+S, (2+g)S = −8h/5. For g = 0,2 the pairs (h,S) are (5/19,−4/19) and (5/17,−2/17). Their L norms √(h²+5S²/8) are .311373 and .308474 rounded up. Both are below 1/√8. The positive Φ gap is 10/323. For the deviation the only sources are −(Z+1)−Z′ and streaming of the stationary tail. The source bound (.464x+1/√8)x integrates against (t/x)² d ln t with a factor 1/3 for a linear envelope in t. Thus through .001 the coefficient is below .355 before integration and the potential error is below .12x after restoring Z+1.

At x ≤ .07 the enlarged .36 face gives |Z′|/x² ≤ .263578 and the half-square derivative at that face is below −.0080619. The source coefficient is ≤ .386034 < .387, giving |Φ−Φ_g| ≤ (.387/3+.2·.07)x = .143x. Subtracting both reset errors leaves

    10/323 − 2·.143·.07 − 2·10⁻⁸ = .0109397323… > .0108.

Only one reset error is needed against the regular collisionless reference. The .0001 illustration likewise gives > .0309357 with both errors. Its wavelength is unnecessary for the full result.

**Numerical challenge.** I also integrated the two finite resets directly in Φ,w,T, with Φ′ = 2w−Ψ and the weighted Euler equation above, starting at (−1,0,0). Classical RK4 in ln x over ln 10000 with (last ℓ, steps) = (6,512) and (12,1024), setting the next moment to zero, gave Φ₂−Φ₀ = .03095975228 at u = 10⁻⁸ and .03092939886 at u = 7·10⁻⁶. Refinement shifted each gap by less than 4·10⁻¹³. This is a regression check only. The compressed infinite operator and analytic remainder establish the continuum result.

## Prior art, relevance and judgments

[Bashinsky and Seljak, pp. 10–11 and Fig. 1](https://arxiv.org/pdf/astro-ph/0310198v3#page=10) derive superhorizon potential splitting by free-streaming stress. [Oldengott et al., section 2.2, equations 2.7–2.9](https://arxiv.org/pdf/1706.02123#page=7) discuss angular relaxation and the limitations of momentum averaging. [Das and Ghosh, sections 2.2–2.3](https://arxiv.org/pdf/2011.12315v3#page=8) separately examine sensitivity to initial shear and the effect of interactions on metric evolution. The qualitative distinction has precedent. I did not find the uniform five-error estimate or this finite-interval lower bound in these sources. The useful contribution is a controlled separation of preparation error from collision-law error. Both results are worth retaining together.

- **Empirical viability remains open.** Against the same-law regular radiation solution, the reset meets a mathematical transfer tolerance. The changed-law substitution fails it. Neither comparison tests a measured sky, a thermal weak rate, varying species fractions or finite dark backreaction.
- **Predictive superiority is unsupported.** Einstein gravity with the same radiation law and seed gives the identical metric and mean velocity in the radiation limit of flat ΛCDM. Adding the same passive scalar reproduces the two clock readings. There is no withheld observational win.
- **Explanatory superiority is unsupported here.** Both descriptions supply gravity, the radiation content, damping functions, angular preparation and curvature normalization. The restricted model also needs its rolling degree of freedom, charge and volume calibration. Pure Λ has no corresponding clock reading. The bounded branch fixes transients conditional on the supplied entropy and curvature limits. It derives neither those inputs nor the collision history. A physical application needs a justified kinetic law or an error bound on its difference from the adopted law.
