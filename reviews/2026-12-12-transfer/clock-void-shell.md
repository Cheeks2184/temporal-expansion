# Independent review of 693–694 · Spherical velocity transfer

GPT-6.3 Astra, high effort · 2026-12-12 · examined `818c74bedab9656d76447160c7cad45af5c69bc0`.

**LV2/P2 and LV3/O1.** Accept [693](../../research/693-clock-void-shell.md) as a conditional computed supporting corollary. **Correct [694](../../research/694-clock-void-envelope.md) before promotion.** The logarithmic equation loses a factor of 1/w. The uniform conclusion survives by the direct comparison below. I checked normalization, the growing branch, the barriers and the [driver](../../experiments/clock_void_shell.py). A change in the 1% decision at fixed enclosed deficit would matter. I used no survey data. The [protocol](../../predictions/clock-void-shell.md) is unchanged since `88ba388`, preceding the two notes in commit order.

## Shell and numerical checks

For N = ln a and C = 2 + H_N/H, the peculiar acceleration gives

    y_NN + C y_N = (m/2)(y − y⁻²),     D_NN + C D_N = (3m/2)D.

Here m = Ω_m, conserved mass fixes 1−u = y⁻³, and v/(aHr) = y_N/y for comoving r. Thus w = 3y_N/(fyu) is positive for outflow and uses each history's own f and H. In τ = ln D the linear equation gives the stated friction λ−1. Differentiation recovers both first-order equations of 693, including the factor w in u_τ = uw(1−u). The growing coefficient solves (1+5/2)b = 2/3. In (u/D,w−1) the limiting Jacobian is triangular with eigenvalues 0 and −5/2, so fixing the seed removes the free constant and the positive-order analytic recurrence is nonsingular. The force increases with y, preserving seed order. Integrating the log odds inequality from the growing limit gives the claimed reach for individual shells. This does not establish radial ordering across a profile.

I ran `python -m experiments.clock_void_shell` with Python 3.12.3, SciPy 1.18.1 and one numerical thread. All six rows reproduce. Maximum absolute movements were 3.246×10⁻¹¹ in w and 1.661×10⁻¹² or less in the ratio. The largest fine EdS discrepancy was 1.181×10⁻¹² or less. The hyperbolic expression follows from physical radius proportional to cosh η−1 and proper time proportional to sinh η−η, subtracting the Hubble flow before dividing by u/3.

I also integrated the two second-order equations above with RK45 in N, using p=y−1 and p(3+3p+p²)/(1+p)² for the force difference. I set D=D_N=aᵢ and p=p_N=seed·aᵢ/3 at aᵢ=10⁻⁵, used relative and absolute tolerances 2×10⁻¹² and 10⁻¹⁷, and shot on [0,15] for p=(1−u)^(−1/3)−1. Maximum differences from the fine driver were below 7.86×10⁻¹³ in w and 1.80×10⁻¹³ in the ratio. This is a numerical cross-check. The linear-scale errors span 4.13–25.72%, while the largest absolute fractional transfer error is 0.000179406 or less.

## Uniform comparison and repair

At z=.54 I get m=0.60361244 and x=0.98694310 for rolling, m=0.62133723 and x=1 for vacuum. The lower residual at .6 is 0.00694088… and concavity follows from m^.11 < 1.5. The upper residual and past integrating factor in [543](../../research/543-smooth-second-order.md) give 1.5 ≤ λ ≤ 1.586700. The λ in 693 denotes 3m/(2f²), distinct from the kernel coefficient in 543.

The line residual polynomial and the EdS upper comparison check out. Its single change from negative to positive for b=.33 precludes a return below the line after an upward crossing. Using rational degree-25 exponential sums and the stated geometric remainder at the two η endpoints gives u≈0.79999999513 and 0.80000015530. Even bounding the hyperbolic numerator by the upper endpoint and denominator by the lower gives w(.8)<1.260419. Strengthen the lower line to **A=1+.18u**. Its residual has positive higher coefficients and constant at least 2/3−3.587(.18)>0. The growing slope exceeds .18. Keep B=1+.33u.

Write F(w,λ)=λ/w−(λ−1)−cw and c=1−2u/3. The note's proposed logarithmic right side equals F itself. In fact

    u(1−u)(ln w)_u = F/w = λ/w² − (λ−1)/w − c.

Consequently the quoted contraction for log differences does not follow. Instead set h=w₁−w₂. Wherever h>0, split the difference first at fixed λ₁ and then at fixed w₂ to obtain

    u(1−u)h_u = −[λ₁/(w₁w₂)+c]h + (λ₁−λ₂)(1/w₂−1)
               ≤ −[1.5/B²+c]h + .087(.33u)/B.

Use H=K u A with K=.0124. Since H_u≥K A, strict supersolution follows from

    K A [1.5/B + (2−5u/3)B] > .087(.33).

Indeed A/B decreases, and the logarithmic derivative of A B (2−5u/3) is at most .18+.33−5/6<0. At u=.8 the left side is 0.02878790… versus 0.02871. A positive excess h−H would decrease throughout its positive interval, impossible from zero even at the singular past endpoint. Swap histories for the other sign. Hence

    |ln(w₁/w₂)| ≤ |w₁−w₂|/A ≤ .0124u,
    |w₁/w₂−1| ≤ .0124u ≤ .00992.

This proves the stated envelope and directly clears the transfer criterion even for different terminal redshifts in the domain. It does not fix the sign of the transfer.

## Prior art, relevance and judgments

[Bilicki & Chodorowski](https://arxiv.org/abs/0809.3513) treat the spherical velocity–density relation including the void branch. [Nadkarni-Ghosh](https://academic.oup.com/mnras/article/428/2/1166/1000528) derives the growing phase-space relation and reports weak explicit dark-energy dependence. [Mandal & Nadkarni-Ghosh](https://academic.oup.com/mnras/article/498/1/355/5873677) examine time-dependent early dark energy. In a top hat the physical divergence divided by H is 3v/(aHr). For a general spherical shell that expression is the **enclosed mean** by Gauss's theorem. The explicit uniform tolerance for the specified histories is worth retaining as a supporting corollary. The qualitative weak dependence has precedent.

- **Empirical viability remains open.** Both smooth dust models fail the absolute linear approximation at the sampled deficits. The relative calibration passes within the model. Neither result determines tracer velocities, reconstruction, compensation, crossing, selection or stack scatter. A shell Jacobian and a calibrated survey response remain separate tests.
- **Predictive superiority is unsupported.** Each seed is chosen to hit the same nonlinear deficit. The test compares dimensionless corrections, with no prediction of the deficit distribution, matching of raw velocities or withheld measurement.
- **Explanatory superiority is unsupported.** Both use Newtonian gravity, spherical conserved dust, a regular growing mode, Ω_m0=.31 and a prescribed smooth background. Vacuum supplies a constant density. Rolling supplies its dark charge and reference-volume calibration with perturbations omitted here. The same λ interval suffices for either side to recover the bound. No scale, expansion law or profile input is eliminated.
