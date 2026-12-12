# Independent review of the perpendicular cold sum wave

**LV2/P2 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [550](../../research/550-cold-sum-wave.md) and [the driver](../../experiments/cold_sum_wave.py) at `ec90560ed5a1fb6fb543afa9a2bba12d597620bc` against [registration 7779852](../../predictions/cold-sum-wave.md). **Accept as a conditional proved-math and computed supporting corollary.** An invalid comparison for varying λ, failure to control the infinite tail at A=0.2, or a missing Fourier factor could reverse the decision. All three checks pass. The error is full minus exact quadratic, divided by one incoming linear amplitude. Both fields have a negative correction of magnitude below 1/400 at each registered amplitude.

## Time comparison and signs

From [543](../../research/543-smooth-second-order.md), 3/2 ≤ 3m/(2f²) ≤ (3/2)m^(−1/6) < 11/6 since 100·9⁶ < 31·11⁶. The λ here is the coefficient in [549](../../research/549-all-order-cold-growth.md), distinct from the second-order response in 543. At each earlier time factor out the **running** amplitude A(τ)=A exp(τ−τ_eval) to power n. The normalized homogeneous matrix has positive off-diagonals and both row sums 1−n. Its propagator preserves order and contracts the maximum norm by exp[−(n−1)Δτ]. Bounded past data thus give no extra term.

For upper source bounds s,t the constant pair d=(s+u)/n, u=maxₗ (ls+nt)/[(n−1)(n+l)] has first residual zero and second right-hand side

    [λs + nt − (n−1)(n+λ)u]/n ≤ 0.

The derivative of the maximized expression with respect to l has sign s−t, including for negative sources. Taking lower sources and a minimum reverses the inequality. This argument permits arbitrary time variation across the interval. The driver rounds *after* solving for the pair. The enlarged box encloses the solution even if its rounded corner alone no longer satisfies the coupled residual inequalities.

Each positive or negative unit seed has weight 1/2. At (1,1) the two ordered quadratic contributions give S=1/2, T=0. For constant λ=3/2 my real cosine coefficients in density and normalized infall U=Θ/f are respectively

    degree 2     5/7,          3/7
    degree 4    −173/1155,   −73/385.

Here positive U denotes infall. Reality and inversion symmetry double the positive complex coefficient, with no extra factor from the different wave (1,−1). Each lattice step flips the parity of j+l. The subtraction therefore starts at degree four and uses 2A^(n−1) after normalization. The two conjugates already cost at least the real amplitude divided by √2 in the weighted shell, so the normalized tail charge is √2 T/A.

## Independent closure

I replayed `python3 -B -m experiments.cold_sum_wave` with one numerical thread and checked that all twelve displayed intervals enclose the rational results before float conversion. Separately I generated outputs in the wedge x≥y≥0 with x+y≤n and x+y congruent to n modulo two, excluding zero. For each output k I enumerated signed p at order i and inferred q=k−p at order n−i. I used α=(k²+p²−q²)/(2p²), β=k²(k²−p²−q²)/(4p²q²), exact rational interval products and both components of the inverse matrix at all source and λ corners. All 1,624 component intervals through order twelve fit inside the driver's enclosures. I checked the pinned source directly as the working copy advanced.

To avoid reliance on subtracting nearly equal roots I bounded 1/|k| from above by (floor(10¹⁵/|k|)+1)/10¹⁵ using integer square roots. Wedge multiplicities are four on axes and diagonals and eight elsewhere. At inflated amplitude 0.20002 I tested the following trial values directly in the tail inequality. P and H are rounded up and slack down.

| N | P upper | H upper | T chosen | Lower bound on T−γ(H+2PT+T²) |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 0.511585472 | 0.000131397598 | 0.000175 | 3.53×10⁻⁷ |
| 10 | 0.511604637 | 0.000015028875 | 0.000019 | 4.13×10⁻⁸ |
| 12 | 0.511606665 | 0.000001755569 | 0.00000214 | 2.98×10⁻⁹ |

The shell bounds apply uniformly after scaling each degree at earlier times by exp[n(τ−τ_eval)]. The retarded integral gives n/[2(n−1)]≤γ above N. Summing through m uses only the tail through m−1, starting from zero. This proves the bound by finite induction before taking the monotone limit. Removing the inflation absorbs every fixed power of n. In particular unweighting the gradient estimate costs at most n and integrating in τ cancels it, bounding the accumulated Lipschitz norm by P+T. The flow argument of 549 applies even though 2A exceeds 1/e.

At N=12, using √2 < 1.41422, my independent enclosures at A=0.2 round outward to [−0.001391, −0.000993] and [−0.001730, −0.001401]. Degree ten already suffices. Degree eight leaves both **budget** tests inconclusive although infall already has a definite negative sign. At A=0.1 the respective trial tails 1.7×10⁻⁷, 4.7×10⁻⁹ and 2×10⁻¹⁰ give positive slack and pass both tests at every order shown. These are arithmetic checks, without formal proof automation.

## Prior art, relevance and judgments

[Hartmeier and Garny](https://arxiv.org/abs/2308.06096v1) derive Eulerian density and velocity kernels for general expansion histories. [Saga, Taruya and Colombi](https://arxiv.org/abs/1805.08787v2) study crossed waves and high-order Lagrangian convergence near shell crossing against simulations. I found no matching uniform signed Eulerian remainder for this harmonic in those works. Retain 550 because it resolves the selected wave beyond the coarse radius in 549. Other harmonics, initial spectra and an EdS substitution require separate estimates.

- **Empirical viability remains open** for the restricted and flat ΛCDM histories. The test controls one synthetic mode in smooth-background Newtonian dust. It supplies no physical launch distribution, relativistic or multispecies error, or observed survey residual.
- **Predictive superiority is unsupported.** Both clear the same approximation threshold at matched linear amplitude. Their nonlinear predictions need not coincide. No held-out measurement was scored.
- **Explanatory superiority is unsupported.** Ordinary GR in the same Newtonian limit reproduces the argument from the prescribed expansion, Poisson coupling, periodic irrotational cold fluid and retarded growing preparation. Flat ΛCDM supplies its vacuum density and the restricted branch its dark normalization and transition. The bound derives none of these inputs or the special two-wave state.
