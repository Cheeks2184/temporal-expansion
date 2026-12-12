# 543 · A uniform angular error bound for the second-order density kernel

**LV2/P2.** [Protocol 1eddc4c](../predictions/acoustic-second-order.md). Take a single Newtonian irrotational pressureless fluid before shell crossing with smooth dark background. Use the rounded history of [541](541-acoustic-growing-bound.md) and flat ΛCDM at the same Ω_m0=0.31. Extend the growing boundary into dust domination. This deliberately changes the closure of [463](463-nonparallel-cold-kernel.md), which supplied scale-dependent linear histories and finite launches. Compare the time-dependent kernel construction of [Fasiello, Fujita and Vlah](https://arxiv.org/abs/2205.10026).

## A pair of barriers for linear growth

Use N=ln a, primes for d/dN, m=Ω_m, x=−w_dark and c=2+H′/H=1/2+3x(1−m)/2. Both histories have 0.31≤m<1, 0.85≤x≤1, m′=−3xm(1−m). Let D/a→1 be growing dust, g=3m/2 and f=D′/D. The growth equation is f′+f²+cf=g. Throughout a≤1,

    m^(7/12) ≤ f ≤ √m.

For a trial y=m^γ the residual (g−y²−cy−y′)/y is

    h=1.5 m^(1−γ)−m^γ−0.5+(3γ−1.5)x(1−m).

At γ=1/2 it is (√m−1)/2<0. For γ=7/12 substitute the minimum x=0.85. The resulting h is concave in m since its second derivative has the sign of m^(2γ−1)−1.5. It is zero at one and positive at 0.31, using 0.31^(5/12)>0.61 and 0.31^(7/12)<0.51 by integer powers. The sign transfers to f−y by the integrating factor for (f−y)′+(f+y+c)(f−y)=yh with the bounded past condition. D and D′ are positive by the cooperative growth equation.

## Removing the potentially large scale ratio

For nonzero input magnitudes p,q and cosine μ define α=1+μ(p/q+q/p)/2 and β=μ(p/q+q/p)/2+μ². Here β is the ordinary Euler kernel, unrelated to the acceleration coefficient, which is zero. For the symmetric mixed density X and velocity V use

    X′=V+α f D²,      V′=−c V+g X+β f²D².

Eliminating V with L=∂_N²+c∂_N−g gives LX=D²[(g+f²)α+f²β]. Since L(D²)=(g+2f²)D², the fastest growing solution is

    X/D²=α+(β−α)λ,     L(D²λ)=f²D²,      λ→2/7.

No free primordial quadratic mode is supplied. The density-kernel difference from EdS is (1−μ²)δ, δ=2/7−λ. All dependence on p/q cancels. The antiparallel zero-output value refers to the continuous kernel limit. This is an absolute difference, since the reference can vanish.

## Positive comparison

    L(D²δ)=(3/7)(m−f²)D².

The forcing is nonnegative and bounded by (1−m)D²/14. Indeed m−f²≤m(1−m^(1/6))≤(1−m)/6 by summing six powers of m^(1/6). Since (ln(1−m))′=3xm≥0.7905, one has 1−m≤0.69 a^0.79. The trial supersolution U=C D²a^0.79 satisfies

    LU/U=0.79²+0.79(4f+c)+2f²+g > 0.79²+0.79×3.37+0.96.

For the middle bound minimize the concave lower function 4m^(7/12)+0.5+1.275(1−m) at the endpoints, using 0.31^(7/12)>0.5. Therefore C=0.01161 suffices. Positivity of the retarded solution for L follows from the nonnegative off-diagonal entries of its first-order system in value and derivative. To take the infinite-past limit one may divide by D, obtaining (L(Dv))/D=v″+(2f+c)v′. Both comparison functions divided by D and their derivatives vanish toward the past for the regular growing solution. Integrating twice preserves the forcing order and excludes a homogeneous D contribution.

Thus 0≤δ≤0.01161 a^0.79. At incoming real cosine amplitudes A≤0.2 the normalized difference is bounded by **0.002322**, below 0.0025 for either history. This is conservative. The EdS coefficient is lower than the actual density response at noncollinear angles in this closure.

**Judgments.** Conditional proof pending independent challenge. The result supports a common shortcut over the entire angular domain in the reduced system. It does not bound radiation, massive species, relative streaming, primordial terms, nonlinear dark stress or higher perturbation orders. No survey vector, predictive preference or origin of the dark law follows. In particular the linear error of 541 cannot be substituted for an error bound on second-order forcing.
