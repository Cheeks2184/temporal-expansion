# Can finite vacuum accuracy coexist with nonlinear screening of a weak mass?

**LV1/D49.** The [question registered at 9d3714f](../ROADMAP.md) concerns a loophole in the [exact single-Galileon test](341-galileon-vacuum-and-local-force.md). A small residual curvature allows nonzero nonlinear coefficients. The test here is whether they can suppress a local scalar force on the same range of Hessians, and whether that range can be certified using the mass and radius alone. Use an arbitrary fixed vacuum midpoint V₀, half-width W>0 in energy-density units and a uniform allowed residual εW, with 0≤ε<1. These are specifications for the theory, with no measured vacuum interval or observational score assumed.

## From a physical curvature tolerance to a kinetic bound

Keep the units, universal conformal charge, linear tensor gravity and decoupling approximation of note 341. Reverse the scalar sign if necessary so β>0. Take a continuous, regular Lorentz-isotropic scalar branch Π=c(V)I for every V in [V₀−W,V₀+W]. Set the free Weyl perturbation to zero. The physical linearized Einstein tensor is (6βM²c−V)η/M². Demand its coefficient in magnitude be at most εW/M². The vacuum scalar equation and the resulting polynomial bound are

    P(c) = Σⱼ binom(4,j) kⱼ cʲ = 4βV,
    a = 24β²M²,      |P(c)−ac| ≤ 4βεW.

Let I be the closed interval between the two endpoint values of c, with midpoint b and half-width h. The curvature condition implies h≥(1−ε)W/(6βM²). Continuity supplies the polynomial bound everywhere in I. In fact c is injective by the scalar equation and increases between the two vacuum endpoints. Both the constant term and the centering of the residual matter. Small curvature at isolated vacua does not supply this hypothesis.

For a diagonal total Hessian the coefficient K of a single eigenvalue in Σ kⱼeⱼ is symmetric and affine separately in each of the other three eigenvalues. On the diagonal it equals P′(c)/4. A symmetric separately affine polynomial is uniquely fixed by its diagonal, by expansion in elementary symmetric polynomials. Write K₀=a/4=6β²M². If all three arguments of K belong to I, then

    |K/K₀−1| ≤ D,       D = (112/3) ε/(1−ε).

Here is one way to reproduce the numerical constant. For ε>0 normalize p(x)=[P(b+hx)−a(b+hx)]/(4βεW) on [−1,1]. In the degree-four Bernstein basis on t=(x+1)/2 the absolute coefficients of any such polynomial of supremum norm at most one are bounded respectively by (1,7,35/3,7,1). This is the degree-four case of the coefficient theorem of Lubinsky and Ziegler. The derivative with respect to x has degree-three Bernstein coefficients 2(Bⱼ₊₁−Bⱼ), hence each is at most 112/3 in absolute value. These are the vertex values of its symmetric separately affine polarization. Interior values are convex combinations of the vertex values. Restoring the derivative scale 4βεW/h and dividing by a gives D. For ε=0 the exact polynomial identity suffices. The fourth Chebyshev polynomial attains the mixed-vertex constant for arbitrary bounded quartics. Sharpness of the resulting physical force estimate does not follow. [Lubinsky and Ziegler, Theorem 1.3, equation 1.13](https://doi.org/10.4153/CMB-1990-033-1)

## Force at a specified radius

Add a weak static spherical nonrelativistic mass with enclosed mass m(r). Take the branch sourced by that mass with no independent scalar monopole, continuous from zero perturbation. Superpose a time-independent radial field φ on the chosen vacuum. Write y=φ′/r. The total mixed Hessian eigenvalues are c, c+y+ry′, c+y and c+y. Subtract the vacuum field equation and integrate once, with regular central matching or the corresponding point-source flux. The result is

    J(y) = βm(r)/(4πr³),       J(0)=0,       J′(y)=K(c,c+y,c+y).

Indeed the field equation is r⁻² d[r³J(y)]/dr. The coefficient of ry′ is K(c,c+y,c+y). For the remaining terms each elementary symmetric polynomial of the three spatial perturbation eigenvalues separately gives this divergence, including the factors 1, 1 and 1/3 in J for e₁, e₂ and e₃. The quartic interaction about nonzero c enters these coefficients through the background. This uses the classical spherical current of Nicolis, Rattazzi and Trincherini. [Equations 52–57](https://arxiv.org/pdf/0811.2197v2)

If D<1 and c and c+y are in I, integration along the segment gives K₀(1−D)≤J(y)/y≤K₀(1+D), interpreted by continuity at zero. The radial eigenvalue can leave I without spoiling this current estimate. Bounds on all characteristic coefficients would require their respective triples to stay inside I. Relative to the tensor acceleration m(r)/(8πM²r²), after subtracting the homogeneous background, the scalar acceleration βry obeys

    1/[3(1+D)] ≤ F_scalar/F_tensor ≤ 1/[3(1−D)].

There is also a source-based sufficient condition. Put the orbit on the V₀ branch, and let c₊ denote the value at V₀+W. For ε<1/2 the available positive displacement c₊−c(V₀) is at least (1−2ε)W/(6βM²). Throughout that displacement J′≥K₀(1−D)>0. Its integral to the endpoint is therefore at least β(1−D)(1−2ε)W. For a positive source on the inverse branch connected to y=0, the preceding force bound follows whenever

    mean enclosed density = 3m(r)/(4πr³) < 3(1−D)(1−2ε)W.

This criterion applies outside a compact source on the branch continued inward from weak response, or on a regular sourced branch that remains on this inverse. It does not assert that the entire body has such a solution. For illustration ε=0.001 gives D≈0.03737. At mean densities below 2.88 W the scalar contributes at least 0.321 times the tensor force. These are dimensionless consequences of a specified tolerance. Using the criterion in a solar-system test requires a physical W and an overlapping weak-field decoupling patch at that radius.

## A screened branch outside the tested interval

Set V₀=0, k₁=K₀, k₂>0 and all other kⱼ=0. Then P(c)=4K₀c+6k₂c². At any fixed W and positive ε one can choose k₂ sufficiently small to meet the uniform tolerance on the regular root through zero. For example set C=W/(6βM²) and require 0<k₂ C/K₀<min(1/12, ε/6). On [−2C,2C] the polynomial is strictly increasing and covers the required range of 4βV. In that interval the residual in units W is (3/2)(k₂ C/K₀)(c/C)²≤ε. At the midpoint the exact sourced current is J=K₀y+k₂y². Its positive root gives F_scalar/F_tensor=K₀/[3(K₀+k₂y)], which becomes small at large positive y. The associated mean enclosed density exceeds the sufficient low-density range. This is a classical solution in the specified equations. Keeping a finite source, small potentials, an effective-field-theory cutoff, acceptable characteristics and a common patch for the vacuum and local tests imposes separate conditions. In the exterior the squared radial propagation speed relative to the flat light cone is (1+2x)²/(1+2x+3x²)>1 for x=k₂y/K₀>0. The screened solution fails a subluminal-propagation requirement. The algebra alone supplies no measured screened system or viable ultraviolet completion.

**Assessment.** Empirical adequacy remains open. The weak-field result is conditional on an interval of independent vacuum changes, uniform curvature tolerance, boundary branch, source preparation and overlap of scales. Predictively it restricts the local scalar force for a specified source relative to pure tensor gravity. No withheld measurement has been scored. Explanatory superiority is unsupported for this mechanism. Equal-input Einstein gravity with the same Galileon coefficients and matter charge, metric normalization, vacuum and monopole boundary data gives exactly the same relation. Neither construction supplies the restricted material, its charge, its transition volume, or a dynamics connecting successive vacuum solutions. A vacuum filter with more fields or different couplings needs its own comparison.

The [independent referee](../reviews/2026-12-09-transfer/finite-vacuum-and-carrier.md) verified the derivation and its physical domain.
