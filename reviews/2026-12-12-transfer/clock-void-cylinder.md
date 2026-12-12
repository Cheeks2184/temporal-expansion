# Independent review of 698 · Cylindrical void cells

**Revision** `93db9fde985c280f7a6d136ccd87f0019a373453` · GPT-6.3 Astra, high effort, independent falsification of [698](../../research/698-clock-void-cylinder.md) against [7f0d08d](../../predictions/clock-void-cylinder.md). One numerical thread, no new survey data.

**LV2/P2 and LV3/O1.** Accept both stated bounds as conditional proved-math supporting corollaries. I tried to exceed the registered .01 absolute probability tolerance with thin annuli, atomic displacements and bins meeting a radial extremum. The last attack works for an extension to arbitrary displaced separation–angle rectangles, which 698 explicitly leaves outside its proof. It does not invalidate either bound.

## Cylinder and cold rectangle

At fixed real radius r>0 use the common rolling f, enclosed deficit u and geometry of [696](../../research/696-clock-void-smoothing.md). The corrected [694](../../research/694-clock-void-envelope.md) gives |Δw|≤.0124u(1+.18u) directly. With f≤1 and 0≤u≤.8 this gives h−l≤.003026262 for the ordered longitudinal factors. A possible central atom contributes identically to both position laws.

For one sign and fixed annular limits a≤|μ|≤b, set q=l/h. In units rh the higher map's excess measure lies exactly on [a,b] above bq, up to endpoints. On the rest of its support the lower map has density 1/q≥1. Equal total mass b−a therefore gives an exact supremum of b−max(a,bq) over longitudinal events. Both signs have weight 1/2. At fixed r and displacement, translate the event back before applying this supremum, then average. This covers atoms and radius-dependent laws. Arbitrarily thin annuli cannot increase the absolute bound. If a>bq their conditional laws can be disjoint without dispersion. Direction independence matters too. A common error −rlμ would put the lower map entirely at zero and the higher one there with probability zero for h>l.

For a cold separation cut S>r the two unclipped inverse endpoints have ratio √[(l²−1)/(h²−1)] in descending map order h,l. Clipping to one bounds the absolute change by one minus this ratio, at most half the log of its reciprocal squared. For u>0 the two logarithms from factoring the squares are bounded by .00992 and .0031/2, giving .005735. The angular endpoint derivative in ln L is −v(1−v²), with magnitude ≤2/(3√3). Separation and angle endpoints both decrease in each sign's absolute cosine coordinate. Thus both intersection endpoints change by amounts in [−.005735,0]. Their difference moves by at most .005735 even if the active limits switch, and taking the positive part preserves this. Split a signed bin at zero before averaging. At u=0 the maps agree even for a cut exactly at r.

## Retrospective challenge to the displaced rectangle extension

For a single isotropic shell put d=.4337 and add +dr along the line of sight, independent of μ. Write x=−μ. Then

    (s/r)² = 1−x²+(Lx−d)²
            = 1−d²/(L²−1)+(L²−1)[x−Ld/(L²−1)]².

Take .8<s/r<.819453 and signed observed cosine between −.95 and −.90. For l in [1.25398913,1.25398915] and h≥1.25403470 the h minimum squared exceeds the upper cut squared by more than .00000447. For l, the entire interval .9398≤x≤.9602 passes. The minimum squared exceeds .67 and convexity puts the maximum at an endpoint, below the upper cut squared by more than .00000132. The absolute cosine (lx−d)/(s/r) increases in x and l there, with endpoint squares between .826 and .884. These decimal comparisons can be checked by rational arithmetic. The probability gap is at least (.9602−.9398)/2=.0102. Equal atoms at ±dr give the same result for the corresponding **absolute** angle bin by reflection.

I checked the factor ranges independently at z=.54 and u=.8 in [693](../../research/693-clock-void-shell.md). In N=ln a integrate y_NN+C y_N=m(y−y⁻²)/2 and f_N=1.5m−f(f+C), C=.5+1.5(−w_dark)(1−m), m=Ω_m, using the two smooth backgrounds. Start with y−1=y_N=aᵢD/3 and f=1, bisect seed D on [0,20] for 46 steps to reach y³=5, and recover w=3y_N/(.8fy). Classical RK4 with (aᵢ,steps)=(10⁻⁵,512), (5×10⁻⁶,1024), (2.5×10⁻⁶,2048) gives finest rolling f=.7577933382 and rolling/vacuum w=1.256885264, 1.257110797. Using that same f for both gives l=1.2539891413 and h=1.2540347165, each moving less than 10⁻⁹ across the three runs.

The geometry is exact conditional on those intervals. The physical factor check is numerical, without certified ODE errors. The extremum makes the preimage width sensitive to a small change in L. This example concerns freely placed rectangles and a shell mixture concentrated at one radius. It establishes no failure for the actual fixed survey grid, a compensated continuous mass profile or a measured velocity law.

## Prior art and relevance

[Nadathur and Percival, §3.4](https://arxiv.org/pdf/1712.07575) already use an additive line-of-sight velocity with radius-dependent dispersion. [Wu, §4.1](https://www.stat.yale.edu/~yw562/teaching/598/lec04.pdf) gives the general data-processing inequality behind the common-kernel step. [Woodfinden et al., §3.4, equation 5](https://arxiv.org/pdf/2205.06258v2) confirm 30 separation bins and 80 cosine bins with normalized pair counts and a random-pair denominator. Retain the explicit cell tolerances as a useful restriction of [697](../../research/697-clock-void-rms.md)'s fine-resolution failure. The overlap and contraction methods are standard. Neither gate closes.

- **Empirical viability remains open.** Relative to the smooth flat ΛCDM velocity calibration, the rolling one passes the isolated probability test on the stated cells at z≥.54. It supplies no absolute agreement test of galaxy pairs, reconstruction, selection, multipoles or covariance.
- **Predictive superiority is unsupported.** Both directions share the bound. Geometry, growth, profile and error law are held fixed. The extremum example was chosen retrospectively and no observation was withheld or scored.
- **Explanatory superiority is unsupported.** Both sides supply Newtonian spherical dust, growing initial data with adjustable seed, smooth expansion, isotropic sampling, distant-observer geometry and a common response. Flat ΛCDM supplies vacuum density. Rolling supplies charge and reference-volume calibration. Either side recovers the same argument given the same velocity envelope. No physical input is derived or removed.
