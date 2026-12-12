# 709 · The best one-site preparation for a positive finite band

**LV2/P1 and P4.** [Protocol 7183a1e](../predictions/clock-quartet-band.md). Use [705](705-clock-quartet-uncertainty.md)'s radiation-slice canonical prescription. At a single marked location take the averaged displacement δq−μ δr/ṙ and rate perturbation, with respective intervals of half-widths D=μ/(5H) and U=μ about zero. The first is the leading excursion from the radiation endpoint in [165](165-restricted-early-interactions.md), used here as a declared diagnostic. It need not be the analytic radius in the coupled theory. The second requires a rate between zero and twice the background. These are separate measurements on the same state. Neither alone tests timelikeness.

## Resolution and concentration

Use the product of three Fejér kernels on the physical torus of side L, each |Σ_{j=0}^{n−1} exp(ijθ)|²/n with θ the corresponding angle, n≥2. Average in normalized volume. The coefficients are products of (1−|m|/n)₊. The squared sum in one dimension is S=(2n²+1)/(3n). The radiation-slice commutator at a single point has magnitude

    c=(S³−1)/(L³ Z),    Z=(1+x)^(3/2).

The subtraction removes the fixed homogeneous pair. The corner wavenumber is K=2π√3(n−1)/L. The window remains positive as the torus grows at fixed K and has peaks of physical width of order L/n. It has tails, rather than compact spatial support.

By canonical reduction the two quadratures act like one position and momentum with Planck constant c, tensored with spectators. Use the [Landau–Pollak concentration problem](https://www.math.ucdavis.edu/~saito/data/ONR15/PSWF-II.pdf). If P,Q are the two interval projections then PQP on the first interval, scaled to [−1,1], has kernel

    sin[b(s−t)]/[π(s−t)],      b=D U/c.

Let λ be its top eigenvalue. The maximum of the smaller success probability is (1+√λ)/2. The upper bound follows from the projection inequality used in [640](640-clock-resolution-global.md). For attainment take a normalized top eigenvector v in P and add Qv/√λ, normalizing the sum. Each projection then has the claimed probability. The same .99 target and full-width product 4b≈10.82 appear in [Lin et al., Table II](https://arxiv.org/pdf/2605.04484v2). The eigenvalue increases strictly with b because the Fourier transform of a nonzero function supported on the interval cannot vanish throughout a frequency interval. Continuity follows by uniform kernel continuity, with limiting norms zero and one. The construction permits arbitrary normal states. The extremizer need not have finite energy. Away from the threshold on the passing side, smooth rapidly decreasing approximations attain the strict probability requirements by norm continuity.

## Rational certificate

Run python3 -m experiments.clock_quartet_band. The [driver](../experiments/clock_quartet_band.py) brackets λ=.98² by

    11083/4096 < b_critical < 5543/2048.

Multiply the kernel by π and expand through degree 30 in s−t. The absolute operator error is bounded by 2b(2b)³²/33! by integrating the cosine Taylor formula through degree 31 over unit frequency fraction and using the interval length. The polynomial kernel with coefficient matrix A acts within the monomials through degree 30 and vanishes on their orthogonal complement. Its quadratic form on the coefficient vector is GAG, with G the Gram matrix. Even and odd blocks separate. The driver tests positive definiteness of cutoff times G minus GAG by rational elimination, enclosing π between 3.1415926 and 3.1415927 and adjusting the cutoff for the operator error. A negative pivot witnesses a strictly negative direction. Each bisection decision was certified. This is exact arithmetic for the spectral comparison, not a machine-checked proof of the physical reduction.

At the rounded [703](703-clock-quartet-benchmark.md) inputs,

    (K_max/H)³ = μ² Z (2π√3)³ (n−1)³ / [5 H⁴ b_critical (S³−1)].

Numerical conversion gives 13.8256–13.8270 at n=64 and 14.0467–14.0481 in the large-volume limit, where (S³−1)/(n−1)³ tends to 8/27. At both resolutions K/H=1 and 10 pass the one-site existence test while 20, 100 and 10⁶ fail it. The large-volume statement concerns the limit of finite-volume optima. It does not construct one infinite-volume state.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-band.md). The failure uses a supplied linear canonical theory and a specific preparation requirement. Allowing a larger interval, a different filter, a fluctuating homogeneous sector or a different measured variable changes the problem. This is neither a physical ultraviolet cutoff nor evidence that the particles of the thermal plasma probe this dark frequency. A matched GR scalar with the same Hessian ties at equal inputs. No tested likelihood, predictive preference or independent derivation of scales follows.
