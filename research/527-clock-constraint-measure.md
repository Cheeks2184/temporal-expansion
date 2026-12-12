# 527 · Does the longitudinal constraint weight the short waves?

**LV2/P4.** [Registration 0cd4c9c](../predictions/clock-constraint-measure.md). Retain a finite set of real nonzero harmonics on the prescribed static torus of [419](419-clock-mode-matching.md), with positive Q,W in the original charge convention. Use the [canonical second-class prescription](https://hrcak.srce.hr/en/file/489576), section 3. This tests the mode count in [526](526-clock-casimir.md) before taking any infinite product.

For a unit real eigenfunction e with −Δe=k²e use η=a e, δλ=l e and ξ=−X∇e/k. Thus ∇·ξ=k X e and the vector basis has unit norm. Set f=F′(μ), d=sμk>0, U=Kc²k². The quadratic Lagrangian after the endpoint transformation is

    L = M ȧ²/2 − U a²/2 + l(f ȧ − d X) − g l².

Here M=K>0, or M=K+βk²/μ²>0 for the [isolated acceleration term](423-clock-acceleration-matching.md). The constant λ times the second-order pullback is a total derivative on the periodic box. Its endpoint generator shifts the canonical momenta by an exact differential with unit Liouville Jacobian. Transform endpoint states too. The O(a²) homogeneous velocity correction multiplies ∂L_total/∂μ−Q=0 in the fixed-charge Routhian. The homogeneous multiplier correction multiplies its own stationary equation. No replacement of Q by just the kinetic momentum is allowed.

## One canonical time slice

With p=M ȧ+fl the Hamiltonian and secondary equations from preservation of π_l=π_X=0 are

    H=(p−fl)²/(2M)+Ua²/2+d l X+g l²,
    χ_l=−f(p−fl)/M+dX+2gl=0,     χ_X=d l=0.

In primary then secondary order the Poisson matrix has blocks (0,−D; D,0) with D the symmetric Hessian in l,X. Its diagonal entries are f²/M+2g and 0, its off-diagonal entries d. The signed determinant of D is −d². The bracket determinant is d⁴. Preservation of the secondaries fixes both primary multipliers. The positive square root d² cancels exactly against the Jacobian 1/d² of δ(χ_l)δ(χ_X) integrated over l,X. The primary delta functions simply remove their two momenta. The unique solution l=0, X=fp/(Md) pulls the symplectic potential back to p da and leaves H=p²/(2M)+Ua²/2. The frequency is √(U/M). Gaussian integration of p still has its ordinary kinetic normalization.

Changing to Y=kX and π_Y=π_X/k preserves phase volume and replaces d everywhere by sμ. The cancellation is identical. Each transverse coordinate drops out at quadratic order. Quotient its primary translation by fixing the coordinate to zero with unit bracket. This uses the linearized quotient only. For k=0 no unit longitudinal vector exists. Use the separate [homogeneous calculation](418-homogeneous-clock-measure.md) and the prescribed global sector. The inverse for X is not uniformly bounded as k approaches zero.

**Judgments.** Conditional proved-math supporting corollary. No residual longitudinal determinant changes the oscillator spectrum within this canonical Gaussian prescription. A scalar supplied with the same dispersion and sector spectrum gives the same spectral sum. No new data, prediction advantage over ΛCDM or explanation of the matching coefficient follows. The interacting field measure, nonlinear relabelling group, metric constraints and state selection remain open.

[Symbolic replay](../experiments/clock_constraint_measure.py) with SymPy checks both coordinates, determinants, the two-form and the reduced Hamiltonian. Run python -m experiments.clock_constraint_measure.
