# 419. Which way does a finite matching term move a physical clock-mode frequency?

**LV2/P4.** The [homogeneous measure calculation](418-homogeneous-clock-measure.md) leaves the field-theory matching coefficient undetermined. If an independent gλ² density is present, does it change a nonzero spatial mode at identical conserved Q, winding W, external geometry and physical wavenumber? Test the sign, the fixed-sector differential response, and whether a mode becomes unstable at finite positive g. A cancellation after including the spatial label constraint would defeat this proposed readout. Use a prescribed static flat torus with a proper-time standard. Gravity and ordinary matter perturbations are omitted in this test of the material action.

## Background at fixed physical charges

Use c_light=1, V,W,Q,A,b>0, s=W/V, and let μ be the rate of the homogeneous clock per unit matter proper time. Set c=√(1−Aμ²) and F(μ)=c/b−sμ. In the spatially uniform Lagrangian per unit proper volume, λ F(μ)−gλ², the multiplier and momentum equations are

    F(μ)=2gλ,       Q/V=λ F′(μ),       F′=−Aμ/(bc)−s.

This includes the topological contribution to the shift charge. The tree solution is μ₀=V/(b√D), c₀=W/√D, λ₀=−QW/D with D=W²+AV²/b². For positive g solve F F′=2gQ/V on μ₀<μ<1/√A. The left-hand side increases from zero to infinity: F and F′ are negative, F″=−A/(bc³)<0, so its derivative F′²+F F″ is strictly positive. Consequently μ increases and c decreases strictly with g, staying interior at every finite g. This test compares homogeneous stationary states at the same V and total charge. Holding the same μ as g changes would prepare a different charge.

## Reduction of the nonzero harmonic

In proper Cartesian coordinates use φ=μτ+η and take the spatial labels to be the homogeneous linear map evaluated at x+ξ. To first order their spatial Jacobian changes by ∇·ξ. The pulled-back reference four-volume density is s[μ+η̇+μ∇·ξ] to this order. The covariant kinetic function is P=√(1+A∂φ·∂φ)/b. Let δλ be the perturbation of the multiplier about its constant background λ. Up to boundary terms the quadratic Lagrangian density is

    K/2 [η̇²−c² |∇η|²] + δλ [F′η̇−sμ ∇·ξ] − g(δλ)²,
    K = −λ A/(bc³)>0.

Here the constant multiplier multiplying the pulled-back four-form gives a boundary contribution. The periodic spatial divergence integrates to zero and the exact time derivative can be removed with the corresponding endpoint canonical transformation. The total conserved Q above is the momentum in the original convention. The kinetic Hessian comes from expanding P before using the auxiliary equation. At linear order a zero-mean harmonic carries no change in total winding or total shift charge. Equivalently reduce the homogeneous clock velocity at fixed Q: a change of that velocity at order η² multiplies ∂L/∂μ−Q in the integrated Routhian and vanishes. A homogeneous multiplier shift at this order multiplies F−2gλ=0. Thus neither response changes the quadratic action for a nonzero harmonic.

Varying ξ gives sμ ∇δλ=0. On each nonzero periodic harmonic δλ vanishes, including for positive g. Its equation fixes the periodic divergence of ξ to F′η̇/(sμ). The right-hand side has zero mean, so a longitudinal lift exists for every such harmonic at finite wavelength. The transverse relabellings do not affect the frequency. This accounts for the label response that would be lost by imposing a rigid spatial map before variation.

Take a real eigenfunction of the flat spatial Laplacian of eigenvalue −k², normalized by ∫e² dV=1 with k>0. If η=a(τ)e(x), the canonical amplitude is √K a. The linear frequency measured by the external standard is ω=ck. The harmonic approximation gives a one-quantum spacing ℏω; equivalently a classical small-amplitude oscillation has this frequency. The square-root rest cone and kinetic Hessian are established scalar-field results. The fixed-charge background and nonzero-mode label equation specify which background is being compared here. [Garriga and Mukhanov](https://arxiv.org/abs/hep-th/9904176v1) · [Constrained-material reduction](https://arxiv.org/abs/2011.06521v1)

## Physical response and limitations

At fixed Q,W,V and k the ratio ω_g/ω₀=c_g/c₀ lies strictly between zero and one for every finite g>0 in this truncated action. Both the time kinetic coefficient and squared speed stay positive. Implicit differentiation at zero gives

    (dμ/dg)₀ = 2QVW²/D²,
    (d ln ω/dg)₀ = −2AQV²/(bD^(3/2)).

The first derivative also follows by commuting the charge and matching derivatives of the fixed-charge Hamiltonian, since ∂Q H_min=μ and (∂g H_min)₀=VQ²W²/D². This independent route tests the ensemble and dimensions. In particular the dimensionless first-order fractional frequency change equals −2(1−c₀²) times the fractional homogeneous density increase divided by c₀² at the same order, using ρ₀=Q/(b√D). The identity ω²/k²+Aμ²=1 holds for both actions. If the homogeneous clock rate and A are already known, this frequency supplies a consistency relation; the two readings cannot be counted as independent determinations of g from the background.

This is a material dispersion calculation on an external static metric and an ideal, arbitrarily small excitation, with no claim of a self-gravitating static torus. Predicting an expanding-universe spectrum requires a controlled wavelength window and dynamical metric, radiation and matter response. The calculation determines no upper cutoff, coupling value, occupation or measured residual. Other allowed derivative operators may change this dispersion. The positive kinetic and gradient signs are statements about this mode and this action; the limit c→0 at very large g calls for a separate interaction analysis.

**Judgments.** Empirical adequacy and predictive performance against flat ΛCDM remain open. The case g=0 has a rolling scalar with the tree frequency. A positive matching term moves that same mode at fixed physical inputs, without introducing another propagating harmonic here. GR supplied with the same material, coefficient, normalization, geometry, charges and mode has the same result. Explanatory superiority is unsupported. Conditional derivation, supporting for P4, pending independent review. Next distinguish a change that can be inferred from μ alone from dispersive corrections at fixed measured μ, and require a physical EFT band before applying either to transfer.

Run `python3 -m experiments.clock_mode_matching` to recover the frequency from the stationary Hamiltonian in multiplier variables at three volumes and four couplings. The replay checks monotonicity, the cone identity and the small-coupling slope. It uses dimensionless inputs with A=3.5, b=0.7, W=1.4 and Q=0.8.
