# Can a horizon supply the length scale of the restricted cosmology?

**LV1/D47–D49.** A gravitational bound on the energy inside a region motivates tying the dark density to an infrared length. Saturating the bound and selecting the future horizon are additional assumptions. Test the homogeneous action of Li and Miao, which evolves that length and includes the stress of its constraint. Fix its dimensionless coupling and ordinary gravitational strength. Allow arbitrary initial values of the length and its conjugate multiplier, even separately for each radiation abundance. A match on an open interval would advance the source question. No measured distances or fitted model parameters enter. [Cohen, Kaplan and Nelson](https://arxiv.org/abs/hep-th/9803132) · [Li's horizon prescription](https://arxiv.org/abs/hep-th/0403127v4) · [Li and Miao, equations 2.2–2.4](https://arxiv.org/pdf/1210.0966v3)

### What the stress measures

Use flat FLRW, dimensionless scale factor a, reduced Planck mass M, and light speed and ℏ equal to one. In a fixed comoving coordinate volume the dark action density in coordinate time is

    S_d = −(M²/2) ∫ dt [2c N a/L² + λ(dL/dt + N/a)].

Here c>0 is a dimensionless coupling, L is a comoving length, λ has units of inverse length squared, and N converts coordinate time to matter proper time. Vary N and a before fixing the time coordinate. With a dot for a proper-time derivative the two auxiliary equations and stress are

    L̇ = −1/a,       λ̇ = −4ca/L³,
    U = cM²/(aL)²,  B = M²λ/(2a⁴),
    ρ_d = U+B,      3p_d = −U+B.

The independent radiation-like integration mode in λ cancels from the trace. The full dark stress at one volume thus determines the positive physical length ℓ=aL through T=ρ_d−3p_d=2U. No assumption about L at future infinity is needed. The positive length obeys ℓ̇=Hℓ−1. If the rolling target has trace T(a)>0, any exact match requires

    H ℓ [1 + T′/(2T)] = 1,       ℓ = √(2cM²/T),

where a prime denotes d/d ln a. Ordinary radiation changes H at fixed a and fixed target T. Two positive, distinct H values cannot both satisfy the identity. Choosing λ or the future endpoint separately cannot change the trace of the required stress.

### A single-history test at finite volume

In fact a single flat target history with conserved dust and radiation cannot match exactly on any open interval. Put x=Aa⁶/(Aa⁶+b²), ρ=C/√(Aa⁶+b²), with A,b,C>0. Then T=(4−3x)ρ, x′=6x(1−x) and ρ′=−3xρ. The factor multiplying Hℓ is

    D(x) = 1 − 3x/2 − 9x(1−x)/(4−3x).

It tends to one at x=0 and is −1 at x=2/3. At an intermediate finite volume D vanishes while ℓ and H stay finite. To exclude even a shorter open interval use the real analytic function 2cM² H² D²−T on a>0, with 3M²H²=m₀/a³+r₀/a⁴+ρ and nonnegative constant abundances. Equality on the interval would make that function vanish identically, including at the zero of D where its value is −T<0. Only explicit target functions are analytically continued in this argument. It requires no extension of an actual solution of the horizon action beyond the interval. An approximate match at finitely many epochs is outside the result. A check of the sign and normalization is the matter-free de Sitter solution of the horizon action at c=6, where ℓ=1/H, T=12M²H² and D=1.

**Physical inputs and verdict.** Both sides receive the matter metric, ordinary Einstein gravity, ordinary matter and its measured proper time. The proposed sector adds a length and a conjugate variable (one homogeneous canonical pair), the dimensionless saturation coefficient, and initial or boundary data consistent with the gravitational constraint. Time reparameterization invariance leaves the proper-time equation above invariant. The original action specifies homogeneous dynamics. Establishing perturbative stability or assigning a physical clock readout would require additional physics. An ordinary metric vacuum term is allowed and changes the stress at fixed state. Neither a prescription for its removal, a rate measured by an ordinary clock, nor the transition and density scales follow here. GR with the same horizon action and data obtains the same test. Relative to ΛCDM no measured viability or predictive superiority is assessed; explanatory superiority for the exact rolling source from this action is unsupported, subject to independent review. Reopening requires an independently motivated change to the trace–length relation or the proper-time propagation of the length, with its complete stress specified.

The [independent referee](../reviews/2026-12-09-transfer/horizon-trace-and-publication.md) obtains the stationary point at x=(6−2√3)/9, checks the negative-L branch and the common-vacuum trade, and exhibits exact matching at one epoch. Li and Miao already isolate the trace in their equation 2.6. The new application is its incompatibility with the restricted stress profile.
