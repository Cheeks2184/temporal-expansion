# M2 statement-first and proof-check notes (frozen before reading any internal review)

Written 17 Dec 2026 after reading only: BRIEF.md, ledger rows LP/TF/P/EV/NE,
`proofs/window.md` section 1-2 (framework), the five proof files, and
`formal/MassGap/Thermal.lean`. The one internal review opened so far is
`reviews/pressure-audit.md` section "Obtaining bounded probes on the published
run", because `log-period.md` section 5 and `thermal-fidelity.md` section 3
cite it as a proof step (it is a primary claim, not a check). No other file
under `ym/reviews/` had been opened when this note was written.

## Statement-first predictions (before reading proof bodies)

- LP. Read as: Z_b = sum_i L^(-c E_i); hypothesis is a bound exp(C L^alpha) on
  the number of thermally weighted states at inverse temperature c log L.
  Predicted mechanism: a local excitation of energy E can be placed at ~L^3
  positions, so too few states forbids small E. Predicted that a naive count
  would give (3-alpha)/c and that the rigorous version would lose something;
  predicted the hard part is multi-insertion (k growing with L) and the passage
  from bounded lattice probes to the singular continuum words. Free massive
  gas: X_b ~ L^(3-cm), so the hypothesis needs cm > 2 and the claimed rate
  3(1-alpha)/c = 3m - 6/c <= m, equality at c = 3/m: consistent, attainable.
  Photon gas: X_b ~ L^3/log^3 L: hypothesis fails, as it must.
- TF. Y = -2 log fidelity(rho_b, rho_{2n-b}). With a simple top eigenvalue
  Y ~ sum_{i>0} (lambda_i/lambda_0)^b, so Y <= L^-gamma literally contains a
  uniform finite-volume gap >= gamma/c unless the level is frozen
  (E_i << 1/L). Predicted: the content beyond "uniform finite-volume gap
  implies infinite-volume gap" is the treatment of frozen multiplicity.
  Could not see in advance how the TV bound (2) is proved for non-commuting
  insertions (pointwise kernels of T^q are not log-convex in q).
- P. P(n) = Tr rho^2 for rho = T^n/Tr T^n on the (2n)^3 slice. Elementary
  part: P >= S gives p_0 >= S and a gap log(S/(1-S))/n in that one box.
  New part must be a bootstrap from one box to all larger boxes via the
  permutation symmetry. Worked out by hand that x_* ~ 0.0306, S_* ~ 0.9424
  from Psi = 0. Free scalar estimate: needs m*l ~ 6. Gapless: photon gas
  purity ~ 0.35 at most; massless scalar zero mode gives 0.
- EV. Poincare inequality applied to K(.,y)/psi gives 1 - C E <= <psi,rho psi>.
  Trivial once written; the hypothesis demands 97% overlap of a trial state
  with the thermal state on a lattice with n -> infinity.
- NE. Easy direction of nuclearity vs spectrum. Plausible.

## Proof check (all steps listed were verified by hand)

- LP `log-period.md`: (3) Gram/Bessel interpolation correct (delta = 2b/W makes
  the lambda_j exponent come out as b). (4) Hoelder with exponents k/(k-1), k
  and Jensen correct, n - d = n(1-1/k) + r/k. (5) ||T^v (1-T^h)|| <= h/(e v)
  correct; cell-by-cell operator norms times one reserved Tr T^b correct.
  (6) follows, including Z_b^3 -> exp(3 X_b / k). (7) correct. (8) log-convexity
  correct. Section 5: positivity/continuity/full-support argument correct;
  boost argument correct given Lorentz covariance of each phase.
- LP `log-packing.md`: forest count for the deleted fraction correct; row bound
  (6)-(8) correct (sixth differences give (1+d)^-6 per direction, cube root
  gives (1+d)^-2 per coordinate, sum gives C/D per unmarked coordinate);
  (9) and the M-elimination correct. Rate 3(1-alpha)/c follows.
- TF: sigma normalisation, (3), the Cauchy-Schwarz step on kernels and (2) all
  correct. (6) and the log-convexity passage correct. Rate gamma/c correct.
  (7) correct.
- P: (3), (4) (derivative identity s v^(s-1)+s-2-2(s-1)v checked), (5), (6),
  (7), (9), (10), (11), (12), (13) all correct.
- EV: identity for E and the variance step correct. .972^2 = .944784 > S_*.
- NE: (2), (5), (6), (7), section 4 all correct.
- Lean: `Thermal.lean` states exactly the abstract scalar inequality (3) with
  the Gram norm replaced by the largest absolute row sum; the path-integral
  inputs (coordinate identity, raw budget, row bound, summability) are
  hypotheses. Not built by me.

## Concerns fixed before reading reviews

1. LP and TF pass to the continuum only through "bounded substitutes" for the
   singular words. This is not in the public interface of the external
   construction; `pressure-audit.md` derives it from internal declarations.
   P does not need it (section 5 of purity.md uses the cutoff-bounded words
   directly and only fixed-configuration convergence).
2. LP additionally needs Lorentz covariance of every phase (boost step).
3. TF's hypothesis contains a uniform finite-volume transfer gap whenever the
   top level is not frozen; LP's hypothesis is a uniform-in-(L,a) bound on a
   thermal free energy (thermodynamic form of the gap plus finite-size
   control). Only P has a hypothesis at one bounded physical scale.
4. EV is practically unattainable except for an exactly known vacuum.
5. NE needs a Haag-Kastler net; the external construction supplies Wightman
   fields only.
6. None of the hypotheses is established for Wilson Yang-Mills on the tuned
   trajectory; all documents say so.
