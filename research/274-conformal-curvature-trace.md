# 274. What trace does conformal curvature memory produce?

**LV1/D47–D49.** The [RR referee](../reviews/2026-12-09-transfer/retarded-curvature-memory.md) identified an independent principle that removes the growing logarithm of note 273. In four dimensions the conformal scalar operator L=−□+R/6 satisfies L6=R. Cusin et al. replace the two inverse wave operators with two inverse conformal operators and find a near-vacuum cosmology. Test whether the full homogeneous stress, including departures from the constant particular solution, can yield the exact restricted density F and pressure p at the same Newton calibration and ordinary abundances. Permit an independent constant vacuum subtraction as a stronger test. [Cusin et al., equations 3.1–3.12](https://arxiv.org/html/1602.01078v1)

## Varying the physical metric

Use the normalizations and flat expanding target of [note 273](273-retarded-curvature-memory.md). Write μ=m²/6 and C=M_P²μ/2, with units of energy density. The localized correction to the action on the prescribed multiplier branch is −C times the invariant integral of

    2 S R − 2 S L U + U².

Variation gives LU=R and LS=U. In this local representation variation precedes fixing the retarded state. In conformal coordinates write the physical metric as a²(−n² dλ²+dx²), dη=n dλ. A prime below means d/dη. For homogeneous scalars Lf=(af)″/a³ and R=6a″/a³. Set u=a(U−6), s=aS. Integration by parts in conformal time, with interior variations, gives the correction per coordinate volume

    −C ∫ dλ [2 (ds/dλ)(du/dλ)/n + n a²(6a+u)²].

The smooth metric-dependent change of variables leaves the on-shell metric stress invariant because the auxiliary Euler equations hold. In these variables u″=0, s″=a²(6a+u). The four local data are u,u′,s,s′ on an interior slice. The physical causal prescription selects them. Arbitrary finite choices only enlarge this test.

Varying n at fixed a yields the matter-frame effective density. Varying a at fixed n generates an infinitesimal Weyl variation of the entire physical metric and reads its trace. With q=u/a and T=ρ−3p, the results are

    ρ/C = (6+q)² − 2s′u′/a⁴,
    T/C = 144 + 36q + 2q²,       q=(α+βη)/a.

The second auxiliary drops out of the trace for every history. The density sign and normalization can also be recovered by expanding the undivided Friedmann equation (3.10) of Cusin et al. The conservation identity (a⁴ρ)′=a³a′T follows from u″=0 and s″=a²(6a+u). This tests both variations independently of the target equation of state. The constant branch u=0 has ρ=36C and p=−36C, independently of s.

## Can the transient terms survive vacuum subtraction?

The rolling target has T_F=F[1+3/(1+ra⁶)], so T_F is positive with a nonzero a⁻³ coefficient at large a. With bare vacuum density Λ_v the required trace equality is T_F=4Λ_v+C(144+36q+2q²). On the imposed analytic target, η is a primitive of 1/(a²H) as a function of a, hence analytic for a>0. Equality on an open interval implies an identity on the continuation. In particular, if H²∼L₀² a⁻³, L₀>0, then η∼2√a/L₀ and q→0.

The constant requires Λ_v=−36C. If C≠0 and β≠0, the first surviving term is proportional to a⁻¹ᐟ². It forces β=0 for equality with the a⁻³ tail. The term in α/a then forces α=0. The remaining trace vanishes identically, in conflict with T_F>0. For C=0 an independent constant alone also fails. This includes both ordinary radiation preparations and any finite inflationary offset. No use of measured late-time data or physical extension of the kernel beyond the tested interval enters the identity theorem.

**Interpretation.** Conformal covariance fixes a nontrivial fact about the source. All dependence of its homogeneous trace on the second retarded inverse disappears, and the first inverse supplies precisely two transient shapes through q. The invariant operator, mass and retarded boundary prescription are independent inputs, as are Einstein gravity and minimal matter coupling. The causal definition supplies no independently radiating auxiliary species. The operator permits a local vacuum term and supplies no absolute ordinary-mass calibration for m. GR supplied with the identical correction has the identical trace. Exact rolling origin is unsupported for this fixed conformal kernel. It predicts a different conditional background from the rolling family. Empirical viability and predictive superiority on measured events receive no new assessment. The fourth-order conformal anomaly operator is a different kernel with different homogeneous data and a different metric variation.

The [independent referee](../reviews/2026-12-09-transfer/conformal-curvature-trace.md) derives the trace without imposing FLRW. Give U−6 and S Weyl weight −1 during a joint variation. The conformal kinetic bilinear is invariant. The on-shell auxiliary equations then give −tr(T)/C=2U(U+6) from the remaining potential, reproducing the homogeneous result.
