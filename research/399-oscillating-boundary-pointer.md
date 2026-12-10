# 399. Which lags can a periodic boundary instrument prepare?

**LV1/D49.** Test an autonomous harmonic pointer attached to the two outer readings of the normalized clock action. A real oscillator accumulates abbreviated action ∮p dx on a closed excursion even though its full principal action over a period is zero and its net displacement vanishes. Require a solution of the gravitational and oscillator endpoint equations at the same proper duration. Distinguish an ensemble that fixes one lag on each slab from a preparation that fixes the same lag on the whole sequence. The comparison uses the same normalized Einstein action and identical apparatus. [Cyclic instrument](398-boundary-lag-pointer.md) · [Normalized-gravity minisuperspace](https://arxiv.org/abs/1401.8113)

## The oscillator fixes an energy

Use the notation and expanding flat branch of note 398. Let A=D+mJ, L(V)=V/√(V²+U²) and W(V)=D+mJL. Add the positive-inertia oscillator action S=∫(p dx−E dτ) to the numerator, with E=p²/(2I)+Iω²x²/2, I,ω>0, x_i=0 and x_f=δ=mT−Δθ. It represents an endpoint principal function in dust time; it adds no independent bulk stress. The pointer coordinate is real and dimensionless, I has inverse-energy units and ω has energy units. The numerator uses a single action on the joined slab, with an intermediate pointer position integrated by stationarity. An identification with the instantaneous lag at every intermediate slice would define a different apparatus.

At fixed lifted lag on an individual slab, the common endpoint variation is (A−E)dT. Thus E=A. Choose the initial momentum positive. Write X=√(2A/I)/ω for the amplitude. We first choose any fixed I,ω with X greater than the common lag bound of note 398. This is an open inequality on apparatus constants. At a positive outward crossing of x=δ,

    p_f(δ)=√(2IA−I²ω²δ²),       ωT=2πn+arcsin(δ/X).

The normalized endpoint budget is 6M²∫H²V dτ=∫p dx−Jδ. The oscillator identity d(xp)/dτ=2(p²/I−A) gives ∫p dx=AT+p_fδ/2. The gravitational constraint and its derivative on the expanding branch give

    V̇²=3V(W+RV)/M²,       (2M²/3)V̈=W+VW′+2RV.

Subtract the integrated second identity from the endpoint budget and use V L′=L(1−L²). Its exact equivalent is

    (2M²/3)(V̇_f−V̇_i)=mJ∫ L(1−L²)dτ + p_fδ/2.                 (1)

These equations impose the global quotient condition as well as the local lapse and clock equations. Their signs use the oscillator action added in the numerator; F=−S in the subtraction convention of note 398.

## A stationary sequence at bounded terminal speed

Let B denote a positive trial upper bound on terminal speed u=V̇_f and v denote the final volume. For each v and 0≤u≤B set

    R(v,u)=M²u²/(3v²)−W(v)/v.

The density W(V)/V is strictly decreasing, so every such pair gives an expanding segment from Vᵢ to v, with an integrable turning endpoint for u=0. Proper duration, lag and the integral in (1) are continuous, also at u=0; note 398 bounds the integrable endpoint by the dust square root. At v large compared with B in these fixed units, R≤0 and the initial speed is at most √(3Vᵢ W(Vᵢ))/M. The integral on the right of (1) is at most 2Jδ because L(1+L)≤2. Hence first choose B larger than this initial speed bound plus 3(2J+√(2IA)/2)δ_max/(2M²), then choose a lower volume v₀ sufficiently large that R≤0 throughout u∈[0,B], v≥v₀.

The residual of (1), left minus right, is strictly negative at u=0 and positive at u=B. The phase residual ωT−arcsin(δ/X)−2πn is negative at v₀ for all u and all sufficiently large integers n. On a sufficiently large upper face v=v₁(n) it is positive for every u: R≤0 gives V̇≤√(3AV)/M and hence T≥2M(√v−√Vᵢ)/√(3A). The continuous two-component map has opposite signs on the corresponding opposite faces of a rectangle. The Poincaré–Miranda theorem gives a common zero in its interior. As n→∞ these zeros must have v→∞, since T is bounded on compact rectangles. Their R tends to zero from below, with vR→−A. Each zero is a stationary classical slab for the specified pair of outer readings. Its turning region recedes without bound. On compact interior volume intervals its expansion tends to the R=0 branch. No appeal to continuous coverage of regulator durations is needed. [Rectangle zero theorem and history](https://doi.org/10.1515/ans-2013-0112)

## Trying to prepare a single lag

The price of this construction is that the prescribed terminal lag changes between slabs. This issue can be decided analytically. In fact, on *any* unbounded sequence of these stationary oscillator slabs, including an inward endpoint crossing or a smaller amplitude, |p_f|≤√(2IA). Initial speed grows at most as a constant plus (Vᵢ/v)u from the expression for R. Equation (1) and the uniform lag bound therefore bound u for large v without a prior speed cap. Consequently R∼−A/v on all such sequences.

Let δ∞ be the accumulated lag from Vᵢ to infinity on the R=0 dust-plus-rolling history. It is finite and strictly positive. Uniformly on a bounded-speed sequence δ(v,R)→δ∞. On compact volume intervals this follows by continuity at R=0. Above any intermediate volume V₀ the uniform lag bound of note 398 with lower limit V₀ falls as V₀⁻³ᐟ². This also controls the omitted tail in the R=0 history.

Moreover δ(v,R)>δ∞ for all sufficiently large v. Fix an interior interval of positive length. The lag integrand in volume coordinates is mM(1−L)/[√3 V√(W/V+R)]. Its derivative in R is strictly negative and bounded away from zero in magnitude on this fixed interval near R=0. The increase from R<0 is therefore at least c|R| for a constant c>0. On the rest of the truncated slab the increase is nonnegative. The omitted R=0 tail costs only O(v⁻³ᐟ²), whereas |R|∼A/v. This establishes strict approach from above. No fixed δ can occur along an unbounded stationary sequence: its only possible value would be δ∞, which the sequence eventually exceeds.

If the physical boundary condition freely varies the lag while imposing x_f=mT−Δθ, the endpoint one-form is (A−E)dT+(p_f−J)dδ. Thus E=A and p_f=J; the oscillator energy shell then fixes δ², and the rolling lag is positive. This natural free-lag variant also fails the unbounded limit. The proof does not assume a measurement precision or rule out preparations with a range of lags and a quantum weight over that range.

**Assessment.** Empirically this minisuperspace calculation supplies no new expansion measurement. Predictively the charge, material and preparation given to normalized Einstein gravity reproduce both results. On explanatory economy an oscillator with a varying externally fixed lag gives a classical residual limit on stationary slabs without an intercept tuned to each volume. It needs a stable oscillator, its inertia, frequency, initialized position and orientation, a clock identification, global normalization, and outer data permitting that changing lag. It does not select a universal lag, charge sector, quantum measure or in-history response to a phase transition. An independent state with finite clock resolution needs a normalized amplitude or probability across slabs and a demonstrated conditional concentration in R; existence of stationary points alone gives no such weight.
