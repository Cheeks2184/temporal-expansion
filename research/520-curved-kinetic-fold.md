# 520 · The massive trace at a curved fold

**LV2/P2.** [Question ca4ee40](../predictions/curved-kinetic-fold.md). The [flat example](519-kinetic-fold-stress.md) used an inertial observer and planar symmetry. Ask instead about the scalar −tr T of a single massive species. Compare the usual [cold-flow folds](https://arxiv.org/abs/astro-ph/0510743). Here the phase distribution is continuous with a slope cusp, rather than a delta measure on the central sheet.

Assume a smooth Lorentzian metric and smooth invertible timelike mass-shell flow between spacelike slices on a neighborhood of the relevant trajectory. In a smooth orthonormal launch frame the distribution is F(|Q|)=1/(exp(|Q|/T)+1) with constant T>0, where Q is initial spatial momentum. In final local slice coordinates x and spatial frame momentum p, the inverse flow gives a smooth submersion Q(x,p) to three dimensions. Assume the zero sheet projects to x with an ordinary fold at (x₀,p₀), and all contributions outside a small phase neighborhood to the observed trace are smooth near x₀. In particular simple zero branches are harmless by using Q as a fiber coordinate. The last hypothesis includes sufficient decay and regularity at infinity.

## Reduce at fixed position

The kernel of the projection on the sheet is exactly ker Q_p, so Q_p has rank two at the fold. Select two momentum directions y with independent derivatives and a third v spanning the kernel there. For fixed x,v the function |Q|² has a nondegenerate local minimum in y near the fold, by its positive Gram Hessian at the zero. At the minimizing y the vector Q is perpendicular to the two derivatives. Its signed component g(x,v) along their smoothly chosen unit normal satisfies |Q_min|²=g². Taylor's formula about this minimum gives a positive smooth quadratic matrix in the two displacements. Taking its positive square root times the displacements as new fiber coordinates u gives exactly

    |Q|²=|u|²+g(x,v)².

At the fold dg has nonzero x component since dQ has full rank and the v derivative vanishes there. The sheet is u=0, g=0. The fold criterion is gᵥ=0 and gᵥᵥ≠0, seen by solving for a transverse x coordinate and differentiating twice along the kernel. Choose the normal sign for a minimum. Translate v to its smooth critical point and absorb the positive quadratic factor by a local coordinate t to obtain g=t²−h(x), with dh≠0. Both changes preserve the base point x and have nonsingular fiber Jacobian.

## Invariant moment

For signature −+++ the positive trace reading is ∫m² F(|Q|) d³p/√(m²+|p|²). Include the positive weight and absolute Jacobian in a smooth W(x,t,u) with a compact cutoff equal to one near the fold. Its angular average in the u plane is a smooth function of |u|² down to zero, by Taylor expansion with derivatives and cancellation of odd powers. Put r=√(|u|²+g²). The radial measure is 2πr dr and the lower limit is |g|. Extend the averaged weight smoothly to slightly negative squared radii for the lower-limit calculation. The integral from zero to a fixed positive cutoff in r is smooth in (x,t). Subtracting the integral from zero to |g|, the even part of F gives smooth powers of g² and the odd part gives

    |g|³ [π W(x,t,0)/(6T) + O(g²)]

with smooth bracket, because the leading odd slope is −1/(4T). Cutoff transitions away from the origin are smooth. Integrating in t as in 519 produces a smooth function plus

    (h₊)^(7/2) B(x),      B(x₀)=64π W(x₀,0,0)/(210T)>0.

Indeed subtract the smooth continuation g³ times the bracket and rescale t=√h s on the remaining interval. The even part in s gives a smooth one-sided coefficient. Thus −tr T is C³ and fails C⁴ transversely. Its fourth weak derivative also fails local square integrability since squaring h^(−1/2) gives a logarithmic divergence. Smooth changes of spatial coordinates cannot remove this scalar obstruction.

## Conditional consequence for gravity

Assume in addition a smooth solution of the Einstein equations through such a fold, with smooth other stress traces. Then the trace equation R=4Λ−tr T_total/M² would give smooth −tr T for this species, a contradiction. Thus those assumptions cannot hold jointly. This proof uses smooth geodesic dependence in deriving the normal form. It gives no precise optimal regularity for a coupled metric of limited differentiability. No fold is shown to form in the actual cosmology. The local fold contribution to stress is finite. Finiteness of the full stress tensor also requires a convergent high-momentum energy moment and the equations require far fewer than four derivatives of stress for a pointwise curvature reading.

**Judgments.** Conditional proved-math supporting corollary. [Independent check](../reviews/2026-12-11-transfer/curved-kinetic-fold.md). This limits smooth continuations in both the rolling and vacuum comparators given identical matter and fold assumptions. It neither challenges finite measured stress nor scores a prediction. The result uses a specified relic cusp and smooth background as hypotheses. It supplies no new clock law or explanatory advantage.
