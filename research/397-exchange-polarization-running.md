# 397. Does the relative polarization preserve the rolling law at one loop?

**Question registered before the calculation at 250d96d.** On LV1/D49 and LV2 take the local exchange action of construction C on its regular, positive-charge, parity-even branch. Use its specified relative susceptibility h₀(z)=1/(1+z). If the one-real-polarization logarithmic running lies outside the tangent space of a constant density and the two rolling scales, renormalizing those three inputs cannot preserve the classical law by itself. A cancellation from another independently required sector would reopen this conclusion for the combined action. This is a theoretical consistency test. No validation data enter it. [Local action and dualization](../reviews/2026-12-09-transfer/integrated-actions-and-stability.md) · [Two-volume test](../manuscript/theoretical-synthesis.md#two-volume-test)

## A determinant at fixed physical charge

Use ordinary proper volume V, fixed material period U>0, conserved diagonal charge K>0 and positive three-form mass coefficient gₘ. Put S=√(V²+U²), y=U/S and z=(U/V)². The classical energy density is R+K/S with constant vacuum offset R. On this homogeneous branch η=S/K. In the covariant action the four-form kinetic coefficient is h₀/η, while the algebraic mass coefficient is gₘ. After first-order dualization and constant canonical normalization the single relative scalar has squared mass

    m² = gₘ η/h₀ = gₘ S³/(K V²) = (gₘ U/K)/[y(1−y²)].

In natural units gₘ U/K has dimensions of squared mass in the brane normalization. We quantize this canonical scalar alone with the ordinary local scalar measure in dimensional regularization. Freeze the geometry and material backgrounds for the leading, zero-derivative term. A physical application needs curvature and fractional mass variation slow on the inverse-mass scale, a positive mass below the effective cutoff, and a perturbative correction. In four dimensions its renormalized one-loop potential in modified minimal subtraction and its explicit scale derivative at fixed tree inputs are

    P₁ = m⁴ [ln(m²/μ²)−3/2]/(64π²),
    ∂P₁/∂ln μ = −m⁴/(32π²).

Here P₁ denotes an energy density, not the pressure. The physical density is scale independent once the required local coefficients run. Massive-form duality for constant couplings is prior art. We do not assume a theorem about all measures, zero modes or curvature terms at variable coupling. [Martin, equations (3.1)–(3.2)](https://arxiv.org/pdf/hep-ph/0111209v2) · [Buchbinder, Kirillova and Pletnev, sections III–IV](https://arxiv.org/abs/0806.3505)

The determinant adds −N V P₁(η,z) to the frozen homogeneous Lagrangian with ordinary lapse N. At fixed K take the Routhian L−KẆ and eliminate the regular stationary velocity and auxiliary field. Their order-one-loop shifts multiply the vanishing tree stationary derivatives, so the correction to the energy per proper volume is +P₁ at the tree solution. This elimination is joint: the tree multiplier constraint determines Ẇ and its momentum equation then determines η. Simply varying an already on-shell cosmological potential with respect to the unconstrained clock would miss this ensemble choice.

## A finite algebraic witness

At fixed V, independent infinitesimal shifts of R,K,U span the three density shapes 1,y,y³. The normalized logarithmic shape is F(y)=1/[y²(1−y²)²]. If F=a+b y+c y³ on an open subset of 0<y<1, multiplying by the denominator gives a polynomial identity. Evaluating the polynomial at zero would give 1=0. This uses polynomial coefficients and requires no physical extrapolation to infinite volume.

There is also an exact check at four finite volumes V/U=√(1/y²−1). Take y=(1,2,3,4)/5 with weights (3,−8,7,−2). Their weighted sums against 1,y,y³ all vanish, whereas their weighted sum against F is 34421875/1016064. These are mathematical probes of the functional form. Using them as physical readings would require a common valid mass window and independent volume and density calibration.

## What would protect the action?

In the chosen scalar EFT the zero-derivative divergence requires a local operator proportional to (gₘ η/h₀)². Its running coefficient is fixed by the species; its finite matching value needs a renormalization condition or a microscopic calculation. Choosing a field-dependent subtraction scale moves the same matching problem to the local coefficients. The exact argument tests closure at first order and permits even independent shifts of K and U per history. Renormalization of gₘ cannot change the tree energy on D=0. No measured discrepancy follows from a nonzero beta function, and this calculation supplies no lower bound on a physical residual. Other modes, the measure of a specified parent theory, and higher-derivative terms still require their own calculations.

**Judgments.** Empirical viability retains its prior classical domain; no observational statistic has been evaluated here. Predictive superiority remains open. On explanatory economy, Einstein gravity supplied the same constrained material, scalar, normalization, measure, charges, state and matching condition produces the same running. A separate ΛCDM model without this material has no such polarization. The classical exchange construction supplies no protection against this contribution on its own. A physical multiplet with a symmetry fixing both its interactions and the cancellation in an occupied rolling state could remove this particular cost. Establishing that protection would still leave the independently coupled ordinary vacuum to be tested.
