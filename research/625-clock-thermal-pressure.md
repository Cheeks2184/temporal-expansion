# 625 · A uniform analytic pressure law for the equilibrium plasma

**LV2/P2.** [Registration bf16931](../predictions/clock-thermal-fluid.md). To evolve [622](622-clock-thermal-rate.md) after ideal decoupling we need the spatially varying pressure, including a bound on its differentiated nonlinear remainder. Use the zero-chemical-potential ideal pair integrals of [449](449-energy-compensated-weak-freezeout.md). The ordinary equilibrium assumptions are essential. An independently conserved chemical asymmetry or another thermal state would change the closure.

## Inversion without a temperature grid

Fix any reference T>0 and write θ=T/T_local−1. Normalize the local density and pressure by the **reference** photon plus pair density ρ. Write their changes as f(θ), j(θ) with zero constants. For y=E/T and z=m_e/T the pair energy density divided by T⁴ is

    (2/π²) ∫_z^∞ y²√(y²−z²) Σ_{l≥1} (−1)^(l−1) exp[−l(1+θ)y] dy.

The pressure integrand has the extra factor (1−z²/y²)/3. In absolute series extend to zero, replace the weight by y³ and integrate. The resulting bound is 12 ζ(4)/π² times (1−|θ|)⁻⁴, twice the photon coefficient. Adding photons and using ρ≥π² T⁴/15 gives coefficient bounds 3 binom(n+3,3) for f and binom(n+3,3) for j. The absolute majorant also justifies the integrations. At θ=0 differentiation gives −f′≥4/3 by photon heat capacity alone and the upper density bound. Positivity of the actual Fermi derivative weight gives 0<j′/f′≤1/3. This is the adiabatic squared sound speed for this one-parameter fluid.

Use the stronger fact ρ≤3ρ_γ and −ρ f′≥4ρ_γ only through the preceding bound. To invert u=f(θ) on |u|≤.008, put the nonlinear tail on the right and divide by f′(0). At |θ|≤.01 its size is at most 3(.99⁻⁴−1−.04)<.0031 and derivative ≤12(.99⁻⁵−1)<.62. Thus the map has radius ≤.0111×.75<.01 and Lipschitz constant below .465. For the analytic inverse, |j(θ(u))|≤.99⁻⁴−1<.042. All constants are uniform even as the pairs disappear.

## Use in the spatial norms

Set J(u)=j(θ(u)) and c²=J′(0). Cauchy now bounds each coefficient of degree n by .042/.008ⁿ. In [608](608-clock-boost-development.md)'s algebra at ‖u‖≤.000011 this gives

    ‖J(u)−c²u‖ ≤ 660 ‖u‖²,
    ‖D[J(u)−c²u]‖ ≤ 1320 ‖u‖ ‖Du‖.

Indeed sum the geometric tail and its derivative at ratio .000011/.008. The same product rule works for the weighted first frequency moment. Hence the full pressure derivative costs less than .35. This bound is for rest energy, not normal energy in a moving fluid. The conversion has to be made before using the pressure in Einstein evolution.

**Judgments.** Conditional proved-math supporting corollary. The analytic constants allow a test of the massive plasma approximation in either cosmology. They establish no collisional accuracy, neutrino closure, empirical preference or reduction of initial inputs.
