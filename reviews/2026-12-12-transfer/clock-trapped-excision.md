# Independent review of 677 at 0b493c96e178849cdea480ec5edbbc71c99f14c6

GPT-6.3 Astra, high effort. **LV2/P3 · Accept as a conditional proved-math supporting corollary.** I checked [677](../../research/677-clock-trapped-excision.md) against the [registration at 146b96c](../../predictions/clock-trapped-excision.md). The proposed exterior data are insufficient even for the necessary initial rate of a curvature scalar. The serious possible cancellations were the constraints, the two fixed integrals and the radial divergence in the expansion. None removes the difference.

## Smooth constraint data

In [674](../../research/674-clock-trapped-data.md)'s conventions the radial momentum constraint is proportional to (U/R)′−(U′−U/R)/R, identically zero. Adding the extrinsic contribution 2(RU²)′/R² to the intrinsic scalar 2[R(1−Γ²)]′/R² gives 4m′/R². Thus changing the sign of U on an isolated bump preserves both constraints and the complete spatial metric. The normal dust density is the background plus M²(χ′r_s B+χ B_y)/R². The B_y term is nonnegative. The negative part on the fixed cutoff shell is uniformly O(r_s), smaller than the positive background for sufficiently small r_s. Integrating against the common metric proves equality of proper dust masses between the two preparations.

Near the center U=0 and Γ²=1−H²R² give smooth Cartesian data. Use disjoint smooth collars for the sign bump and the approach to −3. On the mass rise and plateau through y=2, Γ²≥10−4−4(Hr_s)². Taper back to HR on a fixed scaled interval beyond 2, where 1−1/y≥1/2. With U=HR thereafter the background terms cancel exactly until the separate volume correction. All joins can be flat at their endpoints. At y=3/4, 2m/R>1 and U<0 imply U±Γ<0. The zero near 1 is simple by differentiating 1−1/y−(Hr_s)²y². The bump need only lie inside the enclosing trapped sphere. Its own support is untrapped.

## Volume, charges and the missing datum

The bounded scaled core contributes O(r_s³) to the volume defect. On the remaining fixed ball the defect tends to zero by bounded convergence. In the fresh background annulus a nonnegative nonzero bump h in U has volume derivative −4πH∫R³h dR. Local inversion there restores V exactly for small defects. The correction is identical for both signs because Γ is even on the inner bump. No derivative at r_s=0 is needed. Uniform s then gives W=sV and Q=−K(s+A/(b²s))V. The fixed-volume equality case in 674 is satisfied. In background label units one can even choose the radial label radius L by L³=3∫₀ᴿ r²/Γ(r) dr. This is regular at zero and L=R throughout the outer homogeneous collar by volume compensation. The same degree-one map extends by identity.

I checked the sign independently at finite amplitude. Put u=αf, D=1−H²R²>0 and x=u/√D on the bump. Then (arsinh x)′=u′/Γ+H²Ru/(DΓ). Integrating the u′ term by parts with vanishing endpoints gives

    Δ∫θ dV / (8π)
      = ∫ [2R (x/√(1+x²) − arsinh x) − H²R³u/(DΓ)] dR < 0.

Indeed arsinh x−x/√(1+x²) vanishes at zero and has derivative x²/(1+x²)^(3/2). This also recovers the stated linear term at fixed r_s. All common collars cancel. The volume itself agrees while its clock derivative differs by N Δ∫θ dV.

## Proper-time test and limitations

With k=∂φ ln|K|, energy conservation gives N nN=(N²−A)(Nk/A+θ). Differentiating W on the closed leaf gives 0=V N² k/A+2N∫θ dV after division by s. Differentiating Q independently gives the same equation multiplied by (N²−A)/N² after division by Nρ_d. Thus conservation imposes no second rate condition. In the shared exterior, n ln|p_d|=2k/N+Aθ/N². Both density derivatives agree by continuity since dust and clock normals coincide on the leaf and their exterior expansions agree. The trace equation M² ℛ=ρ_b+ρ_d−3p_d gives Δ(nℛ)=−6p_d Δk/(M²N)>0 along the initially comoving dust. A common prescribed K(φ) in the local scalar theory forces Δk=0. It need not lift both solutions to the compact sector.

Read “exterior data” as the initial geometric and matter data specified in the registration. In particular [175](../../research/175-compact-scalar-lift.md)'s label map agrees on the leaf. Its time-dependent Jacobian, the lapse derivative and the multiplier derivative are not additional matched data. A collar flux computed only from the matched inputs cannot distinguish the pair. Supplying the missing expansion integral suffices for this rate, with its subsequent evolution still open. Distinct full preparations establish neither nonuniqueness from complete data nor a signal after a common past. Smooth developments are assumed for the derivative interpretation. No event horizon, singular continuation, uniform curvature cutoff or realistic formation history is established.

## Prior art, relevance and judgments

[Helou, Musco and Miller, Eqs. 11–12](https://arxiv.org/pdf/1601.05109v6) give the spherical expansions. [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) discuss initial data in the scalar reconstruction and [Nesterov](https://arxiv.org/abs/2505.13548v1) treats spatial nonlocality. [Jacobson and Pulakkat](https://arxiv.org/abs/2508.03106v1) study loss of predictability after shell collapse in a different theory with an elliptic lapse. That stronger conclusion cannot be imported here. I found no identical fixed-stress trapped pair in these sources. The specific advance over [178](../../research/178-compact-pressure-response.md) is to isolate the missing interior extrinsic curvature at fixed matter and intrinsic geometry. Worth recording for P3. The global response itself was already known.

- **Empirical viability remains open** against flat ΛCDM. There is no measurement or calibrated collapse population here.
- **Predictive superiority is unsupported.** The local prescribed scalar and compact law differ on this initial-data test. No withheld observation selects either or favors the candidate over ΛCDM.
- **Explanatory superiority is unsupported for this result.** Both scalar comparisons share Einstein gravity, minimally coupled dust, the rolling pressure law and launch data. The compact theory supplies the winding constraint and full interior geometry to determine a rate that the local comparator supplies through its coefficient function. GR with that same global prescription recovers the rate. No independent scale or vacuum input of ΛCDM is derived.
