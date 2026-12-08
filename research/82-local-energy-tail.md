# Can a local receiver attain the marginal energy limit?

At cf2a734 the sharp accuracy index used a rank-one effect coupling vacuum to a continuum. The next question is whether receiver locality alters the result, and whether the requisite preparation is itself strictly local. Fix the chiral current of [note 72](72-local-current.md) on the Minkowski line. The baseline is vacuum outside a bounded source interval for a deterministic local operation. An extensible local output with a finite marginal energy moment and a distinct later local reading would refute the proposed strict-source obstruction. Test noncompact translated coherent preparations separately with one fixed bounded local effect. [Bostelmann, Cadamuro and Del Vecchio, current net](https://doi.org/10.1007/s00220-021-04249-x) · [Full energy bound and sharp index](81-marginal-continuation.md)

## Strict localization of the source

Use natural units ℏ=c_light=E*=1 for the right-moving current; H translates every bounded local algebra along the line. Vacuum is stationary. A bounded deterministic source operation leaves the vacuum statistics on all disjoint intervals unchanged by locality (e.g. a local unitary or a nonselective local channel). More generally, suppose its normal output agrees with vacuum on every bounded interval of an open half-line, and its total-energy law has finite exp[aH/log(e+H)] moment for some a>0.

Take any fixed bounded local effect in any bounded interval. There is an open interval of real times for which the translated support lies in the vacuum half-line. Its probability agrees exactly with vacuum on that interval. By the [quasianalyticity theorem](74-energy-tail.md) the two probabilities agree for all times, hence for the original effect. This holds for every local effect. The directed union of bounded local algebras generates the quasilocal observable algebra by norm closure, so the output is operationally vacuum. In the irreducible vacuum Fock representation, normality extends this identity to the weak closure as well. Selective conditioning on a distant measurement can change complement statistics and does not satisfy this source premise. A separate ancilla not tested by the chiral observables is outside the conclusion. [Knight on strictly localized excitations](https://doi.org/10.1063/1.1703731)

In particular every nonzero strictly compact Weyl displacement of vacuum in the current sector fails this marginal energy condition for **every** a>0. Such displacements can have finite mean energy and arbitrarily small amplitude. Approximation in state norm to a nonvacuum strictly local output by states with finite marginal moments forces those moments to become unbounded for each fixed a: any bounded subsequence would transfer its bound to the limit by testing increasing bounded spectral truncations of the weight.

A quantitative form uses V_K=min(exp[aφ(H)],K) for K>1. For a strictly localized nonvacuum target τ and any admissible state ρ, their trace distance is at least max(0,Tr τ V_K−M)/(K−1), by testing the effect (V_K−1)/(K−1). Some finite K gives a strictly positive gap. This is a target-dependent bound.

## A fixed receiver and a spatially decaying coherent source

Keep I=[0,W] fixed. Put c₀=π/a, choose A₀>e³a/2 and take the real G of [note 81](81-marginal-continuation.md). Prepare opposite coherent displacements with profiles ±f_s(x), f_s(x)=λ G(−x−s). Their centers are translated to the left as s increases. They have nonzero tails extending into the receiver before the nominal arrival; the source operation has unbounded spatial support. The energy and frequency spectrum are independent of s. The one-particle intensity is k|f̂_s(k)|²dk/π, and the total energy is the sum of Poisson-distributed quanta of energies k. Subadditivity of φ(k)=k/log(e+k) follows because φ(k)/k decreases. The compound Poisson bound is

    ⟨exp[aφ(H)]⟩ ≤ exp{ ∫ (exp[aφ(k)]−1) k |f̂_s(k)|² dk/π }.

The Fourier estimate for G in note 81 has extra decay of order k/log²k beyond the needed one-particle marginal exponent, enough for the factor k. At zero the intensity is integrable. The exponent on the right scales as λ², so any prescribed M>1 admits a single λ>0 for the whole family.

Measure the sign of the local current J(h), with one fixed real nonnegative smear supported in I and with nonzero integral in every small [0,η]. Choose, for instance, a tent of unit integral vanishing at both endpoints. It belongs to the completed local smear space and its vacuum variance σ² is finite. The opposite Gaussian means differ in sign; the absolute click contrast is erf(|μ_s(t)|/(√2 σ)) with

    |μ_s(t)| = λ |∫_I h(x) G′(t−s−x) dx|.

For a remote left source, G′(u) is positive and increasing on the arguments in question. Indeed if V=log G, then V′=−2u+A₀c₀ exp(−c₀u) exp(exp(−c₀u)) and (V′)² dominates |V″| as u→−∞. Moreover log log(1/G′(u)) is asymptotic to exp(−c₀u). For each fixed η>0 the integral is between λ G′(t−s−η) times the mass of h in [0,η] and λ G′(t−s) times its full mass. Constant factors and the small-argument conversion by erf do not affect log-log asymptotics. Sending s→∞ and then η↓0 shows

    log log(1/|Δp_s(t)|) / exp(c₀(s−t)) → 1.

For an ordinary smooth nonnegative smear supported strictly inside I, take b=inf supp h. The same proof multiplies this limiting expression by exp(c₀b), which cancels in the ratio of the two times. Thus no reliance on a sharp receiver edge is needed. Smoothly cutting the translated profiles off far from their centers also approximates the physical coherent states uniformly in s in trace distance: the translated profile error tends to zero in H¹ and hence in the one-particle homogeneous H¹⁄² norm. The compact approximants themselves have infinite marginal moment whenever nontrivial.

The earlier maximum on [−L,0] lies at zero for all sufficiently large s; it varies continuously and decreases through all sufficiently small errors. Thus the ratio of later to earlier log-log accuracies tends to exp(−πT/a), exactly the unrestricted index. Restricting the receiver to this single fixed local effect retains the sharp worst-case index when these noncompact preparations remain allowed. Restricting the preparation to a deterministic strictly local operation on vacuum gives only the vacuum within the marginal budget. The causal speed in both statements is supplied by the chiral field dynamics.

The [numerical check](../experiments/local_tail.py) uses W=1, a=π, A₀=40 and a triangular unit-mass smear. It bounds the mean using a shrinking interval η=min(1/2,exp(−s/2)), evaluating log-log accuracies without forming the tiny probabilities. At s=12 and T=0.7 the mean index is bracketed by 0.49537 and 0.49835 around the limiting value 0.49659. This calculation concerns the mean; the probability conclusion uses the Gaussian response derived above.
