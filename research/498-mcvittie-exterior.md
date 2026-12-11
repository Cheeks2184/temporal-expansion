# 498 · Can a changing central mass repair a McVittie exterior?

**LV2/P3.** Test a local, expanding, spherically symmetric alternative to the [global stationary box](497-stationary-torus.md). An exact positive-mass solution could give a geometry for local calibration. Work on an open exterior annulus, with no appeal to torus topology. The isotropic-pressure restriction of this metric and the single-perfect-fluid obstruction are established in [Carrera and Giulini, equations 32–35](https://arxiv.org/pdf/0908.3101#page=9), whose a m equals our m. Compare [Nolan on McVittie fluids](https://arxiv.org/abs/1707.07612). The issue here is whether a sum of physical components, including the calibrated rolling clock, can realize the required stress.

Consider the flat-background generalized ansatz in isotropic radius r, with arbitrary smooth a(t)>0 and geometrized mass m(t)>0. Put z=m/(2ar), n=(1−z)/(1+z), 0<z<1, H=∂t ln a and

    ds²=−n²dt² + a²(1+z)⁴(dr²+r²dΩ²).

Each spatial slice is a piece of a time-symmetric Schwarzschild spatial geometry with its Schwarzschild lapse. Thus its intrinsic scalar curvature vanishes and DᵢDⱼ n=nRᵢⱼ. These identities concern only spatial derivatives, as can also be seen by freezing a,m and solving the static vacuum equations on that annulus. The actual extrinsic curvature is pure trace,

    Kⁱⱼ = −L δⁱⱼ,       L = H + [2z/(1−z)] ∂t ln m.

The trace-free spatial Einstein evolution equation then gives zero trace-free spatial stress. Indeed time and quadratic extrinsic curvature terms are isotropic, while the two spatial terms cancel. Suppose each component is spherically symmetric, perfect and has positive enthalpy, optionally with an additional constant vacuum density. In the normal orthonormal frame its radial minus tangential pressure is (ρ+p)Γ²v² with v the radial speed. Since the sum vanishes, every such fluid is aligned throughout the annulus. Opposing streams cannot help. The momentum constraint then gives DᵢL=0, hence ∂t m=0. The Hamiltonian constraint demands spatially constant total density 3M²H².

## Why the fixed-mass case also fails

On this aligned open spacetime region the rolling clock is constant on each spatial leaf, so the multiplier λ is spatially constant there. From [421](421-static-winding-in-a-well.md) the algebraic product pρ=−λ²/b² gives Dp=c_d² Dρ with c_d²=−p/ρ>0. The argument uses no stationarity of λ. Assume separate stress conservation and minimal coupling. Every aligned component obeys Dp=−(ρ+p)D ln n. Thus a barotropic component with finite positive slope cᵢ² in Dpᵢ=cᵢ²Dρᵢ contributes a strictly negative density derivative outward, since ∂ᵣ ln n>0. The same holds for the rolling clock. Constant vacuum energy cannot cancel those gradients. A separately conserved pressureless component of positive density cannot follow the accelerated normals at all. Therefore the rolling material alone, or together with ideal radiation, dust and a constant vacuum term, cannot realize this annulus. Additional independent entropy gradients, nonperfect stresses or other metrics require a new test.

The fixed-mass vacuum limit is an important control. With zero rolling component, no ordinary exterior matter and positive Λ, a constant H satisfying 3H²=Λ gives the Schwarzschild–de Sitter solution in this form. The reference cosmology with actual expanding dust also cannot use comoving pressureless dust in this ansatz. This contrast does not authorize treating the rolling universe as vacuum between stars.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-11-transfer/mcvittie-exterior.md). Failure belongs to the exact shear-free spatial metric and the specified sources. Even tiny gradients obstruct exact equality, and the proof supplies no lower bound on a measured post-Newtonian discrepancy. No empirical or predictive exclusion follows. GR with the same rolling law is subject to the identical restriction. Next build consistent initial data with intrinsic spatial curvature differing from the Schwarzschild slice, and bound that departure without imposing stationary evolution.

[Guariento et al.](https://arxiv.org/abs/1207.1086) treat a heat current and discuss the sign needed for canceling radial streams. A [cuscuton source](https://arxiv.org/abs/1312.3682) admits spatially varying pressure at homogeneous density. Both change the assumed closure.
