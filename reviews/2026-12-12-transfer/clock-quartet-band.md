# Independent review of the one-site preparation band

**LV2/P1 and P4 · GPT-6.3 Astra, high.** I reviewed [709](../../research/709-clock-quartet-band.md) and its [driver](../../experiments/clock_quartet_band.py) at `abaeea8cdccbeaa965626b4f04cc3e2c16cb19f6` against [7183a1e](../../predictions/clock-quartet-band.md). **Accept as a conditional proved-math supporting corollary, with a computed benchmark.** I challenged the zero-mode subtraction, the half-width convention, attainment with spectators and the spectral enclosure. None changes the registered decisions. All numerical checks used one thread. No sky data entered.

## Reduction and possible counterexamples

In [705](../../research/705-clock-quartet-uncertainty.md)'s flat-gauge reduction the radiation-slice displacement contains both field coordinates. The rate contains the dark momentum divided by Z and coordinate terms only. A radiation momentum would change this bracket, but the lapse constraint contains coordinates and the time shift of the proper rate contributes only −μ̇ δr/ṙ. Differentiating the relative displacement in coordinate time would test a different variable.

Equivalently the equal-slice bracket kernel in physical coordinates is (δ_periodic − L⁻³)/Z. Smearing twice by W/L³ gives (⟨W²⟩−1)/(L³Z). Each dimension contributes 1+2Σ_{j=1}^{n−1} j²/n² = (2n²+1)/(3n). Only the all-zero vector is removed. Modes on the coordinate planes remain. The product Fejér window is nonnegative with zeros. At fixed corner K the limiting bracket is K³/[(3√3π)³ Z]. It has the units of displacement times rate. The corner coefficient is n⁻³, so K describes support and gives no guarantee of appreciable response near the corner.

For a regular finite canonical representation the pair spans a symplectic plane. Tracing out spectators preserves both marginal probabilities. Fourier integration over [−U,U] with phase pu/c followed by scaling the displacement by D gives b=DU/c. The full interval product divided by c is **4b**. The map f ↦ (Pf,Qf) has squared norm at most 1+‖PQ‖ by bounding the off-diagonal blocks of its product with its adjoint. This bounds the smaller probability by (1+√λ)/2 even for mixtures. For v in the first interval with PQPv=λv and ‖v‖=1, the proposed sum has squared norm 2+2√λ and each projected squared norm before normalization is (1+√λ)². The .99 criterion therefore targets .9604. A nonzero compactly supported v adds strictly positive spectral weight on every open added frequency band. This proves strict increase by testing the old maximizing vector.

The optimizer is unrestricted in energy. Approximation by Schwartz states suffices on the strict passing side without supplying a uniform stress budget. A concrete limitation of the one-site inference is a coherent shift in a sine displacement mode with a node at the marked point. The shift leaves both readings there unchanged and can make the displacement success probability arbitrarily small a quarter period away. The result does not supply a translation-invariant state, a simultaneous measurement or a gradient constraint.

## Independent certificate and replay

Running `python3 -m experiments.clock_quartet_band` reproduced 11083/4096 and 5543/2048, separated by 3/4096. In the driver the rows used as columns of G are valid by symmetry. The second multiplication contracts the columns of AG. The two parity blocks exhaust the polynomial range. On its complement the polynomial operator vanishes and the lower comparison cutoff is positive. The cosine integral supplies the divisor 33! and the interval length supplies the factor two. A negative Schur pivot after positive pivots is a strict witness. The π bounds and both signs of the error adjustment are conservative.

I separately checked the endpoints with rational moments, avoiding the driver's sinc expansion and elimination. On [−1,1] let F have kernel exp(ibst), let B truncate that exponential at degree 18 and put α=b/(2π). The target operator is T=αF*F. For A=αB*B,

    ‖F‖ ≤ 2,   ‖F−B‖ ≤ e = 2b¹⁹/19!,   ‖T−A‖ ≤ E = αe(4+e) < 4.7×10⁻⁹.

Use v(s)=1000−920s²+294s⁴−47s⁶+5s⁸. For even coefficient vectors indexed by half-degree, B and B* both act by

    (Bv)ⱼ = (−1)ʲ b²ʲ/(2j)! Σᵢ 2vᵢ/(2i+2j+1),   0 ≤ j ≤ 9.

With the same moment matrix for inner products, compute r=α‖Bv‖²/‖v‖² and d²=α²‖B²v‖²/‖v‖²−r². The second eigenvalue of A is at most 2b/π−r+E by the trace of T and the norm bound on each eigenvalue shift. Thus g=2r−2b/π−E is a lower bound on the gap from r to that second eigenvalue. The spectral variance inequality gives

    r−E ≤ λ₁(T) ≤ r+E+d²/g   when g>0.

Indeed the expectation of (λ₁(A)−A)(λ₂(A)−A) is nonnegative in v. Using the driver's rational π enclosure and factoring α² out of the variance, I obtained g>.197 and d²<4.76×10⁻⁷ at both endpoints. The lower endpoint gives λ₁(T)<.960385 and the upper gives λ₁(T)>.960430. This independent check also covers the odd sector through the trace.

As a floating-point cross-check, Gauss–Legendre quadrature of the original sinc kernel at orders 16, 32 and 64 gives b≈2.70607198493. Direct summation of the squared one-dimensional weights and the [rounded inputs](../../predictions/clock-quartet-benchmark.md) give K/H≈13.82648 at n=64 and ≈14.04760 in the limit. Both pass at 1 and 10 and fail at 20, 100 and 10⁶. The decimals describe the supplied inputs only.

## Prior art, relevance and judgments

[Landau and Pollak (1961)](https://doi.org/10.1002/j.1538-7305.1961.tb03977.x) solve the joint concentration problem. More directly, [Lin, Li, Wang and Wu, v2, Theorem 2 and Table II](https://arxiv.org/pdf/2605.04484v2) already give the equal-.99 target .9604 and a full-width product of 10.82 in canonical units, agreeing with 4b≈10.82429. Cite this close precedent. The useful contribution here is the application to a fixed-mean radiation-slice observable with a specified spatial window and a reproducible rational enclosure. Retain it as a preparation diagnostic. A physical state selection or stress bound would change its relevance to early control.

* **Empirical viability remains open against flat ΛCDM.** The failed resolutions exclude the stated pair of marginal demands in this linear prescription. No observation requires those demands or establishes that the diagnostic excursion is a dynamical boundary.
* **Predictive superiority is absent on the shared domain.** GR with the matched scalar gives the identical threshold. Flat ΛCDM alone has no corresponding rolling quadrature. No withheld measurement was scored.
* **Explanatory superiority is unsupported here.** Both calculations use Einstein gravity, radiation, the background, the same nonzero-mode Hessian, canonical quantization, fixed mean, marked site, filter and widths. The compact description supplies a calibrated volume rule and charge, while the local comparator supplies a reconstructed scalar function. Once those inputs give the same bracket, the concentration theorem supplies the whole bound in either description. Neither construction derives the preparation demand, dark scales or production law from this test.
