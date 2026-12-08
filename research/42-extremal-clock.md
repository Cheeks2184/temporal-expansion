# What does an independently identified extremum buy a clock network?

**Question and decision rule.** Retain the continuum of labelled mirrors, signed optical seconds, bounded half-echo error η, bounded log-frequency-ratio error δ, known period B and fixed positive derivative budgets K,M of the [marked-clock experiment](41-clock-ring-precision.md). Add independent knowledge that the reference clock is a lapse maximum, with no calibration of its second derivative. The baseline has cube-root error from either noise source. A better general upper bound and two rings sharing a record at its predicted error scale would establish the gain and its limit. A pair that needs a nonzero reference slope fails this test. This is a synthetic measurement design. Classical stable differentiation supplies the regularization idea. [Ramm and Smirnova](https://math.k-state.edu/~ramm/papers/441.pdf)

In the stationary intrinsic metric the signed log lapse f has f(0)=f′(0)=0, and R(0)=−2f″(0)/c². The target curvature is in inverse square metres for c in metres per second. No gravitational dynamics, external spatial ruler or independent remote-clock lap measurements enter. Spatial relabelling and periodic resynchronization preserve the observations and the target. Reversing f interchanges maxima and minima.

## Choosing the echo spacing

On the periodic lift, a zero of f″ lies within B/2 of any point. Thus |f″|≤MB/2. Taylor expansion of f′ at s±u also gives |f″(s)|≤K/u+Mu/2. Set H=min(MB/2,√(2KM)); it has units s⁻². Extremality gives |f′(s)|≤H|s| near the reference.

For each target ±h, choose a mirror whose reported signed coordinate differs from the target by at most η. Continuum coverage ensures existence even with discontinuous errors. Its true coordinate differs by at most 2η. For h≥2η the corresponding change of f is bounded by 2Hη(h+2η). The central sum of the two log readings divided by h² therefore has error at most

    Mh/3 + 2δ/h² + 8Hη/h.

The first term is the third-derivative remainder. Take h=max((δ/M)^(1/3), √(Hη/M)). For sufficiently small budgets this lies inside the identified arc and satisfies h≥2η. The worst error in f″ is O(M^(2/3)δ^(1/3) + √(MHη)). At exactly zero noise one takes the ordinary second derivative. The bound needs only a stationary point at the reference.

## A timing ambiguity even with a unique fastest clock

Let k=2π/B. Choose q>0 with q/k<K/4 and qk<M/4, and let f₀=q(cos(ks)−1)/k². It has a unique maximum at zero modulo B and f₀″(0)=−q. Choose a smooth odd bump ψ supported on [−1,1], |ψ|≤1 and ψ′(0)=1. For example use ψ(u)=u exp(−u²/(1−u²)) inside the support and zero outside. Inside a period centred at zero set

    w=C√(qη/M),     F(s)=s+ηψ(s/w),     f₁(s)=f₀(F(s)).

Extend F as a degree-one lift. For fixed large C and sufficiently small η, w<B/2, |F−s|≤η and F′>0. Assign the label x optical position x in the first ring and F⁻¹(x) in the second. Reporting x is allowed in both, and their exact redshifts agree label by label. Each ring can have vanishing synchronization offset. The unique maximum remains at label zero.

Outside the bump all bounds are inherited. Inside, |F|≤w+η, |f₀′(F)|≤q(w+η), and |f₀″|≤q. In the chain rule for f₁‴ the two new terms are bounded by 3q(1+O(η/w))η‖ψ″‖∞/w² and q(w+η)η‖ψ‴‖∞/w³. Their sum is at most a bump-dependent constant times M/C². The base third derivative and first derivative retain slack as η/w→0. Yet the f″ gap at zero has magnitude q(2η/w+(η/w)²). Any estimator on the common record incurs at least half this gap in one ring. This proves a square-root timing lower bound at fixed B,K,M, even with exact redshifts and positive scalar curvature in both rings.

## Vertical ambiguity and scope

With exact echo coordinates keep f₀ above and compare f₀−δ(1−cos(ns))/2, with n the largest positive harmonic of k below or equal to (M/δ)^(1/3). The reported f₀ values fit both rings, each with the same unique maximum. The added slope vanishes in the small-budget limit and the added third derivative is at most M/2. Their curvature gap in log-lapse units is δn²/2. The two separate ambiguities coexist as lower bounds on the combined-budget experiment, since each also obeys the other error allowance. A maximum and a sum of two positive rates differ by at most a factor of two.

For fixed B,K,M the optimal exponents are therefore 1/2 in timing and 1/3 in log redshift. Multiply the f″ error by 2/c² for scalar curvature. This result specifies neither an exact minimax constant nor a stochastic error bar. The continuum and independent extremum calibration matter. Inferring the location of the fastest clock from noisy redshifts changes the observation model.
