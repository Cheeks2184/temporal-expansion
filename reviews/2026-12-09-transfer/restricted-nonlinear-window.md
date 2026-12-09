# Independent referee report on notes 170–172

**Revision examined** `8a7f85e417f367cfb3b140620c1419f6b3b2590c`. **Signed by assignment** · independent adversarial scientific referee, GPT-6.2 Astra, high effort, 9 December 2026.

**Decision on LV2 and D42.** Accept all three notes at their stated scope. Each result is worth recording as a supporting, model-specific corollary. The finite-volume identity and two conditional calculations sharpen the domain-of-validity ledger. LV2 remains open and D42 retains its existing finite-scale-factor linear classification. No substantive correction is required. The most important qualification for any synthesis is that neither scalar scattering calculation has eliminated the constrained gravitational and clock variables at nonlinear order.

## 170 · Accept the compact identity and initial data

In the preferred labels write $z=A v^2/b^2$, with $dV=v\,dU$. On the regular branch $N=b\sqrt{1+z}/v$, $w=d\ln N/d\ln v=-1/(1+z)$. The spatial equations set $wNv\rho=\lambda(t)$. Dividing by $w$ and integrating over labels gives $Q=W\lambda\langle1/w\rangle$. Independently, $2XP_X-P=-1/[b\sqrt{1+AX}]$ and $\sqrt{1+AX}=b/(Nv)$ give $\rho=-\lambda Nv/b^2$. Both routes yield $\lambda=-(Q/W)/(1+\langle z\rangle)$. At fixed $V,W,Q$, $\langle z\rangle=x(1+s^2)$. Thus the magnitude decreases strictly for positive variance. The sinusoidal example has $s^2=\epsilon^2/2$ at every nonzero harmonic, whereas finite support and uniformly bounded fractional amplitude give $s^2=O(W^{-1})$. A proper-volume average would change these statements.

The flat torus metric follows by changing the first coordinate to the integral of $v$, with its period changed accordingly. With $K_{ij}=-H\gamma_{ij}$, the Hamiltonian left side is $6H^2$ and the momentum left side vanishes. The proposed two fluids supply precisely $3M^2H^2$ and zero momentum. Smoothness, positivity and compactness bound $\rho$, so a single sufficiently large $H$ suffices for any particular pair of compared profiles. The coordinate change also transforms the labels and preserves their relative volume scalar.

I checked the possible obstruction from propagation of the spatial constraint. In label coordinates, let $\beta^i$ be the ADM shift with $\partial_t\gamma_{ij}=-2NK_{ij}+\mathcal L_\beta\gamma_{ij}$. On the initial slice,

$$
 (\partial_t-\beta^i\partial_i)\ln v=3HN+\partial_i\beta^i,\qquad
 (\partial_t-\beta^i\partial_i)\ln\rho=-3HN(1+w)
$$

Using $\rho\propto |\lambda|Nv$ gives $\partial_i\beta^i=-6HN-(\partial_t\ln|\lambda|)/(1+w)$. Choose $\partial_t\ln|\lambda|=-6H\langle N\rangle/\langle(1+w)^{-1}\rangle$. The source has zero label mean and admits a smooth periodic shift, for example by integration in the first coordinate. The normal Euler equation also holds since $dp=-(\rho+p)d\ln N$ along the slice. The compensating dust can start at rest and subsequently evolve. This construction establishes compatible slice data only. In particular it allows different dust profiles. It says little about a localized scattering experiment at fixed spectator state.

**Prior art and explanatory comparison.** Barvinsky, Kolganov and Vikman give the temporal charge in (4.17). Nesterov's (20)–(23), (30) and especially (118) give the native constraint, averaging convention, shift condition and density. In our notation (118) reads $Nv\rho=c_0 w^{-1}/\langle w^{-1}\rangle$. Hence $c_0=Q/W$ and the present multiplier is $c_0/\langle w^{-1}\rangle$. Nesterov's density variable Λ differs from this multiplier. The conventional theory obtains the identical variance with the same lapse law, reference measure and charge. Retain the result as a matching condition with an explicit realization. Priority for the underlying nonlocal mechanism belongs to the published theory. [Barvinsky, Kolganov and Vikman](https://arxiv.org/pdf/2011.06521v1) · [Nesterov](https://arxiv.org/pdf/2505.13548)

## 171 · Accept the central-angle frozen scalar kernel

Define $F=\rho+p\simeq\rho_\star r a^6$, $T=\rho_\star/(1+x)$, and $B=\sqrt{\rho_\star r}/H_r$. Here $x=ra^6$, $h=E/H$ for the proper energy of one incoming quantum, and $H=H_r/a^2$. On this radiation history,

$$
 q-q_\star=Ba^5/5+O(a^5x),\qquad T-\rho_\star=-\rho_\star r a^6[1+O(x)]
$$

Successive applications of $d/dq=(1+x)(Ba^4)^{-1}d/da$ give leading derivatives $T''=-6H^2$, $T'''=24H^3/\sqrt F$, $T''''=-216H^4/F$. The canonical comparator has the same leading field excursion and leading potential displacement. The negative mass squared has magnitude of order $H^2$ and poses no pole on the specified hard angular strip.

For an independent count, let $p$ legs carry derivatives in $T^{1-n}[(\partial q)^2]^n$ and take $k-p$ coefficient derivatives for $k$ external legs. The other $2n-p$ derivatives act on the background and give $O(F^{n-p/2})$. If $p=k$, division by $H^k F^{1-k/2}$ leaves $O(x^{n-1} h^p)$. For $m=k-p>0$, the coefficient derivative is $O(T^{-n}H^m F^{1-m/2})$. Products of multiple field derivatives of $T$ are smaller by extra powers of $F/T$. The resulting relative bound is $O(x^n h^p)$. With $n=2$ these give the following complete list for the square-root correction, in increasing order of the number of differentiated legs.

| External legs | $p=0$ | $p=1$ | $p=2$ | $p=3$ | $p=4$ |
| --- | --- | --- | --- | --- | --- |
| 3 | $x^2$ | $x^2h$ | $x^2h^2$ | $xh^3$ | — |
| 4 | $x^2$ | $x^2h$ | $x^2h^2$ | $x^2h^3$ | $xh^4$ |

Terms in the table are bounds up to constants. At fixed leg number the higher binomial orders converge for small $x$, because polynomial growth in $n$ is dominated by the additional powers of $x$. The canonical quadratic kinetic term produces no higher vertex in this coordinate. The table covers the off-shell internal legs too, since on the central angular strip every momentum component is $O(E)$.

For $|\cos\theta|\le1/2$, in the massless leading kinematics $s=4E^2$, $t=-2E^2(1-\cos\theta)$, $u=-2E^2(1+\cos\theta)$. The sum of the absolute potential exchanges relative to the leading quartic is at most $(24^2/216)(1/4+1+1)h^{-2}=6h^{-2}$. Dressing either cubic with the terms in the table is small when $xh^4\ll1\ll h$. Corrections from the propagator mass and the $O(x)$ kinetic normalization are regular on this strip. The frozen leading contact is therefore $+216H^4/F$ in the stated sign convention. Using $\rho_\star=2.72\times10^{-11}$ eV⁴, $r=0.178$ and $H_r=1.38\times10^{-35}$ eV at its illustrative $8\pi$ diagnostic gives $a=8.2207245\times10^{-10}$, $H=2.0420\times10^{-17}$ eV, $E_2=0.0071156$ eV and $xh^4=5.494\times10^{-40}$ for $h=10^4$. Here $h\gg14$, which allows a packet with $E^{-1}\ll\Delta\tau\ll(14H)^{-1}$.

The strongest counterexamples to extending this result are soft crossed exchange, loss of the packet hierarchy as $H$ rises toward the early endpoint, and new interactions after solving the constraints. Even a large central-angle tree result leaves loop control and the physical partial wave undetermined. The canonical reconstruction reproduces the same leading kernel. Retain as a conditional calculation that removes one specific cancellation hypothesis. The reconstruction method and the preferred-frame scattering method precede this specialization. [Padmanabhan](https://arxiv.org/abs/hep-th/0204150) · [Baumann et al.](https://arxiv.org/pdf/1502.07304v2)

## 172 · Accept the asymptotic hierarchy and finite return

The derivative projection gives $E_2^4=30\pi F c_s^5/(1-c_s^2)=30\pi\rho_\star/(1+x)^3$. Its absolute logarithmic slope per e-fold is $9x/[2(1+x)]$. Conserved positive dust and the dark component both scale at leading order as $a^{-3}$ in the zero-vacuum flat future. Thus $H\propto a^{-3/2}$ and $E_2/H\propto a^{-3}$. A positive vacuum leaves $H$ asymptotically constant and gives $E_2/H\propto a^{-9/2}$. A negative vacuum can terminate this expanding branch at finite $a$. The $r=0$ solution lacks the rolling degree of freedom. Neither endpoint provides a counterexample within the claim's domain.

An independent way to count the acceleration crossings is to put $u=x/(1+x)$. The ratio of the dark accelerating term to the dust source of deceleration is proportional to $\sqrt u(2-3u)$, positive for $u<2/3$. Its single maximum is at $u=2/9$, hence $x=2/7$. An initially accelerating epoch has exactly one subsequent crossing for zero offset in the specified dust example. With $H_0=1.44\times10^{-33}$ eV, $M=2.435\times10^{27}$ eV, $\Omega_m=0.31$, $y_0=0.85$, $r=1/y_0-1$ and flat closure $\rho_\star=3M^2H_0^2(1-\Omega_m)/\sqrt{y_0}$, independently bisecting $q=(1-3\rho_{\rm dark}/[(1+x)\rho_{\rm total}])/2$ gives $q_0=-0.37975$, $a_{\rm end}=1.41993622$, $E_2/H=3.30995\times10^{30}$ and slope 2.66055 at the return. The formal equality occurs at $a=2.3266810\times10^{10}$. It already lies outside a calculation requiring $H,|d\ln E_2/d\tau|\ll E\ll E_2$. Equality identifies the failure of a hierarchy extrapolated on the classical background. Its position supplies neither an observed epoch nor a physical exclusion of classical deceleration. Spatial derivative corrections can matter earlier since the physical wave number is $E/c_s$. Classical tachyon dust and its possible inhomogeneous caustics have independent prior literature. Neither establishes that such a caustic occurs at this equality. [Baumann et al.](https://arxiv.org/pdf/1502.07304v2) · [Sen](https://arxiv.org/abs/hep-th/0209122) · [Felder, Kofman and Starobinsky](https://arxiv.org/abs/hep-th/0208019)

## Judgments and conditions for a stronger claim

| Judgment | Decision on the reviewed domain |
| --- | --- |
| Empirical viability | Open for nonlinear perturbations of the constrained cosmology against observed structure. All three notes use theory or illustrative parameters. No new observation of a scalar kernel or future expansion enters. |
| Predictive superiority | No held-out test favors the candidate. The compact constrained descriptions agree in 170. The two scalar reconstructions agree at leading order on the strip in 171. In 172 the matched first-derivative scalar with the same stress and characteristics shares the quadrupole. Positive-vacuum flat ΛCDM has a different future from the zero-offset finite return, and no incoming dark scalar. |
| Explanatory superiority | Unsupported by these three proposals. Conventional GUMG derives the same compact constraint. A reconstructed scalar needs the specified stress history. The candidate supplies the volume law, charge normalization and transition, ordinary matter, gravity, and the future vacuum choice. None of the three results derives an independent scale or selects the vacuum condition. |

For promotion beyond these statements the decisive calculation is the fixed-charge, constraint-reduced wave-packet kernel with metric and spectator modes, explicit boundary data and control of the large-box limit. Its comparison with the fixed-history scalar could reveal a cancellation or an interaction absent in that scalar. A claim for infinite-time evolution also requires control of other channels and extra operators past the finite local hierarchy. The present results warrant a validity-map entry, with no change to observational standing.
