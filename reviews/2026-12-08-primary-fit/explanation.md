# Does the lapse prescription explain more with fewer inputs?

Independent review of D3-A and D3-J in the [claim ledger](../../ledgers/claims.md), examined at revision `128af0ca8881252e4e3983e16bcbfa70e828bc44` (8 December 2026). **Model/effort: not exposed to this worker runtime; not inferred.** The relevant decision is whether the prescribed lapse and its matched scalar require fewer independent inputs than flat ΛCDM or a scalar baseline, after matching both background and perturbations.

## Decision

The registered D40 rule was a historical fit screen: the common-supernova-magnitude PR3 primary comparison gives `Δχ²=7.240` over flat ΛCDM, above its threshold of six. This is a relative score under that likelihood and calibration, not absolute fit adequacy or a prospective independent prediction. The primary spectra alone favor ΛCDM by 1.248, and note 127 says the threshold supplies no significance or odds for a temporal origin. The result therefore does not establish explanatory economy. The logistic lapse history uses two additional shape coordinates, `y₀` and `κ`; `κ=6` is at its prior ceiling. It is not a lower-dimensional background fit than ΛCDM. Its compared CPL model has the same two shape coordinates and a larger gain, but statistical ranking does not settle explanation. [Registered gate](../../predictions/primary-planck.md) · [Primary fit](../../research/127-primary-fit.md)

For one fixed matter content and matching initial data, the lapse fluid and its reconstructed k-essence have identical classical observables, including scalar perturbations. Note 108 fixes the lapse rest sound speed from the logistic history, `cₛ²=−w/(κ−1)`, while the background pressure slope is `cₐ²=(1+κ)w`; note 110 verifies the preferred-lapse constraint for periodic nonzero modes, including the required shift. A strictly barotropic fluid is a different baseline: its rest response is `cₐ²<0` at the fitted point, whereas the matched scalar has positive `cₛ²`. The barotropic instability does not distinguish lapse gravity from its matched scalar. [Perturbation match](../../research/108-mixed-modes.md) · [Finite-mode constraint](../../research/110-preferred-shift.md)

## Bounded calculation: keep one scalar action while varying spectators

There is a precise family-level comparison. In a fixed minimally coupled scalar theory `L(φ,X)`, let `p=L`, `ρ=2XL_X−L`, `cₛ²=p_X/ρ_X`, and `cₐ²=p′/ρ′`, where primes denote `d/d ln a`. Chain rule gives

```text
det ∂(p,ρ)/∂(φ,X) = ρ_X (cₐ²−cₛ²) ρ′/φ′ .
```

At the fitted present point `y₀=0.61847, κ=6`, note 108 gives `cₐ²≈−4.33` and `cₛ²≈0.124`; the lapse density has `ρ′/ρ=−3(1+w)≈−1.145`, and the regular clock is timelike and monotone. With a nondegenerate kinetic term, this Jacobian is nonzero. The inverse function theorem then fixes `φ(a)` and `X(a)` locally from the target `p(a),ρ(a)` on a chosen regular branch. Since `X=H²(φ′)²/2`, it fixes `H(a)` too. Adding separately conserved dust while retaining the same lapse law, integration constant `C`, and flat Friedmann equation changes `ρ_total` and hence `H`; one fixed regular scalar action cannot reproduce both histories with the same lapse-fluid `p,ρ`.

The target does allow this spectator comparison: notes 101 and 108 give the lapse-fluid density as `C/(Na³)` with separately conserved matter, and note 110 states that ordinary matter enters gravitational constraints but not the lapse scalar’s conservation identity. The conclusion is conditional on a fixed action, minimal coupling, a monotone clock, and a nonsingular local map; a nonminimal matter coupling, singular or changing branch, or a more general constrained action lies outside it. It does **not** remove the known per-history scalar equivalence. Note 108’s reconstruction has `φ(a)` depend on `H_total(a)`, so changing spectator abundance can retune `K(φ)`; the 2021 prior art likewise notes that reconstruction carries initial-condition dependence. Thus the calculation identifies a real possible advantage—one lapse law can be reused across spectator histories where one fixed regular scalar action cannot—but does not show fewer total assumptions: `N(V)` still needs an independently justified law, and the fitted logistic law has two shape parameters.

## Prior art and status

The [2017 proposal](https://arxiv.org/abs/1705.09470v2) already describes GUMG as GR with an effective fluid. The [2019 Hamiltonian analysis](https://arxiv.org/abs/1903.09897v1) identifies a third local degree of freedom on its fluid branch and gives the stability conditions. The [2021 k-essence construction](https://arxiv.org/abs/2011.06521v1) establishes the matched scalar description, including scalar sound speed, while noting that its reconstruction carries initial-condition dependence. This is established prior art; the spectator calculation is a bounded corollary about reuse of a fixed action, not a new observation.

**Classification remains open for D3-A and D3-J.** For D3-A, a fixed-law, multiple-spectator comparison is a promising explanatory test; no independent principle presently selects the fitted `N(V)` law. For D3-J, neither description yields a shared parameter predicting universal clock or matter Lorentz behavior. A finite-volume `k=0`/boundary comparison remains outside note 110’s nonzero-mode result. Observational equivalence at one cosmology cannot decide origin; reopening requires an independently motivated lapse law or a fixed scalar action that covers the spectator family, with boundary data and branch conditions declared before matching.

**Relevance:** decisive to the explanatory question, but supporting only; no empirical classification changes. **Novelty:** corollary of established GUMG/k-essence equivalence.
