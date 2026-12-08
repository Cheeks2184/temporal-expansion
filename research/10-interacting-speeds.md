# Can interactions synchronize the limiting speeds of different fields?

## Test and prior art

Compare the free-field baseline with a scalar coupled to a distinguishable fermion and then several independent fermion species. The discriminators are the sign and magnitude of the finite-scale transfer of a small speed split, and the slowest mode when the number of species increases at fixed per-species coupling. Attraction requires a shrinking split toward lower energy. Exact universality at a finite scale would require erasing a nonzero initial split. The many-species hypothesis fails if adding a species creates a slower allowed contrast. These are analytical tests of published beta functions. The examples below illustrate their sizes without fitting observations.

Anber and Donoghue calculated these one-loop functions in 3+1 dimensions. Their discussion includes slow logarithmic running, thresholds and more elaborate sectors with many couplings. Here one real scalar has the usual positive quadratic kinetic energy with spatial gradient coefficient $c_b^2$ and each massless Dirac field has spatial Dirac coefficient $c_i>0$. The interaction is $-\sum_i g_i\phi\bar\psi_i\psi_i$. Spatial rotations, translations, energy and the vector charge of each fermion are preserved. The independent charges forbid a bilinear mixing distinct fermions. A single real scalar has no scalar kinetic mixing partner. Scalar self-interactions compatible with the symmetries can be required by renormalization. The calculation uses the one-loop speed and Yukawa flow, perturbative couplings and speeds close to one common value. Vacuum stability over arbitrary scales is outside this approximation. [Primary calculation, Eqs. 3–4, 18–19, 43–50](https://arxiv.org/pdf/1102.0789v2)

## One scalar and one fermion

Write $L=\ln(\mu_*/\mu)$, $\eta=c_b/c_f-1$ and $y=g^2/(16\pi^2 c^3)$, using the common speed $c$ of the reference equal-speed solution in these units. A common change of time or length units preserves the ratio. To first order in the split, Eq. 18 gives $d\ln c_b/d\ln\mu=4y\eta$ and $d\ln c_f/d\ln\mu=-(2/3)y\eta$. On the equal-speed line the coupling obeys $dg/d\ln\mu=5g^3/(16\pi^2c^3)$. Combining the equations gives
$$
\frac{dy}{dL}=-10y^2,\qquad
\frac{d\eta}{dL}=-\frac{14}{3}y\eta,\qquad
\frac{\eta(L)}{\eta_*}=(1+10y_* L)^{-7/15}.
$$
The numerator and denominator refer to boundary data on the same trajectory, with both fields active. Corrections from the split to the running coupling enter the last equation at second order in the split. For $y_*=0$ both speeds retain their initial values. For $y_*=0.01$ and a scale ratio of $10^{16}$ the remaining split is 0.486452 times the initial split. A gap ending this two-field regime after only eight decades gives 0.614192. Matching at a threshold requires the low-energy field content and kinetic coefficients. Holding the coupling fixed throughout would incorrectly turn the logarithm into a power of the energy ratio. For this massless flow the sign survives every finite scale. The infinite-range limit is an idealization. RG scale is an energy at which to compare modes, independent of cosmological clock time. [Source, §§3 and 7](https://doi.org/10.1103/PhysRevD.83.105027)

## Which modes benefit from more species?

For $N$ fermions let $x_i=c_i-c$, $b=c_b-c$, and $k_i=g_i^2/(24\pi^2c^3)$. Linearizing Eq. 48 gives
$$
x_i'=-k_i(x_i-b),\qquad b'=6\sum_i k_i(x_i-b),\qquad ' = d/dL.
$$
If $v=(x_1,\ldots,x_N,b)$ and $v'=-Jv$, the diagonal matrix $W=\mathrm{diag}(6,\ldots,6,1)$ makes $WJ$ symmetric. Direct multiplication yields $v^TWJv=6\sum_i k_i(x_i-b)^2$. For all active $k_i>0$ the only zero mode changes every speed equally. The transverse eigenvalues are positive because $J$ is similar to the symmetric positive semidefinite matrix $W^{1/2}JW^{-1/2}$. An uncoupled species retains an independent speed. The weighted mean $m=(6\sum_i x_i+b)/(6N+1)$ is conserved to this order even when the strengths run.

If all $k_i=k$, the collective perturbation $(1,\ldots,1,-6N)$ decays at instantaneous rate $(6N+1)k$. Every zero-sum fermion perturbation with $b=0$ decays at rate $k$, with multiplicity $N-1$. Together with the common mode these exhaust the dimension. At $N=1$ the only relative rate is $7k$. At $N=2$, initial values $(+\epsilon,-\epsilon,0)$ source no scalar response and have relative rate $k$. Adding species at fixed strength therefore fails to speed up every possible contrast. This restricted diagonal model and the random coupling matrices in the published Fig. 2 have different interactions.

For unequal running strengths let $\lambda_2(L)$ be the smallest transverse eigenvalue. Differentiating the squared $W$-norm of $v-m\mathbf1$ gives an upper bound on its norm by the initial norm times $\exp[-\int_0^L\lambda_2(u)du]$. Positive instantaneous gaps alone cannot guarantee arbitrarily strong suppression. Different-scale matrices need not commute. A finite perturbative interval plus thresholds supplies no universal small residual.

## What a clock would read

At tree level the massless dispersion is $\omega_i=c_i|\mathbf p|$. In a regime where measured packet speeds track the matched kinetic coefficients, an ideal same-path echo records $N_i=2\ell\nu/c_i$ cycles of a common stable clock. The fermion-to-scalar tick-count ratio is $c_b/c_f$. This requires specified packet energies, calibrated delays, a common path, and suitable sources and detectors. Radiative dispersion, damping and boundary conditions can change the apparatus model. The Yukawa action supplies no bound-state clock transition, absolute common speed, gravitational sector or microscopic signal-front theorem. Its explanatory contribution is an explicit tendency toward a common kinetic cone in a restricted field theory.
