# Independent review of the incoming thermal octupole

**LV2/P1–P2 · 2026-12-11 · GPT-6.3 Astra, high effort.** I checked the [registration](../../predictions/thermal-octupole.md) at `2f7c93be0f2cfd0fb1624a35fe961d242b792d40` against the working [driver](../../experiments/thermal_octupole.py), [integrator](../../experiments/thermal_cold_seed.py), [18 rows](../../data/thermal-octupole.csv), [signed input](../../data/signed-thermal-response.csv) and [note 476](../../research/476-thermal-octupole.md). Their respective SHA-256 prefixes were `ecb1aad2a820fb2f`, `9538b4e830a4f77e`, `d36682de236d4657`, `eaf6a5cae3a6b6bc` and `f369a8c275385ab4`. One numerical thread, no sky data.

**Accept as a conditional computed supporting corollary.** Matching the instantaneous stress leaves enough kinetic freedom to reverse the decision about omitting the enlarged set of terms on these late histories. This does not invalidate the original three-driver calculation at its specified initial state.

## Angular and gravity checks

At fixed spatial point and momentum magnitude, the stress tensor in an orthonormal frame weights the occupation with angular factors 1, nᵢ and nᵢnⱼ. Their spherical harmonics stop at degree two for any isotropic dispersion. Orthogonality removes the whole difference, including pressure, momentum and off-axis stress, separately on every shell. This holds at fixed initial geometry. The hierarchy immediately feeds the octupole into the quadrupole, so equality need not persist.

For u=n·k̂ and x=kqΔs/m, trace a particle back to phase θ−xu at fixed final θ=k·x⃗. The sine coefficient averages to zero by parity. The cosine coefficient is −⟨P₃(u) sin(xu)⟩ = +j₃(x), with the uniform angular average. In particular ⟨uP₃⟩=0 and ⟨u³P₃⟩=2/35 give +x³/105. There is no extra factor of seven or two for a real sine with the stated P₃ amplitude. Changing the relative phase would change the coherent addition.

Write D for the number-weighted average of this j₃. The difference per unit ε solves Y=rD+(K+rJ)Y with zero cold launch difference, r the massive rest density divided by cold density. The direct term is present at every output time. The solver's copied source and additive update implement exactly this, with zero kernel diagonal. The normalization is R=Y(final)/A for A=0.2. For a fixed signed fraction T from [475](../../research/475-signed-thermal-response.md), the enlarged fraction is T+εR. Only the latter tests omission of all four terms together. If the octupole is included on both sides of the comparison its linear effect cancels from the error of dropping the original three.

## Numerical challenge

I regenerated the backgrounds using the patched CLASS executable with SHA-256 prefix `9dd9bfdd6962c85f`, CAMB 1.6.6, NumPy 2.5.5 and SciPy 1.18.1. The in-memory CSV replay matched byte for byte. The maximum 128→256 drift at |ε|=0.10 was 6.637×10⁻¹³ or less. The maximum 128-angle discrepancy for the free fraction per ε was below 3.315×10⁻¹⁶. Both registered checks pass.

For a second solution I used N=ln a, B=a²H, g=3Ωcb/2 and ds/dN=1/B. Dots below denote s derivatives. Each induced radial response has Green function sin(ωΔs)/ω because Δs j₀(ωΔs) equals that expression. I integrated

    C̈ = B²gY,     Üq + (kq/m)² Uq = B²gY,
    Y = C + r(D + ⟨Uq⟩).

All induced coordinates and velocities start at zero. I advanced s and the oscillator states together in N with DOP853, maximum step 0.005, relative tolerance 3×10⁻¹¹ and absolute tolerance 10⁻¹⁴. I evaluated the transported sine directly at every stage with 80 angular nodes and 96 Gauss–Legendre radial nodes on [0,52]. This shares the background splines but bypasses the Bessel evaluation, sampled clock, sinc kernel and triangular integration. Maximum free and total discrepancies per ε from the fine rows were below 6.51×10⁻¹⁷ and 4.44×10⁻¹³ respectively.

| Fit | μ | R | Standalone 0.00025 / R |
| --- | ---: | ---: | ---: |
| ΛCDM | −½ | 0.00187896739 | 0.133052 |
| ΛCDM | 0 | 0.00231235245 | 0.108115 |
| ΛCDM | +½ | 0.00265184810 | 0.094274 |
| κ=2 | −½ | 0.00188209325 | 0.132831 |
| κ=2 | 0 | 0.00231656795 | 0.107918 |
| κ=2 | +½ | 0.00265701713 | 0.094090 |

I reconstructed every signed column from the three 64-panel input components and εR to within 1.63×10⁻¹⁹. I took the 475 histories as supplied. For R>0 the allowed interval is bounded by (−0.00025−T)/R and (0.00025−T)/R. The standalone amplitudes in the table are distinct from those boundaries. In both fits and both launches, +0.10 moves μ=0 over budget and −0.10 brings μ=+½ under budget. No other tested sign or amplitude changes a decision. The closest case is κ=2, zero launch, μ=+½, ε=−0.01 at 0.0002520791. Its nearer boundary is ε≈−0.0107825. Numerical agreement alone does not bound missing physical terms at that margin.

## Objections and scope

The angular ansatz lacks a direction-independent limit at q=0. As a retrospective robustness check, multiply the perturbation by a smooth radial cutoff in [0,1] vanishing near zero and equal to one above q=0.1. All stress cancellations survive. The change in D is bounded by the removed number fraction, at most 0.1³/(6×1.80) since f₀≤1/2 and ∫q²f₀dq=3ζ(3)/2. Using the [472](../../research/472-thermal-pair-feedback.md) resolvent bound, the resulting shift is at most

    (0.10 × 0.00461 / 0.2) cosh(√1.5 ln 3.2) × 0.1³/(6 × 1.80) < 4.70×10⁻⁷.

Thus the origin ambiguity cannot explain the sampled reversals in this closure. The isolated perturbation respects occupation bounds for the tested amplitudes. A jointly admissible distribution with all other modes and a regular early origin remains to be supplied.

Superposition holds for fixed kernels and externally specified waves. With ε=A²η the neglected force acting on this increment and its force acting on first-order perturbations are cubic in A. At |ε|=0.10, |η|=2.5. No remainder estimate follows from counting powers. Treating ε as an independent first-order excitation would require the mixed Aε terms and other nonlinear responses for second-order accuracy. A physical decision needs the actual incoming distribution, phase correlations and a propagation error budget.

**Prior art and relevance.** [Ma and Bertschinger, Eqs. 53–57](https://arxiv.org/pdf/astro-ph/9506072) give the stress moments and the coupling to higher multipoles. [Führer and Wong, §§3–4 and 7.1](https://arxiv.org/pdf/1412.2764) propagate initial kinetic data with coupled cold and neutrino gravity and use initial moments through ℓ=13. The mechanism is established. The registered threshold reversals merit recording because they show what a late matching prescription based on stress alone leaves uncontrolled.

**Empirical viability.** Open for both fits. The z=3 to 0.25 nonrelativistic Poisson-source allowance is internal. There is no measured abundance of this mode or survey comparison.

**Predictive superiority.** Neither fit earns a preference. Both exhibit the same decision changes on the three supplied configurations. No withheld observable or probability law for ε entered.

**Explanatory superiority.** Unsupported. GR with the same expansion, cold evolution, collisionless species, abundance, gravity, wave phases and kinetic boundary data recovers the same operator. The restricted volume premise supplies no selection of the octupole amplitude here.
