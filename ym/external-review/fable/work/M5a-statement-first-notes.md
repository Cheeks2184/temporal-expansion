# M5a statement-first notes (written 08:45 CST, before reading any proof body or internal review)

Only `ym/proofs/maxwell-local.md` lines 1-30 (statement, claim, related work, first sentences of section 1)
and `ym/proofs/maxwell-scale.md` lines 1-25 (statement, overview, first paragraph of section 1) had been read.

## Statement in my words

G compact matrix group, dim h > 0, G in U(d) faithful. Torus Z_{L1} x ... x Z_{L4}, product Haar on links,
weight exp(-beta * sum_f (1 - ReTr U_f / d)), one term per unoriented plaquette. Full Gibbs law mu: no gauge
fixing, no sector restriction. Fix M with all L_j >= M. Fix an open k-cube D (k vertices per side; only edges
and faces inside D), any rooted spanning tree T of D. Observable: for each chord e=(x,y) of T the holonomy of
the fundamental cycle based at the root, g_e = W(root->x) U_e W(root->y)^{-1}; X_e = sqrt(beta) log g_e in a
conjugation-invariant chart (else a failure mark). Law of (X_e) is invariant under simultaneous Ad, as is the
reference. Reference: A = Maxwell field on Z^4 with weight exp(-|dA|^2/2) per orthonormal color; F = dA has
covariance P = d (d*d)^+ d*; chord value = sum of F over a filling = A_e in the tree gauge of T.
Claim (local): TV <= C_G sqrt(k^4 log(beta)/M) for 2 <= M <= beta^{1/32}, 2 <= k <= M/4, beta >= beta_0(G).
Claim (scale): TV <= C_G sqrt(k^4/M) for log(beta) <= M <= beta^{1/6}.
Constants depend on G and the representation only; uniform in torus sides (>= M), in the tree, in k.

Normalization check: s(e^X) = |X|^2/2 + O(X^4) in the norm (X,X) = Tr(X*X)/d, so beta*s = |sqrt(beta) X|^2/2 and
the scaled field has action |dA|^2/2 per orthonormal color; covariance of dA is exactly the projection P. One
plaquette per unoriented face is the right count for this. Consistent.

## Plausibility

Plausible and I expect it to be true with a much better rate. Local perturbation theory in a patch of side
k << beta^{small}; nonlinear corrections are beta^{-1/2} poly(k). Global sectors (commuting holonomies, twisted
bundles for non-simply-connected G, component-group twists for disconnected G, U(1) flux sectors) are locally pure
gauge; they change the local quadratic form only through boundary conditions at distance >= M/2.

Genuine finite-size effect I expect: symmetric torus L = M, non-abelian G. Constant non-commuting modes
(torons) have quartic action beta L^4 |[c,c]|^2, so c ~ beta^{-1/4}/L and they produce a constant background
curvature [c_mu,c_nu] ~ beta^{-1/2}/L^2, i.e. O(1/M^2) per face in scaled units, non-Gaussian. Over a k-patch this
shifts the law by TV ~ k^2/M^2. So no bound better than ~k^2/M^2 can hold uniformly, and the claimed
sqrt(k^4/M) >= k^2/M^2 is not contradicted. In U(1) the torus harmonic 2-forms contribute covariance 1/V per face
pair, again <= k^4/M^4 in relative entropy.

Limiting cases:
- U(1): Wilson = cos action; theta_f Gaussian with covariance P/beta up to quartic corrections O(k^4/beta^2) in
  relative entropy and monopoles O(k^4 e^{-c beta}); chord angle sums do not wrap since area << beta. True.
  Flux sectors on asymmetric tori give scaled background flux <= 2 pi/(M L) per face. Negligible.
- Disconnected G (O(2), G x finite): open-box tree-gauge chords stay near 1 in the identity component;
  other components only appear as torus holonomies. Local law unaffected. h = dim of identity component.
- SO(3) twisted sectors: flat, isolated, locally pure gauge. Fine.
- Vacuity: non-trivial only when M >> k^4 log(beta) >= 16 log(beta) and beta >= M^{32} (resp. M^6): purely
  asymptotic (beta >~ 10^{19} at best for C_G ~ 10). No content at any simulated coupling.
- beta -> infinity with M fixed: bound does not go to zero. Consistent with the toron effect k^2/M^2.

## Independent proof sketch (what I would do)

1. nu := product of open-box Wilson laws on boxes of side in [M,2M] times Haar on cut links.
   D(mu||nu) = E_mu[-beta S_cut] + log(prod Z_B / Z) <= log(prod Z_B / Z). Only a LOWER bound on Z is needed, so
   only a neighbourhood of the trivial sector has to be exhibited: holonomy sectors are harmless here.
2. log Z >= sum log Z_B - C (V/M) log beta by restricting cut links (after box tree gauges) to beta^{-1/2}
   neighbourhoods. The log is GENUINE for this nu: counting Gaussian modes, chords(total) = sum chords_B + E_cut
   - (#boxes - 1), so prod Z_B / Z ~ beta^{+h E_cut/2}. Removing the log requires a different reference on cut
   links (integrate them against the cut-face weight), not a sharper estimate.
3. Product structure of nu gives average box entropy <= C M^3 log beta. Pass from Wilson box law to a Gaussian
   reference: needs E_mu of the log density ratio, i.e. moments under the FULL torus law of chord variables in a box
   tree gauge -> needs a face exponential moment bound under mu (chessboard / transfer replication).
4. Inside a box the reference is not a product over patches: need Gaussian entropy subadditivity with constant
   lambda_max of the block-normalised covariance (false with constant 1 for general correlated Gaussians: 2D
   Gaussian with correlation rho, shift along (1,1), gives factor 1+rho). For F with covariance a projection P and
   coordinate blocks this constant should be controllable but the degenerate (closed-form) directions need care.
5. Patch chord readings are NONLINEAR functions of box chord variables unless the patch tree is a subtree of
   the box tree; need a change of variables and its Jacobian.
6. Average over ~ (M/k)^4 patch positions, use translation invariance of mu, compare box-Maxwell patch marginal
   with Z^4 Maxwell (boundary at distance ~M: covariance correction ~M^{-4}), Pinsker.
   Expected: TV^2 <~ k^4 log(beta)/M + (k/M)^4 * (nonlinear entropy).
7. Nonlinear entropy guess: cubic term of the action per face beta (dA,[A,A]) ~ beta^{-1/2} a^2 in scaled units
   with a^2 ~ tree-gauge variance of A (grows like the tree distance, <= M for good trees). It is odd, so it
   enters at second order: ~ M^4 a^4 / beta. With a^2 ~ M this is M^6/beta: explains the exponent 1/6 heuristically.

Points to attack when reading the proof: (i) which reference on cut links in the log-free version; (ii) the
constant in Gaussian subadditivity and the kernel of the patch covariance; (iii) moments under mu, not under nu;
(iv) nonlinear patch readings; (v) uniformity over arbitrary patch trees (fundamental cycles can be long:
length up to k^4); (vi) positivity of modified transfer operators for general G incl. disconnected, and odd
periods in the replication argument; (vii) whether 1/6 is really supported.
