# D40 conditional PR4 CamSpec foreground profile

Reviewed revision `b8da4fc` with GPT-6.2 Sol at high effort. D40 asks whether the registered lapse gain survives a change of Planck's high-multipole likelihood. This cell tests whether the three TT foreground amplitudes can be profiled exactly at each fixed set of slopes and gains. It uses the published Cobaya CAMB vacuum fixture and one prespecified displaced nuisance point on the same theory spectrum. Acceptance required agreement within $10^{-8}$ with native CamSpec on the staged inverse cache and within the registered 0.10 of the published fixture. A separate $0.001$ cache-versus-archive diagnostic failed. [Registration](../../predictions/primary-npipe.md) · [Instrument control](npipe-control.md) · [Cobaya fixture](https://github.com/CobayaSampler/cobaya/blob/v3.6.2/tests/test_cosmo_planck_NPIPE.py)

## Selected data and conditional objective

The 9,915 coordinates, in file order, are $143\times143$ TT at $\ell=30$–2000, $217\times217$ and $143\times217$ TT at $\ell=500$–2500, and co-added TE and EE at $\ell=30$–2000. All limits are inclusive. Select raw covariance rows and columns 1,371 through 11,285 (zero based) before inverting. This removes the inactive $100\times100$ spectrum and retains the full temperature–polarization cross-covariance. The corresponding block of the inverse of the entire matrix would have a conditional interpretation. [CamSpec release](https://github.com/CobayaSampler/planck_native_data/releases/tag/v1) · [Cobaya selection and cache](https://github.com/CobayaSampler/cobaya/blob/v3.6.2/cobaya/likelihoods/base_classes/planck_2018_CamSpec_python.py#L78-L208)

Use $D_\ell=\ell(\ell+1)C_\ell/(2\pi)$ in $\mu{\rm K}^2$, including signed TE. Let $d$ be the observed vector and $t_T,t_{TE},t_{EE}$ the theory vectors supported on their respective rows. Column $j$ of $F$ contains $(\ell/1500)^{n_j}$ on TT frequency $j$ and zero elsewhere. For $g=A_{\rm Planck}^2$, $B=F/g$ and $r=d-t_T/g-t_{TE}/(g\,{\rm cal}_{TE})-t_{EE}/(g\,{\rm cal}_{EE})$, the native residual is $r-Ba$ for amplitudes $a$. The absolute calibration divides the sum of TT theory and foreground. The respective polarization gain divides each TE or EE theory once. There are no fitted additive polarization terms. The inherited relative TT calibrations are fixed at one and the wrapper uses its power-law branch. [PR4 defaults](https://github.com/CobayaSampler/cobaya/tree/v3.6.2/cobaya/likelihoods/planck_NPIPE_highl_CamSpec) · [Foreground implementation](https://github.com/CobayaSampler/cobaya/blob/v3.6.2/cobaya/likelihoods/planck_2018_highl_CamSpec2021/planck_2018_CamSpec2021_python.py) · [Gain implementation](https://github.com/CobayaSampler/cobaya/blob/v3.6.2/cobaya/likelihoods/base_classes/planck_2018_CamSpec_python.py#L285-L316)

For the symmetric precision $P$ used by the native scorer,
$$
  \chi^2(a)=k-2h^{\mathsf T}a+a^{\mathsf T}G a,\qquad
  k=r^{\mathsf T}P r,\quad h=B^{\mathsf T}P r,\quad G=B^{\mathsf T}PB.
$$
Polarization residuals enter $h$ through the off-diagonal precision. At fixed slopes and theory, a $7\times7$ Gram matrix of $(d-t_T-t_{TE}-t_{EE},t_T,t_{TE},t_{EE},F)$ supplies all three terms for any gains. Centering the first column at unit gain avoids subtracting large nearby Gram terms. The released priors are uniform on $[0,50]$ for each amplitude and $[0,5]$ for each slope. The independent gain priors are Gaussian around one with widths $(0.0025,0.01,0.01)$. The uniform priors add constants inside their supports. The squared Gaussian penalties are outside the raw high-$\ell$ score, with the shared $A_{\rm Planck}$ prior counted once in the eventual joint fit.

For positive definite $G$, the global minimizer lies in the relative interior of one face of the closed amplitude box. Fix its bound coordinates $a_J\in\{0,50\}$ and solve $G_{II}a_I=h_I-G_{IJ}a_J$ for the free coordinates. Enumerating the $3^3$ assignments and taking the lowest feasible cost gives the unique global solution. The half-gradient $Ga-h$ is zero on free coordinates, nonnegative at lower bounds and nonpositive at upper bounds. Correlations make coordinatewise clipping of the unconstrained solution invalid in general. The replay checks these signs and agrees with SciPy BVLS on a Cholesky factor of $G$ to $10^{-9}$ in each amplitude. A synthetic regression recovers $(0,50,13.8)$ with both kinds of bound active. This is a conditional maximum over amplitudes. Integrating over their prior volume would give a different function.

Cobaya's large-vector scorer calls BLAS $\mathrm{DSYMV}$ on the transpose of the C-contiguous, double-converted cache. The native weight therefore mirrors the **stored lower triangle**. With a Fortran-order cache the same code reads its stored upper triangle. The released covariance has small rounding asymmetry and the float32 cache is approximate. The replay applies the native triangle in tiles and retains the complete TTTEEE weighting. [Cobaya quadratic form](https://github.com/CobayaSampler/cobaya/blob/v3.6.2/cobaya/functions.py#L59-L74) · [Cache preparation](../../experiments/npipe/prepare_precision.py)

## Numerical checks

The published nuisance amplitudes are $(10.35947284,18.67072461,7.54932654)$, the slopes are $(0.83715482,0.94987418,1.23385364)$ and the gains $(A_{\rm Planck},{\rm cal}_{TE},{\rm cal}_{EE})$ are $(0.99818025,0.98781552,1.013345)$. Before scoring I chose displaced amplitudes $(5,26,12)$, slopes $(0.30,1.65,2.40)$ and gains $(0.965,1.024,0.982)$ to stress all denominators and the box solver. The displaced absolute gain is deliberately 14 prior standard deviations from one. Amplitude and slope order is 143 auto, 217 auto, 143×217.

| Fixed slopes and gains | Amplitudes | Reduced raw $-2\ln\mathcal L$ | Native minus reduced | Archive LU minus reduced |
| --- | --- | ---: | ---: | ---: |
| Fixture | Supplied | 11341.170431203594 | $-5.46\times10^{-12}$ | $-0.003344161600$ |
| Fixture | Profiled | 10792.194744987960 | $-1.06\times10^{-10}$ | $-0.003342645530$ |
| Displaced | Supplied | 21815.827439456647 | $+2.36\times10^{-10}$ | $-0.002259679222$ |
| Displaced | Profiled | 17142.139075580430 | $+5.46\times10^{-11}$ | $-0.002324894795$ |

The fixture replay differs from the published 11341.17 by $+0.000431204$. The fixture profile is interior with $a=(12.4691136913,7.4911101867,4.1222960677)\,\mu{\rm K}^2$ and $G$ eigenvalues $(1.1748260043,3.8999749620,31.3092694503)$. The displaced profile has $a=(5.1318507306,0.9974576489,0)\,\mu{\rm K}^2$, eigenvalues $(2.8993122879,5.1817337303,29.1675427095)$ and half-gradient $+63.8535458942$ on the cross-frequency lower bound. Its unconstrained solution $(-2.0668498437,-5.6743811549,-10.6916271853)$ illustrates why clipping fails. The gain penalties are $(0.52983841,1.48461553,1.78089025)$ and $(196,5.76,3.24)$ at the fixture and displaced point respectively.

The independent check builds the five theory blocks directly and solves the selected archive covariance in double precision by LU. Its directly evaluated scores agree with the LU-based reduction within $10^{-8}$, including at the displaced point. The LU-optimal amplitudes differ from the native-cache optima by at most $7.87\times10^{-7}\,\mu{\rm K}^2$ and give the same active constraints. At the supplied fixture, using both triangles of the float32 cache raises the LU score by $0.003398400704$, and applying the native triangle then lowers it by $0.000054239104$. At the supplied displaced point, the two shifts are $+0.001766505862$ and $+0.000493173360$. The $0.001$ diagnostic fails with a maximum observed discrepancy of $0.003344161600$. The native-matched score preserves the registered Cobaya objective. The archive check measures numerical sensitivity at these two points and supplies no uniform error bound for a refit.

## Replay and relevance

Python 3.12, Cobaya 3.6.2, CAMB 1.6.6, NumPy 2.5.5, SciPy 1.18.1 and GetDist 1.7.7. The staged v1 archive is 85,421,478 bytes, SHA-256 `1978dd0c148a87678b4cf07340401814a3bc81b5cb87dbdccb76565a3a883e15`. The fixture hash is `c4c009b490c3c914890bc9374a3f1c54c24d745df06cbf0d36a61ff6ecd21dc1`. The `reference_cls.npz` hash is `93dbc80a289c4a103e9b4e859e72622556e42e7146465a3ec83cfb2300b7bb7a`. The 393,229,028-byte cache hash is `9b9c7459806510e1d37278334e0d5dcd7bf8106bb9b4b218b1e23e2fa3ba484d`. The scratch script hash is `8975ff70a748bc44cee7c64b86b7c27ddaeaf4439a047ad51f1c7cf754a050ca`. [Archived replay script](../../experiments/npipe/foreground_profile.py)

Run the three phases sequentially. The instrument control documents how to prepare the cache and reference arrays. [Instrument control](npipe-control.md)

~~~bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
py=/tmp/te-planck-independent/venv/bin/python
work=/tmp/te-d40-foreground
mkdir -p "$work"
for phase in reduced native direct; do
  "$py" -B -u -m experiments.npipe.foreground_profile "$phase" /tmp/te-d40-npipe \
    "$work/reduced.json" > "$work/$phase.log" 2>&1 || exit
done
~~~

Host availability was about 6.3 GiB at launch, with 11 GiB disk free. The T3 parent cgroup was initially at 2,764 of 2,769 tasks. Each phase reported one process thread at start and finish. The reduced, native and direct phases peaked at 507,484, 2,556,924 and 1,303,584 KiB RSS respectively and took 0.854, 1.372 and 11.890 seconds. The direct check used one factorization. The reduced scorer memory-mapped one cache.

**Prior art and relevance.** Rosenberg, Gratton and Efstathiou give the native foreground law and calibration conventions. Stark and Parker give the general bounded-variable least-squares problem and active-set conditions. Jense et al. use a related Gaussian quadratic to sample CMB bandpowers and integrate out foreground nuisances in CamSpec-NPIPE-lite, with different amplitude support during marginalization. The derivation here is a standard bounded GLS corollary. The numerical verification supports D40 by preserving the full-frequency objective while removing three fit dimensions. It establishes no empirical, predictive or explanatory verdict on D40. The registered vacuum, lapse and CPL refits remain open. [Rosenberg et al., Eq. 6](https://doi.org/10.1093/mnras/stac2744) · [Stark and Parker](https://www.stat.berkeley.edu/~stark/Preprints/bvls.pdf) · [Jense et al., §II.2](https://arxiv.org/html/2510.09430v2#S2.SS2)
