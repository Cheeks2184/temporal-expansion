# Independent review of the conformal curvature trace

GPT-6.2 Astra, high effort, reviewed [note 274](../../research/274-conformal-curvature-trace.md) at db485d6a459c87a314d70ed696c4c7850d2a04be. The exact conformal RR model fails the proposed rolling-history test even with arbitrary finite homogeneous auxiliary data and an independent vacuum offset. I accept this as conditional proved-math, a supporting corollary for LV1/D47–D49.

## Covariant derivation

Let Q=U−6, L=−□+R/6 and C=M_P²m²/12. Cusin et al.'s localized action identifies the two multiplier solutions with μS and μU for its fixed inverse prescription. Integrating the self-adjoint differential operator by parts for interior variations gives the correction −C∫√(−g)[(6+Q)²−2S LQ], since L6=R on any metric. Variation of the two local fields yields LQ=0 and LS=6+Q. These variations concern the localized differential equations. The causal prescription is then imposed on their solutions. Homogeneous contributions to the multipliers independent of the auxiliary states would define a different model. [Cusin et al., equations 3.1–3.6](https://arxiv.org/html/1602.01078v1)

There is an independent pointwise trace check that does not require a lapse or a symmetry reduction. Under a local Weyl rescaling of the metric assign Q and S conformal weight −1. Conformal covariance makes √(−g) S LQ invariant. On the auxiliary equations, the field variations vanish from the first variation for compactly supported Weyl factors, so the remaining variation is the metric trace. The potential gives

    −Tᵘ_ᵤ / C = 4(6+Q)² − 2Q(6+Q) = 2U(U+6).

With signature −+++ this gives the note's ρ−3p on FLRW. The identity applies to the interior local effective stress on any smooth four-dimensional solution of the specified auxiliary equations. It uses no conformal symmetry of ordinary matter and no assumption of a symmetry of the quantum state. A zero-density radiation-era initialization and a finite inflationary preparation select different U, while the trace identity holds for both.

## Lapse and data

For a second normalization check, let a subscript x denote differentiation in x=ln a. Expanding the published Friedmann equation (3.10) at ξ=1/6, moving the entire correction to the source, gives

    ρ/C = U² + 12H²[(S(1−U/6))ₓ + S(1−U/6)] − 2H²Sₓ Uₓ
        = U² − 2H²(S+Sₓ)(U−6+Uₓ).

The second term is −2(aS)′[a(U−6)]′/a⁴ in conformal time. Therefore changes in the second inverse can shift the energy density while preserving the trace. In particular a shift in the homogeneous slope of aS at fixed u′ adds a radiation-like density term. This is harmless because even the trace necessary for matching fails. When u vanishes identically the stress is exactly a vacuum density 36C=3M_P²m². This also checks the normalization against the authors' H²=m² limiting de Sitter solution. [Cusin et al., equations 3.10 and 3.22–3.27](https://arxiv.org/html/1602.01078v1)

On flat FLRW, LQ=0 gives aQ=α+βη. For the imposed analytic target with positive dust-like asymptotic coefficient, η/√a tends to a finite strictly positive number. The trace at large a first determines the vacuum subtraction, then successively forces β=0 and α=0 because the desired trace is of order a⁻³. Changing the conformal-time origin only mixes α with β. A branch with m=0 gives at most a constant trace. Equality on an open interval suffices because the functions in this trace residual extend analytically along the imposed target. No constraint division, retarded inversion at infinite time, or extrapolation of physical observations is needed.

The obstruction even survives constant changes in the ordinary dust and radiation abundances at fixed gravitational calibration. The extra dust trace scales as a⁻³, while the radiation trace is zero. After the same elimination of β and α one would require a³ times the rolling trace to be constant. With y=ra⁶ this factor is proportional to √y(y+4)/(1+y)³ᐟ². Its derivative is proportional to (4−5y) and does not vanish on any open interval. This extension concerns the homogeneous identity only.

## Prior art and scientific assessment

Cusin et al. investigate the conformal kernel for its independently motivated differential covariance. They identify the constant particular U=1/ξ and exponential homogeneous solutions during constant-expansion-slope eras. They derive the late de Sitter branch and test its cosmology. These are direct precedents for much of the mechanism. A bounded literature search found no previous exact finite-interval comparison with this transient target for arbitrary finite auxiliary preparation. The target background itself occurs in Sen and Scherrer. The trace above follows from the established conformal Laplacian and deserves corollary-level novelty. [Conformal RR](https://doi.org/10.1103/PhysRevD.93.083008) · [Transient target](https://arxiv.org/abs/astro-ph/0507717v2)

The empirical fit of conformal RR to actual data receives no new test here. No prospective measurement was scored. The proposed exact explanatory origin of the restricted history is unsupported even after supplying the mass, choice of causal inverse and boundary preparation. Einstein gravity granted the same covariant effective source and initial prescription gives the same background constraint and trace. Neither derives the absolute mass, charge or transition calibration by changing the placement of the correction in the metric equation. A different causal kernel with its own independently specified curvature response needs a separate stress variation. No numerical experiment or new formal proof is claimed.
