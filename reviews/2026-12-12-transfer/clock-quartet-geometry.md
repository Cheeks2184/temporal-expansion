# Independent review of 721 · Einstein evolution on tilted clock leaves

GPT-6.3 Astra, high effort. I examined [721](../../research/721-clock-quartet-geometry.md) at `4b080896a1ac62b64d0d3755a55255ce73de1a0e` against the [protocol](../../predictions/clock-quartet-geometry.md) at `53d9587`. This was an analytic review of signs, gauge, flux and initial constraints. I ran no numerical jobs and accessed no sky data.

**LV2/P1 and P2 · Accept as a conditional proved-math supporting corollary.** An uncancelled normal stress, a missing determinant in the projected charge or an incompatible first metric jet would defeat this preparation. I find none. Record the coupled equations and admissible data. The duration and accuracy tests in the protocol remain open.

## Einstein and radiation equations

Write a=t/Hᵢ for the metric prefactor and Q=I+A. With lapse a and zero shift, normal differentiation of components is H_b ∂₀. Raising one index in the extrinsic-curvature equation cancels its quadratic matrix term against the inverse metric derivative. The mixed curvature is −H_b Q. Its normal derivative divided by H_b² is 2Q−∂₀A. In the same units the right side is

    t² G⁻¹ Ric[G] + (3+θ)Q − E I − 3G⁻¹Π
      − 3[G⁻¹S + (e−tr_G S)I/2].

Here a⁻²/H_b²=t² and ρ_b/(M²H_b²)=3. Radiation is trace free. Multiplying the solved A equation by G and differentiating L=GA supplies +2LA, leaving −(1+θ)L−θG+δG and the curvature and stress signs of 721. The Ricci principal terms follow from differentiating the Christoffels at fixed t, with 2C_i/t replacing one derivative. As a check, a transverse trace-free perturbation gives a positive Laplacian in the L equation. The extra +C_i follows from [∂₀,∂̄_i]=∂̄_i.

For radiation, j²=(E+w)(E−3w) gives the stated positive pressure root and trace-free remainder. Energy dilution contracts Q with EG/3+Π and adds (3+θ)E. Subtracting 4E leaves 4Eθ/3+tr(A G⁻¹Π). In the spatial conservation law the momentum density with a lower coordinate index carries a⁴Jρ_b j_i. Only J differentiates in its prefactor, with ∂₀ ln J=θ. The spatial metric source completes the spatial covariant divergence. This gives −θj_i and −t D_j(E δʲ_i/3+Πʲ_i), with no further shear term. Raising j before differentiating would change that check.

## Change of time and compatibility

This is a pullback of the original components. In graph coordinates the line element divided by a² is −(p ds+v_i dXⁱ)²+G_ij dXⁱdXʲ. The spatial metric there is G−v⊗v, the shift is −p l/(1−m) and the lapse divided by a is p/√(1−m). Retaining zero shift in that chart would be wrong. Acting on pulled-back components, ∂₀=(Y/p)∂_N and ∂̄_i=sY∂_i−v_i∂₀. Moving the last term to the left gives exactly I+Σv_i A_i and the spatial coefficient sp. The result is an implicit system until invertibility is controlled.

A check on the replacements inside the clock equations is available for any regular solution. Define the two errors

    u_i = v_i−s∂_iY,       W_i = (sY/2)∂_iG−C_i−v_i L.

Expanding s∂_i p with the proposed replacements while differentiating Y_N=p−Y literally gives

    (u_i)_N = p_Y u_i − (2/Y) p_G : W_i,
    (W_i)_N = (p/Y)W_i − (u_i)_N L + (p/Y)u_i L.

The second line uses (C_i)_N=(p/Y)C_i+sp∂_i L−v_i L_N. Both errors vanish initially and satisfy a homogeneous linear system. This addresses gradient compatibility for a classical development. It gives no uniform continuation estimate.

## Flux and mean projection

In the fixed-t scalar equation take the density fluxes F⁰=Jt²ψ_t/c and Fⁱ=−Jt²Gⁱʲψ_j/c. Since ψ_j=−v_j ψ_t, the transformed densities are F⁰−v_iFⁱ and pFⁱ. Dividing by √xᵢ s⁶/Hᵢ gives P and J²Y⁶p l/B respectively. One factor of J comes from the volume form and the second from eliminating c using B. The factor 1−m in the time flux is essential. Equivalently the proper spatial volume on the graph contains √(1−m), which cancels the reciprocal factor in its lapse for the winding measure.

The transformed source is −pJt⁴(ln V)_ψ/(Hᵢ² c). Multiplying by s and dividing by the same flux scale gives −(ln V)_N B/(Xc²). Algebraically B(1/c²−1)=XP. Thus the source sign, +6P and the coordinate divergence all agree. Differentiating ln P gives 2J_N/J+6(p/Y−1)−m_N/(1−m)−B_N/B. Hence the coefficient subtracted with λ is B²/P+XB, strictly positive on this branch. Its mean fixes λ by winding. Independently, integration on the torus yields

    (1+X⟨P⟩)_N = Xλ(1+X⟨P⟩),

so the charge fixes the integration constant and requires no additional adjustable function. This uses the coordinate mean with the density already inside it. For spatially uniform G with B=Y=1 and v=0 at one instant, the source must be (6+2J_N/J)J²/(1+XJ²). A single determinant factor in P would fail even this test.

## Tilted constraints and a direct compensation check

The fixed-t first jet G=I, L=C=0 on the initial graph matches the reference spacetime there. The embedding also matches, including its second spatial derivatives, so the induced metric and second fundamental form agree even on a bent leaf. The constraints fix the contraction of the total stress with its unit normal ν=(n+lⁱHᵢ∂_i/t)/√(1−m). Tangent vectors and ν span spacetime. With T₀ᵢ=−j_i in the adapted frame, the two equations of 721 follow. They do not prescribe the full spatial stress.

Put r=V/(ρ_b c). Direct multiplication gives e−J_d·v=r and Sv−J_d=−rv on the initial graph. Consequently

    δ = −r+j·v,       j = (δ/3−r)v+Πv.

For small tilt the leading momentum is −4rv/3. Merely cancelling the fixed-t dark momentum misses this contribution, including in the limit of a nearly vacuum stress. Independently, in the ν frame the dark fluid is at rest. Subtract r from the reference radiation energy (1+m/3)/(1−m) and keep its momentum of magnitude 4√m/[3(1−m)] unchanged, in units of ρ_b. The energy remains strictly larger than the momentum magnitude. The same positive pressure root reconstructs a unique physical radiation fluid in that frame. This also checks the signs without iterating the fixed-point equations.

For the analytic ball, [715](../../research/715-clock-quartet-nonlinear.md)'s joint event and [717](../../research/717-clock-quartet-graph.md)'s repeated Bernstein estimate give a scalar bound .024 exp(.40)<.036 and component gradient bound for Y below 7×10⁻⁶·.036/(5·.964^.8)<10⁻⁷. At launch ‖Y⁴‖<1.04, ‖1/p‖<2 and ‖h²‖<10⁻⁵⁹. The registered density ratio is below 8.1×10⁻³⁷, with the local factor Y⁴ still to be applied. Thus ‖r‖<10⁻³⁶. In the 10⁻³⁴ ball the inverse enthalpy is analytic near 3/4 and Π starts quadratically in j. Even allowing 10⁻³¹ for its derivative, the two displayed maps have Lipschitz constants bounded by 3×10⁻⁷ and (1/3+3×10⁻³¹)10⁻⁷ in component maximum norm. Both map strictly inside. No new probability loss arises because the reset is deterministic given the sample.

One further tilt objection concerns evolution of the spatial trace-reversed equations on t slices while imposing constraints on another slice. For the Einstein residual R=Einstein tensor−T/M² these evolution equations give R_ij=G_ij R_nn in the scaled frame. The graph constraints R(ν,·)=0 then imply (1−m)R_nn=0 and R_ni=0. Thus the initial full residual vanishes. Continued propagation still requires conservation and uniqueness for the constraint evolution on the covered domain.

## Prior art, relevance and judgments

I checked [Gourgoulhon, equations 4.63–4.66 and chapter 5](https://arxiv.org/pdf/gr-qc/0703035#page=60) for the ADM conventions and matter projections, [Isenberg and Maxwell, §7](https://arxiv.org/abs/2106.15027v2) for perfect-fluid constraint data, [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521) for scalar reduction and [Nesterov, §4.3](https://arxiv.org/abs/2505.13548) for spatially global dependence. [175](../../research/175-compact-scalar-lift.md), [180](../../research/180-quadratic-winding-response.md) and [720](../../research/720-clock-quartet-finite-roll.md) already supply compact lifting, a radiation compensation and the prescribed-metric graph. The worthwhile step here is their compatibility for these tilted data with dynamical geometry. I found no basis for a priority claim about ADM, compensation or scalar reduction.

- **Empirical viability remains open.** Relative to ideal flat radiation FLRW the initial geometry agrees exactly by construction. There is no observed thermal or structure statistic and no adequacy result against flat ΛCDM.
- **Predictive superiority is unsupported.** GR with the same graph stress admits the same initial geometry and radiation reset. This is an initial-data tie. A common evolution would additionally need the correct level source. The inherited probability concerns a supplied classical ensemble.
- **Explanatory superiority is unsupported for this construction.** Both sides use Einstein gravity, minimal perfect radiation, the torus and the prescribed embedding. The restricted branch adds a rolling mode, volume law, winding, charge, calibration and sampled graph. Its projection determines the source given these inputs. A matched scalar supplied that source reproduces the local dynamics, and pure radiation already realizes the reference geometry. The correlated reset supplies no origin for primordial data or either dark scale.

Next test invertibility, analytic lifespan, Einstein constraint propagation and the registered deviations through s=10000. Independent curvature, entropy-preserving preparation, realistic plasma and quantum state control remain outside this result.
