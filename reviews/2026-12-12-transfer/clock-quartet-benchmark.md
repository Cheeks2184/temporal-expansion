# LV2/P1 · Independent review of the fixed classical Ricci comparison

GPT-6.3 Astra, high effort, 2026-12-12. I reviewed [703](../../research/703-clock-quartet-benchmark.md) at `83f1915058f22a7b2d86b809cd1bab7c9430c932` against the [retrospective benchmark](../../predictions/clock-quartet-benchmark.md) and [699](../../research/699-clock-quartet-launch.md)–[702](../../research/702-clock-quartet-gravity.md). I checked the input to and consequences of 702's geometric estimates. Their internal derivation is assigned separately. One numerical thread, no survey access.

**Pass as a conditional proved-math supporting corollary given 702.** The comparison with the exact radiation integral meets .001. The decisive risks were a large vacuum term multiplying a metric variation, an omitted initial or force derivative, and sampling at coordinate time. Each can be resolved within the stated assumptions. The approximate integral has separate computational support.

## Reconstructing the coefficients

Writing A=1+xa⁶ and C=(1+x)^(3/2), the Friedmann equation gives H(a)/H=J/a² with J²=1+η(a⁴/√A−1/√(1+x)). The field change dq=√V dψ gives Y′=a³√C/A, hence D=eJA/(a⁴√C) ∂a. Subtracting ρ⋆ before dividing by F gives U=−Ca⁶/A. As a check, DU=−6e√C Ja/A. The limiting derivatives through fourth order are −6ea, −6e²/a⁴, 24e³/a⁹ and −216e⁴/a¹⁴. The last one enters the third variation of the force.

I obtain η=3.674425×10⁻³³ rounded. On the stated complex disk |J²−1|<8×10⁻³³ by the triangle inequality. The branch near one thus has |J−1|<8×10⁻³³. The coefficient of D differs from e/a⁴ by <10⁻³⁷ even using .98⁻⁴. For successive supremum differences b on disks reduced by .003 the next b is bounded by (2×10⁻⁶ b+2×10⁻³⁷)/.003. The common derivative norms decrease by a factor at most 1/1500 per step from two. After four steps the remaining radius is .008. Along the real interval |a²−a₀²|≤100e sup|J−1|, leaving ample margin for the argument shift, including for U itself. These estimates control derivatives of the reconstructed potential at corresponding events. They do not require that a small change in a function alone imply small derivatives.

## Finite x and the gravitational input

V/F=ρ⋆/F+U gives t_Y=−t²U_Y. At fixed d, P_Y=−U_Y(1+td/2)/S. This equals the expression in 703 because (S−1)²=t²d²/(1+S)². Varying d gives P_d=−1/(2S). The vacuum-subtracted stress is therefore Pg+∂Y⊗∂Y/S, and the field equation multiplied by S reads

    □Y − U_Y = ∂Y·∂log S + (td/2) U_Y.

The sign also follows from the canonical homogeneous equation Y″+3ℋY′+U_Y=0 at t=0, where t here denotes F/V. The correction to the coefficient of Y″ is of order t(Y′)²/S², so the initial acceleration estimate needs only the first derivatives and the known initial spatial data. Using ‖d‖<10⁴ and ‖∂d‖<10⁶ gives ‖∂log S‖<10⁻⁴⁷ and the stated 10⁻⁴² allowance, even summing coordinate components. The metric corrections use T Y′, the perturbed inverse spatial metric times the Hessian, and the contracted spatial connection times the gradient. The bootstrap margins in 702 suffice before any improved bounds.

The constant vacuum stress is proportional to the **full** metric. Its normal energy and mixed spatial stress are constant, with zero momentum. Subtraction before estimating those projections is legitimate. Estimating its covariant spatial components as perturbations divided by F could instead introduce a spurious ρ⋆/F enhancement. Here ‖P‖<10⁴ and the gradient products in an orthonormal frame are bounded by 4×40² times a factor below two for 1/S. Even the isotropic spatial Frobenius factor √3 leaves the 10⁶ margin intact. Compensation thus supplies the required initial radiation bound. Independently, the trace has the exact cancellation

    W − (4U+d) = −d (S−1)² / [S(1+S)].

This is smaller than the allowance in 703. Radiation drops out even for nonzero tilt.

## Mixed derivatives, propagation and the marked event

With αᵢ=Eaᵢ/√F, each selected Fourier sign has derivative one in Y′ at launch. In fact √V at launch cancels √T₀ in the velocity data. The spatially constant adjustment has vanishing distinct derivatives by translation symmetry at fixed clock value. The external vectors in [401](../../research/401-early-tensor-exchange.md) are used here with **spatial length E as in 699**. No factor of sound speed from 401's scattering energy enters. Independent incident vectors select a unique sign tuple even after multiplying by position or time shifts. In the square-zero algebra each ordered partition occurs once in a product, giving the usual distinct derivatives without a further 3! divisor. Conversion of M²R contributes F, amplitude conversion contributes (E/√F)³, and division by g gives h³/24. All three factors use launch constants.

For the sum of mode energies in the norm of (ky/a,y′), the norm derivative is at most the sum of absolute forcing terms. The field norm is at most 1.001 times that sum of mode norms because k≥1. On the radius-ten ball the force Lipschitz constant is bounded by |D²U|+10|D³U|+50|D⁴U|<10⁻¹⁰. Starting at three, the energy norm stays below four. Substitution using k²≤2 improves the acceleration bound as well. This closes the scalar assumptions simultaneously with 702's estimates. In the difference problem the common zero initial difference matters. The coefficient errors contribute less than 2.3×10⁻³¹ before the frequency, drag and residual terms. Even using 10⁻²⁹ for all sources gives a field difference below 1.001×50×10⁻²⁹ exp(10⁻⁸), with the same bound for the velocity. The spatial gradient costs at most two. The quadratic kinetic difference with first derivatives bounded by 40 then fits inside 10⁻²³ including the background and metric changes.

The coordinate fluid velocity is G⁻¹j/[a(1+δ+p_r/ρ_r)]. The improved j estimate of 702 is sufficient. In synchronous coordinates dτ/dz=√(1−a²G(v,v)) in scaled units along the flow. Hence τ−z starts at degree two and its inverse changes the sign through degree three. At fixed elapsed time the correction involves the **total** derivative of the translated trace, W′+v·∇W along the flow. The second term is covered by the velocity and spatial derivative estimates. No second time derivative survives because the time displacement squared has degree at least four. Translation costs at most (exp(2‖ΔX‖)−1)‖W‖, below 10⁻⁴⁴ even taking ‖W‖<10⁵. The constant trace offset has zero derivative. Smooth continuation near the endpoint suffices to differentiate the event map. The phase and initial label measure are fixed, so no endpoint or evolving-volume factor remains. Averaging cannot increase the uniform error. The resulting conservative bound is 10⁻²² h³/24 = 4.167×10⁻⁶ rounded up.

## Separate numerical check

I independently integrated the radiation equation in z with classical RK4, retaining all seven unscaled nonempty subset coefficients. For subset m I used frequency squared |Σₘ kᵢ|², initial velocity one for singletons only, and force −U″yₘ−U‴(y²)ₘ/2−U⁗(y³)ₘ/6 in addition to drag and spatial propagation. Products sum over ordered disjoint nonempty partitions. I integrated the full 4U+d coefficient, including −2a³ y′₁₂₃ and spatial products −kᵢ·kⱼ yᵢyⱼ/a² for ordered complementary subsets, against exp(iz)h³/(24N).

| Step | Complex average |
| ---: | ---: |
| .020 | .004583109643 + .378094359279i |
| .010 | .004583126872 + .378094353244i |
| .005 | .004583127941 + .378094352848i |

This agrees with [701](../../research/701-clock-quartet-duration.md) at the precision quoted in 703. Refinement supplies no rigorous quadrature enclosure. The analytical threshold compares the exact integrals and does not depend on those digits.

## Prior art, relevance and judgments

I searched for generalized unimodular or tachyon third-order curvature responses with radiation and proper-time sampling. [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) give the k-essence reconstruction, [Garriga and Mukhanov](https://arxiv.org/abs/hep-th/9904176v1) the general kinetic description, [Gibbons](https://arxiv.org/abs/hep-th/0204008v2) the rolling tachyon cosmology, and [Fröb and Lima](https://arxiv.org/abs/2108.11960v2) a relational cosmological construction in different coordinates. I found no matching fixed-parameter bound for this compensated, marked experiment. The methods are standard. Recording their application is worthwhile because [700](../../research/700-clock-quartet-trace.md)'s ordered limit alone cannot justify this finite epoch.

* **Empirical viability remains open.** Ideal compensated radiation and three classical incident directions give no plasma, BBN or CMB comparison with flat ΛCDM. There is no bound on a finite-amplitude remainder or the probability of this preparation.
* **Predictive superiority is unsupported.** The local reconstructed tachyon ties on these derivatives by 699. The radiation-limit reference clears a retrospective approximation test. Flat ΛCDM lacks this incident mode, and no observed signal or withheld prediction is scored.
* **Explanatory superiority is unsupported here.** Both accounts use Einstein gravity, the calibrated homogeneous history, ideal minimally coupled radiation, torus data, compensation and marked clocks. The compact model supplies the volume prescription, charge and winding. A local scalar supplied the reconstructed tension recovers this reading, with background derivatives retained. The comparison derives neither the calibrated scales nor an incident spectrum and does not select the volume law. P1 remains open for physical matching and quantum control.
