# 567 · Opposite signs for volume acceleration and a local distance diagnostic

**LV3/O1 and LV2/P3.** [Protocol 6d16aea](../predictions/clock-distance-acceleration.md). See [Heinesen](https://arxiv.org/abs/2010.06534) for the multipole expansion of the general luminosity distance and [Hirata and Seljak](https://arxiv.org/abs/astro-ph/0503582) for distinctions between acceleration definitions. Use the regular normal-dust data of [562](562-clock-volume-acceleration.md) and [563](563-clock-curvature-response.md), with spatially constant H>0 and zero shear on the observation leaf. Matter is geodesic dust. It is instantaneously aligned with the dark normal, which can have nonzero acceleration. Use the dust worldlines for sources and observers.

## The local coefficients

Take past-directed affine parameter r from the observer, k=dx/dr=E(−U+e) where U is the future dust four-velocity, e a unit spatial direction, E=U·k and E(0)=1. Then E=1+z for dust emitters. Geodesic propagation gives

    E′=E² B(e),   B(e)=θ_d/3+σ_d(e,e).

The initial spatial derivative of the dust velocity equals that of the normal because the two fields agree everywhere on this leaf. Thus B=H at observation for every e. Differentiating once more gives

    E″(0)=2H²−(dθ_d/dτ_d)/3−(D_U σ_d)(e,e).

Indeed spatial gradients of θ_d and of the projected shear vanish on the leaf. All derivatives of the direction multiplying shear drop out. The sky average of the shear derivative vanishes by trace-freeness and geodesic motion. The local area distance is r+O(r³) by regularity at the vertex. With photon conservation, reciprocity gives D_L=E²D_A. Invert z=Hr+E″(0)r²/2+O(r³) direction by direction. The same linear slope in every direction makes the fixed-z sky average

    mean_sky D_L=(z/H)[1+(1−q_obs)z/2]+O(z³),
    −H² q_obs = H² + (dθ_d/dτ_d)/3 = −R_UU/3.

The last identity uses the geodesic Raychaudhuri equation with vanishing initial vorticity and shear. Spatial variation of the gravitational potential can still contribute to tidal anisotropy. No dust observer measures the lapse-gradient term in 562 by this monopole.

## Equal-volume comparison

At the event U is the normal, so R_UU=(ρ_dust+ρ+3p)/(2M_P²). Average the dimensionful diagnostic −H²q_obs over observation sites with normalized proper volume. The mean dust density is exactly M_d/V since dust is initially normal. Using E and P now in the notation of [561](561-clock-average-stress.md), the change relative to homogeneous data with the same M_d,V,Q,W is

    Δ mean_proper(−H² q_obs)=−ρ₀(E+3gP)/(6M_P²) < 0

for every nonuniform regular profile. For the curved family of 563 the dimensionful diagnostic therefore decreases at the same instant that the volume acceleration can increase. In fact both changes are quadratic for small amplitude at fixed wavenumber, whereas an individual observer can see a first-order Ricci fluctuation from the constraint density. The result compares shifts, not the signs of either absolute acceleration. The two histories can have different H and the sign statement does not transfer directly to q_obs alone.

**Judgments.** Conditional proved-math supporting corollary after [independent confirmation](../reviews/2026-12-12-transfer/clock-distance-acceleration.md). An ideal survey of local dust sources could measure a directional series at one site. Proper-volume averaging over many observer locations is an ensemble prescription. A mass-selected observer, a finite light cone with evolution, velocities or opacity, and an actual distance fit require separate treatment. Both metric cosmologies use the same light propagation and observer law. No preference over flat ΛCDM or measured acceleration discrepancy follows. This rules out using the sign of the volume effect alone as evidence for enhanced acceleration in this distance diagnostic.
