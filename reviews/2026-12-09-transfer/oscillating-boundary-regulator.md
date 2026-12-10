# Referee report on the oscillating boundary pointer

**Decision for LV1/D49.** Accept the conditional mathematical result at revision `5c64282490b85cf7b88b74e9153b152caa8b27c0`. An endpoint oscillator admits an unbounded sequence of classical stationary slabs with compatible, individually prescribed lags. Every unbounded stationary sequence at the fixed charges approaches the same positive lag strictly from above. A single prescribed lag and the specified freely varied lag each exclude such a sequence. Relevance is **supporting** and novelty is a **corollary** for this particular preparation. Independent reviewer: GPT-6.2 Astra, high reasoning effort. [Note examined](../../research/399-oscillating-boundary-pointer.md)

## Endpoint signs and sufficiency

I checked the global condition directly from construction A. Write \(Q=3M^2\int H^2V\,d\tau\), \(\Omega=\int V\,d\tau\), and \(S\) for the added oscillator principal action. On the local clock solution the two first-order matter actions vanish. The numerator is then \(-Q-\Delta\Omega+S\), so its quotient gives \(R\Omega=S-Q\). The integrated lapse equation gives \(Q=\int W\,d\tau+R\Omega\). Both signs follow from adding \(S\) to the numerator. [Construction A](../../manuscript/theoretical-synthesis.md#integrated-construction-a--one-material-count-and-a-normalized-clock-action)

At fixed endpoint volumes the material and apparatus endpoint form is

\[
D\,dT+J\,d(\Delta\theta)+p_f\,d\delta-E\,dT
=(A-E)dT+(p_f-J)d\delta .
\]

Here the elapsed dust reading is an independent boundary variable in the variation. It equals the proper duration on the local solution. Fixing the lifted lag leaves \(E=A\). With \(x_i=0\), the oscillator virial identity gives \(S=p_f\delta/2\). In particular, **the accumulated abbreviated action is** \(\int p\,dx=AT+p_f\delta/2\). Over a complete cycle \(\oint p\,dx=2\pi A/\omega\) and the full principal action over that cycle is zero. This clarifies the opening sentence of the note and preserves its equations.

Integrating the differentiated Friedmann equation gives

\[
\tfrac{2M^2}{3}(u-u_i)
=\int VW'\,d\tau+\int W\,d\tau+2R\Omega
=\int VW'\,d\tau+Q+R\Omega .
\]

Thus (1) is exactly \(Q+R\Omega=S\), since \(VW'=mJL(1-L^2)\). The argument reverses at positive four-volume. At a simultaneous phase and budget zero, integrate the expanding root, integrate both clock rates, and set \(x=X\sin(\omega\tau)\) from the initialized positive momentum. This reconstructs the two-state endpoint trajectory with the required displacement, energy and momentum. The local volume equation holds by differentiating the constraint wherever the speed is positive. All constructed zeros have positive speed, including at the final end. Since \(0<\delta<X\), they avoid the Dirichlet caustics \(\sin(\omega T)=0\). Interface stationarity equates the two pointer momenta under one quotient for the entire slab. The proof establishes stationarity, with no stability or minimizing property required.

## Continuity and the common root

On a compact rectangle with \(v\ge v_0>V_i\), put \(V=V_i+(v-V_i)y\), \(0\le y\le1\). Writing \(\rho=W/V\), one has \(\rho(V)+R\ge D(v-V)/(vV)\) even on the zero-terminal-speed face. Consequently \(d\tau/dy\le C(1-y)^{-1/2}\) there and everywhere on the rectangle, with finite \(C\) independent of \((v,u)\). This integrable majorant and pointwise continuity for \(y<1\) give joint continuity of duration, lag and the integral in (1). The apparatus choice \(X>\delta_{\max}\) keeps the arcsine and the outward momentum continuous on every face. [Uniform lag estimate](../../research/398-boundary-lag-pointer.md)

For the residual of (1), \(u=0\) leaves a strictly negative value. On \(u=B\), the integrated rolling term is at most \(2J\delta\), the momentum term at most \(\sqrt{2IA}\,\delta/2\), and \(u_i\le\sqrt{3V_i W_i}/M\) once \(R\le0\). Choose \(B\) first as in the note, then choose \(v_0\) sufficiently large for \(R\le0\) uniformly. This gives the strict positive sign on the opposite speed face. The phase residual is strictly negative at \(v_0\) for all sufficiently large cycle counts by compactness. On the upper volume face the uniform lower bound \(T\ge 2M(\sqrt v-\sqrt{V_i})/\sqrt{3A}\) eventually beats \((2\pi n+\pi/2)/\omega\). These are exactly the opposite-face hypotheses of Poincaré–Miranda, and strict signs place each zero in the interior. Bounded \(v\) would bound \(T\) on a compact rectangle, so the zeros escape to infinity. This gives existence for each sufficiently large integer cycle count. Uniqueness and continuous coverage of volumes or durations remain undetermined. [Zwirner's proof of the rectangle theorem, p. 132](https://www.numdam.org/item/RSMUP_1946__15__132_0/)

## All stationary branches and the single-lag challenge

The critical step is to remove the trial speed cap before excluding a fixed lag. For every stationary expanding slab, squaring the local initial speed gives

\[
u_i^2=3V_i W_i/M^2-3V_i^2W(v)/(M^2v)+(V_i u/v)^2.
\]

Hence \(u_i\le\sqrt{3V_iW_i}/M+(V_i/v)u\). Insert this in (1), use \(|p_f|\le\sqrt{2IA}\) and the uniform lag bound. The result bounds \((1-V_i/v)u\) independently of the crossing orientation and volume. Thus \(vR=M^2u^2/(3v)-W(v)\to-A\) for every sequence with \(v\to\infty\), even for apparatus constants below the sufficient amplitude threshold for existence.

On any fixed interior interval the lag integral converges to its value at \(R=0\). The same dust bound started at a larger initial volume \(b\) controls both tails by \(C b^{-3/2}\), uniformly to a turning endpoint. On a fixed subinterval the negative \(R\)-derivative of the positive lag integrand has magnitude bounded below as \(R\to0\). Thus the finite-slab lag gains at least \(c|R|\) over its zero-offset integral to \(v\), while the omitted zero-offset tail costs at most \(C v^{-3/2}\). Since \(v|R|\to A>0\), this proves eventual strict excess and convergence to \(\delta_\infty\). Strict excess suffices even if the lags fluctuate along the sequence. It excludes the only candidate constant lag. If lag and duration both vary, endpoint stationarity imposes \(p_f=J\) and \(E=A\), so \(I^2\omega^2\delta^2=2IA-J^2\). A positive right side selects one positive lag, and a nonpositive right side gives no positive rolling lag. This disposes of the free-lag alternative, including its threshold case.

**Independent numerical check.** With \(M=D=J=m=U=V_i=I=\omega=1\), I solved the phase equation for \(n=8\) and the original quotient \(Q+R\Omega-p_f\delta/2=0\) in \((v,u)\). Composite Simpson quadrature used \(V=v^{1-y^2}\) on \(0\le y\le1\), one numerical thread and no project experiment code. With 4,096 panels the common root gave \(v=1643.9249181\), \(u=1.57870924\), \(vR=-1.99949445\) and \(\delta=0.110739947\). Doubling from 2,048 panels shifted the speed by \(1.4\times10^{-7}\). Evaluating the quotient with the Dirichlet formula \(S=\delta^2\cot(T)/2\) gave absolute residual below \(2\times10^{-12}\) on the finer grid. Separately, \(V=t^{-2}\) on the infinite zero-offset history gave \(\delta_\infty=0.110623576\). The first quadrature trial on a volume-linear scale underresolved the small-volume lag and was discarded. This replay checks signs and numerical scales at one cycle count. The sequence claims follow from the estimates above.

## Physical inputs, baseline and prior art

**Empirical viability.** This is a classical flat, expanding minisuperspace boundary-value problem. It adds no expansion measurement or absolute goodness-of-fit test. **Predictive comparison.** Normalized Einstein gravity with the same first-order dust and rolling material, charges, winding, initial volume and final-volume ensemble has the same \(W\), clock rate and lapse equation. Adding the same endpoint action reproduces the one-form and the global quotient above, and hence the exact same existence and exclusion results.

**Explanatory comparison.** The model replaces a slab-dependent action intercept with one fixed oscillator law. It supplies the global normalization, matter and charge preparation, stable harmonic potential, inertia, frequency, initial pointer position and outgoing orientation, the lift and endpoint identification. Existence permits a compatible pair of final volume and lag for each sufficiently large cycle count. No laboratory rule in the note specifies that pair or assigns weights to the pairs. A finite-resolution preparation needs an actual state or sampling rule and a demonstration of concentration to claim selection. The equal-input baseline earns the same conditional simplification. Universal cancellation, a selected charge and response to a vacuum threshold within one history remain open.

**Continuous-coupling objection.** The dust reading and oscillator endpoint displacement are tied only through the outer data in this variation. Indeed the physical rolling lag grows strictly with proper time at every finite volume, whereas the pointer displacement reverses on each oscillation. Identifying both records at every cut is incompatible with these many-cycle trajectories. A gravitating oscillator or a material interaction enforcing continuous readout requires its own action, constraints and stress, followed by a fresh quotient calculation. This distinction matters already at the classical level. [Brown and Kuchař on continuously coupled reference dust](https://arxiv.org/abs/gr-qc/9409001v1)

**Prior art and disposition.** Davidson and Rubin derive the normalized Einstein functional and its separate global self-consistency equation in minisuperspace. Zwirner gives a primary proof of the continuous opposite-face zero theorem and cites Miranda's 1940 equivalence to Brouwer. A targeted search for normalized cosmology with a harmonic endpoint clock and prescribed lag found no earlier treatment of this specific coupled construction or strict lag excess. The novelty claim can rest on the specific boundary ensemble and exclusion. The classical oscillator identity, zero theorem and normalized-gravity mechanism are established ingredients. I find no mathematical correction needed for the stated result. The action terminology and the supply of compatible outer data should travel with any summary. [Davidson and Rubin, Eqs. 1–4](https://arxiv.org/pdf/1401.8113) · [Zwirner, 1946](https://www.numdam.org/item/RSMUP_1946__15__132_0/)
