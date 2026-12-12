# 722 · A finite coupled development on the growth-band ensemble

**LV2/P1 and P2.** [Protocol 53d9587](../predictions/clock-quartet-geometry.md). Use the exact [721](721-clock-quartet-geometry.md) equations and its compensated tilted initial data. The ordinary fluid is ideal radiation without independent perturbations. This estimate concerns a finite analytic class with fixed bandwidth at launch, without truncation of the subsequent spatial dependence. See [717](717-clock-quartet-graph.md) for the norm and [720](720-clock-quartet-finite-roll.md) for the finite-speed terms.

## Geometry estimate

Use radius .40/κ−5(s−1), κ=7×10⁻⁶, leaving over 7100 at s=10000. Let Z collect G−I,L,3.5C_i,δ,j. Denote by E_g the analytic norm taking the component maximum **inside** the derivative sum over orders. Bootstrap E_g≤10⁻¹⁴ and retain 717's d₀,M≤.038 for the clock. The same norm rule applies to matrix coefficients with the maximum absolute row sum at each order, summing also over all three derivative directions in a principal row. Products use the Leibniz rule, so the estimate pays the row sum once.

At zero geometric perturbation the principal spatial row cost of 721 before tilting is ≤3.5. The linear Ricci row costs at most 12/3.5, the 3.5C rows cost 3.5, the radiation rows at most 3. The nonderivative linear map F₀ has rows 2L, −L−tr(L)I+δI, 3.5C, −4 tr(L)/3 and zero. Its row norm is at most 5 but its logarithmic sup norm is at most 4. In particular the diagonal L rows have their own coefficient −2 and the remaining absolute sum 3. This same logarithmic estimate applies after every spatial derivative.

The following loose budgets suffice on the bootstrap ball, for the untilted equations in the weighted variables.

    ‖A_spatial‖≤3.501,    ‖F−F₀Z‖≤.001 E_g+5×10⁻³⁵ s⁴.

Here are details for the nonlinear allowance. Continue the geometric perturbations alone to complex analytic norm .0001 by a common scalar multiplier. Inverse metric row norm is below 1.001 by the geometric series, and |j²| in the algebra is below 4×10⁻⁸. The enthalpy inverse has norm below one by the square-root series. The non-dark algebraic and principal coefficients in 721 are bounded in row norm by 1000 on this disk. For explicit counting, tΓ has each component bounded by 3·1.001 max‖C_i‖. Ricci has four principal groups each summing at most nine inverse-metric entries times one derivative of C, with 1/3.5 from the scaling. Its remaining terms are the two contracted connection products and the two differentiated inverses, using ∂̄G⁻¹=−2G⁻¹CG⁻¹. Each connection product has nine summands per entry and each differentiated connection contributes at most 81 products of two inverse entries and two C entries with factor six. In the fluid divergence each of three directional derivatives of Π uses the derivative of j⊗j−G j²/3 and the inverse enthalpy. At fixed G these have row sums below .01 and 4 respectively before multiplication, with undifferentiated Π below 10⁻⁶. Substituting ∂̄G=2C makes the connection terms linear in C. Each non-dark algebraic source component stays below .01 on this disk. In particular the connection products and differentiated inverses together cost less than 10⁻⁶ per Ricci entry and ‖θ‖<.000301. Even summing 34 component bounds gives a source budget of one. Use this tighter budget for the quadratic remainder q²/(1−q), q=E_g/.0001, retaining 1000 for the principal coefficients. Cauchy on that disk gives variation below 2×10⁻⁷ in the principal rows and remainder below .001 E_g after deleting constant and linear terms from the non-dark source. The normalized dark density scale is below 8.1×10⁻³⁷ s⁴‖Y⁴‖. The exact clock formulas bound c⁻¹ and V/ρ⋆ by 1.01, h² by 10⁻³⁵, so each normalized dark stress component costs below 2×10⁻³⁶ s⁴. Its trace-reversed source fits the displayed allowance.

The tilted matrix differs from identity by at most 3.501·.038/3<.045. Write its inverse as U. The finite expression for p gives ‖p/Y−1‖<.080 and ‖p‖<1.08 by the binomial series and ‖J−1‖<10⁻¹². Thus ‖(p/Y)U−I‖≤1.08/.955−1. The spatial derivative cost is below 4s ∂_radius E_g, absorbed by the decreasing radius. Keeping F₀ separate gives

    D⁺E_g ≤ 4.8 E_g + 10⁻³⁴ s⁴.

Indeed 4+5(1.08/.955−1)+.001·1.08/.955<4.8. Starting below 10⁻³⁴, integration in N=ln s gives E_g≤(1+1/.8)10⁻³⁴ s^4.8<3.57×10⁻¹⁵.

## Clock estimate with moving geometry

In the expanded clock equations geometry enters algebraically, including J_N and the spatial metric derivatives replaced in 721. Compare the clock right sides at the same D,b,v to 720. On the complex geometric disk E_g≤.0001, determinant and inverse determinant square roots are bounded by 1.01 by expanding the three-dimensional determinant at I. The R coefficient B²/P differs from one by less than .20 using 717's binomial bound and ‖m‖≤3·1.001(.038/3)². Thus the scalar projection denominator has inverse below two. The right sides have combined norm below 10⁶(1+s M_radius), where M_radius is the radius derivative of the clock norm M, with the D equation below 100. To see the generous derivative budget, s∂_iG and G_N have component norms below .001. Use d ln J=tr(G⁻¹dG)/2 and dG⁻¹=−G⁻¹(dG)G⁻¹. Each partial of p with respect to Y,B,v_i,G_ij costs less than 50 by the root expansion of 720 with B replaced by B/J. Thus v_N costs below 300(1+s M_radius). Expanding the coordinate divergence of J²Y⁶pl/B by the product rule costs below 5000(1+s M_radius), using ‖l_i‖<.014. The m_N, projection and remaining products stay within the combined bound.

Cauchy with E_g≤10⁻¹⁴ therefore adds at most .0002(1+s M_radius) to the clock estimate, and at most 2×10⁻⁸ to D. Its mean obeys the damped equation of 720 with that added error, so |⟨D⟩|<10⁻⁸. Restoring the mean contribution to the projection and absorbing all radius terms gives

    D⁺M ≤ −3.68M + 1.2·.038 + .022 + .0003,
    D⁺d₀ ≤ 5(M−d₀)+.000001.

Initially d₀,M<.036 from 721. These inequalities close both clock bounds strictly. They control the coupled solution itself, not its difference from a solution starting on an untilted slice.

## Reduction, constraints and coverage

Apply 717's symmetric translation differences to explicit spatial derivatives **after** the algebraic inversions and expansions. The elementwise translations are contractions at fixed radius and their centered differences cost one radius derivative. The geometric estimate uses that rule separately from the clock estimate. All inversions and mean projections are uniformly regular, so the same bounded-operator continuation and compactness proof gives an analytic spatial solution and uniqueness with radius reserve.

To verify the auxiliary variables define e_v=v−∇T and e_C=C−∂̄G/2 using the true fixed-t derivative in the latter. The substituted derivative in the pulled-back system differs from the true one by −e_v∂₀. Hence

    ∂₀ e_C,i = e_C,i − e_v,i ∂₀L,
    ∂_N e_v,i = p_Y e_v,i + (2/Y) p_G : (e_C,i + e_v,i L).

Here p_G is the fixed-Y,B,v,X partial. Zero initial errors persist. The two matter equations ensure conservation, and the projection fixes the charge as in 721. For the Einstein residual the spatial trace-reversed evolution equations imply that spatial residual stress is G times residual energy in the scaled frame. The Hamiltonian and momentum constraints on the graph annihilate its normal. With |v|_G<1 these contractions force all residual components to vanish there. The contracted Bianchi identity gives the homogeneous energy and momentum propagation equations with light and zero characteristic speeds, hence zero residual throughout by uniqueness on the spacelike graph. Equivalently their principal equations in a locally orthonormal normal frame are ∂₀e+div j=0 and ∂₀j+grad e=0 up to common units, with lower-order terms linear in the residual. This use of constraint propagation is standard in [ADM evolution](https://arxiv.org/abs/gr-qc/0703035).

The bounds imply positive timelike perfect radiation, positive clock rate and spacelike leaves. The displacement and slab estimates of 717 hold with probability above .999996. In 720's tension comparison replace P by 721's P, still satisfying ‖P−1‖<.2. The three registered geometric and radiation deviations are below 10⁻⁶ in this chart, with expansion measured by G⁻¹L. The smallness depends on the very low dark density relative to the ideal radiation and the absence of independent matter and metric seeds.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-coupled.md). This tests an analytically controlled compensated launch, with a fixed gauge, ideal radiation and a classical ensemble. It supplies no calibrated bound for observed curvature perturbations, collisionless matter, quantum fluctuations outside the shell or the actual thermal plasma. A local GR scalar given the resulting level function and graph data ties for that history. ΛCDM has no rolling shell to prepare. Neither empirical parity nor predictive or explanatory superiority follows.
