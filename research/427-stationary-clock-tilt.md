# 427. Can stationary circulation evade the compact-well threshold?

**LV2/P3.** The [stationary existence test](421-static-winding-in-a-well.md) assumes alignment of the dark flow with static observers. A smooth tilted solution with stationary stress, the same clock sector, charge and winding, and a winding below the aligned threshold would invalidate the use of that threshold for general stationary material. Test a real, globally single-valued clock on a connected compact spatial torus without boundary, in a prescribed exactly static metric g=−n²dt²+hᵢⱼdxⁱdxʲ with n>0. Allow a fully inhomogeneous spatial clock gradient, nontrivial spatial **label** winding and arbitrary time dependence consistent with stationary stress. Use the base perfect-fluid branch with enthalpy ρ+p>0, X=∇φ·∇φ<0 and ∂ₜφ>0. Ordinary matter, if present, exchanges no nongravitational energy with this component.

## Killing energy tests alignment without prescribing the clock profile

For K=∂ₜ the conserved Killing current is J^μ=−T^μ{}_ν K^ν. Its density Jᵗ=−Tᵗ{}_t equals the dark energy density E measured by static observers. From u_μ=−∂_μφ/√(−X), its spatial flux on a static slice is exactly

    Jⁱ = −[(ρ+p)∂ₜφ/(−X)] Dⁱφ.

Here D and dV refer to h. Pressure makes no spatial contribution to the Killing flux in these coordinates. Since √(−g)=n√h, conservation becomes ∂ₜ(nE)=Dᵢ(mDⁱφ), where m=n(ρ+p)∂ₜφ/(−X)>0. Fix a time slice, subtract any spatial constant from φ, multiply the equation by the resulting function and integrate by parts. Compactness and a single-valued real φ give

    ∫ m|Dφ|² dV = −∫ (φ−⟨φ⟩) ∂ₜ(nE) dV.

Stationarity of the dark stress implies ∂ₜE=0. The left side then forces Dφ=0 everywhere. In fact stationary static-observer energy density alone suffices for this alignment conclusion. This uses the physical flux rather than an assumption that the scalar itself is time independent. Stationary scalar stress with a time-dependent field and the associated symmetry conditions are established prior work. The fixed-charge material and closed spatial slice enter the present test. [Akhoury, Gauthier and Vikman](https://arxiv.org/abs/0811.1620v1) · [Constrained-material stress and current](130-covariant-family.md)

For *stationary stress*, the aligned eigenvalues ρ and p are constant along K. Their ratio −p/ρ=1+AX=1−A(∂ₜφ/n)² then fixes a constant positive coordinate rate μ: alignment gives φ=f(t) and stationarity fixes f′² in time. Thus the hypotheses of the aligned [existence and sufficiency proof](421-static-winding-in-a-well.md) follow. On its degree-one label sector, regular stationary stress is possible precisely when

    bW/√A > ∫ √[(n/n_min)²−1] dV.

Q still fixes the normalization on that branch. In particular the smooth 0.05 winding-density example in that note cannot be repaired by a stationary circulation of the real clock. The separate static-label construction supplies an example on the permitted side of the bound. A relabelling of spatial reference fields cannot affect this energy argument.

For a smooth finite regular slice with m≥m_min>0, Cauchy–Schwarz and the spatial mean-zero Poincaré inequality give m_min ‖Dφ‖₂ ≤ C_P ‖∂ₜ(nE)‖₂, where C_P is the inverse square root of the first positive eigenvalue of −Δ_h. This estimates root-mean-square tilt only with a supplied enthalpy margin and box geometry. C_P grows with the size of a flat torus; the inequality gives no uniform localized-well estimate in the infinite-volume limit.

**Failure conditions and judgments.** In an open region, a boundary flux can balance the integrated gradient. A circle-valued phase with spatial periods can support a persistent gradient: the spatial restriction of φ then fails the single-valued integration-by-parts test. At a Killing horizon the positive regular static chart fails; a shift in a stationary rotating spacetime also changes the relation between spatial flux and Dφ. Time-dependent infall on a cosmological background lies outside the theorem. Ordinary data have yet to show that a real source should realize this stationary compact preparation. Empirical viability and predictive superiority over ΛCDM remain open. GR with the same irrotational material, geometry, clock sector and boundary data gives the identical result, so no explanatory saving follows. Conditional mathematical corollary, supporting, independently derived on the stated domain.

**Independent review.** The reviewer recovered the Killing-energy identity. A helical scalar with nonzero period fails the single-valued clock hypothesis. [Review and counterexamples](../reviews/2026-12-10-transfer/conserved-source-and-optical-path.md)
