# 637 · Replacing the exact resting draw by a minimum-uncertainty band

**LV2/P1 and P4.** [Protocol 6414b73](../predictions/clock-thermal-uncertainty.md). [628](628-clock-thermal-streaming.md) assigned zero scalar momentum at nonzero field variance. That classical distribution cannot itself be a canonical quantum covariance. We check one necessary state condition with two explicit alternatives. For the additional quantum-to-classical issues see [Kiefer et al.](https://arxiv.org/abs/astro-ph/0610700).

## Normalization on the flat reference

Use the specified .6 launch, b=10⁻¹⁰, S=√r d b², and [596](596-clock-offset-timelike.md)'s 6 MeV noise. For each half-lattice pair use √2 times cosine and sine, orthonormal for unit coordinate volume. The two real coordinates each have variance equal to the complex signed-mode power P=H_I²/(2K³), K=L k_h. The physical wave number is k=K/ℓ for physical box side ℓ. In the constant chart Q=√V_i (Y−Y_i), with V_i the homogeneous launch potential, the quadratic kinetic density at rest is canonical. For each coordinate the conjugate momentum is ℓ³ times the flat normal rate u at linear order.

Take independent real Gaussians Q and ξ with variances P and 1/(4ℓ⁶P), respectively. Put u=α Q+ξ with α either 0 or −k²/H_I. The covariance of (Q,ℓ³u) saturates determinant 1/4 in units ℏ=1. For example the pure wave function is proportional to exp[−Q²/(4P)+iℓ³α Q²/2]. Only the uncorrelated state minimizes marginal momentum variance at fixed field variance. The second choice supplies a phase correlation by hand. No prescribed inflationary vacuum, thermal mixture or decoherence follows from this choice. The zero mode is a classical background here.

## Convert density, then compensate

Use the sampled momentum density ℓ³u as initial **canonical** density in unit coordinates on the curved slice. Variation of the full action gives ℓ³ exp(3ζ) V(Y) v/(F√V_i), where v is the normal Y derivative. Equate them and set

    U=x³ exp(−3ζ) √V_i u/[S V(Y)].

The algebraic formula for F in 605 then gives the physical v with the spatial norm of 609. On the prior field and curvature events the norm cost multiplying u is at most x³ exp(.078) 1.001/(S√ρ⋆). The Gaussian state specifies the linear reference variables. Nonlinear conversion and completing the constraints are classical operations.

At initial analytic radius .05, Cauchy–Schwarz gives expected squared u norm at most exp(.1) times the signed mode count times Σ Var(u), summing both signs. Apply Markov to the square at the converted threshold .001 without conditioning on Q. The [single-thread replay](../experiments/clock_thermal_uncertainty.py), python -m experiments.clock_thermal_uncertainty with the numerical environment of 627, gives point rms 1.301×10⁻⁴⁸ and 1.628×10⁻⁴¹ eV² rounded up. Additional failure probabilities are below 7.01×10⁻²⁰ and .000011 respectively. These bounds combine by union with the .000505 cost even in the correlated case.

At launch the massless component must now carry the opposite normal momentum in addition to the density adjustment of 626. Normalize by its reference density. The [606](606-clock-boost-constraints.md) stress formula gives a flux norm below 10⁻⁷⁵ since the scalar-to-radiation density scale is below 10⁻³⁵, ‖v/F‖≤.001 S/.6³ and the physical gradient norm is below 300 S. The energetic change relative to rest is also below 10⁻⁷⁵ in these units by the binomial bound. In the initial orthonormal frame use e,J from these targets and p=(√(4e²−3|J|²)−e)/3. A boosted Fermi distribution with rest density 3p in reference units and three-velocity w=J/(e+p) realizes both moments. At initial m̄=I the physical direction equals n. Its directional brightness is

    1+I₁ = 3p (1−|w|²)²/(1−w·n)⁴.

This is the Lorentz transformation of the temperature in each direction. The boost correction in the 628 angular norm is below 10⁻⁷³ by the convergent binomial series at radius 1.10. Hence the initial E bound still holds, with the factor one half on the brightness norm. No further perfect-fluid assumption is made.

## Survival of the criterion

The scalar norm begins below 148.001 instead of 148, still giving M<160 from the integrated bound in 626. The original lower velocity estimate loses at most .001/1.25² in the last interval, staying above 2.14 by direct substitution in 626. Thus the drift and timelike criteria hold with joint probability above .99948 for each law separately under classical propagation of the draws.

**Judgments.** Conditional proved-math and computed supporting corollary. Minimum canonical momentum noise on this finite band permits the onset test. The full initial quantum constraint, shorter wavelengths, arbitrary squeezing phases, physical production and classicalization are unverified. This statement neither quantizes the compact theory nor supplies an independent observed success, predictive preference or explanation of the displacement over the same GR scalar.
