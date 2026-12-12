# 736 · A coupled analytic bound with free streaming

**LV2/P2.** [Protocol 89b7d71](../predictions/clock-curvature-nonlinear-streaming.md). Use [735](735-clock-curvature-brightness.md)'s equations and data. In addition to the geometry variables of [726](726-clock-curvature-development.md) use H/11 as one more row. At spatial order n let B_n be the sum over ambient degrees j of Rʲ times the maximum Frobenius norm of that coefficient of H/11 over spatial points and derivative strings. Let A_n denote 726's geometric and perfect-fluid row maximum at that order. Use

    E = Σ λⁿ/n! [max(A_n,B_n)+.025 ∂_R B_n].

All radius derivatives apply to positive majorant series. The added angular derivative **outside** the maximum pays for angular transport even at spatial orders where only a geometric row maximizes. Write

    q=κs,   λ=.40/κ−5.3(s−1),    R=1.015−.18(q−κ).

Bootstrap E≤.018q²≤.0000882 and d₀,M≤.038. All spatial products use 722's coefficient row majorants. We give details because using the sum of absolute values for the flat stress functional instead of 735's angular integral would lose the estimate.

## Spatial and angular derivatives

Here G−I and A−I have component norms below .00207 and .00209, respectively (A=G⁻¹), their deviations have Frobenius norms below .0063 and |J^{±1}−1|<.00029 by 726. Also |C|≤.00126q. Extend r² as 1+(A−I)[n,n]. Its deviation costs below .0063R²<.0065, so |1/r|<1.004. For each component V_i the ambient norm costs below 1.03 and V_i−n_i costs below .011 by linear contraction and binomial expansion. The extra spatial row variation thus costs below .033. The geometric and perfect radiation spatial row variations of 726 still cost below .09 combined. Indeed the adjusted Ricci correction costs at most (12/4.25)(.0063·1.51+(.0063·1.003+.0021)/2), the energy row below .019, and the stress divergence below .007 since |j|<.00036 and its stress derivative row is below .002. Hence the flat cost 4.25 plus all variations fits 4.4.

For the angular drift the Frobenius cost of I−nnᵀ is at most √3+√6 R². The vector of quadratic forms has cost at most √3·3·1.0063² |C|R². Including 1/r gives |W|<.030q. Write U=(I+Σv_i A_i)⁻¹ as in 722 for all rows, with −V_i in the transport block. Use K₀=1.145 for (p/Y)U and pU by 726's binomial bounds including the new J, since (1.038/.962)·1.00029/(1−4.4·.038/3)<1.145. The deviation of (p/Y)U from identity costs ≤K₀−1. The finite-X allowance is below 10⁻²⁵ here and below as in 726.

Use a dot on a coefficient budget for its positive R derivative. Each V_i costs below 1.03 and its dotted cost is below 1.04 by differentiating 1.0063R/(1−.0063R²)^.5. Thus the transport inverse has dotted cost ≤.038·1.04/(1−.038·1.03)²<.044. The three spatial transport coefficients after division by s have combined dotted cost below 4. The spatial contribution to E therefore costs at most (4.4K₀+.025·4)s ∂_λ E, absorbed by λ_N=−5.3s. Here the ordinary principal row estimate acts on the maximum, and transport acting on ∂_R B itself costs less than 4.4K₀. In forming analytic row bounds one may majorize each spatial derivative order by the flat row maximum at order zero plus the separate variation series, then invert by a common geometric series. This keeps a single row cost even if the maximizing row changes.

The effective angular transport coefficient (p/Y)UW has budget below .035q and dotted cost below .18q. For the latter, the majorant for W above has logarithmic R derivative at most 4/R+.0063R/(1−.0063R²), and the inverse derivative was just bounded. Write B for the spatial sum of B_n. By the product rule and the loss .18q from the radius decrease on the extra derivative, angular transport costs at most

    q[(.035+.025·.18) ∂_R B − .025(.18−.035) ∂²_R B] ≤ .15 q B.

Indeed for degree j the coefficient relative to Rʲ is at most .0395j−.003625j(j−1)/1.015²<.15. No negative contribution is needed from the angular radius inside the maximum. R stays above 1.002 on the whole interval.

## Algebraic rows

At the flat origin before tilt the added terms are 3fΠᵏ and −4L[n,n]/11 in the weighted source. By 735 their row costs are ≤1.44 and ≤1.125 respectively. Thus the absolute linear row bound becomes 3.44 and its logarithmic bound is ≤1.125. The diagonal L rows have logarithmic bound −2/3 before adding shear, the off-diagonal ones −1. The derivative penalty on brightness is treated separately below.

For explicit remainder bounds use the following simultaneous allowances in the untilted equations.

* The nonkinetic source beyond its flat linear map costs ≤.09 E+.0023 q². Use 726's curvature estimate with the RG/6 subtraction **already applied** to the leading Hessian. This gives −∂_i∂_jζ−δ_ij Δζ/3 with cost ≤2·.000672·1.02 q². The Hessian replacement error is bounded by 6·1.02(.000022+.0063·.00191) q² before the trace subtraction. Including the change of the trace operation on the leading Hessian adds ≤.00275(.0063·1.003+.0021)q²/2. The algebraic curvature terms cost ≤1.51·280[(.00096q)²+(.00126+.00096)q E/4.25]. Together these fit .0022 q²+.016 E. The other L and perfect-fluid rows fit .074 E by 726, using .009 E for the trace replacement, (14+99)E² for matrix and stress products and .007 E+.01 E for the fluid corrections. Dark forcing fits the remaining .0001 q².
* In the real-angle integral |r²−1|≤.0063 since |n|=1. For the first angular term the change of 1/(Jr⁵) costs below .0163. The second term's coefficient G_ij/(Jr³) changes by below .012. Since the average of |n_i n_j| is at most 1/3, the total weighted variation costs ≤3·.40·11(.0163+.012)/3 E<.126 E. One can take each derivative-string maximum after integration, keeping the angular factors inside.
* In the brightness equation the redshift variation costs below .024 E. Replace the factor one multiplying the flat 12R²/11 budget by 1.0063²(1+11E)/(1−.0063R²) and subtract one. This uses Frobenius contractions of A−I, avoiding any angular supremum estimate for complex n. The extra .025 dotted budget on the entire tilted redshift row costs below .075 E. The R²/(1−.0063R²) factor has logarithmic derivative ≤2.014, and the inverse costs below .044 in dotted norm. The derivative on H in 1+H contributes at most 11E beyond these factors after multiplying by .025 since .025 ∂_R B≤E. These estimates include the tilt and p/Y.

Consequently, wherever K bounds the tilt products and K−1 bounds the deviation as above,

    D⁺E ≤ [1.125+3.44(K−1)+(.09+.126+.024)K+.075+.15q] E + .0027 q².

The source term uses .0023K₀<.0027. For K₀ the coefficient is below 2.1. It falls below 1.87 when d₀,M≤.025, since then K=1.093 suffices.

## Closing the estimates

The clock sees exactly 726's equations. With the present G,J bounds the same formulas give |W_clock−1|<.131, |R_clock−1|<.174 (here these are 726's source factors), |m|<.00049, |s∂G|<.00019 and |s∂G⁻¹|<.00020. The log determinant gradient costs below .00029. In 726's first projected group replace .00019 from the determinant by .00029. Its bound becomes 1.92 b₀+.027. The second projected group still costs below .002 using |L|≤.00009. The D forcing is at most 5·1.038·.00029<.0016, so the mean D contribution after projection is below .00055. The extra gradient source costs below .001. The spatial coefficients remain below 3.4 and 2.8. Thus

    D⁺M ≤ −3.67 M+.0456+.033,    D⁺d₀ ≤ 5(M−d₀)+.0016.

Starting below .036 these preserve M≤.036 and d₀≤.038. In fact M≤.022+.014 s^(−3.67), so d₀≤.036s⁻⁵+.02232+.070 s^(−3.67)/1.33. Both are below .025 from s=8 onwards. This justifies the second tilt budget.

Initially E/q²≤.019/4. For s≤8 the ratio is bounded by .00475 s^.1+.027(s^.1−1)≤.01209. Thereafter put z=s/8. The ratio is bounded by

    .01209 z^(−.13)+(.0027/.13)(1−z^(−.13)) < .01734

through z=1250. Thus the E bootstrap closes. The estimate with the early tilt cost continued unchanged would be inconclusive.

## Passing to the physical distribution

Use 726's centered translation differences in space and truncate the explicit ambient angular **right side** after expansion and tilt inversion at degree n. Retain exact stress integrals of the finite angular polynomial and the prescribed background cancellation. For each truncation angular differentiation is bounded at fixed radius and the projection is contractive. The estimates just proved are uniform in both regularizations. With smaller spatial and angular radii still covering the real sphere, tails of derivatives converge uniformly along a compact subsequence by the radius reserve and time derivative bounds. The equations pass to the limit. For uniqueness subtract two expanded systems on smaller radii. Coefficient differences times derivatives of the reference solution are bounded using a further fixed reserve, including the dotted row. The remaining principal terms acting on the difference are absorbed by shrinkage of both radii on successive short intervals as above. No closure at a final multipole has been imposed on the limit.

Compatibility of C and v is unchanged. On the sphere the transport is tangent and along its rays 1+H stays positive. A temperature profile proportional to (1+H)^(1/4) in conformal energy units recovers collisionless transport and stress conservation. Together with the perfect gas and clock this propagates the constraints by 725. The initial event of 725 still has probability above .99989. On it the brightness norm is at most 11·.0000882=.0009702. For physical energy and momentum, solid angle integrates to one and each covariant direction component is bounded by √G_ii<1.002. Both deviations thus stay below .001. Perfect-fluid deviations are below .00036. The metric change from G★ is below .00018, fractional expansion deviation below .000091, and the same displacement and tension tests of 726 hold.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-curvature-angular.md). This controls the nonlinear radiation split on one finite shell and interval. It assumes a particular isotropic realization and no evolution of the background fraction, energy exchange or independent radiation noise. It does not identify the physical thermal history. The same matter and scalar stress in GR obey identical equations on the solution. ΛCDM has no compact clock to prepare. There is no new empirical validation, predictive gain or explanatory saving.
