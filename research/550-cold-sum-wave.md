# 550 · All omitted orders at a perpendicular sum wave

**LV2/P2.** [Protocol 7779852](../predictions/cold-sum-wave.md). Use two orthogonal equal-length growing cosines in the Newtonian system of [549](549-all-order-cold-growth.md). Their positive linear amplitude at the evaluation epoch is A. Index generated modes by integers (j,l) along the two inputs, in units of the common length. Both backgrounds of [543](543-smooth-second-order.md) have λ=1.5Ω_m/f² between 3/2 and 11/6, using (0.31)^(−1/6)<11/9. Use the entire coefficient interval at every time.

## Low-order comparison without a time grid

Factor Aⁿ from each complex Fourier coefficient at degree n. Denote the remaining density and normalized infall by X,U, with seed 1/2 in each of four signed modes. For the convolution sources S,T of 549 computed from lower degrees,

    X′=−nX+U+S,    U′=λX−(n−1+λ)U+T,

where prime is the growth-time derivative. Bound S,T by interval arithmetic on all ordered pairs. For their two upper endpoints s,t take the maximum over λ endpoints of

    u=(λs+nt)/[(n−1)(n+λ)],     d=(s+u)/n.

The fraction is monotone or constant in λ. Hence (d,u) is a constant supersolution of this cooperative system for every allowed λ. Use both lower endpoints and the minimum for a subsolution. The past boundary incurs no unknown transient since the homogeneous norm damps at rate n−1 and the normalized retarded solution is bounded. All low orders are solved independently of convergence of the full series. Zero outputs are omitted.

## Replacing the high-order majorant

Inflate A by a factor 1.0001 before evaluating the weighted shell bounds b_i through degree N. Write P=Σ_{i≤N} b_i and H=Σ_{i,j≤N,i+j>N} b_i b_j. For γ=(N+1)/(2N), seek T≥0 such that

    γ(H+2PT+T²) ≤ T.

The recursion of 549 costs at most γ above order N. Every truncated tail through order m>N only uses degrees through m−1, so induction bounds it by T. This proves summability. Undoing the amplitude inflation pays for arbitrarily many fixed spatial derivatives. The same argument controls the integrated velocity gradient and gives an invertible flow. In particular A=0.2 can pass even though the original 1/e test misses it.

For the real cosine at (1,1), the two complex coefficients together contribute at least their summed magnitude divided by √2 to the shell norm. Thus the entire uncomputed remainder divided by A costs at most √2 T/A. Add this signed uncertainty to the interval sum of orders 4,6,…,N after restoring the real factor two. Odd degrees cannot contribute by lattice parity. These bounds are for full minus *exact* second order, without an EdS replacement.

| A | N | Density error / A | Infall error / A |
| ---: | ---: | --- | --- |
| .1 | 8 | [−.000173, −.000124] | [−.000216, −.000175] |
| .2 | 8 | [−.002607, +.000224] | [−.002946, −.000184] |
| .1 | 10 | [−.000170, −.000126] | [−.000214, −.000177] |
| .2 | 10 | [−.001509, −.000874] | [−.001848, −.001282] |
| .1 | 12 | [−.000170, −.000126] | [−.000214, −.000177] |
| .2 | 12 | [−.001391, −.000993] | [−.001730, −.001401] |

Run python -m experiments.cold_sum_wave. The [driver](../experiments/cold_sum_wave.py) uses rational barriers rounded outwards at 16 decimal places and integer-root enclosures for lengths. It checks the tail inequality directly. At A=.2 the degree-eight bounds are inconclusive for both fields. Degrees ten and twelve prove absolute errors below 0.0025 and a negative correction for both amplitudes and histories.

**Judgments.** Conditional proved-math supporting corollary after [independent challenge](../reviews/2026-12-12-transfer/cold-sum-wave.md). Two nonparallel waves admit a controlled all-order Newtonian continuation at these amplitudes. This is a specific observable, not a uniform truncation allowance for other modes or an assertion about the survey distribution of initial waves. The full Einstein, dark and other species have no corresponding nonlinear bound here. Both backgrounds clear the same screen without a ranking or a derivation of the input law.
