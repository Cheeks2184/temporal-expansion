# 735 · The shear functional of a massless component on the graph

**LV2/P2.** [Protocol 89b7d71](../predictions/clock-curvature-nonlinear-streaming.md). Keep [726](726-clock-curvature-development.md)'s compact graph and coordinates. Split the reference radiation between fraction f=.40 of collisionless massless particles and 1−f of perfect radiation. Use δ,j for the perfect gas relative to its own background. Divide e★,S★ and the dark stress in [725](725-clock-curvature-constraint.md)'s two reset equations by 1−f, retaining Π and δG/3 at their original relative normalization. This works because the initial collisionless stress is exactly f times the reference radiation stress even on the tilted surface. The contraction holds on the enlarged ball .019κ² by the same estimates (.010/.60<.017). The graph normal differs from the normal used for the isotropic distribution.

## Nonlinear transport

As in [628](628-clock-thermal-streaming.md), take n to be Euclidean unit **covariant** momentum direction, A=G⁻¹ here, r²=nᵀAn and J=√det G. Use t derivatives and scaling of [721](721-clock-quartet-geometry.md). The dimensionless physical energy in conformal units is |p_cov|r. Put

    V=An/r,   W=(I−nnᵀ) [(A C_i A)[n,n]/r]_i,    Q=(A L A)[n,n]/r².

Hamilton's equations for |p_cov|r give ∂₀ position along a ray equal to tV, ∂₀ direction along the ray equal to W and log derivative of conformal energy equal to −Q. Define 1+H as the directional fourth power of temperature relative to the background. Use an isotropic thermal spectrum at launch, with H=0. The projected equation on the graph is

    (1−v·V)H_N=−sp V·∇H−(p/Y)[W·∇_n H+4Q(1+H)].

The tangent angular derivative may use any smooth extension. The physical solid angle relative to normalized Euclidean angular average is weighted by 1/(Jr³). The collisionless excess energy, momentum and trace-free spatial stress, in its own background units, are therefore

    ⟨H/(Jr³)⟩,    ⟨H n_i/(Jr⁴)⟩,    Πᵏ_ij=⟨H(n_i n_j/r⁵−G_ij/(3r³))/J⟩.

The isotropic part cancels in the trace-free expression. These are covariant spatial components. Replace 3Π in the constraint-adjusted evolution of 725 by 3[(1−f)Π+fΠᵏ]. Use the actual total radiation energy in the Hamiltonian constraint. The scalar radiation energy still cancels in the adjusted equation. The separate perfect-fluid equations are unchanged. Positivity along the characteristics recovers the underlying distribution and its separately conserved stress.

## A gain from angular integration

Use 628's ambient symmetric tensor expansion H=Σ H_j:n^⊗j with norm Σ Rʲ‖H_j‖_F, R≥1. The physical stress uses only real directions. For a single component set P(n)=n_i n_j−δ_ij/3, a degree-two spherical harmonic. At flat G, the squared operator norm on the jth coefficient without the radius weight is

    ‖⟨P(n)n^⊗j⟩‖_F² = ⟨P(n)P(m)(n·m)^j⟩_{n,m}
                     = ⟨P²⟩ λ_j.

For odd j this vanishes. For even j, conditional on n·m=z the azimuthal average of P(m) equals (3z²−1)P(n)/2 by the transverse circle covariance. Integrating z uniformly gives λ_j=j/[(j+1)(j+3)], maximal at j=2 among even integers. Since ⟨P²⟩≤4/45, the component norm is at most √(8/675)<.109. Equality at R=1 is possible for a diagonal row and a quadratic coefficient parallel to the indicated tensor. This is an application of the [Funk–Hecke formula](https://www.jmlr.org/papers/volume25/23-0383/23-0383.pdf#page=40), with the normalization derived above. For comparison the flat redshift source −4L[n,n] costs at most 12R² times the maximum entry of L. Thus with weight H/9 and R≤1.02 the forward row is below 1.39 and the reverse row below 1.18 before including damping or tilt.

Fixing only the initial stress does not determine this evolution. For example at the homogeneous launch with flat G, zero L and zero tilt, add a sufficiently small real brightness proportional to cos(kX₁) times the third Legendre polynomial of n₁. All initial stresses and currents through angular order two remain unchanged by orthogonality. The streaming derivative of the longitudinal stress has a term proportional to k sin(kX₁)⟨(n₁²−1/3)n₁P₃(n₁)⟩ with nonzero integral 2/35. The counterexample changes the prescribed initial distribution and does not contradict a bound for initially isotropic data.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-curvature-angular.md). This is the exact mixed radiation system for specified initial data and an estimate of one feedback channel. It does not by itself prove a lifespan. GR with the same gas has the same angular response. Neither a survey comparison, a kinetic origin for the split nor an explanatory saving is supplied.
