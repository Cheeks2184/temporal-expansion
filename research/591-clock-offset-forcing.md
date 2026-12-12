# 591 · A forced scalar excursion bound uniform in wavelength

**LV2/P1.** [Protocol f66ff86](../predictions/clock-offset-forcing.md). Use [589](589-clock-local-offset.md) and [590](590-clock-offset-interactions.md). For prior tachyon perturbation equations see [this longitudinal-gauge treatment](https://arxiv.org/abs/1907.13309). Here allow unequal metric potentials as prescribed inputs and retain a possible tachyonic growth term.

## First-order equations

Write ds²=−(1+2Ψ)dτ²+a²(1−2Φ)dx² and prime for d/d ln a. Put v=dY/dτ in the background, λ=−V_Y/V=6√h H_b(t), G=1−v², K=k/(aH), ε_H=−H′/H. Use Z=δY and U=(dZ/dτ−vΨ)/H. Linearizing the square-root equation gives

    Z′ = U+vΨ/H,
    U′ = −D U+(M−G K²) Z+G λ Ψ/H²+3G v Φ′/H,
    D = 3G+2v(λ/H−3v)−ε_H,     M=G λ_Y/H².

Indeed the local normal derivative of v equals G times λ minus G times the normal expansion times v, plus G times the spatial Laplacian of the field to first order. This follows by resolving the equation (g^μν−∂^μY ∂^νY/G)∇_μ∇_νY=−λ along the slice normal and tangent directions. Products of spatial gradients vanish to linear order. The expansion perturbation is −3H(Φ′+Ψ), and proper differentiation supplies v′Ψ/H in U′. Combining the lapse terms using v′=G(λ/H−3v) yields the displayed source. No division by v is needed.

## Background ordering

Let l=max(d,a), x=a/l, S=√r l⁵/Hᵣ. In fact l≤t≤1.44l. Below d use 589. Above d the log offsets y,w of 580 begin nonnegative. At y=0 with w≥0, A_w>0. At w=0 with y≥0, B_y>0. Both follow from [580](580-clock-local-basin.md) on its enlarged early box b≤.36 since h and 1−G are tiny throughout the box and E≤2 there. Thus the nonnegative quadrant is invariant by local Lipschitz continuity.

The momentum bounds in 589 below d and P≤exp(.9)P_b thereafter give v/H≤2.5 S x⁴. Likewise λ/H²≤9 S x⁴. Since λ_Y=6(3g−E)H_b(t)², with E=−d ln H_b/d ln t between 1.99 and 2 by the dust and radiation ratios, we have 0≤M≤6.2 x⁴. Here H_b(t)t²/Hᵣ≤1.004. The physical ε_H is also between 1.99 and 2 by conservation of all three sources. Thus D>0 and G K² increases, since (ln G)′=−2v(λ/H−3v) is negligible (v²<10⁻³⁴ and λ/H≤9√r l³).

## Energy with increasing denominator

Set μ=max(.01,6.2 x⁴), W²=G K²+μ, N²=|Z|²+|U|²/W². The positive derivative of W can be discarded in an upper bound. The mixed coefficient in (N²)′/2 is (μ+M)/W² times Re(Z*U). Hence

    N′ ≤ √μ N + ε S x⁴ (2.5+16.5/W).

This remains valid in the upper derivative sense at zero. At launch N≤√2 ε S. Through d the integrated exponent is bounded by .1 ln(200)+√6.2/2<1.78. As W≥√6.2 x², the source integral in units ε S is at most 2.5/4+16.5/(2√6.2). Therefore N<33 ε S. After d the logarithmic derivative of S is 5. The normalized N/(ε S) has upper derivative at most (√6.2−5) times itself plus 2.5+16.5/√6.2, preserving the same bound.

The [canonical disk](590-clock-offset-interactions.md) now gives |δq|/L_t≤33 ε/.198<.00167 at ε=10⁻⁵, passing .01. The proof uses a finite start and controls field excursion. High k permits large velocity and gradient even for small displacement.

**Judgments.** Conditional mathematical draft pending review. This single-mode forced response is compatible with the specified local field margin. Neither a stochastic sum, a measured primordial prior, a bound on metric feedback nor the domain of the derivative expansion follows. The local GR scalar with the same supplied function gives identical equations. No empirical preference, prediction beyond those inputs or explanatory saving follows.
