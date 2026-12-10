# Can a second dynamical metric supply the restricted rolling source?

**LV1/D46–D49.** The [registered test](../ROADMAP.md) at 11b65b0 starts from the Hassan–Rosen spin-2 potential. Restricting its interactions to retain the bimetric constraint gives a physical reason to try this theory before choosing an expansion history. Compare with the dust plus rolling source read by ordinary metric clocks. Demand equality of the Hubble rate on an open interval of proper volume, even for a single choice of the target charge and scale. Use only the flat, homogeneous, isotropic, simultaneously diagonal, regular positive-lapse and principal-square-root sector. [Ghost-free bimetric action](https://arxiv.org/abs/1109.3515) · [Homogeneous constraints](https://arxiv.org/abs/1111.1655) · [Ratio-variable formulation](https://arxiv.org/abs/1701.00710)

### Two lapse equations

Use a unit coordinate torus, with physical scale factors a,b and lapses N,X for the metrics g,f. The proper volume and dust-clock expansion rate are V=a³ and H=ȧ/(Na). Put y=b/a>0, H_f=ḃ/(Xb), and α=M_f/M_g for finite positive reduced Planck masses. The elementary symmetric polynomials of √(g⁻¹f) are evaluated on eigenvalues (X/N,y,y,y). With a mass normalization m² and five constant real coefficients β₀,…,β₄ the homogeneous action per coordinate cell after subtracting the Einstein endpoint derivatives is

    L = −3 M_g² aȧ²/N − 3 M_f² bḃ²/X − ND_b
        − m² M_g² a³ [N B(y)+X W(y)],
    B=β₀+3β₁y+3β₂y²+β₃y³,    W=β₁+3β₂y+3β₃y²+β₄y³.

Here D_b>0 is the conserved ordinary dust energy in the comparison theory. A constant g-metric spectator vacuum can be grouped with β₀. The lapse equations give 3H²=D_b/(M_g²V)+m²B and 3H_f²=m² W/(α² y³). The Bianchi condition with separately conserved dust is (β₁+2β₂y+β₃y²)(ḃ−Xȧ/N)=0. Both the volume and X/N are invariant under common time reparametrization. Ordinary matter measures g, so interpreting X/N as a second clock would require a physical f-sector probe.

### An identity on one interval already suffices

On the dynamical branch H_f=H/y. Set z=1/V and E=3H². Eliminating H between the two equations gives

    E(y)=m²W(y)/(α²y),        z(y)=(M_g²/D_b)[E(y)−m²B(y)].

Each expression is a finite real Laurent polynomial in y. On an expanding interval z varies, hence the continuous ratio y assumes an interval of values. Grant even an independent target dust normalization A, a constant offset L₀ and an arbitrary positive rolling normalization J. For transition volume U>0 the necessary equality would be

    P(y)=E(y)−A z(y)−L₀ = J z(y)/√(1+U² z(y)²).

In these units E and L₀ have dimensions of inverse time squared, A and J have dimensions of volume per time squared. Squaring gives the Laurent-polynomial identity P²(1+U²z²)=J²z². Multiplication by a sufficiently high power of y and the polynomial identity theorem extend this equality to every real y>0. No continuation of the cosmological solution is assumed. The identity forces |P|≤J/U for every positive y. A Laurent polynomial bounded both as y→0⁺ and y→∞ is constant. On the physical interval z>0 varies and the derivative of Jz/√(1+U²z²) is strictly positive. This contradicts constancy. The argument works even if individual β terms cancel and the apparent degree of the homogeneous constraint drops.

On an algebraic branch a nonzero quadratic β₁+2β₂y+β₃y² restricts continuous y to one fixed root. Then E is affine in z. If the quadratic vanishes identically, both metrics have only separate vacuum terms and the g equation is again affine. In either case the required rolling term has strictly negative second derivative −3JU²z/(1+U²z²)⁵ᐟ² for positive z. The decoupled m²=0 case has the same obstruction. Branch switching does not repair equality: whenever the quadratic is nonzero at a point, the dynamical test applies in a neighborhood. If it vanishes throughout the interval, the algebraic test applies there. Setting J=0 or U=0 removes the nonlinear target and recovers the ordinary affine control.

**Accounting and judgments.** Both sides use common homogeneous geometry, dust conservation, a gravitational calibration and ordinary proper time. Bimetric gravity adds a second Einstein kinetic term, its scale, a spin-2 interaction with constant coefficients (one overall normalization can be absorbed), diagonal diffeomorphism invariance and a choice of regular branch. The generic interacting theory propagates a massless and a massive spin-2 field. The restricted theory instead supplies its winding or volume constraint, charge, transition volume and matter coupling. Giving the Einstein comparator the identical two-metric action and data reproduces the obstruction. On the specified dust domain this mechanism fails even to reproduce the exact homogeneous history; there is no need to posit a physical clock reading X/N to decide it. No likelihood, perturbative exclusion, local-gravity limit, or bound on approximate agreement follows. The test leaves open matter independently coupled to f, a different metric branch outside the common FLRW ansatz, or a genuinely different interaction principle. Such extensions require their own degree-of-freedom, calibration and vacuum-response accounting.

[Note 257](257-bimetric-interaction-history.md) and its independent review already cover the expansion test, including the dust control with two populated sectors. The shorter proof here counts as a rederivation. [Independent review](../reviews/2026-12-09-transfer/bimetric-clocks-and-publication.md)
