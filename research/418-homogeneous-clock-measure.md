# 418. Does eliminating the homogeneous multiplier change the clock phase?

**LV2/P4.** At fixed spatial winding, does canonical quantization of the homogeneous auxiliary pair generate a charge- or volume-dependent factor in a matter-proper-time transition amplitude? Such a factor would qualify the classical stationary elimination used to obtain the two-scale density. Conversely, cancellation would justify that elimination in this particular quantum sector. A second test is whether the same cancellation also occurs for the physically distinct matched action of [note 416](416-multiplier-matching.md). This is an analytic test with an external metric and no validation data.

## Canonical measure on a finite regular interval

Use a compact flat spatial torus, prescribed continuous proper volume V(τ)>0, fixed W,A,b>0 and a homogeneous real clock φ. Work in matter proper time with c=1 and explicit ℏ. Take a positive clock momentum Q and the future rolling branch. The [integrated clock Lagrangian](189-compact-clock-charge.md) has no multiplier velocity. Transforming the clock velocity before imposing its auxiliary equation gives the proper-time energy

    H(Q,V,λ) = √[(Q+λW)²/A + λ²V²/b²].

The primary constraint is πλ=0. Preservation gives the secondary constraint χ=∂λH=0. In the total Hamiltonian H+uπλ, preservation of χ determines u even for time-dependent V, since ∂λχ never vanishes on this branch. Define D=W²+AV²/b². The numerator of χ is (Dλ+WQ)/A and the denominator is H. Its single root λ*=−WQ/D lies strictly between −Q/W and zero. At fixed V,Q,

    {πλ,χ}=−Hλλ,     Hλλ=Q²V²/(Ab²H³)>0.

Use the canonical second-class measure slice by slice. The square root of the determinant of the two-constraint Poisson matrix is |Hλλ|. For a regular test insertion F its integral over the auxiliary pair is exactly

    ∫ dπλ dλ δ(πλ) δ(χ) |Hλλ| F(πλ,λ) = F(0,λ*).

The one-dimensional delta Jacobian cancels the bracket determinant for each V and Q. The constrained symplectic one-form is Q dφ because πλ dλ vanishes, including when λ* moves with V. This also follows by pulling the canonical two-form back to the moving constraint surface in extended time. There is no contribution to the physical clock phase from the auxiliary pair. Using a flat λ integral with a stationary-phase prefactor in the partially Legendre-transformed integral would give a different measure. The determinant prescription and its general cancellation under regular constraint elimination are established theory. [Senjanović, original paper, section 3](https://hrcak.srce.hr/en/file/489576)

## An exact clock readout and a control with the same cancellation

The reduced Hamiltonian is Q f(V), with f(V)=V/√(AV²+b²W²). This is 1/N in [the classical clock solution](190-homogeneous-charge-response.md). Use the ordinary momentum representation restricted to Q>0. Hamiltonians at different proper times commute on this prescribed geometry. For any wave packet supported in the positive sector the momentum-space evolution is therefore

    ψ_f(Q) = exp[−iQ ∫ f(V(τ)) dτ / ℏ] ψ_i(Q).

In the clock-coordinate representation this translates the initial wave packet by the integrated clock advance. This statement uses Fourier transforms of positive-momentum amplitudes and requires no self-adjoint position operator within that sector. It also gives the relative phase of two positive charge components when such coherent preparations are admitted. The phase is exact for the homogeneously truncated Hamiltonian, even when V changes rapidly. A separate metric boundary term or an independently added vacuum energy would acquire its own phase.

As a control, supply the coefficient g>0 and replace H by H_g=H+Vgλ² before imposing the constraints. The secondary bracket now has magnitude Hλλ+2Vg. The determinant cancels its own delta Jacobian just as above. Yet the stationary energy increases strictly at finite V,Q: H has its unique minimum at a nonzero λ*, and simultaneous saturation of the lower bounds on H and Vgλ² is impossible at the new minimum. At fixed V, ∂g H_g,min at g=0 is VQ²W²/D². It is quadratic in Q and gives a relative phase proportional to Q₂²−Q₁² at first order for two distinct positive charges on the same volume history. Equivalently the response of the density to g is Q²W²/D² within a single fixed sector. Thus unit normalization of the auxiliary integral cannot select g=0. The sign and shape of this physical deformation were obtained in note 416; here it tests the interpretation of the measure.

## Domain and decision

The equality concerns a finite-dimensional canonical measure and regular finite positive V,Q. A prescribed volume, a matter time standard, the rolling branch, the two classical scales, the boundary charge or wave packet and the canonical quantization prescription are inputs. Spatial clock, label, metric and matter fluctuations have been removed **before** quantization. Integrating them out of a field theory is a different calculation. A spatially constant clock does not gauge away their physical determinant. The calculation gives neither the coefficient g of the full Wilsonian theory nor an all-modes Ward identity. An independently specified vacuum energy remains possible.

Empirical adequacy and comparative predictive performance against flat ΛCDM stay open. GR supplied with the identical constrained material, external metric, sector, symplectic structure and quantization gives the same phase. Explanatory superiority for the clock measure is unsupported. The result is a conditional application of a known identity, pending independent review. For P4 the next discriminating calculation needs a physical nonzero mode, its normalization at fixed global charge and winding, and an on-shell readout insensitive to a choice of auxiliary variable. One candidate is the difference of finite-volume vacuum energies at equal volume but different torus shapes, provided a common regulator, an adiabatic physical frequency window and control of mixed metric and matter modes can be supplied. It would test finite-size dependence separately from local matching.
