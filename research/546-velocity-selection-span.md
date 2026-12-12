# 546 · Adding triangle shapes cannot by itself calibrate the selected velocity response

**LV3/O1.** [Protocol bee7c61](../predictions/velocity-selection-span.md). Retain the growing dust closure of [543](543-smooth-second-order.md) and [544](544-smooth-redshift-kernel.md), fixed epoch, matched linear power, f, geometry and first-order tracer kernel. Use the conventional plane-parallel map, constant density bias b₁, Gaussian initial modes and tree order. Compare the exact time-dependent kernels with the EdS shortcut. The same comparison need not relate two different primary fits.

## An admissible quadratic selection direction

Use δ_m for matter contrast and Θ for the infall divergence in units of aH. For any scalar define the trace-free projector Tᵢⱼ=∂ᵢ∂ⱼ/Δ−δᵢⱼ/3 at nonzero output. Write Kᵢⱼ=Tᵢⱼδ_m. For an irrotational flow TᵢⱼΘ is minus the trace-free symmetric velocity gradient in the same units. K is the gravitational tidal field up to a background normalization by the Newtonian Poisson equation. Both are invariant under uniform acceleration or velocity shifts at fixed time. A line-of-sight selection depending on these two physical tensors may therefore contain

    O = nⁱnʲ Tᵢⱼ(δ_m−Θ/f).

The 1/f is an epoch-specific basis normalization. The two fields coincide after normalization at first order for a single scale-independent growing mode, so O starts at second order. This is a free difference direction when both tidal and velocity responses are allowed. No change to galaxy motion is required. A restriction tying the two responses to a known selection model can remove it. See [Desjacques, Jeong and Schmidt §2.2](https://arxiv.org/abs/1806.04015) for the selection framework.

## Identity before cyclic averaging

Let μ be the input cosine and ν the output cosine to the line of sight. In the shortcut, F₂−G₂=(2/7)(1−μ²), where G₂ normalizes Θ by f. Thus O in that model has kernel (2/7)(ν²−1/3)(1−μ²). The required change in Z₂ is (b₁δ+eν²)(1−μ²), with δ and e as in 544. Supply exactly these shifts to the shortcut tracer density,

    (b₁δ+e/3) [ (2/3)δ_m² − KᵢⱼKⁱʲ ] + (7e/2) O.

Here the operators have no factors of 1/2. The bracket has kernel 2/3−(μ²−1/3)=1−μ². The sum reproduces the required change exactly for every nonzero output. Its spatial average may be subtracted. Since the shifts start at quadratic order, mapping them to redshift space adds no displacement product at this order. The observed linear kernel stays fixed. The construction uses freedom in both scalar bias and anisotropic selection. O is a direction in the selection basis, not an extra coefficient on top of a complete basis.

This copies all tree auto and cross bispectra of density tracers with freely adjustable shifts for each tracer. The same shift of O works across tracers for the zero initial O response of 544. If their existing responses differ, the change of the O kernel also has to be absorbed separately for each tracer. The identity in the common Fourier kernels survives any identical subsequent linear window on these fields. This includes the [545 harmonic](545-velocity-bispectrum-harmonic.md), but does not rely on an equilateral orientation or an approximately small signal.

**Judgments.** Conditional proved-math supporting corollary. The uncalibrated tracer-only test cannot distinguish this particular time dependence in the specified nuisance class. This is an identifiability obstruction, not evidence for a real selection effect. Fixing the O response, using independent velocity information, or measuring a genuine matter leg can leave a residual. Multiple redshifts need a justified relation between selection coefficients to break an epoch-wise identity. The comparison does not cover unequal linear evolution, scale-dependent growth, loop terms, stochastic selection or an actual lensing projection. The extra nuisance freedom supplies the mimicry and derives no law.
