# Can a reciprocal local detector register a lattice precursor?

A bare-site displacement was the observable in the [ideal chain test](36-simultaneous-precursor.md). Here the detector has its own inertia and exerts force on the medium. Fix the equal-mass, equal-spring case, release the source and the attached mass together from rest, and compare a local relative displacement with its source-off value. Before computing the response, fix the observation time x=1, magnitude threshold A/10⁶ and an absolute readout error at most A/(4 × 10⁶). An absence of detectable extension outside the loaded long-wave acoustic radius would defeat this particular operational test. The mass-in-mass system and its two dispersion branches are established. [Huang and Sun, 2009](https://doi.org/10.1088/1367-2630/11/1/013003)

## Preparation and calibration

At each site n of the infinite line, a mass m with displacement u is joined by springs of stiffness κ to its two neighbors and to a second mass m of displacement y. The experimental idealization is a local length gauge measuring the change in their separation, r=y−u, with calibrated zero at rest. Common translations and constant-velocity boosts leave r invariant. Release both masses in cell zero displaced by A>0; all velocities and all other displacements vanish. The internal springs initially store zero energy. The two strained intercell springs supply total energy κA². The source-off control is the unstrained resting chain. The threshold is a calibrated length relative to the prepared displacement. Sampling at time x=t√(κ/m)=1 requires a common time origin or separately synchronized local readouts.

In dimensionless time the equations are

    u″_n = u_{n−1}−3u_n+u_{n+1}+y_n,      y″_n = u_n−y_n.

Each force has its equal and opposite partner. Summing kinetic energy m(ṹ²+ẏ²)/2 and spring energies κ[(u_{n+1}−u_n)²+(y_n−u_n)²]/2 over sites gives a conserved nonnegative energy in physical time. The total momentum starts at zero and stays zero. An isolated free pair has relative frequency √(2κ/m); fixing its outer mass instead gives √(κ/m). The coupled chain is used throughout the response calculation. With z=4sin²(qℓ/2), lattice spacing ℓ, and λ=ω²m/κ, the two eigenvalues solve λ²−(2+z)λ+z=0. Both are nonnegative. The acoustic slope is c=ℓ√(κ/(2m)), so at x=1 the long-wave radius is ℓ/√2. It gives a continuum comparison for these equations. The microscopic Newtonian springs have instantaneous forces across a link. No relativistic characteristic speed or time-standard dynamics are inferred.

## Infinite-chain readout

Let L denote the acceleration operator on the two displacement sequences. From rest, the displacement is Σ_j x^{2j}L^j U₀/(2j)!. Its norm series converges on every finite time interval since the maximum absolute row sum of L is six. At distance d>0, the earliest possible contribution to the outer displacement uses d intercell steps. The unique path of that length starts on the outer mass at the source; none can end on the inner mass at the same order. Hence r_n/A starts with −x^{2d}/(2d)! at every nonzero distance. At the origin r₀/A starts with +x². These onsets hold for each fixed site. The local extension responds to outer acceleration while the attached mass lags. Reading the absolute inner displacement would have a different leading order and require an additional reference.

Truncate after j=12. Outside twelve cells the polynomial vanishes, while the infinite-series remainder in r/A at every site at x=1 is at most

    2 × 6¹³ / 26! × [1 − 6/(27×28)]⁻¹ < 6.53 × 10⁻¹⁷.

This follows by bounding the first omitted term and the ratio of all its successors, including both readout components. The exact rational recurrence then gives |r₄|/A=2.0957903 × 10⁻⁵ and |r₅|/A=2.4021715 × 10⁻⁷ to the displayed precision. After widening every interval by the allowed measurement error, **exactly sites −4 through +4 register at x=1**. Every control site stays below threshold. The noncentral detections all lie beyond the loaded acoustic radius. The [replay](../experiments/resonant_detector.py) checks the entire support and its uniform tail. Source reversal changes the sign of r; a one-sided positive threshold would give a different result.

This is a fixed-time synthetic discrimination with finite detector inertia, conservative backreaction and prescribed readout tolerance. It supplies no experimental noise floor, self-powered event latch, first-crossing measurement or common early positivity theorem for the loaded chain. A measurement with time integration or a trigger requiring finite stored energy needs its own instrument model.
