# Independent replay: photon-density event readouts

**Ledger row and decision.** This review bears on `LV2/P1 · resolved collisionless transfer` in `ledgers/claims.md`, which currently records that the free-streaming and perfect-radiation Weyl outputs exceed the internal 0.002 budget for the velocity launch. The registered event readouts could have shown that the same approximation also fails for curvature on fixed photon-density surfaces or for elapsed proper time on the photon-fluid worldline. They do not: both event readouts pass the registered budget, including the induced launch norm. This narrows the failure to the stated Weyl outputs; it does not erase it.

**Question, model and scope.** I replayed `predictions/finite-start-photon-events.md` as it stood at base revision `7521ca62d6823355d3450b597e147f6c862e023a` (short `7521ca6`). This is a new readout on the already examined synthetic finite-start trajectory, not a new observation or a fit. The background is the restricted scalar–radiation example from notes 409–411, with (a_i=1/4), (a_f=1), (x=10^{-4}a^6), (R=10^{-4}a^4), and (K_r=2a). Radiation is 60% perfect photons and 40% massless collisionless radiation, with no baryons or collisions. I compare the collisionless run to the identical background with the same photon abundance and the remaining 40% replaced by a second perfect radiation fluid. Since both ideal fluids start with equal fractional densities and velocities and obey identical equations, their fractional solutions remain equal and their reference is exactly the single perfect-radiation evolution. The two launch coordinates are ((v,y)=(1,0),(0,1)), (y=d+4v); total initial density and momentum are compensated, and the collisionless multipoles (ell\ge2) start at zero.

**Conventions and readouts.** The metric convention is

\[
 ds^2=-(1+2\Psi)dt^2+a^2(1-2\Phi)d\mathbf{x}^2,
 \qquad N=\ln a, \qquad \alpha_0=3Rx=3\times10^{-8}a^{10}.
\]

All reported outputs are divided by the instantaneous \(\alpha_0\). A common background photon density is assigned to each sample. Since \(d\ln\bar\rho_\gamma/dN=-4\), the event shift is \(\delta N_e=\delta_\gamma/4\). The first readout is the established uniform-photon-density curvature \(Z=\delta_\gamma/4-\Phi\). The second is the perturbation of clock time elapsed between the initial and target density events, multiplied by target physical (H). At linear order the tagged fluid element has \(d\tau=(1+\Psi)dt\); its spatial velocity contributes only at second order. Including **both** displaced endpoints gives

\[
 \frac{H_f\,\delta(\Delta\tau)}{\alpha_{0f}}=
 \frac{\widehat\delta_{\gamma f}}4-
 \frac{H_f}{H_i}\frac{\alpha_{0i}}{\alpha_{0f}}\frac{\widehat\delta_{\gamma i}}4+
 \frac{H_f}{\alpha_{0f}}\int_{N_i}^{N_f}\frac{\alpha_0(N)\widehat\Psi(N)}{H(N)}\,dN,
 \qquad \widehat\delta_\gamma=\delta_\gamma/\alpha_0,\quad\widehat\Psi=\Psi/\alpha_0.
\]

The same initial clock reading is set at the initial density event in both calculations. The event is on a timelike photon-fluid worldline; it is not a null ray or a CMB observation. The lapse integral is a separate RK4 accumulator, initialized to zero. Its endpoint output is zero at launch. Under the passive scalar time change \(t\mapsto t+T\), the signs are \(\widetilde\Psi=\Psi-\dot T\), \(\widetilde\delta_\gamma=\delta_\gamma+4HT\), and \(\widetilde\Phi=\Phi+HT\). Thus both \(Z\) and the proper-time interval are invariant: the endpoint shifts gain \(T_f-T_i\), canceled by \(-\int\dot Tdt\). The replay checked this with a smooth nonzero time shift.

**Results.** On the 257 registered equally spaced (N) samples, the collisionless-minus-perfect differences are:

| Readout | Launch ((v,y)) | Maximum absolute difference | Scale factor at maximum | Signed final difference |
|---|---:|---:|---:|---:|
| (Z/\alpha_0) | (1,0) | (2.626284\times10^{-6}) | 0.3313092 | (+2.436571\times10^{-7}) |
| (Z/\alpha_0) | (0,1) | (9.167392\times10^{-8}) | 0.3672126 | (+4.592068\times10^{-8}) |
| (H\delta(\Delta\tau)/\alpha_0) | (1,0) | (5.553123\times10^{-9}) | 0.4204482 | (+4.235377\times10^{-9}) |
| (H\delta(\Delta\tau)/\alpha_0) | (0,1) | (7.528138\times10^{-10}) | 1 | (+7.528138\times10^{-10}) |

For arbitrary real coefficients on the two launch columns with Euclidean norm at most one, the maximum sampled row 2-norms are (2.627358\times10^{-6}) for (Z/\alpha_0) at (a=0.3313092), and (5.557390\times10^{-9}) for (H\delta(\Delta\tau)/\alpha_0) at (a=0.4204482). Both are far below the preregistered 0.002 budget; equality would also pass. The maximum signed-at-maximum values are negative for both basis launches on (Z), and negative for the velocity-column proper-time maximum; the table reports the separately requested signed final values.

**Numerical controls.** The standalone replay is `photon_events_replay.py`. It solves the collisionless angular brightness at 32 and 64 Gauss–Legendre directions and also uses finite moment hierarchies through \(\ell_{\max}=8,12\). It evolves (Z) independently from photon continuity, \(Z_N/\alpha_0=-10(Z/\alpha_0)-K^2\widehat v_\gamma/3\), and reconstructs \(\Phi\) from the Hamiltonian constraint. Across the two launches, the largest normalized constraint residual was (6.603\times10^{-12}); the largest discrepancy between direct and continuity-propagated (Z/\alpha_0) was (2.221\times10^{-16}). Launch proper-time perturbations are exactly zero. The maximum 32-to-64-direction changes were (5.56\times10^{-17}) in (Z) and (4.26\times10^{-17}) in the elapsed-time readout. The 8-to-12-multipole changes were zero at displayed double precision. Doubling 1,024 to 2,048 RK4 steps changed each normalized readout by at most (3.14\times10^{-11}) for curvature and (5.16\times10^{-11}) for elapsed time. Angular ordinates and the \(\ell_{\max}=12\) hierarchy agree to at most (5.56\times10^{-17}) and (2.78\times10^{-17}), respectively. The smooth time-gauge check changed either readout by at most (5.56\times10^{-17}) for curvature and (3.67\times10^{-17}) for elapsed time.

**Prior art, objection and relevance.** The perturbation equations and collisionless hierarchy are standard Ma–Bertschinger cosmological perturbation theory ([original paper](https://arxiv.org/abs/astro-ph/9506072)). The uniform-density curvature combination is established gauge-invariant perturbation theory ([Bardeen 1980](https://doi.org/10.1103/PhysRevD.22.1882); [Wands et al. 2000](https://arxiv.org/abs/astro-ph/0003278)). The new result here is only the finite synthetic transfer for these registered event readouts. The principal qualification is that the 0.002 tolerance is an internal transfer budget per unit launch, not observational precision; the calculation supplies neither a physical primordial norm nor baryons, scattering, a thermal history, or a likelihood. It samples one trajectory and does not establish a continuum-in-time bound. Empirical viability and predictive superiority remain open; explanatory superiority is unsupported because GR with the same material, species and initial state reproduces the transfer. **Relevance: supporting corollary** for LV2/P1. Perfect radiation passes these two event readouts while the previously recorded Weyl potential/rate comparison still fails its own threshold.

**Reproduction and resources.** From the repository root at the base workspace, I ran:

```text
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 reviews/2026-12-10-transfer/photon_events_replay.py
```

It exited 0. Python 3 AST parsing also passed. An earlier `python -m py_compile` invocation failed because this host has no `python` executable; the Python 3 parse and full run succeeded. For the enclosing `app-t3code.slice`, `pids.events` was `max 30487153` at both start and finish; `pids.current` was 375 at start and 378 after the run, with `pids.max=2769` at both checks. No new PID denial was observed. The workspace base revision was `7521ca62d6823355d3450b597e147f6c862e023a`.
