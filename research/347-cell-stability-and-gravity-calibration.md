# Can luminal tensors and the Newtonian calibration coexist in the wound material?

**LV1/D47 and LV2.** The [question at 2263af3](../ROADMAP.md) tests the tensor-speed cost of [note 346](346-bending-material-gravity.md). Give the preferred foliation an independent spatial-curvature coefficient. This is an operator of the same derivative order, permitted before imposing any observational requirement. Its contribution to the first variation vanishes on the flat FLRW background with homogeneous lapse. The intrinsic Ricci tensor and all spatial lapse derivatives vanish there. The [independent review of the previous action](../reviews/2026-12-09-transfer/bending-material-gravity.md) also identified this possible counterexample to a general tensor-only cost.

Work in T time with ordinary matter minimally coupled to the spacetime metric. Use the same positive F² and K in the three compact bending fields. Take the two-derivative gravitational action in the form

    S_g = (1/2) ∫ dt d³x N√γ [A σᵢⱼσⁱʲ − (2/3)C Θ² + B R⁽³⁾ + L aᵢaⁱ].

Here Θ is the trace of the extrinsic curvature, σ its trace-free part, aᵢ=Dᵢ ln N. A,B,C,L have mass dimension two. Assume A,B,C,L>0, with B>L/2 to allow attractive static gravity. The previous example sets A=P²−M²s², B=C=P² and L=M². This action allows independent expansion and shear coefficients as well as intrinsic curvature. It omits cosmological vacuum density, independent phase-gradient and mixed matter–geometry operators. The use of ADM variables with a preferred scalar and the distinction between Newtonian and cosmological gravitational constants are established. [Blas, Pujolàs and Sibiryakov](https://arxiv.org/abs/1007.3503v1)

## Stability and the two mass calibrations

On flat FLRW with θᴵ=2πn xᴵ/L₀ the phase and acceleration terms still vanish. Only the Θ² term contributes to the homogeneous Friedmann constraint, 3C H²=ρ_m for minimally coupled ordinary density ρ_m in the zero-vacuum example. An independent change in ordinary dust at fixed scale factor measures the response coefficient G_cos=1/(8πC). This is a homogeneous response, defined independently of any calibration of a compact lens.

In the winding Minkowski box of note 346 let q=2πn/L_box. The tensor speed referred to minimally coupled light is c_T²=B/A. In the previous scalar constraint reduction the intrinsic-curvature terms become B(2k²ζ²+4k²αζ). The trace kinetic terms become C(−6ζ̇²−4k²ζ̇b), and the coefficient of −k²b² becomes

    D = (2/3)(C−A)k² − F²q².

Eliminating the shift gives the kinetic matrix determinant 4F²CAk²/D. The scalar potential becomes K(k²π+qkζ)²+2B(2B/L−1)k²ζ². Both mode forms are positive when D>0; one frequency squared is negative when D<0. The transverse shift reduction uses A in place of the earlier G. Its reduced material kinetic coefficient is positive, as are the tensor forms. Strict positivity for all nonzero momenta therefore requires C−A>(3/2)n²F². Equality at the lowest momentum has the shift degeneracy of note 346. These are local quadratic equations and nonzero-mode criteria on a compact slice; the integrated second-order constraint can limit their extension to exact solutions.

For the static linear response add a conserved pressureless test source δT₀₀=δρ at k>0, with vanishing spatial mean for this periodic linear problem. Its linear action is −αδρ. Take a regular mode with D>0, remove free static modes and solve the longitudinal phase equation. It sets k²π+qkζ=0. Thus the phase can rearrange; fixing π at the original value would give a different stress response. The static shift vanishes. The remaining ζ equation gives ζ=−α, and the lapse equation gives

    −k²α = δρ/(2B−L) = 4πG_stat δρ,      G_stat = 1/[8π(B−L/2)].

The source denotes a Fourier perturbation, not a positive homogeneous mass added to an exactly static empty torus. Matter acceleration measures −∇α and the linear metric slip vanishes in these conventions. Interpreting G_stat as a measured local Newton constant requires suitable source, boundary matching, equilibration of the phases and a common static validity range. The response applies to the specified static equations.

## A cost that survives the extra curvature coefficient

Let t=c_T²=B/A and r=G_cos/G_stat=(B−L/2)/C. Then

    t−r = t(C−A)/C + L/(2C) > (3/2)t n²F²/C + L/(2C).

The direction t>r already occurs on the unwound regular positive branch with C>A. Winding supplies the additional quantitative margin proportional to n²F²/C. The inequality follows from the stable winding criterion. It does not depend on the sign of B−C. A luminal tensor is possible: for example, in common mass-squared units take B=A=3/4, C=1, L=1/4, F²=1/100, n=1. The nonzero-mode forms are positive and the tensor is luminal. This example has r=5/8. More generally setting t=1 enforces r<1. Conversely r=1 enforces t>1. Independent normalizations of spatial curvature and homogeneous expansion cannot set both ratios equal to one on this regular branch with positive L and nonzero winding. There is no absolute minimum discrepancy when L/C and n²F²/C may approach zero. Weak coupling and useful calibration of the probe in that limit have not been established.

**Assessment.** The new operator removes the tensor-only implication of the previous action. A joint relation among two separately defined responses survives, and can be tested if the same effective theory describes waves, the static source and cosmic expansion. No observational likelihood, BBN inference or measured tensor lag enters. Equal-input Einstein gravity with the same preferred-time operators, compact phases, preparation, source and metric coupling yields the identical relation. No rolling κ=2 stress, vacuum cancellation or advantage over ΛCDM follows. Finite-age evolution of the material and additional independently justified phase–gravity operators could change the comparison. The [referee](../reviews/2026-12-09-transfer/calibration-trimer-and-publication.md) independently recovered the static response and quantitative winding contribution. A time-dependent measurement also requires a source history, bandwidth and preparation that realize the static limit.
