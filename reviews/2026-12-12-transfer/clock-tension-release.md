# Independent review of 761 · Constant tension before the compact constraint

**LV2/P1 and P4 · Accept as a conditional proved-math supporting corollary.** GPT-6.3 Astra, high effort. I reviewed [761](../../research/761-clock-tension-release.md) at `15a4581a6e45fcb98037a8f62a1d4cffc97dd4c4` against the [registration](../../predictions/clock-tension-release.md) at `874c640`. I tested for an unmatched free variation, a missing global constraint, loss of a local pair and failure of the crossing near FLRW. The selected classical construction passes. Qualify “fixes a release volume” as **homogeneous**. In general it fixes an upper bound. This is an analytic review without sky data.

## Independent corner test

Take A,b,λ₀,W positive, a real increasing clock with N>√A finite, smooth compact connected clock tori and oriented degree-one labels. Fix compatible outer endpoints, with no side flux, surface stress, label interaction or ordinary conversion. For the Einstein term use the usual boundary terms and match the first and second fundamental forms. Match ordinary Cauchy data with their normal momenta. Vary the common traces and surface position independently before selecting a solution.

In proper normal coordinates write B_A for the derivative of Z with respect to the normal derivative of field Φᴬ. These cofactors depend only on the tangential traces, and B_A ∂τΦᴬ=Z. For the jump [u]=u₊−u₋, the free boundary coefficients multiplying transported trace variations and a normal displacement are respectively

    −[π_A],     [π_A ∂τΦᴬ − L],
    π_A = λ B_A + δ_A⁰ 2λ P_X ∂τφ.

The determinant cancels in the second coefficient on each side. There is no multiplier momentum. On the proposed clock leaf B_i=0 for the spatial labels, and B₀=s₊ by the outgoing constraint. With s_±=√(N_±²−A)/b, the normal Hamiltonians are ρ_± and the two clock momenta are

    π₋ = Aρ₋/N₋ + λ₀s₊,        π₊ = N₊ρ₊.

The earlier cofactor uses the actual shared Jacobian. Substituting s₋ there without a matching argument would beg the question. In fact this test also forces rate continuity within the aligned class. Set ρ₊=ρ₋>0 by displacement and use λ₀=b²ρ₋s₋/N₋. Momentum continuity becomes

    N₋N₊ − b²s₋s₊ = A.

Writing N_±=√A cosh u_± and bs_±=√A sinh u_± gives cosh(u₋−u₊)=1, hence N₋=N₊ and λ₊=λ₀. Conversely these choices annihilate every coefficient pointwise, even for variations breaking alignment. The full stress agrees and the Einstein constraints carry through. Normal derivatives of the labels need not match. This argument assumes alignment of the solution only. It neither selects among all possible tilted surfaces nor proves that the linearized jump equations alone enforce equal rates, since cosh has zero slope at zero.

## Sector, crossing and volume

The early constant term integrates to the endpoint difference of λ₀∫φΩ with Ω the closed pulled-back label form. It shifts the clock charge by λ₀W without adding bulk dynamics. On an earlier leaf the actual label Jacobian need not equal s. Thus the conserved kinetic charge and geometric integral are

    J = (Aλ₀/b²)∫dV/s = Q−λ₀W,       B = ∫s dV.

Only at B=W does ∫Nρ dV=J+λ₀B equal Q on this incident branch. Subsequently J(t)+λ(t)W=Q, with J generally varying. A common added D Z shifts the convention for Q by DW. Use Q_shifted−DW in the quoted ratios. The spatial charges vanish on the clock slices.

For constant λ₀, conservation of j dV along normals, j=Aλ₀/(b²s), gives Dₜ ln s=Nθ. Differentiating the measure adds the same term, so B′=2∫Nθs dV, equal to 6NHW at the expanding homogeneous crossing. Smooth incident families on a common interval straddling this simple root have a unique nearby root. A turnaround, a vanishing weighted expansion or a history ending too soon defeats this inference. On the outgoing side [178](../../research/178-compact-pressure-response.md) gives (ln λ)′=−2A∫Nθs dV/∫N²s dV. This keeps B=W. The crossing refers to the continued incident solution, since every later physical leaf obeys the constraint.

At the root [Moser's theorem](https://doi.org/10.1090/S0002-9947-1965-0182927-5) supplies a label map with volume form s dV. Transport back on the regular incident collar and start the outgoing smooth volume transport at that same map as in [175](../../research/175-compact-scalar-lift.md). A prescribed incompatible map at the junction would invalidate this step. For [515](../../research/515-curvature-frame-lifespan.md) keep its smooth constraint data, enlarged derivative bounds, radiation hypotheses and finite margins on both sides of 0<c_s²<1. This grants a short outgoing interval with those hypotheses only.

An extra restriction follows from Cauchy–Schwarz on the matched leaf,

    V² ≤ (∫s dV)(∫dV/s) = b²WJ/(Aλ₀) = V_m².

Equality requires spatially constant s. Thus an inhomogeneous release can occur at a smaller proper volume even for the very same Q,W,λ₀. Imposing V=V_m independently would exclude nonuniform lapse data. This qualification does not affect the proposed B=W rule.

## Normalization and kinetic count

For homogeneous V=a³, j=J/V gives ρ₋²=(λ₀/b)²+j²/A and p₋=−(λ₀/b)²/ρ₋. Then B=Aλ₀V²/(b²J). A finite positive root requires 0<λ₀W<Q. Equality at J=0 loses the strictly rolling incident clock, and λ₀=0 loses the kinetic term. After release s=W/V and Q=VNρ give ρ₊=Q/√(AV²+b²W²) and λ₊=QWb²/(AV²+b²W²). At the root, with x_m=AV_m²/(b²W²),

    J/(λ₀W)=x_m,      J/Q=x_m/(1+x_m),      c_s²=λ₀W/Q=1/(1+x_m).

With the stated cell normalization r=A/(b²W²)=.178 and a_m=10⁻⁸, x_m=1.78·10⁻⁴⁹. Computing J by subtracting nearly equal double-precision charges would lose it. The small ratio is an input hierarchy, with no probability measure implied. The two stresses agree, while the homogeneous jump in ∂τ ln|p| is −4Aθ/N² from the multiplier rate above. Rest propagation speed and the slope of the evolving background pressure are distinct.

For v=∂τφ in the rest frame the scalar velocity Hessian at fixed coefficient is (λ/b)A(1−Av²)^(−3/2), positive on both sides, and c_s²=1−Av². The earlier endpoint contributes an exact differential to the canonical potential. Later the label equations enforce leafwise constant λ and the winding fixes a global condition. On the regular scalar reduction each nonzero FLRW harmonic retains one dark pair. The [758](../../research/758-clock-vacuum-labels.md) rank deficit therefore has no counterpart here. This count gives neither an independent unconstrained homogeneous pair nor a proof of a full quantum transmission map. At finite but very early release the upper sound margin is tiny. Earlier still, c_s²=[1+x_m(V_m/V)²]⁻¹ tends to zero as V tends to zero. The incident law escapes [759](../../research/759-clock-lapse-noise.md)'s constrained lapse hypothesis but supplies no general early control or noise bound.

## Prior art, relevance and judgments

I searched for Born–Infeld Chaplygin evolution, generalized unimodular scalar charges and nonlocal constraints, variational jumps and cosmological phase matching. The [Born–Infeld reduction, Eq. 7 and following](https://arxiv.org/pdf/gr-qc/0610104), [Barvinsky, Kolganov and Vikman, Eqs. 4.12–4.18](https://arxiv.org/pdf/2011.06521), [Nesterov's spatially nonlocal formulation](https://arxiv.org/abs/2505.13548), [Demoures, Gay-Balmaz and Ratiu on vertical and horizontal jumps](https://doi.org/10.1017/fms.2016.17) and [Deruelle and Mukhanov on cosmological matching](https://arxiv.org/abs/gr-qc/9503050) cover the ingredients. [175](../../research/175-compact-scalar-lift.md) already gives the single homogeneous winding hit. I found no exact precedent for using that hit as a freely stationary compact transition with a propagating precursor. Retain the application because it removes a specific obstruction of the vacuum proposal while exposing the new state cost.

- **Empirical viability remains open.** Against flat ΛCDM with common ordinary matter this checks classical compatibility at one transition and nearby regular data. No absolute thermal, structure or sky test follows.
- **Predictive superiority is untested.** GR given the same two stress laws and matching data ties the homogeneous readings. No withheld observation or independently predicted release epoch enters.
- **Explanatory superiority is unsupported.** Einstein dynamics, geometry, minimal ordinary couplings and ordinary initial data are shared. Flat ΛCDM supplies a vacuum density. This construction retains the calibrated square root, oriented compact sector, scalar pair, charge and later multiplier constraint. It also supplies the change of variational law, a tension or equivalent release ratio, and an incoming state. J,T and Q are linked at fixed b,W. GR given these same inputs recovers the construction. A mechanism selecting the switch and controlling the incoming fluctuations would change the assessment. P1 and P4 remain open.
