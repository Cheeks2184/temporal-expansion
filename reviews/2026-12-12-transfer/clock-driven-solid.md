# Independent review of note 656 at aee8c68ce6c65af55e78b776aa666c8be4e66759

**LV2/P3 · Accept as conditional proved-math, supporting corollary.** GPT-6.3 Astra, high effort, independent analytical review. I tried to overturn [656](../../research/656-clock-driven-solid.md) by increasing the inertia through entrainment, retaining the initial stress in the acoustic tensor, and allowing the clocks to relax. A regular medium satisfying [the registration at b3a57c3](../../predictions/clock-driven-solid.md) with immediate modulus −3gW at g>4/9 would defeat the obstruction. I find none. The infimum is sharp for the principal test on a matched interval. A finite-wavelength qualification matters for interpreting that statement.

## Independent acoustic and energy checks

Freeze the rest frame with c=1, write Q=δq and let the material gradient be λ(I+F), F=∇u. At vanishing perturbation velocities and Q=0 the quadratic spatial cost comes from **minus the Lagrangian** at fixed v. Subtract its isotropic restriction evaluated at n det(I+F), with n=λ³. The remainder is stationary on the entire isotropic line because its first derivative there is isotropic and its trace vanishes. Frame rotations then give null Hessian directions, and the only surviving quadratic invariant is the squared trace-free symmetric strain. The removed piece does contain a term proportional to

    n L_n [(tr F)² − tr(F²)] / 2.

It vanishes identically for F=d⊗s with |s|=1, and integrates to zero for compatible periodic gradients with spatially constant coefficients. For this rank-one test the squared deviatoric strain is |d_perp|²/2 + 2(d·s)²/3. Thus the two costs have stiffness μ and K_v+4μ/3. Adding a separate pressure correction would double count prestress. This does not imply positivity for uniform changes of a movable boundary.

The independent perturbations of C are λ(v u̇_i−∂_iQ). Internal inversion forbids terms linear in C even after differentiation in B or X. The time part of δ²B gives label inertia −nL_n before entrainment. Hence M=−nL_n+vᵀDv, P=S−D and W−M=vᵀPv. As a check, adding α Σ_i C_i²/2 for a single clock increases M by αλ²v² and decreases P by αλ² with zero background change. The attempted increase past W makes a zero-velocity clock wave carry negative principal energy.

In fact the two mixed terms combine by parts at frozen coefficients into

    Q̇ᵀ(nπ_n−Dv) div u = Q̇ᵀ(Pv−b) div u.

They can change the longitudinal roots. They cancel from the Hamiltonian in velocities, and the regular Legendre map permits zero velocities at any chosen gradient by shifting the momenta. The transverse modes see neither term. Principal energy positivity on plane waves therefore gives P ≥ 0 and K_v+4μ/3 ≥ 0 even when the coupled roots are real for other reasons. Transverse causality gives μ ≤ M. Real frequencies alone would be a weaker premise.

## Homogeneous pulse and endpoint

For cell volume V, fixed sites N=nV and scalar momenta J=Vπ, use the stationary value of v·J−VL(q,v,N/V) as the cell energy. Its V derivative is −p. The fixed-v second derivative is K_v/V, the mixed v,V derivative is −b, and the vv block is −VG. Eliminating v thus **adds** bᵀG⁻¹b/V to the second derivative. This also gives dρ/d ln n=W. The useful nonnegative decomposition is

    K_fast + 4W/3 = (K_v+4μ/3) + 4(M−μ)/3 + 4vᵀPv/3 + bᵀG⁻¹b.

At g=4/9 matching requires each summand to vanish. Then Pv=b=0, so even the frozen mixed term vanishes, leaving zero longitudinal stiffness and luminal shear. This is a necessary endpoint condition. It gives no strictly positive longitudinal energy.

The resting labels have zero time current and spatially uniform flux throughout homogeneous forcing. With incoming data fixed, q̇=v(q,J/V,N/V) and J̇=VL_q have no volume-rate term. Thus y=δ ln a=I₁/M_Pl²+O(I₂) moves (q,J) only at O(I₂). The pressure difference at leading order is 3(3gW+K_fast)y. The difference of accelerations is its negative divided by 2M_Pl² to this order. Integrating twice gives −(3gW+K_fast)I₃/(4M_Pl⁴). The common first variation of the ordinary clock momentum leaves the factor −6 from the fixed-clock receiver in [653](../../research/653-clock-driven-scalars.md). Dividing by its fixed-coefficient discrepancy gives the stated limiting lower bound (3g−4/3)/(4g). Here M_Pl denotes the gravitational scale, distinct from label inertia. The whole ordered support span must shrink at fixed action. These homogeneous masks do not test spacelike separation.

## Sharp family and a failed stronger interpretation

Choose 0<v²<min W on a compact expanding interval and include the actual ordinary references in H. Along the prescribed orbit, dU/d ln n=v², hence nf′=W−v²=M and n²f″=−3gW+v². The squared penalty and normalized shear term have zero first variation there. The normalized B perturbation is twice the deviatoric strain, confirming the factor 1/4. Here G=P=1, b=v, D=0 and Pv−b=0. The longitudinal, transverse and clock squared speeds are ε, 1−ε and 1. Direct substitution gives

    K_fast + 4W/3 = 7(εM+v²)/3.

This tends uniformly to zero under the stated bounds. Neither a zero-speed endpoint nor a common short-pulse duration is needed for sharpness.

There is a concrete danger in extending this to finite wavelengths. Set E=n²A=(3g−4/3)W+7εM/3+v²/3. On a frozen prescribed metric the penalty is E(div u+3HQ/v)²/2 to quadratic order. In the longitudinal strain and Q variables the determinant of the instantaneous spatial-plus-potential energy matrix for physical wavenumber k≠0 is

    εM (k²+U″+9H²E/v²) − 9H²E²/v²,      U″=−3Ḣ.

At fixed regular g>4/9 and fixed k this becomes negative as ε,v approach zero. The positive principal energy is entirely compatible with this failure of the full frozen quadratic energy. This diagnostic alone establishes neither a growth estimate on the evolving metric nor an instability within a specified cutoff. The issue concerns this reconstruction. It does not invalidate the principal infimum or prove failure of every material replacement.

## Prior art, relevance and judgments

[Battye and Moss, §II and Eq. 45](https://arxiv.org/pdf/astro-ph/0703744) give the relativistic isotropic elastic wave relation. A particularly close precedent is [Celoria, Comelli and Pilo, Eqs. 2.4–2.10 and B2–B4](https://doi.org/10.1103/PhysRevD.98.064016). In their one-clock normalization the label inertia is W plus their hatted M₁, while the clock spatial coefficient is minus that same hatted M₁. Their strict energy inequalities already bound the inertia by W. [Celoria et al., Eqs. 4.2–4.4](https://arxiv.org/pdf/2103.10402) also analyze mixed longitudinal modes on an expanding background. Credit these precedents for the mechanics. I found no corresponding matched multiplet construction and retarded receiver bound in those sources. Retain the result because it closes the internal-relaxation loophole left by [256](../../research/256-elastic-clock-cone.md) for this specific fast experiment. P3 remains open.

- **Empirical viability remains open** against flat ΛCDM. Matching an assumed background and taking an arbitrarily short probe limit supplies no calibrated measurement or absolute residual.
- **Predictive superiority is unsupported.** The specified local class and compact law differ on the registered driven experiment. No withheld observation selects either response. No conclusion follows for spontaneous cosmological modes.
- **Explanatory superiority is unsupported.** Both sides use Einstein gravity, the same ordinary fields, masks, torus and retarded preparation. The compact law supplies its volume premise, charge and reference calibration. The local realization adds three shifts with an isotropic reference strain, winding, a canonical clock, prepared orbit, reconstructed U and f, and shear and penalty functions tied to that history. GR given the same material action and state reproduces every step. Neither scale of the compact law nor a vacuum prescription follows from this bound.
