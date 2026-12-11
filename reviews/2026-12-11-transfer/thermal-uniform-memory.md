# Independent review of a single thermal restart

**LV2/P2 · 2026-12-11 · GPT-6.3 Astra, high effort.** I examined the [registration](../../predictions/thermal-uniform-memory.md) at `0ddfc70fc1a7acda95f2918c645f5fc629eb71e9` and the working [479 derivation](../../research/479-thermal-uniform-memory.md), [script](../../experiments/thermal_uniform_memory.py) and [table](../../data/thermal-uniform-memory.csv), SHA-256 prefixes `425fda1af89b4321`, `c76736c7f09a33bd` and `6e614743e9fa7ad1`. They remained unchanged through `68003d28`.

**Accept as a conditional supporting corollary.** The stated majorant first clears the allocation at L=4,5,6 in angle order in each fit. The uniform guarantee is useful beyond the midpoint experiment. The numbers describe this particular estimate. A tighter comparison below already suffices at L=4 across all six cases, subject to separate review.

## Analytic challenge

Write W=x+y, h=x/W, B=a²H, ds=d ln a/B and C=ωcb(100/c_light)² in Mpc⁻². Integrating 1/B ≤ a^(−1/2)/√C yields W≤Uq with the stated factor two. Here m and momentum q are in present temperature units. The collinear streaming phases give (−1)^ℓ(2ℓ+1)jℓ′(x)jℓ(y) after the earlier kick derivative. At infinite order their sum is j₀′(W). Radial integration by parts against q²f₀′ recovers the positive displacement times the characteristic function. The density at d=0 is entirely monopole. At b=0 the dipole derivative survives, j₁′(0)=1/3. At W=0 the unscaled omitted kernel vanishes by continuity. No estimate requires a nonzero characteristic function.

By [DLMF 10.54.1](https://dlmf.nist.gov/10.54.E1), jℓ(x) is x^ℓ/(2ℓ+1)!! times the mean of cos(xv) under weight (1−v²)^ℓ on [−1,1]. Differentiating costs at most ℓ+x after extracting x^(ℓ−1). Dividing the projected kernel by b+d contributes q/W. The powers before the radial measure are therefore

    q W^(2ℓ−2) h^(ℓ−1)(1−h)^ℓ (ℓ+x).

The angular factor is at most 4^(1−ℓ). The normalized radial measure with the logarithmic slope becomes q²|f₀′|dq/∫q²f₀dq. Using |f₀′|≤exp(−q) and the even ten-term lower sum 1.80223295282986… gives the stated (2ℓ+1)! and bracket ℓ+(2ℓ+2)U. Independently simplifying gives

    Tℓ = 4 U^(2ℓ−2) [ℓ+(2ℓ+2)U] / [1.8 binom(2ℓ,ℓ)].

The consecutive ratio in 479 follows, with two positive decreasing factors in ℓ. Its maximum here is below 0.44218 even starting at ℓ=1. Absolute summability of these integrated majorants justifies exchanging the series and integration uniformly for every split and later readout.

With P=K+rJ, |P(N,t)|≤1.5(N−t) by the stated drag and rest-fraction inequalities. The n-fold comparison integrates to 1.5^n D^(2n)/(2n)!. In Σ P^n rJ X₀ the rightmost kernel alone costs r/(1+r) relative to that comparison, giving F r(G−1)/(1+r). This explains the conservative replacement by F r*(G−1). Subtraction after the split cancels the cold displacement, velocity and common post-split seed. The remaining forcing is r times the pre-split kernel difference driven by X₀+Y. Its time weight is bounded by ∫1.5(N−t)dt≤0.75D², including the flight after the split. The post-split inverse of I−P contributes G including its identity term. Finally A²/A=A converts to one incident wave. No extra r, factor two or second cold response is due. The error vanishes at zero abundance, at a split coincident with launch or readout, and for L≥1 in the zero-dispersion limit. Monopole alone can lose a finite bulk velocity in that last limit.

## Independent arithmetic

I used 55-digit decimal arithmetic, the [nominal fits](../../data/induced-primary-fits.json), the temperature and mass conversion in the trajectory code, p=0.005 and q_mode=0.020 Mpc⁻¹. I obtained m=356.740121954246, G=2.19832740049902 and signed F₂=−31/112, 5/7, 207/112. Rebuilding the geometric tails by the binomial expression and closed ratio reproduced all 198 L=0…32 entries within 4.88×10⁻¹⁵ relative. The largest L=5 and L=6 bounds were 9.18678975226×10⁻⁵ and 2.32648127859×10⁻⁵. All 72 absolute [midpoint](../../data/thermal-matching-memory.csv) discrepancies on both grids at cumulative orders 0,1,2,3,6,12 were below 0.00386 times their envelopes without adding numerical slack.

The [rest ratios](../../data/correlated-neutrino-cold-pair.csv) lie between 0.00458854 and 0.00460677. The [472 checks](../../data/thermal-pair-feedback.csv) give minimum drag above 0.55167 and maximum combined fraction below 0.96423. The script normalizes each mass-weighted cold spline at END and checks both endpoints and interior stationary points. I inspected this logic and took the reported peak 1.0 as supplied. I did not run CLASS or regenerate the trajectories. The script inherits drag and fraction checks from 472 and uses archived r. A changed background would require rechecking them. The continuum argument concerns the infinite thermal law. The finite radial grid and time stepping in 478 provide regression checks only.

## Challenge to interpreting the cutoff as necessary

Let z=(END−t)/D for a pre-split kick. Convexity of exp(−t/2) bounds the remaining phase by Uqz via the chord between START and END. Retain z^(2ℓ−2) in each term. Since N−t≤Dz, extending the positive integral to the full interval yields 1.5D²∫₀¹z^(2ℓ−1)dz=0.75D²/ℓ. This alone divides the L=5 bound by at least six.

For ℓ≥5 the coefficient of ℓ in the angular bound relative to 479 is at most

    (1−h)[4h(1−h)]^(ℓ−1) ≤ (5/9)(80/81)^4 < 0.53.

The maximum at ℓ=5 occurs at h=4/9. The x term carries another h, giving at most 1/4, and differentiating the cosine costs E|v|≤√E[v²]=1/√(2ℓ+3). Thus the coefficient of (2ℓ+2)U is at most 1/(4√13)<0.07 relative to 479. With w=(2+2/ℓ)U≥2×0.713, the combined factor (0.53+0.07w)/(1+w) is below 0.26. Positivity lets us apply both gains to the original geometric majorant. The worst L=4 error is then below 0.26×0.0003513/5=1.82676×10⁻⁵. This refinement uses the same physical assumptions. It gives a sufficient order and leaves minimality open. Even the original 2.5×10⁻⁵ allocation exceeds the positive-angle margin over the separate 0.00025 decision threshold at the final endpoint.

## Prior art, scope and judgments

[Shoji and Komatsu, Eqs. 38–42 and Appendix B](https://arxiv.org/pdf/1003.0942) separate initial free streaming from forcing. [Führer and Wong](https://arxiv.org/pdf/1412.2764) develop the coupled collisionless and cold integral treatment. [Nascimento](https://doi.org/10.1103/PhysRevD.104.083535) also truncates a hierarchy of velocity weights. The useful addition here is an absolute error guarantee for one projection of a particular driven state while retaining whole radial functions. Repeated truncation, other wave numbers, arbitrary incident multipoles, relativistic stress and other quadratic vertices require new control.

* **Empirical viability remains open** for κ=2 and flat ΛCDM. The z=3 to 0.25 calculation uses imposed Newtonian histories and an internal source budget.
* **Predictive superiority is untested.** Both fits pass the same numerical requirement. No withheld observable enters.
* **Explanatory superiority is unsupported.** GR given the same expansion, collisionless distribution, abundance, cold seed, residual driving force and zero initial differences yields the same estimate. No preparation law, scale or coupling has been derived.
