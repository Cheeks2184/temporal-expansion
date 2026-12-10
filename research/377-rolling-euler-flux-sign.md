# When can rolling matter reverse the Euler flux of a finite slab?

**LV1/D49.** The [registered boundary test](../ROADMAP.md) at bfc06ee asks whether the positive flux required by the [ordinary-dust control](376-dust-euler-flux.md) survives adding the restricted source. Use the same increasing proper time, positive gravitational coefficient C=3M², affine vacuum coupling, regular positive Euler coupling derivative, and mixed endpoint action as in [note 375](375-york-euler-flux.md). The homogeneous spatial torus has no spatial boundary. No parameter has been fitted. The [primary sequestering action](https://arxiv.org/abs/1903.02829v1) supplies the integrated Euler equation.

### The sign test

With zero residual vacuum, independently conserved dust of cell energy D>0 and positive rolling charge K and volume scale U, put

    y=V/√(V²+U²),     x=H⁻²=CV/(D+Ky),     F=VH³=V x⁻³ᐟ².

As V increases from zero to infinity, x increases strictly from zero to infinity since dx/dV=C(D+Ky³)/(D+Ky)². The Euler holonomy difference ĉ satisfies σ̂′(θ)ĉ=8(Fᵢ−F_f). Direct differentiation using V dy/dV=y(1−y²) gives

    d ln F/d ln V = [K(2y−3y³)−D]/[2(D+Ky)].

The polynomial has its unique positive maximum 4√2/9 at y=√2/3 on (0,1). For D/K≥4√2/9, F strictly decreases across every nonzero interval, including equality where its derivative vanishes at one point. Every finite expanding zero-residual slab then requires ĉ>0. For D/K below the threshold there are two simple turning points, a minimum followed by a maximum. A slab contained between them requires ĉ<0. One extending from the minimum to the first subsequent return to that same value has ĉ=0. That return exists since F tends to zero at large V. In proper time dF/dτ=3VH²(ä/a). The two turning points therefore bound the accelerating portion of this zero-residual solution. Across a slab that contains both signs of acceleration, the endpoint difference decides the integrated flux.

### Finite separation of the boundary values

The endpoint datum I=H⁻²+8θ/M² fixes d=I_f−Iᵢ=x_f−xᵢ>0. In the two-turning-point case let s run strictly between the local minimum and maximum of F. There are three ordered inverse images a(s)<b(s)<c(s) in the x coordinate because F decreases from infinity at the origin and tends to zero at infinity. Extend a,b,c continuously to the closed level interval by their one-sided limits. Define

    d_max = max_s [c(s)−a(s)].

The maximum exists, is finite and positive. For any interior s, F(u)<s on (a,b) and F(v)>s on (b,c). The possible differences v−u fill (0,c−a). Conversely whenever F(x+d)>F(x), any intermediate level lies between the two extrema and forces x and x+d into these respective intervals. Thus a negative Euler flux is attainable at precisely the separations 0<d<d_max, allowing the other boundary inputs to be assigned to the solution. For any such d, fixed d and sufficiently early x give positive flux since F(x) diverges at the origin. Continuity between the positive and negative cases gives a zero. At d=d_max the two outer preimages of a maximizing level give a zero directly, including a repeated root at an endpoint of the level interval. For larger d equal values are impossible: any equal-level pair must be in the closed three-root range and is separated by at most c−a. Positive flux can occur for every d.

For each constructed interval choose any allowed constant θ, prescribe Iᵢ=xᵢ+8θ/M² and I_f=Iᵢ+d, and assign the four-volume T=(1/3)∫√x V′(x)dx between those endpoints. This is positive and finite. Select the original holonomies with σ′c/μ⁴=T and σ̂′ĉ=8(Fᵢ−F_f). The local form strengths then reproduce both differences. Dust and rolling matter use stationary matter endpoint conditions admitting their conserved charges. The resulting histories meet the mixed variational conditions. At independently *prescribed* T, Iᵢ and fluxes these assignments become compatibility tests. In particular selecting ĉ=0 supplies neither T nor a charge. Quantized fluxes, a closed Euclidean manifold or fixed endpoint matter phases would require new checks.

**Judgments.** The sign obstruction for ordinary dust extends to a sharp range of charge ratios. At smaller dust fractions the rolling source permits exact cancellation of the integrated Euler density on a finite slab. All parameters of the source, gravitational normalization, endpoint action, holonomies and state were supplied. Einstein gravity with identical matter and sequestering inputs gives the same sign classification. No independent vacuum selection, empirical adequacy test or gain in predictive accuracy follows. The observed cosmology and the residual at independently calibrated fluxes remain open.
