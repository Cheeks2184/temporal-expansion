# 673 · A regular clock through the future horizon and its price in flux

**LV2/P3.** [Protocol 273deb9](../predictions/clock-horizon-flow.md). The static aligned ansatz of [421](421-static-winding-in-a-well.md) fails as the lapse vanishes. Infall is a distinct preparation. The stationary transonic solution is known [Chaplygin gas accretion](https://arxiv.org/abs/astro-ph/0505618). Test its regularity in the original clock and the two global integrals of [175](175-compact-scalar-lift.md). This is a prescribed Schwarzschild exterior with test stress. It is not a stationary solution of the coupled cosmology.

## Local infall

Use c=1, signature −+++, areal radius r, f=1−r_s/r and static time t normalized at infinity. Take constant K<0 in K√(1+AX)/b, A,b>0, X=∂φ·∂φ. Let φ=μt+ψ(r), μ>0, x=Aμ²∈(0,1), g=1−x. Write c_s=√(1+AX)>0. The scalar equation and norm give

    r² f ψ'/c_s = μ C,     c_s²=(f−x)/(f−xC²/r⁴).

The numerator vanishes at r_*=r_s/g. For a strictly regular crossing the denominator must vanish there, so |C|=r_*². The future branch needs fψ'→μ at r_s in ingoing coordinates, fixing C positive. With z=r/r_* the removable zero factors out:

    c_s² = g z³/[z³+x(z²+z+1)].

This is strictly between zero and one, reaching g/(1+3x) at r_* and g⁴ at r_s. In ingoing time v=t+∫dr/f the radial derivative at fixed v is μ(C c_s/r²−1)/f, smooth at r_s by the simple zero of f. The clock remains timelike and the scalar stress is regular in this chart. The acoustic covariant metric, up to conformal normalization, is g_ab+A∂_aφ∂_bφ. Its Killing norm is −f+x, its time-radial determinant is −c_s² and the radial inverse component is (f−x)/c_s². Thus r_* is the acoustic horizon. The sound cone lies within the matter cone. The lower sound-speed and acoustic determinant margins vanish as g tends to zero, while −AX≥1−g keeps the clock timelike.

## Winding, charge and physical stationarity

On clock slices the induced radial coefficient is 1/f−f(ψ'/μ)²=(1−c_s²)/x. Hence N=√(A/(1−c_s²)) and N dV=r²dr dΩ/μ exactly. With ρ=−K/(bc_s), p=Kc_s/b the contributions of any finite spherical shell to the two slice integrals are

    dW/dr = 4πr² c_s/(bμ),       dQ/dr = 4πr²(−K)/(bμ c_s).

Both remain finite and positive through the two horizons for fixed g. Relative to flat homogeneous shells in the same radial measure with the same μ,K the winding factor is c_s/√g and the charge factor is its reciprocal. At the metric horizon these become g^(3/2) and g^(−3/2). One may integrate a positive label Jacobian locally. The shell integrals are not separately conserved topological charges of a region with boundaries. Both diverge with volume at infinity. This flow cannot be substituted for an entire compact slice without matching the remaining label map, integrals and boundary conditions.

The inward Killing energy per unit t is

    4πr² Tʳ_t = 4π(−K/b)x r_*² = 4πr_s²(ρ∞+p∞)/g^(3/2)>0.

The last form follows from ρ∞+p∞=(−K/b)x/√g. Conservation requires an outer supply. For a stationary conserved Killing current on a finite exterior with no net outer flux and no other outlet, integration between translated time cuts forbids this net absorption. Nor can an exact regular stationary Einstein Killing horizon with other null-energy-respecting matter carry this flux: vanishing expansion and shear require R_ab χᵃχᵇ=0 there, whereas the scalar gives (−K/b) x/c_s>0 for generator χ=∂_v. A dynamical horizon is a different problem.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-horizon-flow.md). The two local clock densities are regular despite failure of static alignment. The supplied open boundary and neglected metric evolution are essential. This gives no observed black hole growth bound, no compact global solution and no explanatory saving over GR with the same matter. The vacuum limit x→0 at fixed A removes the flux and degenerates this scalar clock normalization.
