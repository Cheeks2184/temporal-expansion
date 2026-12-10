# Dust initial data at the zero of the rolling active mass

**LV2/D47.** The comparison registered at 3778c83 asks how long a nonspherical dust volume can agree with the restricted history. Take regular irrotational geodesic dust with Λ=0, a compact comoving domain, and its proper-time slicing. Let V be its spatial volume, a proportional to V^(1/3), D its conserved proper rest mass, H=ȧ/a. Brackets denote proper-volume averages. Use θ for local expansion and σ for the trace-free expansion tensor in the dust frame. Buchert's exact equations, up to the onset of singular flow, read

    Q = (2/3)〈(θ−〈θ〉)²〉 − 〈σⁱⱼσʲᵢ〉,
    3 ä/a = −4πG D/V + Q,
    3 H² = 8πG D/V − (〈³R〉+Q)/2.

At specified V,H and D, matching the acceleration of a flat homogeneous rolling source of density s and pressure p requires Q_target=−4πG(s+3p). The averaged Hamiltonian equation then requires 〈³R〉_target=−12πG(s−p). These are necessary conditions on initial geometry, obtained from the prescribed history. [Buchert's dust equations](https://arxiv.org/abs/gr-qc/9906015v2)

## A crossing that constant expansion cannot follow

For the restricted source s=K/√(V²+U²), w=p/s=−U²/(V²+U²), and positive K,U. At V=√2 U, w=−1/3, so Q_target vanishes. Its slope does not. Using dw/d ln V=−2w(1+w), V̇/V=3H and conservation gives

    Q̇_target = −4πG [ṡ(1+3w)+3sẇ] = −16πG sH < 0.

This is the crossing of the rolling component's active mass. Dust still contributes to the total deceleration. Suppose the physical dust has spatially constant θ on this one slice. Matching Q=0 forces σ=0 everywhere for smooth data. For a regular synchronous evolution the first derivative of each square in Q vanishes on that slice. The derivative of the normalized averaging measure also multiplies a zero square. Hence Q̇=0 regardless of spatial variations in curvature, tidal acceleration or density. Once V, its first derivative and its second derivative have been matched, the derivative of the averaged acceleration requires Q̇_target. The third volume derivative must differ. A constant-mean-curvature gauge chosen on some other slicing need not coincide with dust proper time.

## Matching the first two derivatives is possible

Use a rectangular three-torus with rest-frame spatial metric on the initial slice

    dl² = dx² + exp(2h(x)) dy² + exp(−2h(x)) dz²,
    h(x)=A sin(kx),       k=2π/Lₓ.

The periods set V=LₓLᵧL_z and can be chosen so V=√2 U. The proper volume element is dx dy dz. For two warp exponents h and −h, the scalar curvature is −2h′². Its mean is −A²k². Take extrinsic curvature Kⁱⱼ=−Hδⁱⱼ (future normal convention), dust velocity along the normal and constant positive H. The momentum constraint holds. The Hamiltonian constraint fixes the local density by 16πGρ=6H²−2h′². At the crossing choose

    A²k² = 16πG s,          3H²=8πG(D/V+s).

Then 〈ρ〉=D/V and the minimum density is D/V−s. Choose D/V>s for strictly positive regular dust data. The averaged curvature, volume, expansion and acceleration have their specified values, while the slope obstruction still applies. With c=1 the periods have units of length, A is dimensionless and Gs has units of inverse length squared. This construction supplies a Cauchy slice; it needs no assumption about long-time avoidance of caustics.

**Reviewed assessment.** The instantaneous agreement is a reconstruction, since the periods, initial expansion and curvature amplitude were picked using U,K and D. The slope result uses only spatially uniform dust expansion at the crossing and equality of ordinary rest mass. This limits attempts to generate the rolling history from such preparations. It leaves open initial data with both shear and expansion variance nonzero at the crossing. Einstein gravity supplied with the same geometry and matter gives the identical volume readout. No ordinary clock law, source scale, or immunity to vacuum energy follows. This is an internal viability test with no observational likelihood or prospective score.

**Next question.** In inhomogeneously expanding data the momentum constraint relates the gradients of expansion and shear. Determine whether it permits Q=0 with nonzero shear and variance, the prescribed negative Q̇, and positive dust at the required mean curvature scalar. Success would remove the local obstruction at one more derivative. A history would still require evolution on an interval.

The [independent review](../reviews/2026-12-09-transfer/curved-dust-and-crossing.md) verifies the stated obstruction and exhibits a nonuniform preparation matching the crossing slope. The new preparation awaits a separate check.
