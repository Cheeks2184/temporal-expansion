# Independent review of the unequal cold waves

**LV2/P2 · 2026-12-12 · GPT-6.3 Astra, high effort.** I examined [551](../../research/551-cold-unequal-wave.md), its [driver](../../experiments/cold_unequal_wave.py) and the inherited interval arithmetic at `4c69fe36b53f47c492ecc9778cdb313ff17c7146` against [registration 4ac8ee7](../../predictions/cold-unequal-wave.md). **Accept the A=0.1 result as a conditional proved-math supporting corollary with a computational certificate.** The first stage at A=0.2 is inconclusive. The registered alternative enclosure remains due. A missing permutation, a sign reversal of the infall source or a lost conjugate in converting the norm would change the interpretation.

## Signs and amplitudes

With τ=ln D and U=−div v/(aHf), the transport velocity in growth time is i k Uₖ/|k|². Moving the divergence of the density flux to the right gives +k·p/|p|² on Uₚδ_q. The divergence of the gradient of half the squared transport speed gives +|k|²(p·q)/(2|p|²|q|²) on UₚU_q. The signed dot product matters. For example at μ=−1/2 the two continuity factors for the mixed wave are −3/2 and 9/10, with Euler kernel −21/20. They cannot be replaced by their magnitudes in the low orders. The positive λ coupling is gravitational attraction, and the growth equation leaves 1−λ on U. Removing Aⁿ subtracts n from both diagonal entries. The [constant barriers](../../research/550-cold-sum-wave.md) therefore apply over the stated λ range. The derivative of the constant velocity response with respect to λ has the sign of s−t, so the two endpoints suffice even for signed source intervals.

Each real input supplies A/2 at each sign. The two ordered mixed terms and the real output conversion give quadratic sources 1+13μ/5 and 13μ/5+μ² after dividing by A². At 3p only three +p seeds contribute at degree three. The complex second harmonic at 2p has both coefficients 1/2 after division by A². At 3p each resulting source is 9/8, giving X=U=9/16 after division by A³. Thus the leading real control divided by A is 9A²/8. The equal-length random-walk estimate in the [549 review](all-order-cold-growth.md) does not directly cover the 1:5 seed weights. The present control stands independently.

Lattice parity permits even degrees starting at four for the omitted sum wave and odd degrees starting at three for 3p. Reflecting the second index and reversing μ exchanges sum and difference while preserving the shell sums. The signed finite contribution is twice the positive-mode coefficient times Aⁿ⁻¹, summed over the allowed degrees. The denominator is one incoming real cosine, including for normalized infall.

## Independent enclosure and replay

I ran `python3 -B -m experiments.cold_unequal_wave` with one numerical thread. I also rebuilt the degree-12 comparison in memory without importing the project code. In half-units of |p| use p=(2,0), q=(5h,5√(4−h²)), h=2μ. I accumulated unordered pairs of (degree, wave), adding both fluxes and doubling the Euler term except at identical pairs, which count once. I rounded products with their kernel factors and barrier divisions outwards on an integer grid of spacing 10⁻²⁰. I tested fixed rational tail bounds directly, independently of the driver's quadratic root.

With K=5 in |p| units, the four seed contributions to the weighted maximum norm sum to (5+1)A. On exchanging the two inputs the averaged flux costs at most (|p₁|+|p₂|)/(2K) times their weighted product, and the Euler term costs at most |p₁+p₂|/(2K). Integrating in growth time divides the common n/2 bound by n−1. Hence γ=13/24 works above degree twelve. At A=0.1 with the prescribed inflation I obtain the following upper bounds. H counts ordered low-order pairs with degree sum above twelve.

| μ | P | H | T satisfying γ(H+2PT+T²) < T |
| --- | ---: | ---: | ---: |
| ±1/2 | 0.669752016 | 1.49232 × 10⁻⁷ | 2.946 × 10⁻⁷ |
| 0 | 0.650991961 | 8.36257 × 10⁻¹⁰ | 1.55 × 10⁻⁹ |

Both signs of each target already occur in T. Together they cost at least 5/|k| times the absolute real cosine amplitude, so the omitted uncertainty divided by A is at most |k|T/(5A), with no further factor two. The sum lengths are √21, √26 and √31 in increasing μ order. The control length is 3. For μ=+1/2 the normalized tail costs less than 0.000003281. My full signed intervals rounded outwards are [−0.00346261,−0.00333421] for density and [−0.00326363,−0.00313299] for infall. **Both corrections are negative and their magnitudes exceed 0.0025.** Use “exceeds in magnitude” in the note to avoid a signed reading. At μ=−1/2 both corrections are positive and below 0.000258. At μ=0 both are negative with magnitude below 0.000244. All six 3p ratios lie between 0.0111776 and 0.0111923. All published intervals enclose my independent results.

At A=0.2 I recover P≈1.43898336 for μ=0 and 1.57345716 otherwise. Even without inflation P≥1.2 and 2γ>1 for every finite truncation, so γH+(2γP−1)T+γT² is strictly positive for T≥0 with H>0. More orders alone cannot fix this inequality. Neither the polynomial signs nor this failed certificate decide truncation accuracy, divergence or shell crossing. Keep the registered anisotropic or recentered test through degree 20 open.

## Prior art, relevance and judgments

[Hartmeier and Garny](https://arxiv.org/abs/2308.06096) derive exact time-dependent Eulerian kernels for scale-independent linear growth. [Saga, Taruya and Colombi](https://arxiv.org/abs/2111.08836) compare high-order Lagrangian crossed-wave predictions with Vlasov simulations near collapse. I found no corresponding signed, all-order 1:5 Eulerian error certificate in these sources. Retain this result because a convergent solution can fail the specific quadratic omission screen even where the accuracy of the quadratic kernel itself is satisfactory. [463](../../research/463-nonparallel-cold-kernel.md) used different species histories and finite launches.

- **Empirical viability remains open** for both backgrounds. The deterministic dust test supplies no measured growth, lensing or power-spectrum residual and omits other clustering species and physical short-scale control.
- **Predictive superiority is unsupported.** Both histories share the same pass and failure decisions at fixed linear amplitude. The enclosure neither equates their full fields nor tests withheld data.
- **Explanatory superiority is unsupported.** Ordinary GR given the same expansion, Poisson coupling, periodic irrotational cold fluid, growing boundary and specified waves reproduces the argument. Flat ΛCDM supplies a vacuum density and κ=2 supplies its rolling law, normalization and transition. No such input or initial state follows from this estimate.
