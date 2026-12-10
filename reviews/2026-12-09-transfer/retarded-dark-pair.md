# Independent replay: retarded scalar-potential exchange

**Scope and relevance.** This replays only the frozen canonical potential channel for the fixed quartet of [note 401](../../research/401-early-tensor-exchange.md), as the unresolved scalar subchannel adjacent to [note 403](../../research/403-hard-einstein-radiation-response.md). The relevant ledger entry is note 403 / row `LV2/P1`: the result can replace “the potential-exchange part of the normalized retarded output is uncomputed” with a conditional computed subchannel. It cannot close the full outgoing-observable question. Relevance is **supporting**, not decisive; novelty is a **corollary** of the standard retarded oscillator and tree exchange calculation.

## Setup and factors

Use matter proper time, unit canonical kinetic coefficient, and the luminal massless limit. Let the independent incident amplitudes be $A_1,A_2,A_{-3}$, with waves $A_j e^{i\mathbf k_j\cdot\mathbf x-iEt}$ for $j=1,2$, and $A_{-3}e^{-i\mathbf k_3\cdot\mathbf x+iEt}$. Differentiate the output three times with respect to these amplitudes at zero amplitude. The selected spatial mode is

\[
\mathbf k_4=\mathbf k_1+\mathbf k_2-\mathbf k_3=(0,-1,1)k_0,
\qquad E=\sqrt2 k_0.
\]

At leading order the potential derivatives are $g=V'''=24H^3/\sqrt F>0$ and $\lambda=V''''=-216H^4/F<0$, with $F=\rho+p$. From $\ddot q-\nabla^2q+V'(q)=0$, the pair source for a distinct pair is $-g A_iA_j$; there is no extra factor of two. At third order the source from a pair is $-g q_k q_{ij}^{(2)}$. The direct quartic source per product of the three distinct input amplitudes is $-\lambda$, since $3!$ permutations cancel the $1/3!$ in the field equation. These signs matter: the contact force $-\lambda$ is positive.

For $z=Et$, write $b=\Omega/E$ for the pair's signed drive and $d=\omega/E$ for its free frequency. The three unordered pair channels have

| Pair | \(b\) | \(d\) | \(d^2-b^2\) |
|---|---:|---:|---:|
| \(1,2\) | 2 | \(\sqrt2\) | -2 |
| \(1,-3\) | 0 | 1 | 1 |
| \(2,-3\) | 0 | 1 | 1 |

For each pair,

\[
R_{b,d}(z)=\frac{e^{-ibz}-\cos(dz)+i(b/d)\sin(dz)}{d^2-b^2},
\quad R''+d^2R=e^{-ibz},\quad R(0)=R'(0)=0,
\]

so its generated field, divided by its two incident amplitudes, is $-gR/E^2$. This is the exact retarded solution, including the freely oscillating terms produced by the zero pair data. In particular, each static difference pair has $R=1-\cos z$, not just its constant particular solution.

For the outgoing oscillator $\ddot y+E^2y=S$, with zero third-order data, use the canonical phase-space readout

\[
C(T)=\frac{e^{iET}}{T}\bigl(\dot y(T)-iEy(T)\bigr)
     =\frac1T\int_0^T e^{iEt}S(t)\,dt.
\]

It removes the free negative-frequency output exactly and normalizes the positive-frequency response to a unit resonant force. Thus \(C_{\rm contact}=-\lambda\), and the pair contribution is

\[
C_{\rm pair}=\frac{g^2}{E^2}\sum_{(b,d)}\frac1N\int_0^N e^{ibz}R_{b,d}(z)\,dz,
\qquad N=ET.
\]

The constant, stationary pieces sum with signs \(-1/2+1+1=3/2\). Therefore

\[
\frac{C_{\rm pair}}{C_{\rm contact}}\longrightarrow
\frac{g^2}{-\lambda E^2}\frac32=+\frac4{h^2},\qquad h=E/H.
\]

The potential exchange is **constructive** with the contact in this convention; it does not cancel it. This agrees in magnitude with note 401 and fixes the previously unstated relative sign.

## Exact finite-time result and resonance check

Set \(\alpha=(1-\sqrt2)/2\), \(\beta=(1+\sqrt2)/2\), and

\[
F_N(\nu)=\frac{e^{i\nu N}-1}{i\nu N}.
\]

Direct integration of the exact retarded solutions gives

\[
s(N)\equiv\frac1N\int_0^N\left[e^{2iz}R_{2,\sqrt2}(z)+2R_{0,1}(z)\right]dz
=\frac32+\frac12\{\alpha F_N(2+\sqrt2)+\beta F_N(2-\sqrt2)\}-2\frac{\sin N}{N}
\]

and hence

\[
\frac{C_{\rm pair}}{C_{\rm contact}}=\frac{8}{3h^2}s(N).
\]

Using \(|F_N(\nu)|\le2/(|\nu|N)\),

\[
|s(N)-3/2|\le\frac{2+3\sqrt2/2}{N}=\frac{4.1213204\ldots}{N},
\quad
\left|\frac{C_{\rm pair}}{C_{\rm contact}}-\frac4{h^2}\right|
\le\frac{8}{3h^2N}\left(2+\frac{3\sqrt2}{2}\right).
\]

This is a sharper bound than the conservative $(4+3/\sqrt2)/N=6.1213204\ldots/N$ recorded in note 404; that larger bound is also valid. Each static channel is bounded by $1/N$ from its exact $-\sin N/N$ correction, rather than $2/N$. The sharper relative error bound is $(4/3+\sqrt2)/N$. At $N=100\pi$ (50 carrier cycles), it is $0.875\%$; the exact normalized ratio is

\[
\frac{C_{\rm pair}/C_{\rm contact}}{4/h^2}
=1.00218244321+0.00264103995i,
\]

whose complex difference from unity is $0.343\%$. The example can remain in the frozen hierarchy by taking $h$ sufficiently large; for instance, $h=10^8$ at the illustrative epoch in note 401 satisfies its phase-drift conditions and leaves $xh^4\ll1$ and $E\ll E_2$.

There is **no intermediate on-shell coincidence**: the retarded pair denominators $d^2-b^2=(-2,1,1)$ stay away from zero. In the conventional $\Omega^2-\omega^2$ sign they are $(2,-1,-1)E^2$, as in the prior quartet replay. The stationary pair pieces do have the expected external coincidence: after multiplying by the remaining arm, each drives exactly $(\omega_4,\mathbf k_4)=(E,\mathbf k_4)$, producing the common $T$-growth removed by the normalized readout. The free transients do not coincide with that outgoing frequency: their readout detunings are $2\pm\sqrt2$ for the sum pair and $\pm1$ for each difference pair. The static-pair transient remains finite and is the $-\sin N/N$ term above.

## Scope, physical transfer, and prior art

This is an initial-value coefficient in a frozen canonical scalar control, with incident plane waves present at $t=0$, a square interval, and independently zero second- and third-order scalar data. It is not an adiabatic in-state scattering amplitude or a measured cosmological observable. The Fourier phase and the fixed-time hypersurface are coordinate choices; no relational detector, radiation-worldline tag, clock coupling, lapse/shift solution, or constraint-compatible nonlinear initial data has been supplied. A physical transfer must include the metric constraints, kinetic and rolling-background vertices, induced radiation and its free sound, and the normalization/readout on a common physical preparation. The reconstructed canonical quintessence control has the same leading $g,\lambda$; flat $\Lambda$CDM supplies no analogous rolling dark incident mode. None of this subchannel changes empirical viability or explanatory cost.

Prior art establishes the ingredients, not this specialized finite-time number: scalar four-point calculations decompose into quartic contact and two-cubic exchange contributions (for example [Chen et al., ghost-inflation trispectrum](https://arxiv.org/abs/1004.1776)); preferred-frame scalar scattering and cosmological scalar perturbation actions are discussed in [Baumann et al.](https://arxiv.org/abs/1502.07304) and [Garriga and Mukhanov](https://arxiv.org/abs/hep-th/9904176). The project’s [note 171](../../research/171-restricted-finite-angle.md) already records the corresponding infinite-duration hard-exchange power count. A bounded search of those cited lines and exact-phrase web searches found no direct calculation of this quartet with zero retarded pair data and the canonical finite-time readout. That is a scoped novelty statement, not an exhaustive literature claim.

## Reproducibility and environment

- **Workspace revision:** 620f203b97b6a2d905f2aa76e85342392e352ad3 (the replay base). At close, shared HEAD was d65d906263e1c59dbe05642d403656b686c0fb00; the intervening diff adds note 404 and leaves notes 401 and 403 unchanged. The shared worktree also contained in-progress edits to README.md, ROADMAP.md, STATUS.md, and ledgers/claims.md, plus a pre-existing deletion under reviews/2026-12-08-primary-fit/; this replay did not alter them. Note 404 was inspected as context.
- **Exact check:** Python standard-library composite Simpson quadrature of the retarded pair integrand (N=200000, $ET=100\pi$) versus the displayed closed form. Absolute complex difference was $4.25\times10^{-15}$. The first attempt used unavailable cmath.expm1; replacing it with (cmath.exp(1j*nu*L)-1) passed. Single process, no numerical threads.
- **Workdir:** `/home/joshua/.t3/worktrees/temporal-expansion/t3-caa9e3fd-915f67f8e8dc2306`.
- **Cgroup:** resolved from `/proc/self/cgroup` to `/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/app-t3code.slice`. Entry `pids.events` was `max 30487153`, `pids.current=142`, `pids.max=2769`, `memory.current=3884072960`, `memory.max=max`; exit event counter remained `max 30487153`, with `pids.current=137` and `memory.current=3895222272`. No PID-event increment occurred.

The independent result is conditional and computed. It narrows one supporting scalar subchannel; the full constrained outgoing observable and the early-domain assessment remain open.
