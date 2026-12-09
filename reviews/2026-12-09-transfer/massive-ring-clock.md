# Independent referee report on the massive ring clock

Reviewed [note 295](../../research/295-massive-ring-clock.md) at `04527d3f77d33e1996b563d683fcb5f244deceb2` for LV1/D47. Reviewer assignment was independent scientific falsification, GPT-6.2 Astra, high effort. **Accept as a supporting conditional mathematical corollary.** A parity-allowed massive transition can speed up as the ring expands. The two-periodic-Majorana example fails the restricted clock law and has positive active gravitational mass in each clock level. The obstruction applies to the specified ring identification.

## Vacuum and transition

For a nonchiral real Majorana field with spatial phase `a=0` or `1/2` in units of a turn, the bulk-subtracted oscillator vacuum energy is

    C_f(a,L) = (m/π) Σ_{n≥1} cos(2πna) K₁(nmL)/n.

The two spatial spin structures give a useful falsification test. In the Ramond sector the sum is `+A(L)`. In the Neveu–Schwarz sector it is `A(2L)-A(L)`, which is negative. As `mL` tends to zero these give `+π/(6L)` and `−π/(12L)` to leading order. The periodic real scalar contributes `−A(L)`. One Ramond Majorana thus cancels the scalar, while two leave `+A(L)`. Two antiperiodic spectators would fail this sign test. All levels compared in the note use the same spin structure. The real field multiplicities, the massive zero oscillator, and the infinite-line subtraction are consistent. The scalar result appears explicitly in Pawellek, Eq. (49). Expanding the two logarithms in Fonseca and Zamolodchikov, Eqs. (2.9a,b), gives the fermion sums directly. Their additional bosonic Ising projection, Eq. (2.11), is a separate choice of theory. [Pawellek](https://arxiv.org/pdf/1303.4708) · [Fonseca and Zamolodchikov](https://arxiv.org/pdf/hep-th/0112167)

The probe can couple to the spatial average of the scalar field. At zero deformation its vacuum-to-one-boson matrix element is `1/√(2mL)`. Both states have zero total momentum and identical spectator occupations and fermion parity. The probe is odd under scalar reflection, as this transition requires. The level flow alone supplies no dressed form factor or linewidth. A measurable spectral line at finite coupling therefore retains the note's readout assumption.

## Characteristic and analytic interval

In Smirnov and Zamolodchikov's convention `α=-t`. Put `H(L)=L-tC(L)`. Each level obeys `H(L_j)=R+tjm`, and `dL_j/dR=1/H'(L_j)`. On the increasing component attached to infinity, `L_1>L_0` and `tω=L_1-L_0`. Hence `ω'=[1/H'(L_1)-1/H'(L_0)]/t`. For the two Ramond spectators `C=A` is strictly decreasing and convex, so `H'>1` and decreases with `L`. These inequalities give `0<ω<m` and `ω'>0`. For the scalar alone `H=L+tA` has a minimum at `1+tA'=0`. The regular common domain is `R>min_{L>0} H(L)`, since the vacuum reaches the fold first as `R` decreases. There `ω>m` and `ω'<0`. With one matched spectator `H=L` and `ω=m`. These are statements about the two levels under review. [Smirnov and Zamolodchikov, Eqs. (5.3)–(5.7)](https://arxiv.org/pdf/1608.05499v2)

The Bessel series converges locally uniformly for complex `L` with positive real part, yielding real analytic energies on the regular inverse branch. Write `V=γR³` with fixed `γ>0` and calibrate `1/ℓ=m`. Then `R⁶(ω-m)→0` for all three seeds, while the restricted clock gives `R⁶(z-m)→-m b²W₀²/(2ℓ²γ²)`. The latter is nonzero when `bW₀≠0`. Equality on any open interval would extend to infinity on the connected real analytic branch. This also verifies the conclusion independently of the numerical size of the leading exponential. Its coefficient in the note follows by shifting the argument of the first Bessel harmonic by `tm`.

A serial quadrature check at `m=1, t=0.4, R=3` gave `(ω,ω')=(1.00500534,-0.00640992),(1,0),(0.99509771,0.00614657)` for zero, one and two periodic Majoranas. I integrated the Ramond logarithm over rapidity from zero to eight with composite Simpson spacing 0.01, bisected each characteristic, and differenced the resulting energies at `R±10⁻⁴`. The analytic inequalities establish the signs throughout the stated domains.

## Metric response and reopening

For any seed level `F_j(L)=λL+C(L)+jm`, differentiation gives a direct check of the integrated active mass,

    E_j − R E_j′ = [F_j(L) − L F_j′(L)]/[1 − t F_j′(L)]
                 = [C(L) + jm − L C′(L)]/[1 − t(λ + C′(L))].

For `C=A` the numerator is strictly positive in both levels. A seed bulk shift preserves this sign on the regular branch, including when it rescales the asymptotic gap to `m/(1-tλ)` for `1-tλ>0`. A tension added after dressing cancels from the left side. For `λ=0` the direct check above gives active masses 0.05972585 and 1.03638384 in the two-spectator vacuum and excited state. Fixed nonnegative populations preserve the sign. Scalar reflection also forbids an off-diagonal matrix element of the reflection-even ring stress between these two levels in the undriven theory. A dynamical probe or embedding can carry additional stress.

Varying the proper wound length gives `p_∥=-R E_j′/V`, with zero transverse pressures for the ideal ring. Summing three equally populated orthogonal orientations yields `V(ρ+3p)=Σ_j N_j(E_j-R E_j′)`, where `N_j` counts rings over all directions. An FLRW application requires spatial averaging or homogeneous preparation as well as isotropic orientation. A separately supplied four-dimensional vacuum energy can accelerate that system. Its contribution is independent of the transition.

**Relevance and prior art.** The Casimir energies, both spin sectors, the characteristic, and the mass rescaling all have primary precedents above. The search identified these ingredients and no independent prior claim specific to the restricted cosmological clock. The value of the comparison is the counterexample to a universal gap-slope obstruction and the failure of the same sign-correct seed on the clock and stress tests. Empirical viability of the cosmology is untested here. GR with the same matter, subtraction, embedding and occupations gives identical predictions on this domain. Explanatory superiority from this ring identification is unsupported.

**Reopen** with an independently specified spectrum or volume coupling that yields the calibrated nonzero `R⁻⁶` term, an accessible transition and the required full stress in the same state. A finite-precision comparison would require independent calibration, a specified range, measurement covariance and a decision rule. Neither avenue follows from reversing the sign of the spectral slope alone.
