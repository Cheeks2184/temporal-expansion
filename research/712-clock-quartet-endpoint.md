# 712 · The kinetic cost of a one-sided field range

**LV2/P1 and P4.** [Protocol e07058c](../predictions/clock-quartet-endpoint.md). In the finite linear model of [711](711-clock-quartet-transport.md) can a non-Gaussian state keep the field above the early endpoint with small kinetic noise? Use the leading reconstructed distance D=μ/(5H) in [165](165-restricted-early-interactions.md), an extra domain assumption. There is no hard wall in the specified full-line canonical algebra. The restriction below is on the state at one epoch. It does not prescribe a new self-adjoint momentum on a half-line.

At each point let X=1+δq/D and Y=δq̇/μ with either all modes of the n=64 cube at unit gain, or the Fejér gains of [709](709-clock-quartet-band.md) on both variables. Write overbars for normalized spatial averages of quantum expectations. The zero mode is fixed so X has average one. Use [705](705-clock-quartet-uncertainty.md)'s linear canonical prescription, here with unperturbed radiation and limiting Z=1. Then [X,Y]=iγ with γ=5HΣW²/(μ²L³), summing squared gains over nonzero signed modes. This is dimensionless. Set ε to the allowed upper bound on the average negative part of X, a mean overshoot, not a probability.

## Two spectral bounds

At each point reduce to one canonical pair with spectators. If ε=0 the state has support on X≥0 almost everywhere in space. Finite kinetic form on the line implies zero trace at the endpoint. For the auxiliary form Y²+sX with s>0 the ground energy there is e(γs)^(2/3) with e the first positive root of Ai(−e)=0. This follows by rescaling X by (γ²/s)^(1/3) and taking the decaying Airy solution with no interior node. See the [quantum bouncer](https://www.reed.edu/physics/faculty/wheeler/documents/Quantum%20Mechanics/Miscellaneous%20Essays/Quantum%20Bouncer/E2.%20Bouncer.pdf) and [DLMF zeros](https://dlmf.nist.gov/9.9).

[Kiukas et al., Appendix](https://arxiv.org/pdf/1109.5087) give the same half-line constant for arrival times. [Robinett](https://arxiv.org/abs/0909.2209) studies the asymmetric linear well.

For ε=.01 instead use Y²+s max(X,−8X) on the full line. The average potential divided by s is at most 1+9ε. A sufficient dimensionless ground energy lower bound is e=1.5. In the rescaled coordinate z match Ai(z−e) on the positive side and Ai(−2z−e/4) on the negative side, dividing each by its value at zero. The resulting function f is positive. The jump of its derivative from left to right is

    Ai′(−e)/Ai(−e)+2Ai′(−e/4)/Ai(−e/4) ≈ −.356902.

Thus the auxiliary operator minus e applied to f is a positive point mass. Equivalently the excess quadratic form on a smooth compact test ψ is ∫f²|(ψ/f)′|² minus the jump times |ψ(0)|². Form closure gives the bound for all finite form states. This argument avoids boundary conditions on the relaxed state.

Apply the same s at every point, integrate and maximize e(γs)^(2/3)−sM, where M=1 or 1.09. This gives

    average Y² ≥ 4e³γ²/(27M²).

The form bounds hold for mixed states by linearity. Inhomogeneity or spectator correlations are unrestricted. There is no assertion that one state attains all the individual ground energies.

## Scale and interpretation

Run python -m experiments.clock_quartet_endpoint. The [driver](../experiments/clock_quartet_endpoint.py) uses SciPy Airy evaluations and direct lattice sums. At h=11.80 the raw γ is 6.055685. For zero and .01 mean overshoot the lower bounds on average Y² are 69.4410 and 15.4327 rounded down. They scale as h⁶. Hence h≥5.821 and h≥7.479 respectively suffice to defeat the unit budget. With Fejér gains γ=.229706 and the corresponding bounds are only .09992 and .02221 approximately. These latter inequalities leave feasibility open.

For a massless instantaneous reference the kinetic expectation is ΣW²|k|/(4L³), corresponding to average Y² of 3.99435 raw or .08013 filtered. Even subtracting twice the raw reference kinetic term, which covers the entire free massless zero-point energy, leaves a positive raw lower bound above 3.72μ² on the free excitation density in the relaxed case. This uses nonnegative spatial gradient energy. The reference is a comparison oscillator, without the negative potential curvature, gravity or renormalized stress of the rolling branch. The relaxed kinetic lower bound itself is only about 4.24×10⁻⁵⁵ of the plateau. A large cost relative to the rolling kinetic term need not gravitate appreciably compared with radiation.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-endpoint.md). The field endpoint comes from continuing the matched function along a prescribed history. A different extension or state domain can remove that assumption. The inequality does not establish the physical stress, exclude the restricted theory, or measure a cosmological discrepancy. A GR scalar with identical canonical data and the same domain pays the identical cost. ΛCDM alone has no rolling degree of freedom. No predictive or explanatory advantage follows.
