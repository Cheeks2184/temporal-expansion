# Does gravitating dust reopen disformal acceleration?

Test the pointwise and pathwise versions of the [scalar-only exclusion](11-disformal-timing.md) separately. The baseline is flat GR with positive pressureless rest mass, a canonical free scalar and $\Lambda=0$. Matter and photons share the same constant disformal metric. An accelerating regular homogeneous solution with the two speeds arbitrarily close at reception falsifies the pointwise extension. To test sustained acceleration, compare the exact photon and tensor distances before choosing any density or coupling. The observation and lag prior are reused from the preceding pass. Disformal stress exchange, effective kinetic coefficients and possible instabilities are established topics. [Koivisto et al.](https://arxiv.org/abs/1205.3167v2) · [van de Bruck & Morrice](https://arxiv.org/abs/1501.03073)

## Background charge and a rolling branch with zero charge

Let $N$ be the positive Einstein lapse, $u=\dot\phi/N$, $H_E=\dot a/(Na)$, and $\mu>0$ the conserved comoving rest mass per unit coordinate volume. Set $b^2=1-Du^2>0$, $r=1/b$, $d\tau=Nb\,dt$. In units $c=\hbar=1$, the action per unit coordinate volume after removing the Einstein boundary term is
$$
L=-3M^2a\dot a^2/N+a^3\dot\phi^2/(2N)-\mu\sqrt{N^2-D\dot\phi^2}.
$$
The final term sums the proper times of comoving, free massive particles. Vary the lapse before fixing it. The scalar shift symmetry and the Friedmann constraint give
$$
P=u(a^3+D\mu/b),\quad 3M^2H_E^2=u^2/2+\rho_d,\quad \rho_d=\mu/(a^3b).
$$
The Einstein pressure is $u^2/2$ since the dust term in $L$ is independent of $a$. The material rest density is $\mu/a^3$. Individual Einstein-frame energy densities exchange energy; the total obeys the Einstein continuity equation. Choose the expanding root and a connected regular root for $u$ from the initial charge. Define $K=a^{-3}\partial P/\partial u=1+D\mu/(a^3 b^3)$. Differentiating $P$ and changing clock variables yields
$$
K\frac{du}{d\ln a}=-3u,\quad q_E=\frac{\rho_d+2u^2}{2\rho_d+u^2},\quad
q_m=q_E-\frac{d\ln r}{d\ln a}=q_E+\frac{3(r^2-1)}{K}.
$$
A positive $K$ gives a locally invertible charge on the homogeneous positive-kinetic branch. A linear perturbation or nonlinear stability theorem requires the space-dependent matter equations too. For $D\ge0$ this branch always decelerates. For $D=-k<0$ acceleration requires $0<K<3(1-r^2)/q_E\le6(1-r^2)$. Subluminal tensor propagation close to the photon cone therefore requires a small homogeneous kinetic coefficient if the material scale factor accelerates.

In particular take $P=0$ with $u\ne0$. The branch has $r=a^3/(k\mu)$ for $0<r<1$, $ku^2=r^{-2}-1$, $\rho_d=1/k$ and $K=1-r^2$. Its expanding solution satisfies
$$
H_m^2=(1+r^2)/(6kM^2),\qquad q_m=-1-3r^2/(1+r^2).
$$
Every interior epoch accelerates. The limit $r\to1^-$ approaches a degeneracy only $\ln(1/r)/3$ future e-folds away. The speed history is $r(z)=r_o/(1+z)^3$. This counterexample invalidates a universal pointwise speed bound with dust. An arbitrary regular continuation through $K=0$ and control of density perturbations there have not been established. An alternative nonzero-charge example sets $1-r_o^2=\epsilon$ and $K_o=2\epsilon$, giving $q_{m,o}=1/(2-3\epsilon)-3/2<0$ for $0<\epsilon<4/9$.

The charge also restricts the near-luminal limit without assuming sustained acceleration. Define $A=a^3/(k\mu)$ and $f=(1+z)^{-3}$. Orient the rolling field so $u_o>0$. On its connected past $K>0$ branch, $u(z)\ge u_o$. Rearranging $u(A-r)=P/(k\mu)$ gives
$$
r(z)-r_o f=(A_o-r_o)[f-u_o/u(z)],\quad A_o=r_o^3/(1-K_o).
$$
The bracket has magnitude at most one. As $r_o\to1$ along accelerating reception states, $K_o<6(1-r_o^2)$ forces $A_o-r_o\to0$. Thus $r(z)$ approaches $f$ uniformly on common regular past intervals. At $z=0.01$ the limiting ratio is 0.970590. This is a limiting history, without a finite-parameter timing likelihood.

## A distance bound for acceleration sustained along the path

The following kinematic test needs only an expanding, flat pair of FLRW metrics with a common scale factor, $0<r\le1$ and $d\tau=dt_E/r$. Suppose $q_E\ge1/2$ and $q_m\le0$ from tensor emission through photon reception. Positive dust and a free scalar imply the first condition. Write $B=\ln(1+z)>0$ at the photon endpoints, $a_T=a(E_T)$, $a_e=a(E_\gamma)$, and prime for $d/d\tau$. Since $d\ln r/d\ln a=q_E-q_m\ge1/2$, $r\le e^{-v/2}$ at $v=\ln(a_o/a)$. The comoving photon path weights $dv$ by $1/a'$, a nondecreasing function of $v$ because $a''\ge0$. For oppositely ordered functions their covariance under uniform $dv$ is nonpositive, as follows by integrating the product of their pairwise differences. Thus the distance-weighted average speed satisfies
$$
\langle r\rangle_\chi\le G(B)=2(1-e^{-B/2})/B<1.
$$
If $\Delta\ge0$, subtraction of the late receiver interval and addition of the early source interval yield $(1-G)\chi\le c\ell/a_T$. Convexity gives $a_e-a_T\le a'_e\ell$, and $\chi=c\int_0^B dv/a'\le cB/a'_e$. Adding the two contributions to $a_e\chi$ gives the exact bound
$$
D_A\le c\ell\,[B+1/(1-G(B))].
$$
For $B\to0^+$, $1-G=B/4+O(B^2)$, so a measured *finite* redshift matters. A brief recent interval with $q_m<0$ supplies no such kinematic bound across a longer path. The exact charge constraint above remains available for testing that case dynamically.

## Observational comparison and its epochs

At the adopted host cosmological redshift 0.00980, the 10 s source ceiling gives $D_A\le4108.4$ light-seconds if that redshift applies to burst photons. Hjorth et al.'s spectroscopy was obtained the next day. Their inferred cosmological redshift has an uncertainty of 0.00079 dominated by the peculiar-motion model. The direct heliocentric measurement is 0.009783 ± 0.000023. Neither redshift measures a distance by itself. [Hjorth et al.](https://arxiv.org/abs/1710.05856v1)

An alternative comparison uses follow-up photons directly. If acceleration persists through the HST exposures, and the host redshift is still near 0.00980, their source lag relative to the GW is at most one year plus 10 s by the two-photon endpoint relation. The resulting angular-distance ceiling is about **411 light-years**. The transferred SBF estimate gives about **130 million light-years**. This is an exclusion of the sustained branch conditional on the source lag, continued acceleration, the host redshift at the selected epoch, negligible source depth and differential delays, and the waveform and stellar calibrations in D6. It uses the same event as D6. A new fit or significance obtained by counting the two exclusions as independent would double-count the observation. [Calibration and timing manifest](../data/ngc4993.json)

## Does an accelerating reception state have an accelerating past in this dust model?

The kinematic theorem assumes sustained acceleration. The dust charge lets us decide that assumption for every regular expanding branch in this particular model. For $u>0$, set $x=\sqrt{1-r^2}$ and $p=P/(\sqrt{k}\mu)$. Reversing the sign of the scalar if necessary covers both rolling orientations. The conserved charge gives $A=r(1+p/x)$, so $x+p>0$. The positive-kinetic branch also has $x^3+p>0$. Substitution yields
$$
K=\frac{p+x^3}{p+x},\quad
S=\frac{d\ln r}{d\ln a}=\frac{3x^2(p+x)}{p+x^3},\quad
q_E=\frac{1+x^2+2px}{2-x^2+px}.
$$
For $p<0$ the difference $S-3=-3p(1-x^2)/(p+x^3)$ is positive, and $q_E\le2$. For $p=0$ the exact rolling branch above has $S=3$. For $p>0$ both denominators are positive and $q_m<0$ precisely when
$$
N(x)=x^3(5-4x^2)+p(-1+5x^2-2x^4)+p^2 x(3x^2-2)>0.
$$
Set $t=x/(1-x)>0$. In ascending powers of $t$, the coefficients of $(1+t)^5N(t/(1+t))$ are
$$
-p,\quad -5p-2p^2,\quad -5p-8p^2,\quad 5p+5-9p^2,\quad 8p+10-2p^2,\quad (p+1)^2 .
$$
There is one change of sign: the fifth coefficient exceeds the fourth by $7p^2+3p+5$. To see why this gives a single positive root, divide the polynomial by $t^j$ where $j$ indexes the first strictly positive coefficient (constant index zero). Negative coefficients of lower degree now multiply negative powers; their contributions strictly increase with $t$. Nonnegative coefficients at and above $j$ contribute nondecreasing terms. The original polynomial is negative at zero and positive at large $t$, and the scaled polynomial has only one crossing. Thus positivity persists as $x$ increases.

Along the past branch $u$ increases and so does $x$, by $K\,du/d\ln a=-3u$. For $p<0$ both positivity conditions persist as $x$ grows; for $p\ge0$ they hold throughout the rolling interior. As $x\to1$, $A\to0$ on these branches ($p>-1$). Therefore material acceleration at reception implies acceleration at all earlier regular epochs of this expanding solution. A static scalar $u=0$ gives an ordinary decelerating dust solution on a regular branch. A negative $K$ rolling branch cannot accelerate for $D<0$ by the acceleration equation. The proof does not cross a kinetic degeneracy.

Consequently the finite-redshift bound applies even if one imposes acceleration only at the chosen reception epoch in this constant-coupling, zero-potential, flat dust model. Acceleration through the later HST epoch follows if acceleration is required today and these epochs lie on the same expanding branch. The result is conditional on the same astronomical transfer assumptions. Independently changing the coupling, adding pressure or a potential, or altering matter's conformal spatial scale requires a new dynamical argument. This algebraic history test is written mathematics with computational regression checks.

### Kernel-checked algebra

For positive charge the [Lean proof](../formalization/Dust.lean) verifies the cross-product identity and proves strict sign persistence for every $0<x\le y<1$ in a linearly ordered field. It constructs the positive charts from the interval hypotheses. The proof compares Horner evaluations directly. It requires neither the differentiability of an FLRW solution nor a library theorem about polynomial roots. The identification of the physical variables, their time ordering and the distance inequality retain their written derivations.

[Host distance and upper limits at the HST follow-up epoch](host-distance.png). Both ceilings allow a full year from gamma reception to host photometry. The smaller bound uses the scalar-only identity. The dust ceiling additionally uses the adopted cosmological redshift 0.00980. The host marker uses SBF luminosity distance and the same redshift, with the published scale systematic indicated. The random 1.4 Mpc distance error is also small on this logarithmic scale.
