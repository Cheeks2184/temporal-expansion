# A material length in the fourth derivative of the dust volume

**LV2/D47.** The [dust referee](../reviews/2026-12-09-transfer/curved-dust-and-crossing.md) supplied a positive nonuniform preparation at the zero of the rolling active mass. The question registered at ec97ad0 is whether its physical wavenumber survives a further derivative. Work in units of time and length (c=1) set by (8πGs)^(−1/2) at the crossing and quote densities in units of that crossing density s. Ordinary dust mean d=2 then sets H=1. Take the entire periodic torus for the dust-time volume V. An average below is on the initial slice unless otherwise indicated. [Buchert's scalar averaging equations](https://arxiv.org/abs/gr-qc/9906015v2)

Use the diagonal spatial metric X²dx²+Y²dy²+Z²dz². Initially X=1, Y=exp(h), Z=exp(−h), h=(√2/k)sin(kx) with k>0. The volume element is initially constant. Set c=cos(2kx), q=h′²=1+c, r=3/4 and P=(1−r²)/(1−2r c+r²). The local dust density is 2P, and the directional expansion rates (A,B,C)=(Ẋ/X,Ẏ/Y,Ż/Z) are (1+u,1,1), with u=P−1+c/2. Since 〈P〉=1, the mean volume rate is V̇/V=3. The momentum constraint holds because the transverse rates coincide, Y′/Y+Z′/Z=0, and the longitudinal rate enters equally in the divergence and the gradient of the trace. The intrinsic curvature is −2q. In units used here the Hamiltonian constraint is −2q+6+4u=2ρ. Its solution ρ=2P is positive.

## Use the integrated spatial curvature

For any smooth periodic warped metric of this form on the dust slices, differentiation in radial proper length ds=X dx gives scalar curvature −2(Y_ss/Y+Z_ss/Z+Y_s Z_s/(YZ)). Two integrations by parts give

    I = ∫ ³R dV = 2 ∫ Y′Z′/X dx dy dz,      V̈ = 12πG D − I.

The volume identity follows by eliminating Q from Buchert's two equations with Λ=0. D is the conserved proper rest mass. This derivation uses no spatial boundary flux. The symmetric metric is preserved locally by translation and reflection in y,z with comoving Gaussian time up to failure of the dust slicing.

At the initial slice N=Y′Z′=−q, Ṅ=2N and Ī/V=2〈−q(1−u)〉. Here and below divide the derivatives of I by the *initial* volume. The Poisson moments give 〈qu〉=r+1/4=1, hence Ī=0. The volume and its first three derivatives are V,3V,5V,0. This independently recovers the reviewer's slope match without differentiating the shear variance.

The mixed Einstein evolution for dust reads Θ̇=−θΘ−Ric+(ρ/2)1 in the chosen units. The initial mixed Ricci eigenvalues are (−2q,−h″,h″). Consequently

    Ÿ/Y = −2−u+h″+P,        Z̈/Z = −2−u−h″+P,
    Ȧ = −(3+u)(1+u)+2q+P.

Use these in N̈=Ÿ′Z′+2Ẏ′Ż′+Y′Z̈′, and (1/X)̈=A²−Ȧ initially. After integrating h′h‴ by parts one obtains

    Ï/V = 2〈q(2−2u²−P+2q)〉 + 4〈h″²〉.

For a direct evaluation, 〈qP〉=1+r, 〈q²〉=3/2, 〈h″²〉=k². The Poisson Fourier series has coefficients r^|n| for angular argument 2kx. Convolution gives 〈qP²〉=(1+r)²/(1−r²)=7. Expanding q u² then gives 〈q(P−1)²〉=9/2, 〈q(P−1)c〉=33/32 and 〈qc²〉/4=1/8. Thus

    V⁽⁴⁾/V = −Ï/V = 129/8 − 4k².

## Compare with the same rolling history

Put v=V/V_cross. The target has v̇=3 and v̈=5 at v=1, with v̈=(3/2)[2+F(v)], F(v)=√3 v(1+1/(1+2v²))/√(1+2v²). Direct differentiation gives F′(1)=0 and F″(1)=−4/9. Therefore v⃛=0 and v⁽⁴⁾=−6. The dust geometry matches the fourth derivative precisely when

    k²/(8πG s_physical) = 177/32,

where k is now the physical angular wavenumber at the crossing and the ratio is dimensionless. For example the initially permitted dimensionless k=1 fails at this derivative. At fixed V the longitudinal period can vary with a compensating transverse area. Its physical wavelength is measurable on the initial slice and is additional preparation data.

**Reviewed assessment.** This extends the instantaneous agreement of the referee's family by selecting a length from the target. It gives a precise failure condition for other lengths. It supplies no physical selection of U, K, the chosen density correlation, the initial shear, or zero vacuum energy. Einstein gravity given the same data makes the same prediction. Empirical viability and predictive superiority over ΛCDM receive no new test. The fifth derivative with this specific wavenumber and unchanged profile is a discriminant. A family with further adjustable Fourier modes requires a fresh input count.

The [independent review](../reviews/2026-12-09-transfer/dust-wavelength-horizons-and-hermite.md) records the derivation, scope and prior art.
