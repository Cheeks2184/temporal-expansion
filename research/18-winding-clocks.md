# Can a clock reconstruct geometry from light that returns around space?

The [homogeneous lapse result](01-lapse.md) is local on a regular time interval. Consider two global experiments. First mark an inertial emitter on a flat cylinder and compare opposite light paths. Then mark a comoving clock in an expanding flat space with one compact direction. Ask whether *all* winding return times and their redshifts determine the scale factor. A pair of inequivalent expanding metrics with the same complete record disproves that inference. These are ideal thought experiments. No identified astronomical return is used.

## A synchronization offset and an observer

On a complete flat $1+1$ cylinder take $x\sim x+L$, with $x$ measured in length units, and
$$
 ds^2=-c^2(du+A(x)\,dx)^2+dx^2 .
$$
Fixed $x$ observers are inertial and measure $u$ as proper time. The covering coordinates $T=u+\int^x A\,dx$, $X=x$ turn one winding into the translation $D=(ch,L)$ with $h=\oint A\,dx$. A single-valued offset $u'=u+f(x)$ changes $A$ by $-f'$ and preserves $h$. A smooth positive homogeneous lapse in $du=N(t)dt$ disappears by integration on its regular interval, subject to both paths fitting within it.

Sending light in opposite directions and comparing each first return to emission on the same clock gives $\tau_+=L/c-h$ and $\tau_-=L/c+h$. For a spacelike identification $|ch|<L$, the circumference of the quotient in the frame where its identification is purely spatial is $\ell=c\sqrt{\tau_+\tau_-}$. The emitter's oriented speed in that frame is $v/c=(\tau_+-\tau_-)/(\tau_++\tau_-)$. Reversing the orientation exchanges the readings. The undistinguished cylinder has one invariant length; a specified emitter supplies a second invariant through its velocity relative to the identification. A change of frame can diagonalize the metric globally while putting the emitter in motion. A null identification admits a closed null ray, and a timelike one admits closed timelike curves. The two positive-clock-time inference requires a spacelike identification. This reproduces established flat-cylinder physics and gives no new local cone or evolution law. [Bansal, Laing & Sriharan](https://arxiv.org/abs/gr-qc/0503070v1) · [Harris, Proposition 1.3 and Example 3.1](https://arxiv.org/abs/1412.7742v3)

## One winding length in an expanding space

Now use a spatially flat $3+1$ FLRW metric $ds^2=-c^2dt^2+a(t)^2d\mathbf{x}^2$ with a translation identification of comoving length $L$ along one axis. The scale factor is positive and dimensionless, $t$ is a material clock's proper time, and photons follow metric null geodesics in vacuum. Define conformal distance $X(t)=\int^t c\,dt'/a(t')$. A flash emitted at $t$ along the identified axis first returns at $F(t)$ determined by $X(F(t))=X(t)+L$. Both orientations give the same return for this comoving emitter. In geometric optics a fixed comoving photon wave number gives frequency proportional to $1/a(t)$. Thus
$$
  1+z(t)=\frac{a(F(t))}{a(t)}=F'(t).
$$
Redshift is determined by the complete differentiable timing record, albeit potentially measured with different noise. All higher winding counts compose the same map. This setup differs from returning rays in compact vacuum $2+1$ gravity; that work already uses return times and frequency shifts to probe geometry. [Meusburger](https://arxiv.org/abs/0811.4155v2)

For complete conformal coverage $X(t)\in\mathbb{R}$ and fixed $L$, any alternative $\widetilde X=f\circ X$ with the same return map satisfies $f(x+L)=f(x)+L$. Thus $f(x)=x+p(x)$ for $L$-periodic $p$. Conversely every smooth such $f$ with $1+p'>0$ has the same clock record and gives $\widetilde a=a/[1+p'(X)]$. Holding the physical proper clock fixed makes this change potentially measurable by other experiments. It is the single-translation freedom of Abel's functional equation. [Jarczyk, Łoskot & Zdun on simultaneous Abel equations](https://www.impan.pl/en/publishing-house/journals-and-series/annales-polonici-mathematici/all/60/2/108247/commuting-functions-and-simultaneous-abel-equations)

## A counterexample with positive density and the dominant energy condition

Fix $t_0>0$, $t>0$, $y=\ln(t/t_0)$ and $L=2\pi ct_0$. Compare
$$
 a(t)=t/t_0,\qquad \widetilde a(t)=\frac{t/t_0}{g(y)},\quad g(y)=1+0.1\cos y .
$$
Their conformal primitives are $ct_0 y$ and $ct_0(y+0.1\sin y)$ up to constants. Both are increasing onto the real line. Every one-turn reception is at $e^{2\pi}t$, with $1+z=e^{2\pi}$. Every $n$-turn return and redshift agrees. Yet the first universe coasts, while the second has $t^2\ddot{\widetilde a}/\widetilde a=+1/11$ at $y=0$ and $-1/9$ at $y=\pi$. The comoving geodesic-deviation acceleration distinguishes the metrics.

Both can be sourced in flat Einstein gravity with $\Lambda=0$ by a conserved homogeneous perfect fluid. In units $c=1$, $8\pi G\rho=3H^2$ and $8\pi G(\rho+p)=-2\dot H$. The two models permit different equations of state. For the second, set $J=1-g'/g$ with prime in $y$. Then $H=J/t$, $t^2\dot H=J'-J$, and $t^2\ddot{\widetilde a}/\widetilde a=J'-J+J^2$. The bounds $8/9\le J\le10/9$ and $|J'|\le10/81$ yield $0<-\dot H<3H^2$, hence $\rho>0$ and $-\rho<p<\rho$. The first satisfies these same inequalities. The continuity equation follows by differentiating the Friedmann density and using the pressure relation. This argument provides homogeneous Einstein sources and the dominant energy condition. A fixed common equation of state or perturbative microphysics would be an additional restriction.

## Two independent winding lengths

For two labeled loop families sharing the same isotropic scale, suppose their comoving lengths $L_1,L_2$ are known and $L_2/L_1$ is irrational. With complete return maps, $p=f-\mathrm{id}$ has both periods. Integer combinations of the lengths are dense in the real line; continuity forces $p$ constant. The conformal origin is free and $a(t)$ is unique. If only the common length scale is unknown, rescaling both lengths scales $X$ and rescales $a$ inversely. Rationally related lengths retain a periodic ambiguity for those observed families. Diagonal paths can add another length even on a square torus. The identification assumes the paths have known winding and the light, clock and spatial scale have the stated common coupling. This is an ideal uniqueness result. Finite sparse data and uncertain lengths require a conditioning analysis. [Simultaneous translations](https://www.impan.pl/en/publishing-house/journals-and-series/annales-polonici-mathematici/all/60/2/108247/commuting-functions-and-simultaneous-abel-equations)

A complete continuous record on a conformal slab of width at least $L_1+L_2$ also suffices on that slab when all pairs with both endpoints inside are available. Extend $p$ periodically from one full $L_1$ interval; the observed first translations make it agree with $p$ throughout the slab. The difference of this extension at $x+L_2$ and $x$ is $L_1$-periodic and vanishes on a full $L_1$ interval by the second observed returns. It therefore vanishes everywhere. This duration is a sufficient criterion in conformal distance, which is not known from a proper-time duration alone. [Fine & Wilf, continuous periodic functions](https://doi.org/10.1090/S0002-9939-1965-0174934-9)
