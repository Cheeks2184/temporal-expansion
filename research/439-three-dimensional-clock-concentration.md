# 439. Can bounded gravity conceal an arbitrarily slow material clock?

**LV2/P2.** The [plane evolution](415-plane-packet-evolution.md) controls one regular packet from specified initial data. A three-dimensional structure calculation also needs a domain of admissible initial states. Test the proposed shortcut of bounding the minimum proper rate from the Einstein constraints, total winding, charge, regular metric, bounded stress and smooth spatial variation of the rate. A sequence with all these uniform controls and a rate tending to zero would defeat the shortcut. Seek a physically interpretable additional bound. This is a constraint and functional-estimate question on a single leaf. No data selection or parameter fit enters.

## Compact constraint data with a concentrated label density

Use a fixed flat three-torus of side 2π in fixed proper length units. For 0<ε≤1 set

    g(x)=Σᵢ(1−cos xᵢ),      sε=cε/(ε+g),      cε=W / ∫ dV/(ε+g).

Here W>0 is the same integrated label volume in every member. At the origin g is quadratic in proper distance r. In three dimensions the singularity of 1/g is integrable. Monotone convergence therefore gives a strictly positive finite limit of cε and uniform positive upper and lower bounds. Each sε is a smooth positive label Jacobian of integral W. A reference torus with constant volume density W/V supplies a degree-one label diffeomorphism by Moser's volume-form theorem. This argument requires the integrated winding sector; it does not prescribe identical label maps across members. [Moser, *On the volume elements on a manifold*](https://doi.org/10.1090/S0002-9947-1965-0182927-5)

Take fixed A,b,Q>0 and the regular, future-oriented clock branch of the [compact charge relation](187-plane-dark-compression.md). With X=1/sε, in the original clock calibration

    N=√(A+b²sε²),       μ=1/N=X/√(AX²+b²),
    λ=−b²Q/[A∫X dV+b²W],
    ρd=−λ√(AX²+b²)/b²,       pd=λ/√(AX²+b²).

X and all its spatial derivatives are uniformly bounded, as are μ, ρd, pd and each of their spatial derivatives of any fixed order. The multiplier tends to a finite strictly negative constant. Yet at the origin X→0, μ→0 and N→∞. The proper volume per label vanishes in this sequence even though the label map is regular in every member. The lapse here has a physical definition through the calibrated clock. A change of time coordinate does not change the magnitude of its scalar gradient.

The Hamiltonian and momentum constraints permit these data exactly. Take extrinsic curvature Kⁱⱼ=−Hδⁱⱼ with one fixed positive H large enough that Eγ=3M²H²−ρd is positive everywhere, for M⁻²=8πG. Give the radiation zero flux and pressure Eγ/3. All stress profiles and their spatial derivatives remain bounded. The spatial Einstein constraint reads 3M²H²=Eγ+ρd, and the momentum constraint vanishes on both sides. The electric Weyl tensor vanishes on this leaf by the trace-free Gauss equation for flat spatial metric, isotropic curvature and isotropic stress. The magnetic Weyl tensor vanishes by the curl of K. The spacetime Ricci tensor in the normal orthonormal frame is bounded by Einstein's equation. The radiation profile is a chosen compensation and is allowed to differ across members. A fixed radiation density at every point would be a stronger question.

## A sufficient acceleration bound and its exponent

On the same fixed three-torus consider any smooth positive s with winding W, and use u=√A μ so 0<u≤1. Suppose u has a uniform spatial Hölder bound |u(x)−u(y)|≤C d(x,y)^α for one 0<α≤1. The normal congruence has physical acceleration aᵢ=Dᵢln N=−Dᵢln u. A uniform bound on its proper spatial L³ norm then supplies a strictly positive uniform minimum of u. The statement concerns smooth leaves in this metric class; propagation of either bound is additional work.

To see this directly put f=−ln u≥0. Its spatial integral is uniformly bounded since f≤N/√A and ∫N≤√A V+bW. Around a minimum of u choose fixed 2R below the injectivity radius. The spherical mean m(t) of f is bounded by a common constant at some t₀∈[R,2R] by the shell integral. Differentiation in proper radius followed by Hölder's inequality, first on each sphere then in radius with the measure t²dt, gives

    m(r) ≤ m(t₀) + (4π)^(−1/3) ‖Df‖₃ [ln(t₀/r)]^(2/3),       0<r<R.

The Hölder bound gives m(r)≥−ln(min u+C r^α). If a sequence had min u→0, take its limit inferior for each fixed small r. The resulting lower bound grows as α ln(R/r) while the common upper bound grows at most as [ln(2R/r)]^(2/3). This is impossible. Constant u is covered directly by winding. The radial estimate is an application of established critical Sobolev control. [Trudinger, *On imbeddings into Orlicz spaces and some applications*](https://doi.org/10.1512/iumj.1968.17.17028)

The constrained family above challenges every lower exponent 1≤p<3 even with uniformly smooth u. There |D ln N|=[b²/(AX²+b²)]|Dg|/(ε+g). Near the isolated minimum it is bounded by a constant times r/(ε+r²), and hence by a constant times 1/r. Away from that minimum it is uniformly bounded. All the subcritical Lᵖ norms stay bounded. On √ε≤r≤r₀ for fixed small r₀ the magnitude is also bounded below by a positive multiple of 1/r, so its cubed integral diverges logarithmically. The exponent distinction relies on the three-dimensional proper volume measure.

**Judgments.** Bounded stress and even bounded spacetime curvature on the initial slice fail to select a uniform clock margin in this admissible three-dimensional family. The Hölder and acceleration criteria give a sufficient alternative. Equal-input GR with the identical clock fluid, charges, label volume, periodic geometry, radiation compensation and initial gravitational data inherits both statements. Flat ΛCDM has no such clock margin to maintain. Explanatory advantage is unsupported, and absolute or predictive survey adequacy remains open. Conditional mathematical derivation, supporting, corollary, pending independent review. The sequence compares different initial data. Showing that one initially near-homogeneous state reaches this regime would require a dynamical estimate, control of the metric geometry and a calibrated physical amplitude and length scale. In particular the expansion-pinching result of note 415 bounds subsequent s by its *initial* maximum in its domain, which is unbounded here.

## Propagation of a supplied initial rate margin

There is a distinct conditional statement for the evolution from one initial state, including curved smooth compact leaves. Use normal-transported coordinates and denote the proper time along each clock-normal line by σ. The [exact winding equation](415-plane-packet-evolution.md) gives ∂t ln s=Nθ−2N²m in calibrated clock time, where m is the leaf average of μθ with the positive weight sN²dV. Using dσ=Ndt and μ=1/N yields

    dμ/dσ=(1−Aμ²)(2m−μθ),
    d arctanh(√A μ)/dσ=√A(2m−μθ).

These are identities at every regular point, with 0<μ<1/√A. Put I(σ)=∫₀^σ max(θ,0)dσ′ along the line and m₋=max(−m,0) on each encountered leaf. The first identity implies dμ/dσ≥−μ max(θ,0)−2m₋. Integrating the resulting scalar inequality gives

    μ(σ) ≥ exp[−I(σ)] { μ(0)−2∫₀^σ exp[I(σ′)]m₋(σ′)dσ′ }.

In particular a nonnegative weighted mean m and uniformly bounded accumulated positive local expansion propagate a uniform positive initial minimum without any two-to-one pinching of the expansion. Local contraction is allowed when the weighted mean stays nonnegative. Negative weighted expansion has an explicit budget set by the initial margin. At the opposite endpoint put Θ(t)=sup_leaf |θ|. Then |m|≤Θ/√A, so the second identity bounds the change in arctanh(√A μ) by 3∫Θ dσ along each line. A finite uniform integral and a uniform initial gap from 1/√A propagate that gap, corresponding to a lower bound on s. On a homogeneous solution m=μθ the identities recover d ln s/dσ=−θ.

These bounds are expressed in local proper times. A finite interval in coordinate clock time alone need not bound those integrals when the lapse grows. They require a smooth foliation and supply no bound on shear, derivatives, radiation shock formation or the evolution of m₋. The constraint family above explains why its initial margin must be supplied or derived independently. This evolution estimate awaits the same independent mathematical review as the concentration result.
