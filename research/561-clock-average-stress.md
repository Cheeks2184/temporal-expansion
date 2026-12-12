# 561 · The mean dark stress at fixed physical volume

**LV2/P3.** [Registration 5022c2b](../predictions/clock-average-stress.md). Use the exact [170](170-restricted-charge-variance.md) reduction on a connected compact regular clock slice. The charge, label volume and physical volume are held fixed. This is a statement about the material part of the Einstein equations. The average below is over proper volume in the dark rest frame. No spatial smoothing of the field equations is assumed.

## Two different averages

Let brackets denote normalized **label** volume, u=v/⟨v⟩>0, ⟨u⟩=1, h=1+w_hom in (0,1), g=1−h and s=√(g+h u²). Define D=1+h Var u and m=1−1/D. Thus m is the fractional loss of multiplier magnitude. From 170 the local ratios of density and pressure to homogeneous values are s/D and 1/(sD). In units of the positive homogeneous density, the homogeneous pressure is −g. Proper averaging weights by u. The fractional mean density excess E and loss of pressure magnitude P are

    E=⟨u s⟩/D−1,        P=1−⟨u/s⟩/D.

The sign of E does not follow from the multiplier alone. Since ⟨u(g+h u)⟩=D, rationalization gives

    E=(h/D) ⟨(u−1)² g u/(s+g+h u)⟩.

Thus 0≤E≤(1/√h−1)m, strictly between these bounds for nonuniform regular profiles. The factor multiplying the variance is increasing from zero to g/(√h+h) since s−u ds/du=g/s. The difference in the dark contribution to R_nn in units of ρ_hom/(2 M_P²) is E+3gP, where n is the unit normal, M_P⁻²=8πG and c=1.

The ratio E/m is a variance-weighted average. To approach either endpoint, take a small label fraction ε at a fixed u=a≠1 and the rest at (1−εa)/(1−ε). First take ε to zero with εa<1. The compensating component contributes only O(ε²) to the variance. Then take a to zero or infinity. Smooth the two plateaus on a torus with transition fractions going to zero first and renormalize the mean. The [170 initial construction](170-restricted-charge-variance.md) supplies a flat spatial metric with this volume element and compensating ordinary density if the expansion is chosen large enough for each profile. This proves sharpness over the material profiles at fixed h with m allowed to vary. The sequence does not keep the ordinary sources or extrinsic curvature fixed.

## Pressure and focusing

The function u/s is concave with second derivative −3gh u/s⁵. Jensen gives P≥m. For a finite upper bound subtract it from the tangent at one,

    h+g u−u/s = h(u−1)² g (u+1)(u+s+1)/[s(s+1)(u+s)].

Since s≥√g and s≥√h u, the last factor after h(u−1)² is at most (1+√g)/√h. Hence

    m ≤ P ≤ min{1,[1+(1+√g)/√h]m}.

The upper constant need not be optimal. The lower coefficient one is sharp by the rare large-a sequence above since the tangent remainder divided by h(u−1)² tends to zero. The dark contribution to focusing therefore strictly increases at fixed volume for every nonuniform regular profile, even though m can be arbitrarily small. Its sign alone says nothing about the net focusing of a compensated leaf.

For uniformly small |u−1| at fixed h, E/m→g/2 and P/m→1+3g/2 by the continuous remainder factors. Small variance by itself is insufficient for those coefficients, as the rare profiles demonstrate. The leading focusing shift divided by m tends to g(7+9g)/2. No assumption about a long-wavelength expansion enters this algebra.

**Judgments.** Conditional proved-math supporting corollary after [independent challenge](../reviews/2026-12-12-transfer/clock-average-stress.md). Flat ΛCDM has no such fixed-charge stress response. GR with the same constrained material and label measure gives the same inequalities. This sign is not a derivation of the volume law, a measured shift of acceleration or a prediction of the averaged expansion. Spatial curvature, shear, variance of the expansion, lapse weighting and changes in ordinary sources all require their own control. The equal-volume constraint itself also leaves the proper-time trajectory of V undetermined.
