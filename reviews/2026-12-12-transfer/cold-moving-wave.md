# Independent review of the moving cold pair

**LV2/P2 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [552](../../research/552-cold-moving-wave.md), the [driver](../../experiments/cold_moving_wave.py) and inherited interval code at `bb191c396f69588e1ab4f839b328485c071408a8` against [b359e44](../../predictions/cold-moving-wave.md) and the [original geometry and decision](../../predictions/cold-unequal-wave.md). **Accept as a conditional proved-math supporting corollary with a computational certificate.** The previously unresolved A=0.2 test closes at degree 16. A missing transverse mode, an incorrect velocity measure or a factor of two in the phase bound could compromise the certificate. I found no decision-changing defect. I recommend making the termwise reality argument below explicit in 552.

## Gravity and continuation

Use gradient matrices with field index first. With F=I+X, the Eulerian force gradient is Z F⁻¹. Its divergence and curl imply L(Z adj F)=(J−1,0). Since J−1=tr X+det X and L(X adj X)=(2 det X,0), the sign and half factor in 552 follow. Each entry of Z adj X is a signed Jacobian of two periodic scalar fields with vanishing average. Opposite modes also cancel it individually because their gradient directions are parallel. Odd displacement and force are preserved for these cosine data, fixing the otherwise free constants. The inverse map is odd, so the Eulerian force has zero mean too.

At nonzero p the gradient is b⊗p̂ with real b because the differentiated vector is real and odd. L reads the parallel and signed perpendicular components of b. Retaining the perpendicular component matters even though the Eulerian force is longitudinal. For rank-one A, A adj B has rank at most one, so its L norm equals its Frobenius norm, bounded by |A| |B| since adj preserves that norm in two dimensions. The trace alone costs at most one on a single gradient mode. Applying a generic matrix trace bound would lose this constant.

Take the sum over modes of the time suprema of the normalized gradient norms. For each mode the retarded velocity integral has kernel exp(−∫(n−1+λ)) times λ at the source. Its mass is bounded by sup λ/(n−1+λ)=11/(6n+5), by integrating the derivative of the exponential in its lower limit. Integrating once more costs 1/n. Thus the degree-n fixed point for Z is affine with linear norm at most c_n≤11/34 for n≥2, even for varying λ in the [inherited range](../../research/543-smooth-second-order.md). The linear growing solution is supplied separately. The quadratic source is −det X₁ in divergence and zero in curl. Its absolute Fourier sum is A²(1−μ²) from the four signed mixed waves.

For the inflated acceleration tail let d=cT and e=T+d/2. The low-low overflow is H and the other source terms cost at most Pe+Wd+de. To bound the partial tail through m, these products use only degrees below m, while the same-degree linear term has already been absorbed in 1−c. Both c_n and n c_n decrease. Thus the induction gives displacement and velocity tails d and 17d respectively. The inflation absorbs any fixed spatial derivative since frequencies have length at most 5n in units of |p|. The equations give the time derivatives. With |X| uniformly below one, each inverse image solves the contraction q=x−s(q) on the cover. Periodicity descends to the torus, and continuity from the identity fixes J>0.

For Eulerian growth-time vorticity ω the material equation gives (Jω)′=−(λ−1)Jω in this plane. The bounded growing past and λ≥3/2 force ω=0. Therefore the pushed solution obeys the same Eulerian equations as [550](../../research/550-cold-sum-wave.md). At each finite order the pushforward has finite support and scales as O(yⁿ). The normalized homogeneous Eulerian system contracts forward at rate n−1 in the maximum norm, fixing the bounded past coefficients uniquely for n≥2. This suffices to identify the signed terms without assuming a common convergent Eulerian norm over all outputs.

## Signs and the two Fourier coefficients

Mass gives the nonzero density mode by label averaging the phase. Infall is volume weighted. Jacobi's formula gives J′=J div_x s′, hence the weight is −J′. The linear part of J′ costs v by the rank-one trace bound, and the rest costs xv by Frobenius contraction with adj X. As a sign check, for constant λ=3/2 the order-two displacement has tr X₂=−3 det X₁/7. Expanding the two pushforwards gives real mixed coefficients divided by A² of 5/7+13μ/5+2μ²/7 for density and 3/7+13μ/5+4μ²/7 for infall. These agree with the two ordered Eulerian sources. The leading 3p real coefficient divided by A is 9A²/8=0.045 in both fields.

**Reality qualification.** At fixed k, exp(−ik·s) is complex. Its Fourier coefficients at ±k need not have equal magnitude. Instead, at each amplitude degree and each exponential power m, remove the common factor (−i)ᵐ/m!. The remaining coefficient field of (k·s)ᵐ, optionally multiplied by J′, is real. Its two Fourier coefficients at ±k are conjugate. Twice the magnitude at +k is bounded by its full Fourier absolute sum. Apply the triangle inequality over m and the omitted degrees *after* this step. Equivalently the absolute convolution majorant is even in label momentum. This proves the driver's division by A with no extra two. Reality of the final observable alone would not justify that shortcut for a k-dependent integrand.

Every lattice vector jp+lq with l≠0 has transverse length at least 5√(1−μ²)>1. Pure nonzero multiples of p have length at least one. At degree two only p±q and their negatives occur, with minimum length at least √21. Projecting each seed displacement along k gives the two stated linear phase costs. The low-degree subtraction removes coefficients of the same positive majorant whose total is bounded, so no lower estimate on the physical low orders is assumed.

## Independent numerical challenge

I replayed `python3 -B -m experiments.cold_moving_wave` with one numerical thread. Separately, without importing project code, I used p=(2,0), q=(5h,5√(4−h²)), h=2μ, computing all three angles directly. I accumulated unordered degree-mode pairs with both ordered fluxes and multiplicities, rounding products and barrier solves outward on a 10⁻²¹ grid. For the tail I used x_n=11 source/[(n−1)(6n+11)], w_n=source+3x_n/2 and computed H by removing the low convolution from PW. I formed the degree-16 exponential as a product of individual monomial exponentials and bounded the scalar Taylor tail starting at power 24 by its first term divided by 1−z/25 for total argument z<2. Square roots used integer brackets at spacing 10⁻²¹. No sky data entered.

| μ | Upper bound on P+cT | H, approximate | Lower bound on (1−c)T−H−Pe−Wd−de for T=3H |
| --- | ---: | ---: | ---: |
| ±1/2 | 0.421052 | 2.05410643 × 10⁻⁶ | 1.4567 × 10⁻⁶ |
| 0 | 0.428162 | 4.72202709 × 10⁻⁶ | 3.2443 × 10⁻⁶ |

Even T=2H retains positive slack above 2.86 × 10⁻⁷ at all three angles. With the prescribed T=3H the largest normalized remainder bound occurs for infall at μ=+1/2 and is below 0.000104692. My outward enclosures for full minus exact quadratic at p+q, divided by A, agree with every displayed interval.

| μ | Density | Infall | Absolute 0.0025 decision |
| --- | ---: | ---: | --- |
| −1/2 | [0.00109203, 0.00159765] | [0.00160486, 0.00209292] | Both pass |
| 0 | [−0.00142547, −0.00089881] | [−0.00204415, −0.00147900] | Both pass |
| +1/2 | [−0.02730883, −0.02612804] | [−0.02578439, −0.02446797] | Both fail |

All six 3p controls lie in [0.0438381, 0.0440876]. The driver asserts the registered 0.0025 breach for the controls. The stronger reported 0.043 lower bound also holds on direct inspection and independent computation. These are interval calculations and analytic estimates, without a formal proof replay.

## Prior art, relevance and judgments

[Rampf, Villone and Frisch](https://arxiv.org/abs/1504.00032) establish time analyticity and a shell-crossing exclusion interval in ΛCDM. [Saga, Taruya and Colombi](https://arxiv.org/abs/2111.08836) compare high-order crossed-wave Lagrangian evolution with Vlasov simulations around collapse. [Hartmeier and Garny](https://arxiv.org/abs/2308.06096) construct time-dependent Eulerian density and velocity kernels. I found no corresponding uniform signed error certificate for these fixed 1:5 outputs in those works. Retain the result because it resolves the failure of [551](../../research/551-cold-unequal-wave.md)'s sufficient convergence test and separates invertibility from quadratic accuracy. It closes only the specified planar P2 subproblem.

- **Empirical viability remains open** for both smooth histories. The calculation assumes the single-stream Poisson closure on every generated frequency. It supplies no observational residual, realistic spectrum, multiple-species evolution, nonlinear clock bound or survey transfer.
- **Predictive superiority is unsupported.** At matched imposed linear amplitudes the restricted and flat ΛCDM histories share all decisions. This neither proves equality of their amplitudes nor tests a withheld observation.
- **Explanatory superiority is unsupported.** Ordinary GR with the same Newtonian limit, periodic cold fluid, irrotational growing boundary, wave geometry and growth-rate bounds recovers the certificate. Flat ΛCDM supplies a vacuum density and the restricted history supplies its rolling law, normalization and transition. The change of coordinates derives none of these inputs or the preparation.
