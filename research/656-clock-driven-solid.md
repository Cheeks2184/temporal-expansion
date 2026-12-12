# 656 · Can an elastic medium and clocks share the cost of negative pressure response?

**LV2/P3.** [Registration b3a57c3](../predictions/clock-driven-solid.md). Extend [256](256-elastic-clock-cone.md) and [653](653-clock-driven-scalars.md). Scalar and elastic propagation in a medium with both temporal and spatial gradients has substantial [prior art](https://arxiv.org/abs/1704.00322). The question here is the homogeneous retarded experiment at fixed incoming data. Use c=1, signature −+++, Einstein gravity and the unchanged ordinary sector of 653.

## Where the inertia can go

Take a smooth scalar Lagrangian density per proper volume L(q,X,B,C), invariant under translations and internal orthogonal transformations of three spatial labels Φ. In a local orthonormal frame set

    X_ab = −∂q_a·∂q_b,    B_ij = ∂Φ_i·∂Φ_j,    C_ai = −∂q_a·∂Φ_i.

On the isotropic history let q̇=v, ∇q=0, Φ̇=0, ∂_jΦ_i=λδ_ij with λ proportional to a⁻¹ at fixed winding. Use L(q,v,λ) for the restriction. Put π=L_v, G=L_vv, S=2L_X (symmetric matrix derivative), so π=Sv. Metric variation gives

    ρ=v·π−L,    p=L−λL_λ/3,    W=ρ+p=vᵀSv+M₀,    M₀=−λL_λ/3.

Freeze coefficients at a regular rolling epoch with W>0. Normalize label fluctuations as δΦ=λu. Isotropy kills first C derivatives at C=0. The quadratic C term is
½ Σ_i (v u̇_i−∂_iδq)ᵀD(v u̇_i−∂_iδq), with D=λ²L_{C_i C_i} at fixed i. The B term contributes ½M₀|u̇|², and X contributes −½ Σ_i (∂_iδq)ᵀS∂_iδq. Thus label inertia M and the pure scalar spatial stiffness P obey

    M=M₀+vᵀDv,    P=S−D,    W=M+vᵀPv.

Terms mixing δq̇ with compression and u̇ with scalar gradients remain allowed. In the principal Hamiltonian expressed in velocities all terms linear in velocities cancel by the Legendre transform. With regular positive kinetic blocks G,M and nonnegative short-wave energy for arbitrary velocities and gradients of plane waves, P is positive semidefinite. Hence M≤W. Increasing relative-flow inertia indefinitely at fixed enthalpy would violate this test.

## Prestress and the fast experiment

Write n=λ³. At fixed q,v the pressure is L−nL_n and its compression modulus is K_v=−n²L_nn. For the spatial energy at fixed q,v split off L(q,v,det(∇Φ)) in the notation where the last argument is n. The remainder vanishes on every isotropic dilation and has zero first strain derivative there. By spatial and internal isotropy its quadratic energy is μ times the squared norm of the trace-free symmetric part of ∇u. Rotations cost nothing in this remainder. For rank-one gradients det(I+∇u)=1+div u exactly, so even nonzero background pressure adds no further quadratic term. The transverse and longitudinal stiffnesses are μ and K_v+4μ/3. Transverse motion decouples. Causality of its two polarizations and nonnegative longitudinal energy at zero velocities require

    0≤μ≤M,    K_v≥−4μ/3.

The latter is a necessary energy condition even when the mixed longitudinal speeds differ from those of a cold solid.

Under homogeneous forcing, fixed winding determines n and the labels at rest still solve their equations. At fixed q and a³π, dπ/d ln n=π. With b=π−nπ_n, this gives dv/d ln n=G⁻¹b and p_v=b. Consequently

    dρ/d ln n=W,    K_fast=dp/d ln n=K_v+bᵀG⁻¹b ≥ −4W/3.

The scalar coordinates and canonical momenta vary dynamically only at order I₂ in 653's pulse experiment since their first-order system still contains no derivative of the imposed volume. Thus 653 applies with D there replaced by K_fast. For g=−p/ρ>4/9 the compact-minus-local receiver coefficient relative to the fixed-coefficient scalar discrepancy is at least (3g−4/3)/(4g)>0 in the short-duration limit. Matching the unforced stress on an interval does not bypass this obstruction. Equality at g=4/9 would require luminal shear, zero pure longitudinal stiffness, b=0 and Pv=0. No regular strictly positive spatial energy attains it.

## Can the bound actually be approached on a matched interval?

Fix any compact regular interval with g>4/9. Use one canonical q with small constant v>0 and potential U satisfying U'(q(t))=−3H(t)v along q=q₀+vt. Supply a solid energy f(n)=ρ_target(n)−v²/2−U(q(t(n))) on the expanding history. Then nf'=W−v²=M and n²f''=−3gW+v² by conservation. Add to the energy

    ½ A(n)[n−n_*(q)]²,    n_*(q(t))=n(t).

This leaves the stress and equations unchanged on the history. Choose shear μ=(1−ε)M and A so n²(f''+A)=−4μ/3+εM, for 0<ε<1. For example the shear energy can be μ tr[(B/(det B)^(1/3)−I)²]/4. All functions are local in fields with n=√det B. The new coupling has only one derivative in its mixed quadratic term δq div u. The principal squared speeds are 1, ε and 1−ε, with positive wave energy. Now K_fast=−4μ/3+εM+v² tends to −4W/3 as v,ε go to zero. This is sharp for the principal test. The mixed lower-order coupling can become large as the clock slows. There is no assertion of uniform lifespan, long-wave stability or a common pulse window below a cutoff.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-driven-solid.md). See also the [one-clock energy inequalities](https://doi.org/10.1103/PhysRevD.98.064016), especially Appendix B, for the inertia restriction. The bound tests a causal material replacement and leaves the original compact equations unchanged. A medium with negative principal energy stabilized only by velocity mixing, singular kinetic constraints, higher derivatives or additional independent spatial frames falls outside this argument. The construction imports the expansion history, elastic functions and a prepared trajectory. It supplies neither an empirical discrepancy with ΛCDM nor predictive or explanatory superiority.
