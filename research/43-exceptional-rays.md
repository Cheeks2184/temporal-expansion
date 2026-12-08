# Can a single ray escape the material shear obstruction?

Retain the noncompact diagonal Bianchi I interior, finite scalar charge, regular rolling branch and positive high-density sound speed of the [near-critical pressure test](38-critical-density-law.md). Write Q=1/(a³ke), R=Q/a², X=b/(ke), q=Q/X, S=diag(Σᵢ) with tr S=0 and S≠0. Use material proper time, natural units and dimensionless a. The question concerns an open Lorentzian extension of the original interior through the endpoint of even one affine null geodesic. The baseline axial Ricci test misses directions in which its leading trace vanishes. A finite-limit screen along one ray would challenge a ray-only diagnostic. A genuine C² counterexample must also admit an open neighborhood of the crossing. Null optics and parallel curvature criteria for Bianchi I are established. [Fleury, Pitrou & Uzan](https://arxiv.org/abs/1410.8473v3) · [Nomura & Yoshida](https://arxiv.org/abs/2105.05642v2)

## What a transverse beam samples

Rescale the comoving coordinates once so lᵢ=aᵢ/a tends to one. With Hᵢ=H+qΣᵢ, one has lᵢ=exp(Σᵢβ), where β=∫₀ᵃ q da/(aH). Fix a conserved covariant unit momentum n. Its local unit spatial direction is mᵢ=nᵢ/(lᵢχ), χ²=Σ(nᵢ/lᵢ)² and its frequency for comoving clocks is ω=χ/a in this affine normalization. Thus m→n. In a comoving orthonormal frame the second fundamental form is K=HI+qS. The relevant Riemann components are R₀ᵢ₀ⱼ=−(Ḱ+K²)ᵢⱼ, Rᵢⱼₖₗ=KᵢₖKⱼₗ−KᵢₗKⱼₖ and R₀ᵢⱼₖ=0. This convention gives positive Ricci focusing for a decelerating isotropic universe with positive enthalpy.

Use spatial unit screen vectors orthogonal to m and project with P=I−mmᵀ. Let d=mᵀSm. Contract twice with the null tangent kᵃ=ω(e₀+m). As a bilinear form on this screen the affine tide divided by ω² is

    (−Ḣ+Hqd)I − (q̇+Hq) S|screen
      + q² [−S²|screen + d S|screen − (PSm)(PSm)ᵀ].

Here S²|screen means restrict S² after squaring. The trace equals Ric(k,k)/ω². For w→2/3, q/Q→1, q̇/q→2H_* and Ḣ=O(Q²). Dividing the affine tide by H_*R gives a limit on n⊥,

    (nᵀSn) I − 3 S|n⊥,       trace = 5 nᵀSn.

Trace and eigenvalues do not depend on the chosen screen basis. If the entire limit vanishes, its trace forces nᵀSn=0 and its restriction forces S|n⊥=0. In the splitting n⊕n⊥ this means S=nbᵀ+bnᵀ for b=Sn perpendicular to n. Its eigenvalues are +s,0,−s for s=|b|>0 and n bisects the two nonzero eigendirections. Conversely both unoriented bisectors of such a shear have precisely this cancellation. Other zero-trace directions have nonzero trace-free tides. This is a curvature prediction for an infinitesimal beam, without a source population or a measured sky map.

## A ray whose transverse tide goes to zero

Choose eigenvalues (+s,0,−s) and one bisector. The spatial screen axes are the zero eigendirection and its orthogonal complement in the screen. Reflection in the zero eigendirection eliminates their mixed tide. Then d=−s tanh(2sβ). The two diagonal entries before multiplying by ω² reduce exactly to

    −Ḣ+Hqd,               −Ḣ+(q̇+2Hq)d−2s²q².

Since q has limiting log-scale slope 2, β/q→1/(2H_*) by l'Hôpital's rule. Differentiating the exact constraint H²=H_*²[1+O(E⁻²)]+s²q²/3 gives Ḣ/q²→2s²/3; the differentiated E⁻² term is negligible by the bounded logarithmic slopes in the prior calculation. Thus these affine eigenvalues are asymptotic to −(5/3)s²a²R² and −(20/3)s²a²R², respectively. In particular both vanish for R=exp(ε sin(ln ln(1/a))) even though generic focusing has no limit. The [synthetic integration](../experiments/exceptional_ray.py) retains the exact zero-charge constraint and integrates the anisotropy for this example. Finite-charge statements above follow from the written asymptotics.

## A crossing has neighboring geodesics

At a fixed point on the proposed geodesic in the interior, vary its initial direction. The remaining affine duration in the past direction is

    U(n)=∫₀^{a_base} da/[H(a)χ(a,n)].

It is continuous in n by dominated convergence since H→H_*>0 and all lᵢ→1 uniformly in this finite set. Suppose a C² extension carries the selected ray smoothly past its endpoint. The geodesic equation has a C¹ vector field. Continuous dependence along the extended compact segment guarantees existence for all sufficiently close initial conditions for a common duration strictly exceeding U(n). For sufficiently close n′ this duration also exceeds U(n′). Uniqueness identifies these solutions with the embedded interior rays for their entire original affine intervals. Their tangents and Ricci contractions therefore have finite limits at U(n′).

The quadratic polynomial n′ᵀSn′ is nonzero on a dense open subset of the sphere. On each such direction Ric(k,k)/R→5H_* n′ᵀSn′≠0. An unbounded subsequence of R or two distinct bounded subsequential limits contradict the required finite limit. Thus **even one crossing in an open C² extension requires R to have a finite limit**. When that limit exists, the [explicit angular collar](38-critical-density-law.md) constructs local C² extensions. The same neighborhood argument applies at constant 0<w<2/3, since q̇/q→3wH_* and generic focusing is proportional to (3+3w)(n′ᵀSn′)a^(3w−2). All individual crossings in that class are obstructed too.

The opening of the initial-direction set matters. An extension of an artificially narrowed cusp that removes nearby interior tails is a different problem. No regular continuation of constituent matter is inferred. Inhomogeneous shear, a change in the high-density matter law, or failure of the extrapolated rolling solution would require a new test.
