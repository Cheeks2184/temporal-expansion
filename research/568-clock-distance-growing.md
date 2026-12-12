# 568 · Local dust skies and the growing volume response have opposite signs

**LV3/O1.** [Protocol cbf71c5](../predictions/clock-distance-growing.md). Use [567](567-clock-distance-acceleration.md)'s transparent metric light propagation with geodesic dust, now on the [565](565-clock-growing-acceleration.md) scalar branch. Keep the order of operations fixed. At each observer average luminosity distance over directions at fixed observed redshift. Extract H_s and q_s from that sky, then average −H_s²q_s over proper volume of the selected dark slice. Compare with the homogeneous state at equal V,W,Q and dust mass. The calculation concerns local coefficients in the limit of zero source distance. [Umeh, Eqs. 39, 42 and 49](https://arxiv.org/pdf/2202.08230) gives the fixed-redshift dust plus Λ estimator. Compare [Heinesen](https://arxiv.org/abs/2010.06534) and [Hirata and Seljak](https://arxiv.org/abs/astro-ph/0503582) for multipoles and averaging conventions.

## Direction drift

Let B be the projected dust expansion tensor, B=H I+σ at the observer, and B_e=e·B e. Here H is one third the local dust expansion. The scalar tangent has zero first-order vorticity. Any second-order antisymmetric velocity gradient has zero contraction with e⊗e and its products with shear start at third order. Assume B_e>0. Parallel transport of k=E(−U+e) gives projected direction derivative B e−B_e e at the vertex, up to the irrelevant rotation just described. Thus, writing C_ij=R_iUjU with trace R_UU and using the projected geodesic evolution D_U B=−B²−C through the required symmetric order,

    E″(0)=2B_e²−e·(D_U B)e+2(e·B²e−B_e²)+eⁱeʲeˡ D_i B_jl
         =3e·B²e+C_e+odd terms.

The odd spatial gradient averages to zero even when divided by B_e³. Inverting z(r) separately on each ray before angular averaging (brackets here denote sky mean) gives

    H_s⁻¹=⟨1/B_e⟩,
    −H_s²q_s=−H_s³ ⟨[C_e+3(e·B²e−B_e²)]/B_e³⟩ + O(ε³).

The factor H_s³ is essential when the linear distance slopes are anisotropic. Put r=R_UU/3 and C_tf=C−rI. The identities ⟨(e·σe)²⟩=2|σ|²/15 and ⟨e·σ²e⟩=|σ|²/3 yield

    −H_s²q_s = −r − (3+2q₀)|σ|²/5 + 2 C_tf:σ/(5H₀) + O(ε³),

where H₀ and q₀ are homogeneous at evaluation, r₀=q₀H₀². The local trace expansion cancels out of the isotropic term. A directional average of individually inferred decelerations would give a different formula.

## Averaging observers and using the constraints

Let v be the relative dust velocity on the clock slice. In R_UU the dust enters through its rest density. Its mean is d₀(1−overline(|v|²)/2) at this order by fixed mass. The dark term in 2M_P² R_UU is ρ+3p+2(ρ+p)|v|². The dark mean of ρ+3p follows from [561](561-clock-average-stress.md). With the notation of 565 use g=−w, h=1−g, q₀=b+f−1 and distinguish q=k/ℋ. For one real cosine the traceless dust expansion in H₀ units is −P times the unit wave dyad minus its trace part. The traceless tidal tensor in H₀² units is (bM+fD) times that same trace-free dyad from −q²Φ, since both perfect fluids have zero anisotropic stress at first order. The dyad has squared norm 2/3. Tilt squared has amplitude q²z² in the sine quadrature. Therefore in units of H₀² times the spatial mean of linear dust contrast squared the change is

    [−(3−2b) g(7+9g) h D²/12 + (b−4f) q²z²/6
      −2(3+2q₀)P²/15 −4P(bM+fD)/15] / M².

The cosine or sine mean square cancels between numerator and denominator. At fixed late epoch the first two terms vanish in the short-scale limit of 565. The last two approach a strictly negative sum because q₀>−1 and smooth P/M is positive. This shift is order unity in the chosen normalization, whereas the positive volume shift carries q⁻². Light-cone depth goes to zero first. The expansion is not uniform in survey depth as k increases.

## Registered checks

Run python -m experiments.clock_distance_growing with SciPy. The [driver](../experiments/clock_distance_growing.py) uses the two 565 integrations. Every value below is negative, opposite to the volume sign. Maximum numerical movement was below 2×10⁻¹⁵ against .00001. Rerunning 565 after factoring out the common states reproduced the earlier values.

| K | z=1 | z=.5 | z=0 |
| ---: | ---: | ---: | ---: |
| 150 | −.59656979 | −.37925908 | −.14575860 |
| 300 | −.59657364 | −.37926111 | −.14575806 |
| 600 | −.59657461 | −.37926161 | −.14575793 |

**Judgments.** Conditional proved-math and computed supporting corollary after [independent fitting](../reviews/2026-12-12-transfer/clock-distance-growing.md). The leading shear and tidal contributions also arise in ordinary growing dust with smooth dark energy. This is a difference between two diagnostics of the same solutions, without a predictive or explanatory ranking. Proper-volume sampling, infinitesimal distance, the dust-only past and perturbative amplitudes prevent identifying this result with a measured shift in a supernova fit.
