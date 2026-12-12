# Independent review of 720 · Finite rolling on the compact clock graph

GPT-6.3 Astra, high effort, 2026-12-12. Reviewed [720](../../research/720-clock-quartet-finite-roll.md) and [717](../../research/717-clock-quartet-graph.md) at `39828b8cbe639517f2998cd343a8e78ec896eed0` against the [protocol](../../predictions/clock-quartet-finite-roll.md) at `78330bf`. Analytic reconstruction only.

**Verdict for LV2/P1 and P2.** Pass as a conditional proved-math supporting corollary. The exact finite-speed test removes a genuine qualification on 717 for this preparation. I found no blocking error. The proof controls the solution in a common ball. The small difference of vector fields evaluated at the same fields does not itself bound the distance between the two evolving solutions by the same small number.

## Winding, charge and the equation

Use coordinate averages on the original torus. Write h=1−v·v, G=Y⁴p and reserve b_ref for the constant b of [170](../../research/170-restricted-charge-variance.md). Inverting the graph gives ψ_t=ψ_s/p and ∇|ₜψ=−vψ_s/p. Hence U=Hᵢψ_s√h/(Tp) and the proper leaf element is (T/Hᵢ)³√h times coordinate volume. In the winding element √A c dV/(b_ref U) the tilt cancels, leaving the homogeneous normalization times B=Gc√(1+X). Thus

    (1+X)G²=B²+XY⁶h,     c²=B²/(B²+XY⁶h),     U²=XP/(B+XP).

The lapse-weighted energy in the temporal charge carries one inverse c from ρ=V/c and another from converting the volume measure. Consequently Q/(b_ref W)=V⟨B/c²⟩=V(1+X⟨P⟩). Using ⟨1/c²⟩ without B, or averaging with proper volume, would alter this result. The positive triangular conditional-density lift works on the torus. Each integrated conditional gains one period in its own coordinate and is periodic in the preceding coordinates, so it and its derivatives glue modulo periods. Its diagonal factors multiply to B. As in [175](../../research/175-compact-scalar-lift.md), label endpoints must be free to realize the lift.

With F=t²ψ_t/c and spatial flux J=−t²∇|ₜψ/c, the undivided equation has flux V(F,J) and source −t⁴V_ψ c/Hᵢ². Dividing through after differentiation gives the stated minus sign and c+U²/c=1/c. The graph Jacobian multiplies the source by p and changes the flux to (F−v·J,pJ). Here J=vF, so the time flux carries h. Removing √xᵢs⁶/Hᵢ leaves (P,Y⁶pv/B). Multiplication by s then gives precisely the source λB/c². A useful independent conservation check, before dividing out V, is

    (V X⟨P⟩)_N = −V_N⟨B⟩.

Thus enforced winding conserves V(1+X⟨P⟩), with its one constant supplied by Q. No division by V_N is required even if it vanishes. The homogeneous solution gives λ=6/(1+X).

Logarithmically differentiating P gives 6(p/Y−1)−2v·v_N/h−b_N/B. Inserting the balance law yields the stated coefficient −(B²/P+XB) of λ. Its average stays strictly negative. The projection propagates ⟨b⟩=0 and the average flux then recovers the charge derivative. In the expanded system the only substitution in s∇p is s∇Y→v, so the gradient defect solves e_N=p_Y e. This restores compatibility from zero data in the continuum limit.

At X=0 the two tilt contributions to b_N supply 8 and 2 times B²|v|²/(Y⁵h). Combining with 6B²/Y⁵ leaves 6LY+4LY|v|², as in 717. For nonzero mean D one must subtract the extra 1.2⟨D⟩R/⟨R⟩ as 720 specifies. As a further check, on linear zero-mean data δG=(b+.6XD)/(1+X) and δλ=0. The principal pair is b_N=s div v plus lower orders and v_N=s∇b/(1+X) plus lower orders. This recovers the homogeneous sound speed squared 1/(1+X).

## Analytic budget and attempted failures

I checked the inherited [715](../../research/715-clock-quartet-nonlinear.md) event using the two-field Gaussian union bound and the three coordinate Bernstein factors. It gives the stated probability above .999996 for the supplied classical samples. At launch .024 exp(.30) times the extra factor 1+3κ(1−.033)^(−.8)/5 is below .033. Only the input fields need the Fourier cutoff.

With a=.038, w=a/3, direct substitution in 717 gives l<1.1294, r<1.1724 and F<2.417 using the unrounded product. The projected J coefficients are below 1.88 and .022, and the spatial coefficients below 3.30 and 2.74 including all three components. The radius derivative pays 3.5s and the remaining radius exceeds 7800. The M inequality at .033 has margin 3.68·.033−1.2a−.022>.053. This stronger barrier avoids relying on strict inward pointing at the corner d₀=M=a.

For clarity use rₐ for analytic radius, distinct from the multiplier rate λ. On |X|≤.01, ‖XP/B‖<.0126, so the roots and inverses continue on the positive branch. The mean denominator has modulus at least 2−1.1724−.01·1.05>.81. In p and Y⁶p/B the only differentiated root argument involving fields is XY⁶h/B². Its partials in Y,B,v_j are each below .1 in norm using the stated power bounds. The product-rule allowance 50 is ample. After expanding gradients, s∂ⱼY costs w, s∂ⱼb costs s∂ᵣₐM and the sum over the three differentiated v components costs at most s∂ᵣₐM. This verifies the 200 and 1000 allowances and leaves ample room for the scalar projection inside 10⁶. Cauchy summation costs X/(.01−X) times that bound, well inside 10⁹X for physical X. Only the terms multiplying s∂ᵣₐM use the derivative reserve.

An independent mean check is G−B=X(P−B)/[(1+X)(G/B+1)]. The equation for ⟨D⟩ therefore has damping 5 and a source of order X even when the mean is initially zero. The note's looser mean bound is sufficient. Omitting this correction by assuming ⟨D⟩≡0 would be unjustified. Symmetric differences must act on the differentiated b,v **after** expansion, since a discrete chain rule would fail. With this reading the fixed-step operators are bounded, the same radius argument applies, and the positive residual radius gives compactness at every finite spatial order. The limiting equation restores both the gradient identity and the flux law. No discrete conservation of the latter is needed.

## Physical scope and tension challenge

The identity U²=XP/(B+XP) gives 0<U²<3X immediately. The positive branch gives p>0. Integrating ψ_s between s and t by bounding its denominator below by one, and from zero to t by bounding the denominator above by √(1+xᵢt⁶), verifies the .040 relative excursion on the covered slab. The lower endpoint zero fixes a reference integral only. Evolution has been proved from the initial graph, with no guarantee of complete constant-time slices at either endpoint.

The decrement ratio in 720 is exact. To check its margin independently, set f=(1+D)^1.2. Then

    P−1−1.2D+b = [f−1−1.2D−1.2Db+b²−f|v|²]/B.

Pointwise the absolute remainder is bounded by
[.12(1−a)^(−.8)a²+2.2a²+(1+a)^1.2·3w²]/(1−a)<.0041.
The linear mean is bounded by 1.2|⟨D⟩|, so even .005 suffices for the registered .5 test. This check uses the real fields. It also avoids inferring a difference norm solely from an upper bound on ‖P‖.

There is no universal sign relative to the reference at fixed s. At launch D=0 with nonconstant zero-mean b gives ⟨P⟩>1 by strict convexity. For a small nonzero shell sinusoid D and b=.6D the quadratic correction is −.24⟨D²⟩−⟨|∇D|²⟩/25, hence ⟨P⟩<1 for sufficiently small amplitude. Both signs persist under small changes of data. This is compatible with 170's one-sided comparison at fixed proper volume, a different reference. A single background V_b supplied to all realizations already fails the exact charge test in the first example.

## Prior art, relevance and judgments

The prior-art search covered the covariant charge and reduction in [Barvinsky, Kolganov and Vikman, §§4–5, especially (4.17)](https://arxiv.org/pdf/2011.06521), the spatially nonlocal constraint in [Nesterov](https://arxiv.org/abs/2505.13548), the perturbative comparison of [Fabris and Kamenshchik](https://arxiv.org/abs/2606.16378v1) and [triangular transport on a torus](https://doi.org/10.1137/120874850). These supply precedents for the ingredients. I found no matching finite-interval estimate with this charge projection and shell preparation. Worth retaining as a corollary of 717 because it tests the exact action without subtracting nearly equal tensions. It does not close either gate.

- **Empirical viability remains open against flat ΛCDM.** This is a conditional classical existence and timelikeness result on prescribed ideal radiation. It tests no observed expansion, growth or radiation statistic. It supplies neither a physical quantum ensemble nor a coupled Einstein solution.
- **Predictive superiority is unsupported.** A local square-root scalar supplied the realization-specific V(ψ), metric and data reproduces the trajectory and stress. The common trajectory ties by construction. The probability concerns the assumed launch distribution. Flat ΛCDM has no analogous rolling pair and there is no withheld observable here.
- **Explanatory superiority is unsupported for this comparison.** Both scalar descriptions use the same metric, clock normalization, kinetic law and graph preparation. The compact theory adds the label constraint, winding and shift charge and thereby determines a profile that the local replay must be given. Giving the baseline the same integral prescription recovers the determination. No independent origin for that prescription, either dark scale or the launch distribution follows. The next material test is a constraint-compatible gravitational and radiation development with control of the perturbed volume, flux and physical time slicing.
