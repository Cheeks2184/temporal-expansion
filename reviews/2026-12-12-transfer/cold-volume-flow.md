# Independent review of the three-dimensional growing flow

**LV2/P2 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [553](../../research/553-cold-volume-flow.md) at `7a58d30398da4df3b6471150e0181ea6d6e00f70` against [registration 04bedd4](../../predictions/cold-volume-flow.md). **Accept as a conditional proved-math supporting corollary.** The arbitrary-phase extension survives the compatibility, mean and tail challenges. The result concerns the regular growing, periodic, single-fluid Newtonian problem of [549](../../research/549-all-order-cold-growth.md) on the two smooth histories of [543](../../research/543-smooth-second-order.md), through evaluation at a≤1. The exact arithmetic is a regression check. No sky data were used.

## Could inversion discard part of the equation?

Write F=∂x/∂q, Z=∂g/∂q with vector components indexing rows. Then Z adj F=J ∂g/∂x. Its trace must be J−1. Expanding the second invariant as tr(X B(X))/2 and using X adj X=(det X)I gives the stated trace and antisymmetric equations. The cubic substitution of X/3 is exact. In the quadratic product only the trace permits the analogous substitution in general.

Let R be the curl vector extracted from Z adj F. In label coordinates the exact identity is

    F⁻¹ R = curl_q(Fᵀg) = Σᵢ ∇q gᵢ × ∇q xᵢ .

The second derivatives of x cancel, and the first equality follows by the cross-product change of variables. In particular it is F⁻¹R that is automatically solenoidal. This distinction matters for a trial field. In formal degree n, R below n is already zero, so Rₙ equals the degree-n curl on the right. Removing curl_q gₙ leaves a transverse source. Thus the projection in the norm estimate loses no equation. This also gives a proof before establishing convergence or global invertibility.

For the zero mode, each quadratic matrix entry in Z B(X) sums differences ∂ⱼgᵢ ∂ₖsₖ−∂ₖgᵢ ∂ⱼsₖ, whose mean vanishes by parts. The cubic entries are scalar triple products of gradients, each a divergence by div(∇u×∇v)=0. Replacing g by s covers the remaining invariants. This argument uses periodicity alone.

After inversion, uniform label mass gives ⟨g⟩q=⟨g⟩x+⟨δg⟩x. Componentwise, −⟨gᵢ div g⟩x=⟨gⱼ ∂ⱼgᵢ⟩x=⟨∂ᵢ|g|²/2⟩x=0. Zero label mean therefore enforces the periodic potential convention, including in the absence of reflection symmetry. The mean displacement and its velocity can consistently vanish in the growing frame.

## Complex coefficients and ordered products

For unit real p the real map a↦(p·a,p×a) is an isometry onto the transverse subspace. Its inverse on arbitrary pairs after projection is (d,c)↦dp−p×c, of real operator norm one. For the infimum norm in 553 any real contraction extends by applying it to each summand and taking the infimum. This gives both directions of the isometry, including on complex pairs. The norm dominates ordinary complex Euclidean length by the triangle inequality and equals it on a vector times a single phase. Thus the linear longitudinal gradient costs exactly the absolute density coefficient, and the final pointwise operator bound follows. Products distribute over the decompositions, so independent phases require no extra constant.

For A=a⊗p write q=αp+u with u perpendicular to p. Then |qᵀB(A)|²=(a·p)²|u|²+(u·a)²≤|a|² for unit q and real inputs. For the ordered cubic term C=b⊗q acting on the adjugate pair gives b⊗(a×d) times q·(p×t)/2. Both products have rank at most one, giving the claimed bounds on the full divergence-curl vector. The cubic half counts both ordered permutations.

At degree two X₁B(X₁) is symmetric after summation and the trace is halved, giving s²/2. At higher degrees with left slot Z₁=X₁ the correction halves just the trace, a contraction on the output pair. The entire left slot costs s. With left degree i≥2 the triangle bound instead costs zᵢ+xᵢ/2. The cubic left slot costs 2s/3 at degree one and at most zᵢ+xᵢ/3 thereafter. These checks recover w and h without assuming the nonlinear gradient is symmetric.

## Independent tail check

The bounds on f in 543 give 3/2≤λ=3m/(2f²)≤(3/2)(0.31)^(−1/6)<11/6. On division by yⁿ, y=D/D_eval, the retarded velocity-gradient response is bounded by sup λ/(n−1+λ)≤11/(6n+5), using the positive integrating factor even for varying λ. Integrating again costs 1/n. Thus the linear trace feedback is a contraction with constant cₙ, as in [552](../../research/552-cold-moving-wave.md). No free higher-order growing contribution is allowed.

I ran `python3 -m experiments.cold_volume_flow` with one numerical thread. All four cases passed. Independently I multiplied polynomials with exact fractions, using xₙ=11bₙ/[(n−1)(6n+11)], wₙ=bₙ+3xₙ/2 and hₙ=bₙ+4xₙ/3 for n≥2. I placed all three proposed tail increments at degree N+1 and summed only coefficients above N of xw+x²h/2. Moving higher terms to N+1 preserves their entire contribution above the cutoff. This bypasses the driver's low-order subtraction and reproduced the following rounded bounds.

| S | N | Tail slack | 1−P | (1−P)³ |
| ---: | ---: | ---: | ---: | ---: |
| .3 | 16 | .005986375 | .66705139 | .29680955 |
| .3 | 20 | .006042334 | .66707170 | .29683667 |
| .4 | 16 | .000663440 | .52776920 | .14700501 |
| .4 | 20 | .002946141 | .52775993 | .14699726 |

For a finite tail through M the sources use indices at most M−1. The induction hypothesis on that shorter tail and monotonicity of cₙ bound the summed sources by the high polynomial mass above. Each zₙ costs at most 1/(1−c) times its source. The driver's extra s²/2 subtraction exactly restores the generic degree-two mass s². **Minor wording point:** specify that .00066 and .00294 are lower bounds on the *tail slack at N=16 and 20*, respectively. The separate slack .473−P is below .001 in both .4 runs.

Finite seed support limits frequencies to nK, and exponential inflation pays for every fixed spatial derivative. On a fixed torus nonzero frequencies have a positive minimum. Recovering the displacement and velocity therefore causes no summability problem. With spatial operator norm below P, solving q=x−s(q) is a contraction on the cover and respects lattice translates. Orientation follows by continuity from the identity. The velocity gradient in space is O(y) into the past by the retarded bounds and the bounded inverse. In the vorticity equation its stretching and divergence terms have finite accumulated norm, while the damping accumulates at least half the elapsed growth time. Bounded past vorticity must vanish.

## Prior art, relevance and judgments

[Zheligovsky and Frisch, §§3.3–4](https://arxiv.org/pdf/1312.6320) give Einstein–de Sitter convergence estimates and distinguish trajectory analyticity from invertibility. [Rampf, Villone and Frisch, §§5–6](https://arxiv.org/pdf/1504.00032) use a Fourier majorant and control shell crossing in ΛCDM. [Matsubara, Eqs. 26 and 30–37](https://arxiv.org/pdf/1505.01481) derives general longitudinal and transverse recurrences, including the gradient cross product above. The value worth recording here is the explicit common seed-amplitude guarantee with arbitrary phases and no frequency-ratio penalty. I found no basis for a priority claim or a comparison of optimal time radii. The 1/e threshold is the older project's sufficient Eulerian criterion only.

- **Empirical viability remains open.** The bound gives a single-stream domain for both reduced histories. Finite variance alone cannot ensure S≤.4. For M distinct cosines with amplitude proportional to M^(−1/2), variance stays fixed while S grows as √M. A physically calibrated spectral domain and the omitted species and metric responses are still needed.
- **Predictive superiority is unsupported.** Both pass the same sufficient test. This gives neither equality of their detailed fields nor a comparison against a withheld observable. It also supplies no uniform second-order accuracy guarantee.
- **Explanatory superiority is unsupported for this result.** Give flat ΛCDM the same periodic Newtonian dust law, regular growing boundary, mean convention and linear seed. Its own growth history satisfies precisely the same response bound. No use of a specific volume principle, dark charge or transition calibration is required in this argument, and it derives none of those inputs. The result supports P2 without closing it.
