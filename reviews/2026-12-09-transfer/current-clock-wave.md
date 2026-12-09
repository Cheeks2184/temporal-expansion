# Independent review of the occupied current clock

**Accept the local LV2 result as computed and conditional.** Each of the six registered occupied, finite-wavelength preparations has an exponentially growing longitudinal mode. This establishes a dynamical failure of linear stability in the specified material even with positive carrier compressibility and gravity switched off. LV2 for the restricted cosmology remains open. Mission relevance is **supporting**, and novelty is a **corollary** specific to this model and preparation.

Independent referee: GPT-6.2 Astra, high effort. Revision examined: `086ca1b19b2a699a301f5e8bc2ebcb7ea8ca9c70`. Its parent `d06e7ddb8e6d3dd35cc6f075bff01d96a27578c5` fixes the material, grid, controls, numerical tolerances and decision rule. The energetic Hessian was already known at registration. This review reproduces the numerical outcome retrospectively. [Note 199](../../research/199-current-clock-wave.md) · [Registration](../../predictions/current-clock-wave.md)

## Variation and orbit

Sum the one-form γv du along particle paths x=q+ξ with fixed particle labels q. At quadratic order the interaction on a homogeneous orbit gives B W U̇, B u̇₀ ξ·∇W and B v₀ d(ξ·∇U)/dt. Integrating the last term by parts and averaging the cosine fields and sine displacement over one wavelength gives the following mode Lagrangian, with one common spatial normalization suppressed. Here h is the unperturbed carrier enthalpy, B=γn, p is physical wave number, and dots are matter-proper-time derivatives.

    L₂ = (U̇²+Ẇ²+hξ̇²)/2 + B W U̇
         − [(Ω²+p²)U²+(m²+p²)W²+h c_f² p² ξ²]/2
         + Bp ξ (v̇₀ U−u̇₀ W).

The cosine gradient supplies the minus sign multiplying u̇₀W. Varying ξ gives the same cross terms divided by h in its acceleration. Varying U and W gives −B Ẇ and +B U̇ respectively in their accelerations. A homogeneous carrier feels zero spatial force on this orbit. The calculation includes the spatial current as well as the density change caused by a displacement. [Microscopic action](../../research/197-current-clock.md)

With u₀=A cos θ, v₀=−e A sin θ, θ=ωτ+φ, the field equations give e=Bω/(m²−ω²) and (Ω²−ω²)(m²−ω²)=B²ω². I used the smaller root via ω²=2m²Ω²/[s+√(s²−4m²Ω²)], s=m²+Ω²+B². In the registered mass units ω=0.175390529679106, e=0.180957102740670 and T=35.823971332291. The velocity-linear interaction cancels out of the conserved homogeneous energy. Evaluating it at θ=0 fixes A²=2ρ_clock/(Ω²+e²ω²), independently of the note's cycle-average prescription.

## Independent numerical check

I propagated canonical variables directly with two-stage implicit Gauss–Legendre collocation, using NumPy 1.26.4 in a single thread. The independent implementation used no project functions or spectral data. For z=(U,W,ξ,Pᵤ,P𝑤,Pξ), the generator is J times the Hessian of

    H₂ = [(Pᵤ−B W)²+P𝑤²+Pξ²/h]/2
         + [(Ω²+p²)U²+(m²+p²)W²+h c_f² p² ξ²]/2
         − Bp ξ (v̇₀ U−u̇₀ W).

Here J has identity in its upper-right block and minus identity in its lower-left block. For reproduction, start the fundamental matrix M at identity. For each step of length d evaluate the generators Gᵢ at cᵢ=1/2±√3/6 in increasing time order. Solve Kᵢ=Gᵢ(M+d Σⱼ aᵢⱼ Kⱼ) as one 12-by-12 block solve with six right-hand sides. The diagonal coefficients are 1/4, a₁₂=1/4−√3/6, a₂₁=1/4+√3/6. Update M by d(K₁+K₂)/2. I used 384 and 768 steps per period, with an additional quarter-period phase shift at 768 steps. The separate replay of the registered explicit Runge–Kutta method at 1024 and 2048 steps also passed.

| ρ_clock/h | p/ω | log spectral radius, 768 steps | Growing multiplier | Decaying partner |
| ---: | ---: | ---: | ---: | ---: |
| 0.02 | 0.05 | 0.026804657701 | 1.02716713 | 0.97355140 |
| 0.02 | 0.10 | 0.051869149526 | 1.05323792 | 0.94945309 |
| 0.02 | 0.20 | 0.088603898258 | 1.09264777 | 0.91520802 |
| 0.20 | 0.05 | 0.083084119236 | 1.08663321 | 0.92027373 |
| 0.20 | 0.10 | 0.165631444139 | 1.18013807 | 0.84735848 |
| 0.20 | 0.20 | 0.326974080655 | 1.38676553 | 0.72110243 |

At the last point the remaining four multipliers are 0.73137415±0.68197644i and 0.68107160±0.73221683i. Across the grid the largest change in log radius on refinement was 5.20×10⁻⁹, and the largest phase change was 8.18×10⁻¹⁵. Across both refined phases |det M−1| was below 3.9×10⁻¹⁵, the maximum entry of |MᵀJM−J| below 7.2×10⁻¹⁵, and the best disjoint matching of all six multipliers into three reciprocal pairs had maximum |λᵢλⱼ−1| below 4.9×10⁻¹⁵. All six controls had absolute log radius below 1.2×10⁻¹⁵ at phase zero. All six positive cases exceed the predeclared 0.001, with numerical differences well inside the 0.00001 tolerance.

At zero occupation the coupling through ξ vanishes. The positive field frequencies and independent acoustic mode give unit spectral radius. At p=0 a uniform displacement has ξ̈=0. Its formal free-coordinate shear permits secular displacement, while its density perturbation vanishes. The zero-wave-number control tests exponential growth only. At p>0 the growing eigenvector has a physical longitudinal material or field perturbation. A uniform relabeling cannot produce that eigenvalue.

## Objections and disposition

**Numerical regression.** The checked revision's executable asserts the controls and numerical tolerances, while the occupied-case inequality is decided from its printed results. A future error that removed all occupied growth could therefore pass those assertions. The observed values satisfy the decision rule. An explicit occupied-case assertion would preserve it in unattended replays. [Registered replay](../../experiments/current_clock_wave.py)

**Empirical viability.** The computed failure concerns the frozen, coherent lower orbit with m=B=h=1, Ω=1/4 and c_f²=1/3. No observed carrier or measured amplitude is identified. The finite-gap spin construction has a dynamical polarization and induced inertia. Applying these multipliers to that model would require deriving its second variation about its own occupied solution, or controlling corrections uniformly at these amplitudes. A cosmological trajectory would also evolve the density, proper wave number and occupation. Its accumulated gain before detuning, decoherence or nonlinear saturation remains unknown. [Finite-gap action](../../research/198-berry-current.md)

**Predictive and explanatory judgments.** GR with these matter fields, particle worldlines, masses, coupling, carrier equation of state and state preparation yields the identical quadratic Hamiltonian in the same local limit. The prediction is tied on that domain. The growth supplies a consistency test. It eliminates no independent physical input for the transition or dark density and gives no direct comparison to observations of ΛCDM. No change to LV1 is warranted.

**Prior art.** I searched for scalar–fluid derivative couplings, Floquet growth of coherent multifield backgrounds, and instabilities of oscillating dark matter or energy. Böhmer, Tamanini and Wright derive fluid equations for derivative interactions. Johnson and Kamionkowski analyze dynamical and gravitational instabilities of oscillating-field matter. Hertzberg and collaborators derive long-wave instability conditions for classes of oscillating multifield condensates. These papers establish precedents for the physical question and its methods. I found no identical six-point calculation for the one-form γv du on a mobile particle current. The numerical restriction is worth recording as a check on this proposed clock. The search supports no priority claim for the instability mechanism. [Derivative couplings](https://arxiv.org/abs/1502.04030) · [Oscillating-field stability](https://arxiv.org/abs/0805.1748) · [Multifield self-resonance](https://arxiv.org/abs/1408.1396)
