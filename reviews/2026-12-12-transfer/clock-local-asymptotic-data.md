# Independent review of note 578 at bf465aa417f19c0498f502d821a5ecb4fcc14bc4

GPT-6.3 Astra, high effort. **LV2/P3 · Accept as conditional proved-math, supporting corollary.** I checked [578](../../research/578-clock-local-asymptotic-data.md) against [registration 0284078](../../predictions/clock-local-asymptotic-data.md), the [local action](../../research/576-clock-local-tracker.md) and [future estimates](../../research/577-clock-local-global.md). A singular limiting derivative or a lost scalar constraint could invalidate the rank conclusion. Neither occurs. This is worth retaining because an open basin selecting the calibrated abundance at a fixed finite launch would have reduced the preparation cost of the local replacement. The earlier linear and large-displacement tests alone do not settle that question.

## Reduced phase space and shear

Use a unit comoving cell, fixed scale convention, fixed dust and radiation charges, flat expansion and zero vacuum. For lapse N, v=Ẏ/N and H=ṅ/N. The scalar Lagrangian −Na³V√(1−v²) gives P=a³Vv/√(1−v²), with ∂P/∂v=a³V/(1−v²)^(3/2)>0 in the interior. The lapse constraint is

    −p_n²/(12M²a³) + m + R/a + √(P²+a⁶V²) = 0.

The expanding root has p_n<0. In the action with n as time one retains P Y′ and the Hamiltonian −p_n, exactly the factor in 578. In particular ∂L_n/∂C=1/H. The gravitational momentum adjusts when the scalar data vary. Fixing H at launch as well would remove a direction and change the question.

The type-two generating function YP−∫L₀(s,P)ds gives q=Y−S and adds −L₀ to the Hamiltonian. Directly, q′=∂_P L_n−∂_P L₀+S_P ∂_Y L_n, which includes the term from the changing momentum. Put B=m+P and a_ref=exp(n_ref). An exact primitive at fixed P is

    S = [2√3 M (Bx−2R)√(Bx+R)/(3B²)] from x=a_ref to x=a.

Its two growing terms are 2√3 M a^(3/2)/(3√B) and −√3 M R a^(1/2)/B^(3/2). This verifies both the radiation residual and its disappearance at R=0. Since V_Y<0, P′>0, so freezing P at launch misses even the leading coefficient. Changing the finite reference only shifts q_∞ by a smooth function of C_∞.

## Derivatives and rank

By 577, Y/a^(3/2) has a positive finite limit and P=Cv→C_∞>0. These place each tail in the required strip before bounding q. At large ψ the factors exp(3ψ/2)H_b, 1/√h and exp(6ψ)V are smooth functions of exp(−ψ) near zero with finite nonzero limits. Iterating (H_b/√h)∂_ψ thus gives the claimed symbol bounds. With U=a⁶V(q+S)² and A=m+R/a, rationalization gives

    J = 2√3 M a^(3/2) U / [(C+P)(√(A+C)+√(A+P))].

For each fixed i,j, ∂_q^i ∂_P^j U=O(a^(−6−3i/2)). A P derivative reaching the potential introduces a derivative of S at cost at most a^(3/2) per extra field derivative. The denominator stays separated from zero and its reciprocal has bounded derivatives on the strip. This gives q′=O(a^(−9/2)) and even P′=O(a⁻⁶). In particular replacing P(n) by C_∞ in the final displacement changes it by only O(a^(−9/2)).

For uniformity take a closed inner rectangle strictly inside the late rectangle. The integral of the supremum of the vector field on the larger rectangle is eventually smaller than the gap, ruling out a first exit. Shrink the initial neighborhood to have compact closure mapped into the inner rectangle at that finite epoch. All finite-epoch variations are then bounded. For X=(J_P,−J_q), the first variation solves T′=DX T with ∥DX∥≤K exp(−9n/2). Gronwall bounds T, and integrating T′ gives uniform Cauchy tails. At order k the same linear equation has an additional sum of D^j X, j≥2, applied to lower variations. Each summand is uniformly integrable by induction. This justifies passage to the derivative limit locally at every fixed order, with no claim uniform up to P=0 or the past endpoint.

The finite determinant is one in (Y_i,P_i) and stays one in the limit. In (Y_i,v_i) it acquires the positive Jacobian above. The inverse function theorem gives a local chart (q_∞,C_∞), hence both signs of an abundance error and one free position along the matched level. This gives no separate sign for either partial derivative of C_∞, global range theorem or probability of matching. With fixed m,R an entire H(a) instead determines ρ=3M²H²−m/a³−R/a⁴, v²=−(ln ρ)′/3 and V=ρ√(1−v²). Inverting the decreasing potential and choosing positive v fixes the orbit. The comparison at equal ordinary density can use the invariant ratio C_∞/m.

## Prior art and judgments

[Sen, §§2.2 and 3.2](https://arxiv.org/pdf/hep-th/0209122) supplies the square-root Hamiltonian and gravitational constraints. [Abramo and Finelli, §§3 and 5](https://arxiv.org/pdf/astro-ph/0307208) describe dust behavior for steep inverse powers and an initial-condition dependent correction in a fluid background. [Féjoz, Knauf and Montgomery, §§4–5](https://arxiv.org/pdf/2103.13717) give a methodological precedent for canonical comparison flows and locally uniform derivative limits in classical scattering. Their particle hypotheses do not establish the cosmological bounds. I found no identical fixed-launch rank result for this self-gravitating two-fluid reconstruction. Credit the application and keep the novelty claim narrow.

- **Empirical viability remains open** against flat ΛCDM. This classical homogeneous limit supplies no measured residual or demonstration of future effective-theory control.
- **Predictive superiority is unsupported.** GR with the identical reconstructed square-root scalar ties at equal inputs. No withheld observation tests the asymptotic abundance. The result excludes dynamical selection on an open set for this replacement only.
- **Explanatory superiority is unsupported.** Common inputs include Einstein gravity, minimally coupled ordinary fluids, their charges and the scale convention. Flat ΛCDM supplies a vacuum density. The local model sets it to zero, adds a rolling scalar and fixes its potential using a dark scale and transition calibration with spectator densities matched to the actual state. The change to Y reproduces the same result in ordinary scalar GR at identical cost. One preparation condition survives for abundance, and the full history also fixes the remaining position. No new law selects those data or derives the original winding constraint. The finite-volume support question and the [future cutoff](../../research/172-restricted-future-window.md) remain separate.
