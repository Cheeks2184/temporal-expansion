# Independent linear sound-speed crossing replay

**Scope and registered question.** This is an independent numerical replay of the LV2/D42 simple crossing specified in the final paragraph of `ROADMAP.md` at b21788d. It asks whether the exact two-fluid linear transport, launched with a forward dark mode and zero radiation pair at entry, agrees with the finite-window quadratic-phase estimate. The requested finite demonstration passes when the doubled-resolution change is below 1% and the largest-k amplitude error is below 15%. The required material band is a separate physical condition.

## Background and equations

I set $M^2=1$, $a_*=1$, and $\mathcal H_*=1$. Equal densities and the Friedmann equation give $\rho_{d*}=\rho_{r*}=3/2$. I expanded the restricted background as

\[
 c^2(a)=(1+2a^6)^{-1},\quad
 \rho_d(a)=\frac32\sqrt{\frac{3}{1+2a^6}},\quad
 \rho_r(a)=\frac{3}{2a^4},
\]

with $h_d=\rho_d(1-c^2)$, $h_r=4\rho_r/3$, and $b=-3c^2$,

\[
 \mathcal H(a)=\sqrt{\frac{a^2(\rho_d+\rho_r)}{3}},\qquad
 g_j(a)=\frac{a^2 h_j}{2}.
\]

This has a simple crossing $c^2=s^2=1/3$ at $a=1,\eta=0$, with $g_{d*}=1/2$ and $|c'_*|=2/\sqrt{3}$. I obtained the incoming scale factor by integrating $a'=a\mathcal H(a)$ backward from the crossing.

For each $k\in\{512,2048,8192\}$, I used $\eta_i=-k^{-2/5}$ and $\eta_f=+k^{-2/5}$. At entry I set $u_i=1$, $v_i=i c_i$, and $z_i=w_i=0$. I integrated all four equations in note 275, recalculating $\Phi$ from its algebraic constraint at every RK4 stage:

\[
\begin{aligned}
\Phi&=-\frac{g_d u+g_r(z+3\mathcal H w/k)}{k^2+3g_r},\\
u'&=-kv+3\mathcal H b u+3g_r(w-v)/k,\\
v'&=kc^2u-\mathcal H v+k\Phi,\\
z'&=-kw,\qquad w'=ks^2z+2k\Phi.
\end{aligned}
\]

The fixed step was chosen so $k\Delta\eta\le\pi/64$, or 128 steps per $2\pi/k$ period; the doubled run halves that maximum step to $\pi/(128k)$. The backward background integration used the same step ceiling. These are fixed-step RK4 integrations, with no adaptive solver or external numerical library. I measured $A=|(z-iw/s)/2|$ at exit; the incident normalization is $u_i=1$.

For the registered leading estimate I evaluated the exact finite-window integral

\[
I_k=\left|\int_{-k^{-2/5}}^{k^{-2/5}}
\exp\!\left(i k|c'_*|\eta^2/2\right)\,d\eta\right|
\]

using composite Simpson quadrature with 20,000 equal panels, and formed $A_{F,k}=g_{d*}I_k/(ks)$, with unit dark amplitude at crossing. I used one thread for the computation.

## Results

| $k$ | $\eta_{\rm win}$ | standard RK4 $A$ | doubled RK4 $A$ | Fresnel $I_k$ | estimate $A_{F,k}$ | resolution change | error vs estimate |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 512 | 0.0824692444233 | 2.06862856972×10⁻⁴ | 2.06862860515×10⁻⁴ | 0.137185382572 | 2.32043020186×10⁻⁴ | 0.00000171% | 10.8515% |
| 2048 | 0.0473661427034 | 2.73012395806×10⁻⁵ | 2.73012401458×10⁻⁵ | 0.0683446206562 | 2.89004773927×10⁻⁵ | 0.00000207% | 5.53360% |
| 8192 | 0.0272047051030 | 3.11672004354×10⁻⁶ | 3.11672012768×10⁻⁶ | 0.0303743458332 | 3.21105409117×10⁻⁶ | 0.00000270% | 2.93779% |

At the doubled resolution, the endpoint scale factors (a_f) were 1.08412121072, 1.04791796578 and 1.02738802610, respectively; the corresponding entry scale factors were 0.919274456593, 0.953203281869 and 0.972981964695. The standard and doubled amplitudes agree far inside the registered 1% tolerance at all three wavenumbers. The largest-k result differs from its finite-window estimate by 2.94%, inside the registered 15% tolerance. Thus the numerical part of the finite crossing criterion passes.

## Qualifications and disposition

This is a **computed, conditional finite-window result** for the specified flat expanding background, linear equations, initial state and three comoving wavenumbers. It is not a continuum asymptote, an empirical amplitude, or a test of nonlinear packet scattering. The calculation does not establish that a physical material-theory band includes every reported $k/a$ and both sound frequencies over these intervals. The registered physical-band prerequisite therefore remains open; do not interpret the numerical threshold pass as a physical cutoff validation. The comparison uses the prescribed zero-radiation initial pair, not the gapped-interval graph $Z=TX$ of note 275.

Preflight read `/proc/meminfo` and the cgroup-v2 ancestors of the current T3 process. Host `MemAvailable` was 10,329,876 kB. `app-t3code.slice` used 3,879,796,736 bytes; its `app-t3code-agents.slice` child used 3,881,127,936 bytes under `memory.max=11,895,877,632`, with `memory.events` reporting `oom 0`, `oom_kill 0`, and `oom_group_kill 0`. The first query through the system manager did not expose the user-session slice counters, so I read the actual cgroup files directly. The environment had `/usr/bin/python3` but no `python` alias or SciPy; after those command-level availability errors, I ran the self-contained Python 3 integrator and quadrature described above. No process denial or OOM occurred.
