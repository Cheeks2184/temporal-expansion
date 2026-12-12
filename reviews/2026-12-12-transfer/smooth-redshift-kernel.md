# Independent review of the smooth redshift-space kernel

**LV2/P2 and LV3/O1 · 2026-12-12 · GPT-6.3 Astra, high effort.** Accept [544](../../research/544-smooth-redshift-kernel.md) and its [driver](../../experiments/smooth_redshift_kernel.py) at `d457edfd132dfd5b45b78a937d42bcb6d04f9f93` as a **conditional, computed, supporting corollary**. The [registration](../../predictions/smooth-redshift-kernel.md) at parent `3728f0a` precedes the calculation. A failure of the velocity or redshift-space maximum, or sensitivity above the launch and refinement allowance, would invalidate this use of the density shortcut. Neither occurred. No blocking finding.

## Derivation and angular normalization

Use positive infall Θ = −∇·v/(aH), with comoving derivatives and physical peculiar velocity. For the symmetrized continuity and Euler sources α and β of [543](../../research/543-smooth-second-order.md), the EdS shapes satisfy F = (5α+2β)/7 and G = 2F−α = (3α+4β)/7. Differentiating D²F and removing αDD′ gives fD²G, including when f varies. In the exact Euler equation the residual source after subtracting that shortcut and dividing by D² is

    g(F−G) + f²(β−G) = (1−μ²) 3(m−f²)/7,    g = 3m/2.

This recovers both error equations, with e = δ′+2fδ. The past growing boundary and f² ≤ m make δ and e nonnegative by the cooperative evolution. At finite launch f = 1 slightly exceeds √m. The sign argument applies to the limiting growing solution, while the numerical positivity test checks only the output times.

For k = p+q ≠ 0, write u = v·n/(aH) along the fixed sightline n. Number conservation gives the Fourier transform of (1+δ_g) exp(−i k∥u) minus the zero mode. The quadratic products −i k∥u₁δ_g₁ and −k∥²u₁²/2 agree in both calculations. The shared quadratic density and tidal operators also cancel. Irrotationality gives −i k∥u₂ = ν²Θ₂. Thus the standalone velocity difference in units fD² is (1−μ²)e/f, whereas the term in Z₂ in units D² is (1−μ²)ν²e. Using e/f directly in Z₂ would count the wrong growth factor.

For any positive lengths p,q take orthogonal vectors of those lengths and rotate their sum onto n. This attains both angular maxima simultaneously, including for unequal lengths. The collapsed limit p = −q has zero difference since ν² is bounded and 1−μ² vanishes. Each linear cosine of **epoch** amplitude A contributes A/2 to its positive Fourier mode. Two permutations give 2(A/2)²ΔZ₂ at +k, and the conjugate doubles this into a real cosine A²ΔZ₂. Dividing by A gives exactly the registered AΔZ₂. This measures one mixed sum mode. It gives no fractional bound relative to an outgoing density, or on the sum of multiple modes.

## Independent transfer controls

I ran `python -B -m experiments.smooth_redshift_kernel` with NumPy 2.5.5, SciPy 1.18.1 and one numerical thread. All 32 table entries round as printed. I also crossed the two launch depths and tolerance settings separately. Maximum absolute differences over the four epochs and five driver columns relative to the fine run were

| Change from a = 10⁻⁵, rtol = 10⁻¹² | Rolling | Flat ΛCDM |
| --- | ---: | ---: |
| Launch only to 10⁻³ | 1.6233×10⁻¹² | 1.4950×10⁻¹² |
| rtol only to 10⁻⁹ with atol = rtol/100 | 2.3385×10⁻¹³ | 2.4095×10⁻¹³ |
| Both | 1.6178×10⁻¹² | 1.4765×10⁻¹² |

For an independent solution I evolved the full fields (d,v,h,w) = (D/a,D′/a,X/a²,V/a²) from (1,1,F,G) at a = 10⁻⁶. I used classical RK4 in ln a with equal steps per output interval, rounding the step count up for a maximum step of 0.001. I obtained c from the Friedmann enthalpy and used

    d′ = v−d,                v′ = gd−(1+c)v,
    h′ = w+αvd−2h,           w′ = gh−(2+c)w+βv².

For orthogonal inputs, f = v/d, δ = h/d²−F and e/f = w/(dv)−G reproduced all five columns within 7.4×10⁻¹⁴. Doubling the step cap changed these three reconstructed quantities by less than 1.1×10⁻¹². At (p/q,μ) = (5,−0.5), (1/8,0.8), (1,−0.999), (2,1) the two full kernel differences agreed with their predicted angular factors within 5.4×10⁻¹³. These are numerical checks, with no certified integration error.

At A = 0.2 all maxima occur at the sampled z = 0. Rolling gives 0.00202997 for velocity and 0.00143673 and 0.00181555 for Z₂ at biases 1 and 2. Flat ΛCDM gives 0.00193361, 0.00136991 and 0.00172975. All pass 0.0025. **Qualify the title** to the maxima. At ν² = 1 the sampled e/δ ranges from about 2.79 to 4.19, exceeding both biases. At ν = 0 the velocity term vanishes. The velocity and Z₂ screens share the same underlying error and cannot be added as independent allowances. The driver prints the physical pass flags and asserts numerical convergence only. A successful exit alone does not establish the physical pass.

## Prior art, relevance and judgments

[Scoccimarro, Couchman and Frieman, Eq. 12](https://arxiv.org/pdf/astro-ph/9808305v2#page=4) already separate b₁F₂ and fν²G₂ from the common mapping products. [Donath and Senatore](https://arxiv.org/abs/2005.04805) study exact time dependence versus EdS for biased tracers in redshift space. [Fasiello, Fujita and Vlah](https://arxiv.org/abs/2205.10026v2) treat time-dependent density and velocity kernels in ΛCDM. The specific value here is the registered two-history maximum and its normalization. Keep it as a check on a shared approximation. A survey claim would require propagation through physical initial conditions, species, bias, higher orders and the actual observable with a common error budget.

- **Empirical viability remains open.** The comparison is with exact growing dust in each smooth history at four epochs. It uses no measured WiggleZ vector or survey covariance.
- **Predictive superiority is untested.** Both histories meet the prospective numerical rule. The different shortcut errors do not rank their predictions for data.
- **Explanatory superiority is unsupported here.** Both sides supply the expansion, dust gravity and conservation, growing state without a free quadratic mode, amplitude, common bias prescription, velocity tracing and plane-parallel map. Ordinary GR given the same smooth history and those inputs reproduces the reduction. The rolling history supplies its dark law and calibration where ΛCDM supplies a vacuum density. No law, scale or state selection is derived by this test.
