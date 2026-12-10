# 456. A mass-gap bound on the rolling clock pole and its dependence on time-derivative mixing

**LV2/P4.** Assume the regular clock has one gapless scalar mode in a local inertial frame, with measured low-frequency slope s=−w and physical heavy rest-frequency gap M. Can locality, positive energy and a matter-light-cone speed limit bound the finite-wavelength error without knowing the individual mixing coefficients? For a time-even two-derivative pencil the answer is yes, with a downward pole shift and an explicit sharp interval. In a two-field theory permitting one-time-derivative mixing the upper endpoint moves above the bare pole. This gives a test of possible matching sectors for note 437. It does not establish a physical mass gap for the cosmological material. [Registration](../predictions/gapped-clock-pole.md) · [Calibrated Hessian pole](437-combined-clock-radiation.md)

Use matter proper time and length, c=1, on a constant background with proper wavenumber q and Q=q². These are local frozen propagators. Interpreting them in FLRW requires a short period compared with the variation times of the coefficients and suitable metric and radiation constraints. Suppress incoming heavy excitations when reading the light pole; a general state also contains their response. Work at tree level with real, rotationally invariant scalars, at most two derivatives, and one positive kinetic matrix. Rescale once to the physical canonical norm and diagonalize the rest mass matrix in that norm. The hypothesis on all principal speeds is an extra inequality relative to the matter metric. Heavy-field reduction in a cosmological clock system, including turning-induced time-derivative mixing, is well established. The contribution here is the explicit extremal interval at common physical slope and gap for these restricted classes. [Achúcarro et al.](https://arxiv.org/abs/1205.0710) · [Rayleigh quotient and isolated-mode estimates](https://www.ams.org/journals/proc/1978-069-02/S0002-9939-1978-0487733-4/)

## Any finite number of time-even heavy scalar modes

Without a gyroscopic term, ω² is an eigenvalue of diag(0,D)+QB, with D≥M²Id, 0≤B≤Id and B₀₀=s in (0,1). Both inequalities are in the canonical field norm. Take 0<Q<M². The light eigenvalue L is ≤sQ by the trial light vector, and the second eigenvalue is ≥M² by positivity. Write b=Bₕ₀ and C=Bₕₕ. Its exact Schur complement and the two consequences of the speed assumptions are

    L = sQ − Q² bᵀ(D+QC−L)⁻¹ b,
    C ≥ bbᵀ/s,             |b|² ≤ s(1−s).

The first matrix inequality is the Schur complement of B≥0. The second follows from (B²)₀₀≤B₀₀. Bounding the inverse with the rank-one lower bound gives

    L ≥ sQ − Q² |b|²/[M²−L+Q|b|²/s].

The subtracted term increases with |b|². Substitute s(1−s) and multiply by the positive denominator to obtain L²−(M²+Q)L+sM²Q≤0. Thus the sharp lower endpoint is

    L₋ = [M²+Q−√((M²+Q)²−4sM²Q)]/2,       L₋ ≤ ω² ≤ sQ.

A single heavy field with D=M² and B=uuᵀ, u=(√s,√(1−s)), attains the lower endpoint. Positive definite gradients approach it with B=(1−ε)uuᵀ+ε diag(s,1−s), which retains B₀₀=s. Decoupling the heavy modes attains the upper endpoint. The q⁴ coefficient is −bᵀD⁻¹b, between −s(1−s)/M² and zero. These bounds use a frequency gap, not an unnormalized mass parameter.

## An arbitrary two-field gyroscopic term

Now allow the canonical kinetic action to contain a constant single-time-derivative mixing, equivalent up to a boundary term to g χ π̇. The energy is positive for positive mass and gradient matrices (semidefinite along the shift mode). The principal characteristic speeds are unchanged by this lower-derivative term. Put the mass matrix in the form diag(0,m²). For B with eigenvalues 0≤b₁≤b₂≤1 and A=B₀₀, the determinant is

    L² − [m²+g²+(b₁+b₂)Q]L + A m²Q + b₁b₂Q² = 0.

The physical heavy gap is M²=m²+g² and the low-frequency slope is s=A m²/M², so b₂≥A≥s. For this two-field comparison M is the actual heavy frequency. A lower bound suffices for the same envelopes by monotonicity in M (the extrema move toward sQ as M grows). The sign of the mixing and the orientation of the gradient axes do not otherwise enter at fixed s and M. The larger root is ≥M² on Q<M²: inserting M² in the polynomial gives Q[M²(s−b₁−b₂)+b₁b₂Q]≤0. The phase-speed ratio r=L/Q of the light root obeys

    M²(r−s) = Q(r−b₁)(r−b₂).

If b₁≤s≤b₂, the smaller root lies between b₁ and s. Raising b₁ increases L; raising b₂ decreases it there. This follows by differentiating the determinant, with derivatives Q(b₂Q−L) and Q(b₁Q−L) divided by the positive separation of the roots. If s≤b₁≤b₂, the smaller ratio lies between s and b₁ and both derivatives are nonnegative. The bracketing follows by evaluating the determinant at sQ and b₁Q, both below M². Consequently the minimum is again L₋ with (b₁,b₂)=(0,1). The maximum is reached for (1,1):

    L₊ = [M²+2Q−√(M⁴+4M²(1−s)Q)]/2,       L₋ ≤ ω² ≤ L₊.

The upper example has m²=sM² and g²=(1−s)M², with strictly luminal principal speeds and positive kinetic norm. It is the frozen two-field dispersion familiar from turning trajectories. At common s,M its light pole shifts *up*. The exact q⁴ coefficient is (b₁−s)(b₂−s)/M², with sharp lower and upper endpoints −s(1−s)/M² and +(1−s)²/M². A positive coefficient alone excludes the time-even pencil but is compatible with a positive-energy two-field completion under the wider assumptions. This argument has not bounded an arbitrary number of gyroscopically mixed heavy modes.

## Consequences for the specified cosmological operator

At a frozen rolling epoch note 437 gives the on-shell coefficient C₄=(W/h)s²(1−s)², with h=ρ+p and W the signed Hessian coefficient there. Matching it as the **total** q⁴ coefficient to the two-field class requires

    −1/[s(1−s)M²] ≤ W/h ≤ 1/(s²M²).

Time-even matching strengthens the upper bound to zero. The result is necessary for this pole. It does not select the full polynomial action, its lapse and shift responses, the absence of additional contacts, or a covariant embedding with the required background over time. Several independent operators can contribute to the same C₄. A rest gap, luminal high-frequency bound, derivative order, number of fields, and heavy initial state are all substantive inputs. In particular a small q⁴ term can coexist with light-sector strong coupling; the two-mode test supplies no lower cutoff for that effect.

**Judgments.** Conditional mathematical matching bound, supporting corollary, pending independent challenge. On the frozen band this class gives an EFT frequency envelope in terms of one independent physical gap and the calibrated slope. Empirical P4 viability on measured epochs stays open until the gap and completion hypotheses have physical support, and transfer with evolving coefficients and matter sources is controlled. Predictive superiority over ΛCDM is untested. Equal-input GR with the identical scalar material and heavy sector has the same two-point pencil. There is no demonstrated explanatory saving. The [matrix replay](../experiments/gapped_clock_pole.py) tests the canonical time-evolution matrices, two-field extrema and several larger time-even pencils. Next determine whether a general set of gyroscopic modes at the same measured gap and slope can evade the interval, or construct the corresponding covariant mixed-species response.

[Independent scientific review at 74fb154](../reviews/2026-12-10-transfer/dynamical-amplitude-and-gap.md) verifies the result on the stated domain and records the gap, background and boundary-state limitations.
