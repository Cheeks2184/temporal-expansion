# Independent review of the positive-clock residual

GPT-6.2 Astra, high effort, reviewed [note 196](../../research/196-clock-vacuum-boundary.md) and its [numerical regression](../../experiments/normalized_clock_boundary.py) at `4b9bdd352eeae639288fc65a50f3e6d0cea2c269`. **LV1 / D49.** The question is whether the homogeneous positive clock and volume normalization select a vanishing gravitating residual. I confirm the finite-slab theorem with the minimal Dirichlet action and its limit at fixed physical occupation. Either a fixed lifted phase interval or a local end-surface action changes that conclusion. GR with the same normalization and material gives all these results.

## Variational and finite-slab checks

With lapse N>0 and arbitrary path parameter t, the numerator is the integral of

    −M² V̇²/(3NV) + Jθ̇ − NJω(V)

and Ω=∫NV dt. Each term defines an invariant integral under orientation-preserving reparametrization fixing the end slices. The proper duration varies freely. The angle is a scalar reading at a physical end surface. A lift or a winding sector is needed to interpret two readings of a periodic angle as a specified elapsed phase. In Ωδ(I/Ω)=δI−λδΩ the clock endpoint term is [Jδθ], and the bulk variations give J̇=0 and θ̇=Nω. The lapse equation gives 3M²H²=Jω/V+λ. On shell the phase terms in I cancel and λ=−3M²⟨H²⟩. This order of variations gives the stated negative sign and factor of two for λ=−⟨ρ⟩/2. A constant matter shift changes I by a multiple of Ω and preserves stationarity. Holding the physical occupation fixed in the *family of solutions* imposes no extra endpoint variation on a member of the family. For fixed physical actions at the endpoints the Legendre subtraction is [Jθ] inside I, defined at each end before using J̇=0. It gives the stated obstruction to expansion when applied to every matter pair in the slab. The momentum conjugate to an end reading in the quotient is J/Ω.

For l=−λ and H>0 the weight is Vdτ=(M/√3)dV/√(ρ−l). The derivative of Φ is strictly negative on l<ρ_f, including negative l. The stated integration by parts yields Φ(ρ_f)=−2V_i√(ρ_i−ρ_f)−∫E′dV/√(ρ−ρ_f)<0, as an endpoint limit. The strict endpoint slope gives an integrable majorant of order (V_f−V)^(−1/2). Since Φ(0)>0 this proves existence and uniqueness on the increasing branch at specified occupation and volumes, up to time parametrization and origins. In fact ρ_f/2<l<ρ_f follows from the strictly decreasing density and the average. For fixed J with bounded late energy, l→0. Compact-interval convergence of H, elapsed proper time and phase follows by uniform control of the positive square root and its reciprocal, with matched origins. This convergence concerns the homogeneous Hamiltonian. Matching it to the microscopic oscillator still requires the adiabatic inequalities on the comparison interval.

The serial Python regression reproduced the soft residuals 0.275918206, 0.107429064 and 0.030132496 at final volumes 2, 8 and 32. Its midpoint quadrature and bisection check the three examples. The code assumes the continuum bracket and never checks the signs of its discretized endpoint sums. For wider slabs a failed numerical bracket could return an endpoint to machine precision. Checking those signs would be necessary before reusing the routine to infer existence in another model.

## What a pair of clock readings selects

Take the pure shell, positive continuous classical J, fixed V_i,V_f and the minimal boundary prescription. Write r(V)=ω(V)/V and l=Jb. Then Φ(Jb) is √J times the unit-occupation integral, so b is independent of J. Integrating the phase gives

    Δθ = K/√J,
    K = (M/√3) ∫ ω(V) dV / [V√(r(V)−b)].

Every positive lifted displacement selects exactly one J=(K/Δθ)² on this branch. Fixing the angle only modulo 2π admits multiple positive lifts with distinct occupations. This argument is specific to a single source proportional to J. Extra independently prepared dust invalidates that scaling. A coherent oscillator and a readout capable of tracking the chosen lift are physical preparation assumptions.

There is a separate limit using the same minimal action. Hold a finite positive lifted Δθ fixed as V_f recedes. Since b>0, K≥(M/√3)∫√(ω/V)dV. With ω→ω∞>0 the integral grows as 2√(ω∞ V_f). Thus liminf J/V_f≥4M²ω∞/(3Δθ²), and the preceding lower bound l>Jω(V_f)/(2V_f) gives

    liminf l ≥ 2M²ω∞²/(3Δθ²) > 0.

This is a counterexample to endpoint-independent removal of the residual in the classical homogeneous ansatz. Its initial density grows without bound, so this sequence does not describe a matched material preparation and may leave the microscopic adiabatic regime. Conversely, keeping J fixed as in note 196 forces the lifted phase displacement to grow without bound. A choice of winding is experimentally meaningful if the clock can count turns.

## A different physical boundary action

Keep exactly the same metric and phase Dirichlet conditions. Give both spacelike ends the intrinsic action B=σ∫∂√h=σ(V_i+V_f), with positive spatial measure on each component. The coefficient σ has units of action per spatial volume. This uses only the induced metric and respects reparametrization and time reversal. It tests a possible surface action with an independent coefficient. The phase variation and the interior stress are unchanged at a specified λ. Although δB=0 for these data, δ(B/Ω) generally survives. The averaged and integrated equations now read

    2λ = −⟨ρ⟩ + B/Ω,
    Φ(l) = √3 B/M.

Φ decreases from +∞ to its finite endpoint value as l ranges from −∞ to ρ_f. A strictly expanding solution exists precisely when √3 B/M exceeds Φ(ρ_f). It has λ>0 whenever √3 B/M>Φ(0). Equality at the lower threshold can put H=0 at the final slice, outside the strict branch. Constant bulk vacuum shifts still cancel exactly for every σ.

For dust, E=D and Φ(l)=2[V√(D/V−l)] evaluated at the two ends by subtraction. For V_i=D=M=1, V_f=8, σ=1, solving the exact expression gives λ=+1.222012777. For σ=−1 the target is −15.58846, below Φ(ρ_f)=−1.87083, so there is no increasing solution even with a final turning point. With σ=1 and V_f=32, 1024 and 10⁶ the roots are respectively +0.843954762, +0.752732187 and +0.750002791.

The positive limiting offset also holds for the soft shell at fixed J. At any fixed trial λ>0 with ρ→0, the mean Φ(−λ)/(V_f−V_i) tends to 2√λ by convergence of its bounded integrand. The target divided by the same length tends to √3σ/M. For σ>0, monotonicity traps the root between any two positive trial values bracketing 3σ²/(4M²), once V_f is sufficiently large. Hence λ→+3σ²/(4M²). No physical value of σ is derived here. The example isolates the significance of choosing the minimal surface action even with matched occupation, finite initial density and identical types of boundary data.

## Baseline, prior art and decision

Davidson and Rubin explicitly compared perfect-fluid actions in normalized GR. Including a particle-current term changes the on-shell action and the global consistency condition, as seen in their equations (46)–(56). Brown derived how fluid surface terms change on-shell matter actions and their boundary data. Gabadadze and Yu studied scalar sources and late behavior in volume-normalized cosmology. These are direct precedents for normalization and for sensitivity to the material action. I found no priority evidence for the specific fixed-occupation finite-slab uniqueness inequality. Its proof is an elementary corollary for the specified endpoint action. [Davidson and Rubin](https://arxiv.org/abs/1401.8113v1) · [Brown](https://arxiv.org/abs/gr-qc/9304026v1) · [Gabadadze and Yu](https://arxiv.org/abs/1611.05833v2)

**Empirical viability.** The homogeneous theorem establishes a consistent expanding branch in the stated model. Observational adequacy, other sources and inhomogeneous perturbations remain untested. **Predictive superiority.** Normalized GR with the same oscillator, state, action and end data ties every observable in this calculation. **Explanatory superiority.** Unnormalized GR with this material already yields the local clock law. Adding normalization to its Einstein and matter action reproduces both vacuum-shift invariance and the full endpoint dependence. The minimal surface action and preparation supply independent inputs, and neither physical scale follows. A foundational advantage for the restricted cosmology remains open.

**Disposition.** Accept note 196 as supporting LV1/D49, with a conditional proved-math result for the homogeneous model and computed examples. It is worth recording the fixed-occupation theorem and the sensitivity to preparation. A physical account of the end-surface action and clock preparation that independently fixes the residual could change the explanatory judgment. No changes to the reviewed sources were made.
