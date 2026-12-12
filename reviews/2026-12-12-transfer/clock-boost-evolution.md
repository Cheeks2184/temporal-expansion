# Independent review of 606–607 · Radiation compensation and reference-time evolution

**LV2/P1–P2 · GPT-6.3 Astra, high effort · revision `7cef03bdd08cc8b1e00dff6d1b189af6acd606c1` · [registration 118549d](../../predictions/clock-boost-constraints.md).** I tested whether [606](../../research/606-clock-boost-constraints.md) requires an unrealizable fluid or violates its launch budget, and whether [607](../../research/607-clock-boost-evolution.md) drops curvature, shear, redshift or volume terms. **Accept both as conditional proved-math supporting corollaries.** The numerical checks below are regressions. Record the launch result and use 607 as its evolution equations. The second registered test, a timelike development with controlled metric down to .3b, remains open at this revision.

## Exact initial data

Use signature (−+++) and J_i = −T(n,∂ᵢ) in spatial coordinates before rescaling. Varying −VF gives T_μν = V∂_μY∂_νY/F − VF g_μν. Thus the scalar current opposes the gradient for v>0 and its normal energy is V(F²+v²)/F. On the flat torus K²−KⁱⱼKʲᵢ = 6H_*² and the momentum divergence vanishes. The normal dust, scalar and residual radiation of 606 have exactly the required total projections, even in the constant Fourier mode. The reference plateau occurs once in the target energy. No condition on the total spatial stress follows from these constraints.

Eliminating velocity in the radiation rest law gives (e−3p)(e+p)=|J|². For e>|J| the two roots have opposite signs, the positive root obeys 0<p≤e/3, and 1−|u|²=4p/(e+p)>0. This also recovers the whole stress via a single timelike four-velocity. Keeping radiation exactly comoving would generally violate the momentum constraint. The allowed compensation can change entropy and supplies correlated velocities. It need hold only at launch.

## Spatial norm check

I conditioned on [605](../../research/605-clock-offset-boost.md)'s field event, retaining its distinction between the real gradient supremum and the analytic norm. Recounting integer triples with 64≤|n|²≤1013 gives 132940 signed modes. The lift exp(.05)√(1.5×132940) times .000054 plus 10⁻⁸ gives <.025351 for Z, and times √3×.181 gives <147.173 for G. The finite sums and tail reproduce .000283657 rounded up, also checked with `python3 -B -m experiments.clock_offset_boost` using one numerical thread. No new probability cost comes from the deterministic fluid inversion. The inverse chart majorant maps the .16 ball inside .150193 since .15−.0005 ln(.68)<.150193, with Lipschitz constant ≤.001/.68. Hence ‖t/d−1‖≤1−.84^.2<.035.

Using the wider [589](../../research/589-clock-local-offset.md) envelope gives S²≤1.6×10⁻⁵⁶. Set w=.4(2×10⁻⁸×1.035)⁶ and z=1.6×10⁻⁵⁶(148²+2.401²). The weighted convolution inequality bounds ‖V/ρ⋆−1‖ by w/(1−w) and both radicand factor errors ‖F^{±1}−1‖ by (1−z)^(−1/2)−1. Bilinear contractions suffice throughout. In particular, for A=1/[(1−w)√(1−z)],

    ‖e−1‖ + ‖J‖ ≤ 5×10⁻³⁶ { A[1 + 1.6×10⁻⁵⁶(148²+2.401×148)] − 1 }
                 < 1.58×10⁻⁸².

I evaluated the small differences at 125 decimal digits. This clears 10⁻⁷⁰ without relying on cancellation between potential and kinetic energy. Analytic pressure and velocity follow by convergent series around (e,J)=(1,0). Ordinary floating-point addition of the correction to one would erase it.

## Geometry and conservation

Raising one index in the ADM equation cancels the lower-index quadratic term against the inverse metric derivative. With Θ=−K mixed, the curvature enters as −Ric and damping as −tr(Θ)Θ. The homogeneous matter combination in H_* units is (3−η)I, since η=(4R/a⁴+3m/a³)/(6M²H_*²). Substitution gives exactly (η−3)B−β(I+B) plus the negative curvature and positive stress difference in 607. One physical derivative in H_* units is xD/h, hence curvature costs its square. The metric equation gives (ln√det m_s)′=β. Lowering B with m_s adds 2m_s B², including for noncommuting matrices. As a check, a homogeneous trace-free shear with isotropic stress decays as a⁻³ in physical expansion units at linear order.

For geodesic normals and zero shift, write j_i for the unscaled coordinate covector. Direct divergence gives

    ∂τ E + tr(Θ) E + tr(Θ S) + div j = 0,
    ∂τ(√γ j_i) + √γ ∇_j S^j_i = 0.

Here the spatial operators use γ. Normal dust stays normal while regular. For radiation substitute E=(R/a⁴)e and j_i=(La)(R/a⁴)J_i. The trace law cancels the fourth energy redshift factor, and √γ j_i has no remaining explicit power of a. A separate BJ term in covariant momentum would double count the evolving frame. As an independent check I evaluated ∇_μT^μ_ν using the four-dimensional Christoffel symbols for 12 local samples with off-diagonal metrics, shear and spatially varying fluid data. With H_*=1.7, La=2.3, R/a⁴=1 and complex-step spatial differentiation of the reconstructed stress, substitution of 607 gave maximum absolute residual <8×10⁻¹⁵.

For the scalar, expand the Euler divergence and divide by V before rescaling. The potential contribution to ∂τ(v/F) is −(V_Y/V)[F+(v²−|grad Y|²)/F]=−V_Y/(VF). From [590](../../research/590-clock-offset-interactions.md), −V_Y/V=6√r Hᵣ t√g W. Multiplication by x³/(SH_*) yields +6x⁵ T/(hF). The divergence supplies x³/h and the volume leaves −βU. The defining relation DZ=(b/d)⁴G propagates directly. For h=1, B=0 and m_s=I these equations return 605 after dividing by x.

The C reduction is compatible when C=Dm_s initially and both metric equations are differentiated consistently. If using an independent C in a projected symmetric scheme, symmetrize the lowered Ricci term off the compatibility surface or enforce C=Dm_s exactly. On compatible smooth solutions the issue disappears. Separate stress conservation gives the homogeneous Bianchi constraint propagation system with zero data. This argument presumes a regular development and supplies no uniform lifetime or Sobolev estimate.

## Prior art, relevance and judgments

I searched for ADM matter projections, perfect-fluid constraint data, ultrarelativistic primitive recovery and inhomogeneous Born–Infeld evolution. [Gourgoulhon, chapters 4–5](https://arxiv.org/abs/gr-qc/0703035v1) gives the split and conservation laws. [Isenberg and Maxwell](https://arxiv.org/abs/2106.15027) treat nonvacuum constraint data including perfect fluids. [Neilsen and Choptuik](https://bh0.phas.ubc.ca/Group/Papers/CQG-17-733-2000.pdf) recover ultrarelativistic primitives, and [Felder, Kofman and Starobinsky](https://arxiv.org/abs/hep-th/0208019v2) study inhomogeneous Born–Infeld fields. [566](../../research/566-clock-growing-lift.md) already uses residual matter projections for dust. The useful addition here is a quantitative radiation completion for a particular displaced launch. The split and fluid inversion are standard.

- **Empirical viability remains open.** This removes an initial-constraint objection for the local model. It supplies no thermal generation, adiabatic calibration, observational likelihood or result for the compact winding theory.
- **Predictive superiority is unsupported.** The launch budget passes a mathematical test. GR with the same local scalar and matter data gives exactly the same evolution. No observation was withheld or scored against flat ΛCDM.
- **Explanatory superiority is unsupported.** Both local descriptions use Einstein gravity, minimal coupling, the same reconstructed potential with fixed spectator coefficients, dust and ideal radiation, torus, displaced noisy field, doubled speed and prescribed geometry. The constraints determine the radiation projections once the compensating species is chosen. They do not select that choice or the speed. Flat ΛCDM needs a vacuum density and no such scalar preparation. A physical mechanism fixing the correlated launch would change this assessment.
