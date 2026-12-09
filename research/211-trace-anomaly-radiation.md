# 211. Can a quantum trace anomaly supply the rolling source?

**LV1/D49.** Conformal matter provides a scale-sensitive gravitational stress with coefficients fixed by quantum field content. It could supply an absolute source without postulating a material oscillator amplitude. Test the proposal that this sector *is* the restricted rolling stress in flat FLRW Einstein cosmology. Before solving any higher-derivative evolution or choosing a quantum state, vary independently conserved ordinary radiation in the target Einstein solutions. A source depending on material volume and fixed dark data has the same stress trace at a given volume in all three histories. The test uses no cosmological likelihood. [Deser and Schwimmer](https://arxiv.org/abs/hep-th/9302047) · [Mottola and Vaulin](https://arxiv.org/abs/gr-qc/0604051)

For a concrete microscopic action take one free, massless real scalar with Lagrangian −[(∇φ)²+Rφ²/6]/2, on the ordinary matter metric of signature −+++. The argument extends to a four-dimensional conformal field theory with nonzero Euler anomaly A. Keep the species and couplings fixed. In the interior, at an exact conformal fixed point with no external material sources, the renormalized trace is

    (4π)² Θ = c W² − A E₄ + b □R.

W is the Weyl tensor, E₄ the Euler density, and b includes the freedom of a finite local R² counterterm. Use curvature conventions with R=6(2H²+Ḣ). A homogeneous isotropic state's traceless contribution can change its energy density by a radiation integration constant: conservation implies d(a⁴ρ)/d ln a=−a⁴Θ. It cannot change this trace identity on a given geometry. Finite volume and Einstein terms may also be moved between the source and the gravitational action, contributing a constant and a multiple of R to the trace.

At a common physical material volume V∝a³ use D=d/d ln a and Y=H². Independently vary radiation initial density at a fixed reference a, holding all rolling normalizations, ordinary dust, spatial curvature (zero), Newton strength M_P⁻² and the scale-factor convention fixed. The necessary target metric family is exactly Y=Y₀+r, Dr=−4r, with r the contribution of ordinary radiation to H², in units of inverse time squared. This uses the target Einstein equation to generate geometries on which to test the proposed quantum source. It does not assume these geometries solve its semiclassical equation.

    R=12Y+3DY,      E₄=24Y(Y+DY/2),      W²=0,
    □R=−Y D²R−(3Y+DY/2)DR.

R is independent of r. The □R term is at most linear in r, whereas E₄ contains −24r². For three physically allowed radiation densities r−δ,r,r+δ at the same volume, define the centered difference as the sum of the two outer traces minus twice the central trace. Its value is

    Θ(r+δ)−2Θ(r)+Θ(r−δ) = 48 A δ²/(4π)².

In particular, even after fitting one constant, the Einstein coefficient and b once, the difference cannot vanish at A≠0 and δ≠0. All three backgrounds can be chosen in the same weak-curvature regime. The target rolling trace −ρ+3p at that volume gives zero. A radiation shift from changing a homogeneous state is traceless and also gives zero. Any discrepancy can be perturbatively tiny; this is a test of an *exact origin*, with no finite-precision exclusion. The argument also applies to any material-volume stress invariant under the same spectator changes.

**Scope and costs.** Semiclassical Einstein gravity with identical conformal matter has the same anomaly, quantum state freedom, finite gravitational counterterms and result. The anomaly coefficient is fixed after supplying field content; the Ward identity leaves the renormalized cosmological constant independent. It supplies no calibrated material phase, transition density or restricted local sound cone. The necessary source condition already fails, so no stability calculation or single-history fit would establish this derivation. Empirical viability of the original restricted model is unaffected; predictive superiority from this mechanism is unsupported. A physical breaking of conformal invariance, a material-dependent external source, additional higher-curvature operators, or a nonuniform boundary stress changes the trace equation. Any reopening must specify that term independently and compute the same radiation difference. This calculation does not bound a small anomaly correction common to both models, or rule out anomaly-driven solutions outside the target family.

The [independent referee](../reviews/2026-12-09-transfer/anomaly-thermal-publication.md) recovered the sign and tested the pure-radiation limit. A massive field *inside* the proposed source requires its mass-operator trace, matched across threshold. Changing a species count in the fixed-point formula alone would miss that contribution.
