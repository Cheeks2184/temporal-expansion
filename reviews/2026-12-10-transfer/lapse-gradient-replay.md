# Independent check: clock-normal acceleration on a static torus

**Question and ledger relevance.** This pass can change LV2/P4's *conditional derivation* assessment: at fixed physical shift charge, winding, external geometry, and nonzero physical wavenumber, does the operator \(+\beta\sqrt{-g}\,a_\mu a^\mu/2\) change the mode readout, and is the sign fixed? The calculation contains no observations and cannot change empirical viability. It is supporting for P4, not a new cosmological prediction.

**Revision and artifact.** The job began at immutable base `3f3f0c30ce242c92cbbfd13e48d042e21d00bbc9`. The standalone replay is [lapse_gradient_replay.py](lapse_gradient_replay.py), SHA-256 `bcbe5970bfe4f48813fdd38f024507c6e517bacaa62761b6f2ecafde41e00a06`. A shared-worktree commit advanced HEAD to `4b465db61cb9799a619b446b763eb99eb602c4a8` during this pass; the two assigned starting notes, `research/419-clock-mode-matching.md` and `research/131-induced-volume.md`, have no diff between the job base and that later HEAD. The replay imports no project code and uses only the Python standard library.

## Reconstruction

Use signature \((-+++ )\), a prescribed static flat torus, its proper time \(\tau\), and \(\phi=\mu\tau+\eta\). With \(S=\sqrt{-X}\), the exact clock normal is \(u_\mu=-\partial_\mu\phi/S\). Its first-order spatial acceleration is

\[
a_i=-\frac{\partial_i\dot\eta}{\mu}+O(\eta^2),\qquad a_0=O(\eta^2),\qquad
a_\mu a^\mu=\frac{|\nabla\dot\eta|^2}{\mu^2}+O(\eta^3).
\]

Thus the term contributes \(+\beta|\nabla\dot\eta|^2/(2\mu^2)\) to the quadratic Lagrangian. Combining it with the tree-level fixed-charge action from note 419 gives, for a unit-normalized eigenmode of physical Laplacian eigenvalue \(k^2>0\),

\[
L_k^{(2)}=\frac12\left(K+\frac{\beta k^2}{\mu^2}\right)\dot q^2
-\frac12Kc^2 k^2q^2,\qquad
\omega_\beta^2=\frac{Kc^2 k^2}{K+\beta k^2/\mu^2}.
\]

The homogeneous operator vanishes, so it does not change the tree-level fixed-sector relation \(Q=V\lambda F'(\mu)\) or its physical proper-time rate \(\mu\). At quadratic order, the added term's contribution to the integrated shift charge is also a periodic spatial divergence and vanishes on the torus. The multiplier/label equation in note 419 is unchanged because this operator depends on \(g\) and \(\phi\), not the reference labels; its nonzero-mode solution remains \(\nabla\cdot\xi=F'\dot\eta/(s\mu)\).

The replay does not assume this linearization for its action-Hessian check. It finite-differences the exact normalized \(u_\mu\) at \(\eta=0\), \(\dot\eta=e(x)\), with \(e=\sqrt2\cos(3x)\), and compares the symmetric second difference of \(\int a^2/2\) against the predicted modal Hessian. It separately evolves the resulting discrete one-mode quadratic action with single-threaded RK4 and reads its proper-time phase from cubic-Hermite-interpolated upward zero crossings. The centered periodic derivative has \(k_{\rm eff}=\sin(k\Delta x)/\Delta x\); no parameters are fit.

## Results

Dimensionless inputs were \(A=3.5,b=0.7,W=1.4,V=1,Q=0.8\), torus side \(2\pi\), and matching coefficient of note 419 set to its base value zero. The fixed-charge solution recovered \(Q=0.8\), with \(\mu=0.473492491439\), \(c=0.46402264161\), and \(K=6.15733501112>0\). These values were held fixed as \(\beta\) changed.

The exact-normal Hessian converged toward \(\beta k_{\rm eff}^2/\mu^2=15.8521429121\): relative errors were \(6.696\times10^{-4},1.673\times10^{-4},4.182\times10^{-5},1.045\times10^{-5}\) as perturbation size decreased from \(0.01\) to \(0.00125\). The discrete longitudinal label lift satisfied the multiplier constraint to maximum residual \(1.05\times10^{-13}\). The integrated quadratic \(\beta\)-correction to total shift charge was zero to numerical precision.

Measured phase frequencies for \(\beta=+0.4\) stayed below the same-sector \(\beta=0\) values and saturated, while the baseline remained linear in \(k\):

| Mode \(n\) | \(\omega_0\) | \(\omega_{+0.4}\) | Ratio |
|---:|---:|---:|---:|
| 1 | 0.464020 | 0.408585 | 0.8805 |
| 2 | 0.928022 | 0.631587 | 0.6806 |
| 4 | 1.855904 | 0.781805 | 0.4213 |
| 8 | 3.710691 | 0.839663 | 0.2263 |
| 16 | 7.412442 | 0.856252 | 0.1155 |
| 32 | 14.753496 | 0.860555 | 0.0583 |

The truncated-action asymptote is \(\omega_\infty=\mu c\sqrt{K/\beta}=0.862022625\); the measured \(n=32\) value is 0.17% below it. At \(n=1\), the sign control gave \(\omega_{-0.4}=0.550596312>\omega_0=0.46401973>\omega_{+0.4}=0.408584905\). For the negative coefficient, the modal kinetic term reaches zero at \(\beta=-1.38046191\); below that pole the mode has a wrong-sign kinetic term. Positive \(\beta\) preserves positive kinetic and gradient terms for every tested mode.

Numerical convergence was observed independently. Halving the time step from 0.08 to 0.02 reduced measured-versus-discrete frequency error from \(4.13\times10^{-8}\) to \(1.61\times10^{-10}\). Doubling the spatial grid from 24 to 384 points reduced fixed-\(k=3\) measured-versus-continuum error from 2.036% to 0.00722%, with second-order convergence.

## Prior art, scope, and disposition

The square-root \(P(X)\) kinetic Hessian and scalar cone are standard results; note 419 credits Garriga and Mukhanov, *Perturbations in k-inflation* (1999), arXiv:hep-th/9904176. Its covariant constrained/reference-field setup credits Barvinsky, Kolganov, and Vikman (2020), arXiv:2011.06521. This replay's contribution is a separate exact-normal Hessian reconstruction plus measured phase and label-lift regression for the added acceleration term. It is a computational regression, not a new formal proof or independent empirical result.

**Disposition:** conditional P4 support. At fixed \(Q,W,V\), positive \(\beta\) adds a positive momentum-dependent kinetic term and lowers the physical nonzero-mode frequency without recalibrating \(\mu\); negative \(\beta\) reverses the shift and can create a kinetic-sign failure. The large-\(k\) freezing is only a property of this truncated operator. No EFT validity band, interaction cutoff, metric perturbations, tensor-shear operators, ordinary-matter response, or expanding background is included, so it does not establish a cosmological frozen spectrum or an observational limit.

**Validation.** From the worktree root, `python3 -B reviews/2026-12-10-transfer/lapse_gradient_replay.py` passed on the final artifact. Earlier runs of that same command failed because the initial finite-amplitude action probes stopped at relative Hessian error 0.002684, and then because the last spatial grid (N=192) remained just above the unchanged 0.0002 error bound (0.0002892). Refining the probe amplitudes and adding N=384 resolved both without relaxing thresholds. `python3 -m py_compile reviews/2026-12-10-transfer/lapse_gradient_replay.py` also passed before those numeric-grid refinements; the final successful direct run parsed and executed the final file. Before/after resource snapshots for the final run: `pids.events` stayed `max 30487153`, `pids.current` 498→510, `pids.max` 2769, and `MemAvailable` 10,508,188→10,533,164 kB. No fresh process-limit denial was recorded.
