# 521 · The finite-mass correction removes the test cusp at small stress cost

**LV2/P1–P2.** [Protocol e7e4a3c](../predictions/relic-mass-rounding.md). The [fold effect](519-kinetic-fold-stress.md) depends on a nonzero radial slope at zero momentum. For a massive species in exact kinetic and chemical equilibrium at zero chemical potential the Fermi exponent contains energy. The usual relic momentum law neglects mass in this exponent at relativistic decoupling. See [Lesgourgues and Pastor, §2](https://doi.org/10.1155/2012/608515). Test only that difference at an instantaneous launch. Noninstantaneous weak decoupling, oscillations, chemical potentials and nonthermal perturbations are independent issues. The mass 0.06 eV and T=3 MeV are illustrative scales from [166](166-restricted-redshift-drift.md) and [461](461-native-collision-launch.md).

## A pointwise stress bound

Let x=|p|/T, μ=m/T, e=√(x²+μ²), f(x)=1/(1+exp x), r=f(e)/f(x). For x>0,

    (ln r)′ = σ(x) − (x/e)σ(e),    σ(x)=1−f(x).

Since (σ/x)′ has sign x f(x)−1<0, r increases from 2/(1+exp μ) to 1. Thus 1/(1+δ)≤r≤1 for δ=(exp μ−1)/2. The energy launch is smooth at the origin for fixed μ>0. The [516](516-compact-vlasov.md) massive ball admits it. No uniform derivative claim as μ→0 follows.

Under the same metric and mass both populations follow identical phase characteristics. The bound is preserved at every phase point by collisionless transport, including through folds in the spatial projection. Integration against any common nonnegative kernel with finite positive denominator preserves it. This covers energy in any observer frame, directional pressures and the positive massive trace reading. It does not give a relative error for signed shear or a derivative. To preserve initial number multiply f(e) by the reciprocal of the initial number ratio. This constant lies in [1,1+δ], so the new ratio lies in [1/(1+δ),1+δ]. This normalization is a comparison choice, no longer exact zero-chemical-potential equilibrium.

In separate homogeneous flat solutions with matched launch scale factor and common positive other densities as functions of a, the physical momenta redshift by the same factor at fixed a, independent of H(a). This includes the regular homogeneous rolling density at fixed clock and charge calibrations. Thus the same bounds hold for total density and the H ratio lies between (1+δ)^(−1/2) and (1+δ)^(1/2) by Friedmann. This compares different expansions and hence different initial extrinsic curvatures. Also, the neutrino energy ratio after number matching is above unity at every finite scale factor, because the increasing ratio r and the particle energy are positively correlated under the original number measure. Its excess tends to zero in the cold future by dominated convergence. Nothing here controls the difference on two independently perturbed metrics.

## Launch coefficients

As μ→0, [f(e)−f(x)]/μ² tends to f′(x)/(2x), dominated for positive x by exp(−x)/(2x). With the x² number measure or x²e energy measure this is integrable including the origin for μ≤1. Integrating by parts gives fractional shifts

    Δn/n = −μ² ln 2/(3ζ(3)) + o(μ²),
    Δρ/ρ = −10 μ²/(7π²) + o(μ²).

Here both energy weights retain the same mass. The coefficients use ∫x² f dx=3ζ(3)/2, ∫x³ f dx=7π⁴/120 and ∫x f dx=π²/12 on the positive axis. [Replay](../experiments/relic_mass_rounding.py) with python -m experiments.relic_mass_rounding. At μ=2×10⁻⁸ the 40 and 60 digit integrations agree to better than 10⁻²⁰ relative. Number changes by −7.68846×10⁻¹⁷ and energy by −5.78978×10⁻¹⁷. At matched number energy changes by +1.89867×10⁻¹⁷. The uniform bound δ=1.00000001×10⁻⁸ clears the registered 10⁻⁷ tolerance in both preparations.

**Judgments.** Conditional proved-math and computed supporting corollary. The [independent quadrature](../reviews/2026-12-11-transfer/relic-mass-rounding.md) used 75 digits. In FLRW use x=a|p(a)|/(a_launch T), keeping μ fixed at launch. The loss of smoothness in the supplied fold example need not persist for an energy-based equilibrium launch, even at nearly identical positive moments. The bound concerns the contribution of this one approximation. It gives no total error for a decoupling calculation or empirical preference between the rolling and flat vacuum backgrounds. The launch prescription and mass are shared external inputs. No explanatory saving follows.
