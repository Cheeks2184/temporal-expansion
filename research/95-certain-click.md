# How much mean energy buys a quiet window before a certain click?

At 5bd23ea the baseline in [note 68](68-positive-click.md) bounded the maximum early click probability by using one quiet interval and the energy expectation. Require a certain click at T and ask whether the optimal exponential coefficient exists and whether the earlier one-sided bound can be approached. Refuting a proposed bound needs an autonomous semibounded generator, a preparation and a single fixed effect with a smaller earlier maximum at the same mean energy. Work in seconds with energy measured above the spectral bottom in angular frequency units. No spatial localization, control cost, repeated monitoring or externally timed switching enters this optimization. [Analytic lower-half-plane method](https://arxiv.org/abs/2309.03625v1)

Let 0<d<D be the nearest and farthest separations of the early window from T. At mean excitation budget Ω, let M(Ω) be the infimum over experiments of the maximum early probability. For d=1 s, D=2 s the optimal asymptotic coefficient satisfies

    2.51520 s ≤ lim_{Ω→∞} [−log M(Ω)]/Ω ≤ 40π/(21 log 3) s < 5.44687 s.

The earlier one-interval argument gave an upper coefficient 4π s. The limit here concerns experiments allowed to vary with the budget.

## Reduction to a positive energy distribution

Purify the preparation and tensor the effect and generator with the ancillary identity. At T the unit vector ψ has effect expectation one, so it lies in the eigenspace at one. Positivity gives A≥|ψ⟩⟨ψ|. Thus any earlier reading at T−s is at least |φ(s)|², where φ(z)=∫exp(−izk)dμ(k) for the spectral probability μ of ψ, supported on [0,∞). Conversely each such μ gives equality using multiplication by k on L²(μ), ψ=1 at T and its rank-one projector. One can add an unoccupied level at zero to fix the energy origin. Thus M is exactly the infimum of sup over [d,D] of |φ|². Only this survival amplitude needs the symmetry |φ(−s)|=|φ(s)|. Generic effects can have asymmetric readouts.

Independent tensor products add mean energies and multiply survival amplitudes pointwise. Consequently −log M is superadditive and nondecreasing. For each u>0 use floor(Ω/u) independent near-optimizers at budget u. Taking logarithms shows that the limiting coefficient exists and equals the supremum of −log M(u)/u, once a finite linear upper ceiling is established.

## A ceiling from both edges of an analytic strip

Write ℓ=−log max over [d,D] of |φ|. For y>0 put L(y)=−log φ(−iy). The tilted positive measure gives |φ(x−iy)|≤exp(−L(y)), L is nondecreasing, and Jensen gives L(y)≤Ωy. On the real axis the two quiet bands [−D,−d] and [d,D] contribute the same bound exp(−ℓ), and |φ|≤1 everywhere. In a strip of height H the Poisson bound on log modulus at −iy gives

    L(y) ≥ ℓ B(y) + (y/H)L(H),
    B(y) = (2/π)[atan(cot(πy/2H)tanh(πD/2H))
                  −atan(cot(πy/2H)tanh(πd/2H))].

Indeed B is the paired-band mass of the bottom strip Poisson kernel sin(πy/H)/[2H(cosh(πx/H)−cos(πy/H))]. The upper boundary has total weight y/H. Regularization of log modulus accommodates zeros. This calculation uses the same analytic strip at all y for fixed H.

Since L(y)≤L(H), division by 1−y/H and passage to the top gives L(H)≥ℓ[tanh(πD/2H)−tanh(πd/2H)]. At the bottom use L(y)/y≤Ω. There B(y)/y tends to [coth(πd/2H)−coth(πD/2H)]/H. Combining both endpoints yields

    Ω ≥ (2ℓ/H)[csch(πd/H)−csch(πD/H)].

For d=1 s, D=2 s take H=π/log 3 seconds. The two hyperbolic cosecants are 3/4 and 9/40. Taking twice ℓ for the probability exponent gives the displayed upper bound and establishes finiteness at every budget.

## A realizable preparation

Set ν=2π/(D+d), r=sec(πd/(D+d)) and θ=νs/2. The Dolph–Chebyshev window uses Tₙ(r cos θ)/Tₙ(r), with Tₙ the first-kind Chebyshev polynomial. To realize it as a probability characteristic function up to phase, multiply diag(exp(iθ), exp(−iθ)) by the symmetric matrix with diagonals r and off-diagonals √(r²−1). Its determinant is one and its trace is 2r cos θ, hence its nth power has trace 2Tₙ(r cos θ). Expanding that trace in closed walks gives nonnegative coefficients at indices −n,−n+2,…,n. Swapping the two states makes the coefficients symmetric. Shifting the indices by n gives a positive energy distribution on 0,ν,…,nν of mean nν/2. [Dolph's original window construction](https://doi.org/10.1109/JRPROC.1946.225956)

The maximum early amplitude equals 1/Tₙ(r) because r cos θ lies in [−1,1] and attains both endpoints. The rate for these preparations tends to 4 acosh(r)/ν. The [offline replay](../experiments/certain_click.py) generates the nonnegative spectral weights and checks the maximum by direct summation. A sharp coefficient for arbitrary positive measures, or a fixed apparatus with its own preparation constraints, remains open. The reflection and the preparation reduction use exact certainty at T.
