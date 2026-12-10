# 376. Which dust abundances admit zero residual vacuum at fixed fluxes?

**LV1/D49.** At a59386e the next test was joint solvability of both global constraints in the mixed ensemble. Start with ordinary conserved dust, no rolling component, in the [flat-slab variational problem](375-york-euler-flux.md). The Einstein comparator has the same material and endpoint prescription. This control tests what the sequestering sector itself can explain before inserting a clock. Take σ affine and σ̂(θ)=s₀ exp(bθ), s₀,b>0 fixed, real fluxes, θ a dimensionless constant on shell, and fix Iᵢ,I_f, T=σ′c/μ⁴>0, and ĉ. The exponential is a specified regular nonlinear coupling and is not selected by the curvature test. [Primary sequestering construction](https://arxiv.org/abs/1903.02829)

Let d=I_f−Iᵢ>0, x=Hᵢ⁻²>0 and C=3M². On a zero-residual expanding dust history V=D H⁻²/C, with D>0 the fixed energy of dust in the torus. The final inverse squared rate is x+d and θ=M²(Iᵢ−x)/8. The four-volume constraint and integrated local Euler equation become

    D(x)=9 C T / {2[(x+d)³ᐟ²−x³ᐟ²]},
    σ̂′(θ) ĉ = (8D/C)[1/√x−1/√(x+d)].

Thus a zero-residual solution requires a positive ĉ; signs here refer to increasing ordinary proper time. Conversely a positive root x determines θ, D, both volumes and the full intervening dust history. The form strengths then integrate to the prescribed differences; the bare Λ offsets the chosen spectator density. This sufficiency is for freely chosen dust preparation at that D, a slab with unfixed elapsed proper time and no independent matter phase or age boundary constraint.

Rationalizing the second equation after substituting D(x) gives a one-variable curve

    ĉ(x) = [36T/(b s₀)] exp[b M²(x−Iᵢ)/8]
           / {u(x)[2x+d+u(x)]},       u(x)=√[x(x+d)].

The denominator is positive. Its logarithmic derivative strictly decreases from infinity to zero. Indeed ln u=(ln x+ln(x+d))/2 is strictly concave, and 2x+d+u is positive and concave since u″=−d²/(4u³)<0; composing with the increasing concave logarithm preserves concavity. At large x the denominator grows as 3x². Consequently ln ĉ is strictly convex, with derivative negative near zero and positive at infinity. The required flux diverges at both ends, giving a unique interior minimum ĉ_min. There are no zero-residual histories for ĉ<ĉ_min, one for equality and two for ĉ>ĉ_min. Distinct roots give distinct D because D(x) decreases strictly. The limiting x=0 is singular and excluded. Therefore the compatible dust preparations at fixed data cannot fill an open interval, although isolated preparations can realize exact cancellation. These are counts of homogeneous zero-residual solutions only; other residual signs and dynamical stability have not been classified.

**Judgments.** Changing a common constant spectator density still has the affine-shift correspondence of note 375. That statement coexists with a flux threshold and a finite set of material abundances for *zero* residual. The constants, exponential function, fluxes, mixed geometry data, expanding branch and dust preparation determine this comparison. Ordinary gravity with the same sequestering sector reproduces it. No physical selection of the nonlinear function, rolling clock, universal vacuum value or likelihood advantage has followed. Reopen with the rolling source included at fixed material normalization and independently specified abundances; determine whether a stationary point of the dust flux curve persists or changes the allowed branch count.

For independently prescribed D there is at most one of the zero-residual roots at that D. The [referee](../reviews/2026-12-09-transfer/rolling-flux-and-clock-spectrum.md) also continues the stationary equations in residual density near the dust threshold, at fixed mixed data and both fluxes. The proposed small rolling-charge derivative still requires independent replay.
