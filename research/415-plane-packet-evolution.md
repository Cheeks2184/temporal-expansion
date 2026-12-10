# 415. A finite compensated packet in the nonlinear fixed-winding theory

**LV2/P2.** The [registered test](../predictions/plane-packet-evolution.md) evolves a smooth plane-symmetric density and relative-velocity perturbation. The initial normal-frame radiation density cancels the change in the dark density. The initial flux supports a spatial variation of transverse expansion on an intrinsically flat clock slice. Unlike holding a scalar coefficient fixed to its homogeneous time history, the computation enforces the compact winding evolution at each integration stage. The [earlier plane preparation](187-plane-dark-compression.md) supplies the fixed-charge relation and its first time derivative. Plane-symmetric relativistic hydrodynamics is established numerical prior art. [Anninos, *Plane-symmetric cosmology with relativistic hydrodynamics*](https://doi.org/10.1103/PhysRevD.58.064010) · [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1)

## Metric, material and constraints

Use the dark clock for time, vanishing shift and normal-transported spatial coordinates on a periodic torus. The metric is −N²dt²+exp(2L)dx²+exp(2B)(dy²+dz²). Set D=exp(−L)∂x, q=DB, volume element ν=exp(L+2B), longitudinal and transverse expansion rates U=L_t/N, V=B_t/N, and θ=U+2V. The principal spatial Ricci components are −2(Dq+q²) and −(Dq+2q²). Choose the dimensionless clock, volume and gravity units of the registration. Here N=√(1+s²), s=dU_label/dV_proper; the longitudinal rate U is distinct from the label measure. With angle brackets denoting a coordinate-period average, the uniform negative multiplier is λ=−2/⟨ν N²/s⟩, ρ=−λN/s and p=λs/N. Its logarithmic derivative k follows by combining dark energy conservation with ∂t⟨νs⟩=0:

    ∂t ln s = N² k + Nθ,        k = −2⟨sν Nθ⟩/⟨sν N²⟩.

The stress and constraint use the instantaneous λ; its input is the conserved charge. The positive proper volume per unit label is 1/s. A fixed coordinate element has proper volume ν, and generally has variable label content sν. Both must be tracked.

Let E and J be the normal-frame radiation energy and signed orthonormal flux, with E>|J| on the physical branch. Inverting the boosted perfect radiation stress gives pᵣ=(√(4E²−3J²)−E)/3, longitudinal stress Sₓ=pᵣ+J²/(E+pᵣ), transverse stress pᵣ. The Hamiltonian and momentum constraints on each leaf in the chosen units read

    −2Dq−3q²+2UV+V²=E+ρ,        2[DV+q(V−U)]=J.

The initial conditions solve both identities by construction. The radiation velocity in the normal frame is J/(E+pᵣ). The reported ratio |J|/E tests its timelike domain. The electric Weyl eigenvalue difference measured by a normal observer is −Dq+V(U−V)−(Sₓ−pᵣ)/2, obtained by taking the trace-free spatial Gauss equation. This measures a physical tidal anisotropy through nonlinear evolution.

## Forward equations

The mixed spatial Einstein evolution and the two radiation conservation equations reduce to

    U_t = D²N + N[2(Dq+q²)−θU+(ρ−p)/2+Sₓ],
    V_t = q DN + N[Dq+2q²−θV+(ρ−p)/2+pᵣ],
    E_t = −N[DJ+2qJ+USₓ+2Vpᵣ+θE]−2J DN,
    J_t = −N[DSₓ+2q(Sₓ−pᵣ)+(θ+U)J]−(E+Sₓ)DN.

The radiation trace vanishes. The last equation evolves the orthonormal flux, accounting for the change in the longitudinal metric length. Homogeneity gives ρ=2/√(1+ν²), E=3ν^(−4/3), U=V=√[(E+ρ)/3]. The [replay](../experiments/plane_packet_evolution.py) evolves log lengths, both expansion rates, log s, E and J. It re-evaluates the global integral at each RK4 stage. Smooth periodic fourth-order finite differences are appropriate before shocks or underresolution. No diffusion, constraint projection or fitted coefficient enters the evolution.

## Finite-interval results

| Grid | Max Hamiltonian residual / H₀² | Max momentum residual / H₀² | Max relative winding drift | Max homogeneous relative error |
|---:|---:|---:|---:|---:|
| 64 | 8.26×10⁻⁶ | 2.65×10⁻⁵ | 9.07×10⁻¹¹ | 2.30×10⁻⁸ |
| 128 | 5.28×10⁻⁷ | 1.68×10⁻⁶ | 5.57×10⁻¹² | 1.38×10⁻⁹ |
| 256 | 3.32×10⁻⁸ | 1.06×10⁻⁷ | 3.44×10⁻¹³ | 8.46×10⁻¹¹ |

These upper bounds cover the 65 registered outputs. The largest 128-to-256 difference in any registered extremum was 7.61×10⁻⁵, below 0.001. No registered failure occurred before H₀N₀t=1. On the final 256-cell slice the proper volume per label ranges from 4.48606 to 4.57671, coordinate volume from 4.52117 to 4.56803, lapse from 1.02359 to 1.02454 and maximum |J|/E is 0.0089834. The signed electric Weyl eigenvalue difference spans [−0.00412332,+0.00412857] H₀². The end clock time is one *initial* Hubble time converted using the background initial lapse. Elapsed local proper time varies across normal worldlines.

**Judgments.** This is one finite-amplitude, constraint-compatible, synthetic initial state in one periodic plane symmetry class. Empirical viability at a physical survey wavenumber and comparative predictive performance versus ΛCDM remain open. GR with this same material, two scales, charge, winding, radiation loading, periodic domain, gauge and packet preparation inherits the evolution. The packet derives no normalization or initial law. The constrained material has an extra rolling degree of freedom relative to flat ΛCDM. Explanatory superiority is unsupported for this comparison. The finite result leaves the first loss time beyond the tested interval undetermined. A matter survey requires a physical calibration of the allowed state and wavenumber, three-dimensional perturbations, ordinary matter and controlled multi-stream or shock treatment. Run `python3 -m experiments.plane_packet_evolution` with NumPy and one numerical-library thread.

## Conditional protection of the volume Jacobian

There is also an analytic sufficient condition on a smooth compact interval, independent of this packet or its plane symmetry. Restore A,b>0 and N²=A+b²s². Define m as the average of θ/N with positive weight sN²dV. The clock and winding equations give k=−2Am and ∂t ln s=Nθ−2N²m in normal-transported coordinates. Suppose θ_min≥0 and θ_max≤2θ_min on every leaf. At any maximum of s, N=N_max and m≥θ_min/N_max, so the upper right derivative of ln(s_max) is at most N_max(θ_max−2θ_min)≤0. Compactness and smoothness suffice at moving or multiple maxima. Thus N≤N_*≡max N(0). On all normal lines m≤θ_max/√A and

    s_min(t) ≥ s_min(0) exp[−(2N_*²/√A)∫₀ᵗ θ_max(t′)dt′].

For finite integrated expansion, both 1/s and N are controlled by the initial bounds. Also ν_t=Nθν, so a positive initial metric volume stays positive under these hypotheses. This replaces an assumed two-sided bound on label density by a sufficient condition on the expansion of the physical normal congruence. It is a continuation diagnostic conditional on a smooth foliation. Neither expansion pinching, gradient regularity nor shock avoidance follows from the initial constraints alone. A failed inequality removes the guarantee; it supplies no singularity diagnosis. This analytic criterion was derived after the numerical protocol and is separate from its registered decisions.

The [independent spectral evolution](../reviews/2026-12-10-transfer/plane-evolution-and-multiplier-matching.md) reproduces all seven extrema to 2.1×10⁻⁷ across all 65 outputs at 256 points. A Raychaudhuri-only trace evolution amplified numerical constraint error and failed the Hamiltonian tolerance at output 30. The alternate curvature reading and conservative radiation evolution support the registered trajectory within its stated domain.
