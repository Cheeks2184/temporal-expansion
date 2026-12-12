# 680 · S2 orbital scales and the radial clock tail

**LV2/P3.** [Protocol 7a2a863](../predictions/clock-s2-annulus.md). Use [674](674-clock-trapped-data.md) with the prepared flow continued across a finite annulus covering S2, before the compensating shell, and with the ordinary dust unchanged there. Use the background mass parameter to specify r_s=2GM_BH/c² in the insertion, independently of the small additional mass. This calculation requires no central extrapolation of the flow.

## Evidence manifest

[GRAVITY Collaboration, A&A 657 L12](https://doi.org/10.1051/0004-6361/202142465), [v1](https://arxiv.org/pdf/2112.07478v1), SHA256 541a6bcd46fdcb76a399e166f01742abafa3f3afbb528013a00c7e91d37651e4 for the retrieved arXiv PDF, 2026-12-12. Table B.1 gives .12495 arcsec and .88441 eccentricity and 8277 pc in the four-star fit. Use the Keplerian lengths .12495×8277×(1±.88441) au for the radial interval. The abstract quotes about 3000 solar masses at one sigma within apocenter for plausible profiles. The reference Plummer scale is .3 arcsec. This is a collaboration inference from astrometry and spectroscopy with fitted central mass and orbit. No covariance with the [EHT mass stresses](../data/clock-horizon-scale.md) is used. Only summary numbers transcribed. A [later GRAVITY study](https://www.aanda.org/articles/aa/pdf/2024/12/aa52274-24.pdf#page=6) reports about 1200 for its profile range. It shares observations and does not replace the registered scale.

## Two separate source terms

Use c=1. With x=r_s/(gr), t=(1−g)x(1+x+x²), [673](673-clock-horizon-flow.md) gives c_s²=g/(1+t). The density and pressure in excess of their homogeneous values, divided by ρ∞, are √(1+t)−1 and g(1−1/√(1+t)). Both are positive. On the common launch annulus define

    D=4π∫ r² δρ dr,     B=4π[r³ δp]_(peri)^(apo).

The Hamiltonian constraint makes D the excess change of Misner–Sharp mass in ordinary mass units, without a proper-volume factor. For a radial geodesic instantaneously comoving with the normal, the orbit-space Einstein equation in [675](675-clock-horizon-rate.md) gives d²r/dτ²=−m/r²−4πGr p, where m has length units. Thus B measures the pressure part of the difference of inward accelerations after multiplying each by r²/G. An orbiting star has angular momentum, and its velocity relative to this slicing matters. These two radial terms do not define a fitted central force or an observed precession.

At leading large radius D₀=πρ∞(1−g)r_s(r_apo²−r_peri²)/g and B₀=2gD₀. The [replay](../experiments/clock_s2_annulus.py), python3 -B -m experiments.clock_s2_annulus, uses the exact profile with rationalized differences. At four million solar masses D and B per unit Ω_d are respectively 2.2690 and 3.8804 times 10⁻¹⁸ solar masses. Across all three mass inputs the sum divided by 3000 is at most 2.614×10⁻²¹ for Ω_d≤1. The maximum fractional leading error is below .000110 and the linear versus log radius density quadrature discrepancy is below 5×10⁻¹². The vacuum tail vanishes. Both numerical controls and the .01 scale test pass.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-s2-annulus.md). There is no demonstrated tension at the level of these source scales. A constant mass interior to pericenter is deliberately removed. The fitted profile, distributed ordinary matter, propagation, time evolution and orbital nuisance parameters preclude interpreting this as a likelihood. The local matching scalar ties on this initial stress. No relative predictive or explanatory gain follows.
