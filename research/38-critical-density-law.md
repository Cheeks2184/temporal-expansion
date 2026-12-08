# Which near-critical fluids admit a twice differentiable material boundary?

Retain the diagonal homogeneous Bianchi I geometry on the noncompact cover, finite scalar charge, expanding regular rolling solution, nonzero trace-free shear, classical isentropic comoving fluid, and dimensionless mean scale factor of [the charged calculation](34-charged-shear.md). In units with c=ℏ=1 let k>0 be minus the constant disformal coupling, E=ke, and H_*²=1/(6kM²). Assume the interior pressure law is smooth, extends to arbitrarily high density, has causal positive sound speed there, and w=p/e tends to 2/3. At exactly constant w=2/3 the local material metric has an analytic extension. The discriminating question is whether the same limiting pressure ratio fixes the extension for a varying law. A divergent or nonconvergent affinely measured curvature on one incoming axis would defeat a C² continuation carrying all rays. The prior Bianchi I curvature criterion uses parallelly transported frames. [Nomura and Yoshida, §4](https://arxiv.org/abs/2105.05642v2)

## A necessary and sufficient limit

Put t=ln(e/e₀), δ=w−2/3, Q=1/(a³E), and R=Q/a². Number and energy conservation give d ln E/d ln a=−3(1+w). Consequently

    d ln Q/d ln a = 3w,      d ln R/d ln a = 3δ,
    ln(R(t)/R(t₀)) = −∫[from t₀ to t] 3δ(u)/(5+3δ(u)) du.

The scale normalization changes R by a constant positive factor. Since δ→0, R=a^{o(1)} and Q=a^{2+o(1)}. The [unsquared charge equation](34-charged-shear.md) has its two regular outer roots with X=b/E=1+O(Q), smooth in Q and z=E⁻². The signed source on its right is sgn(v)√k P Q. The fold charge grows as 1/Q and the central root has K<0. On the outer roots K→1 and G→1+w. These are homogeneous high-density statements.

Write D_i=H_i−H=Σ_i Q/X and Σ²=Σ_j Σ_j². The constraint is H²=H_*²[1+z X⁻²(2/X−1)] + Σ²Q²/(6X²). With a prime here denoting differentiation in ln a, X′=O(Q), H−H_*=O(Q²+z) and H′=O(Q²+z), since the logarithmic slopes of Q and z are bounded. The directional ratios l_i=a_i/a tend to positive limits L_i because D_i/H is integrable in ln a. A unit covariant momentum on the ith axis has affine distance s∼L_i a/H_* to the endpoint. The exact axial Ricci identity gives

    a_i² Ric(l,l) = −2Ḣ + Ḋ_i + 3HD_i − Σ_j D_j²
                   = (3+3w)H_* Σ_i Q + O(Q²+z).

Dots use material proper time. Since z=a⁶Q², the error divided by Q tends to zero. On an axis with Σ_i≠0 the contraction divided by R tends to 5H_*Σ_i/L_i². A C² continuation carrying that affine ray therefore requires R to have a finite limit, including the possibility zero. Bounded oscillations without a limit also obstruct continuity. Some oblique rays can cancel the leading contraction.

For sufficiency normalize the asymptotic spatial ratios to one and use the general angular ray collar, angular momentum n, homogeneous velocity J_i and λ=∫ da/H from [the null-coordinate construction](32-shear-threshold.md). In this paragraph primes denote derivatives in **a**. Suppose R→r<∞. Then aR′=(3w−2)R→0 and H′/a→0. From (ln l_i)′=Σ_i aR/(XH) one obtains l_i′/a and l_i″ both tending to Σ_i r/H_*. This uses only the bounded logarithmic slope of X and its vanishing logarithmic derivative. The limits are uniform under angular differentiation on compact patches for smooth functions of n and l_i.

Set h_i=J_i/H−n_i/H_*. Then h_i=O(a²) and h_i′/a has a smooth angular limit. The ray-coordinate correction to Z_i=ax_i is U_i=−a∫₀ᵃh_i(u)du/u². Its second derivative is exactly −h_i′/a. Thus U_i and its first derivative vanish at the boundary, and its second derivative converges there with the same angular control. Finally a′(λ)=H and a″(λ)=HH′→0. The explicit metric coefficients in the collar are smooth functions of a, l_i, Z_i and angular derivatives of Z_i. Their values and all first and second derivatives have the required one-sided limits, smooth in the angular and ray labels. Across λ=0 use the degree-two Taylor polynomial in λ with these coefficient functions. On a sufficiently small collar its metric remains Lorentzian, since the limiting angular block is round and g_{λv}=−1. The rays reach the boundary with finite affine tangent. This constructs a local C² continuation for every incoming direction whenever R has a finite limit. It supplies no regular fluid or scalar initial data.

## Two fluids with the same limiting pressure

Take δ=κ/t exactly at high t, with e₀ a fixed density scale. The sound speed squared is 2/3+κ/t−κ/t² and is eventually between zero and one for either sign. Direct integration gives R=C(5t+3κ)^{-3κ/5}, C>0. The following decisions apply on both regular orientations at any fixed finite charge.

- **κ>0.** R tends to zero as an inverse power of log(1/a). The material metric extends in C². On a nonzero-shear axis the contraction decays more slowly than every positive power of affine distance. Thus there is no C^{2,α} continuation carrying that ray for any positive Hölder exponent α.
- **κ=0.** The high-density law is exactly critical and the analytic continuation of the constant-pressure-ratio calculation applies.
- **κ<0.** R diverges logarithmically and the same axis forbids C². In the null chart the correction coefficients and their first two derivatives have bounds O(a^{2−j}[log(1/a)]^{3|κ|/5}), j=0,1,2, by the l_i′ and U_i″ identities above. The isotropic continuation matches the first derivatives. Integration bounds their modulus by O(h[log(1/h)]^{3|κ|/5}) across an interval of length h. This gives C^{1,α} for each 0<α<1. A C^{1,1} metric has locally essentially bounded curvature in a regular chart. An affine tangent continuing through the endpoint would be bounded there, while the smooth interior curvature is unbounded along that ray and exceeds each fixed bound on interior neighborhoods. This rules out such a continuation carrying that axis.

For δ=κ/t+o(1/t), ln R=−(3κ/5)ln t+o(ln t). The sign decision survives for nonzero κ. At κ=0 the subleading integral matters. As a separate counterexample prescribe R=exp(ε sin(ln L)) with L=ln(1/a) large, ε>0. Then E=a⁻⁵/R is eventually monotone and defines a single-valued barotrope by conservation. Its δ=−ε cos(ln L)/(3L) tends to zero and dp/de→2/3. The axial curvature is bounded and has two distinct subsequential limits. All these examples concern an extrapolated classical model in the material metric. The Einstein metric, scalar and fluid remain singular, and taking k to zero is a singular limit of this rolling balance.
