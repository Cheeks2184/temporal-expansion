# Which geometry can a ring of stationary clocks recover?

The [flat-cylinder experiment](18-winding-clocks.md) identifies a synchronization offset for specified observers. Now allow stationary rates and spatial distances to vary around the path. Give the observer *every* clock's oriented one-lap times and all pairwise redshifts. A pair of metrics with the same record and different curvature at a uniquely identifiable clock disproves curvature recovery. A separate positive control adds local round-trip echoes. The stationary optical time and causal criterion are established; Harris derives them for more general stationary spacetimes. [Harris, §§2–3](https://arxiv.org/abs/1412.7742v3)

## Time gauge and the two laps

Take $t\in\mathbb R$ in seconds and $x$ dimensionless modulo $2\pi$, with smooth periodic coefficients. Fix the clocks at constant $x$ and orient time by the stationary Killing field. Write
$$
ds^2=-c^2 N(x)^2(dt-\alpha(x)dx)^2+h(x)dx^2,\quad
q=\sqrt h/(cN),\quad B=\oint q\,dx,\quad A=\oint\alpha\,dx .
$$
Here $N,h>0$. The optical density $q$ and the shift coefficient $\alpha$ have units of seconds. Photons follow this metric on the cylinder, or an ideal nondispersive vacuum guide with the specified worldsheet. Mirrors are stationary with negligible turnaround delay. No field equation or matter model is imposed. In the local clock frame the null speed is $c$.

Future light satisfies $dt=\alpha dx+q|dx|$. The clock at $x$ reads signed return offsets $T_\pm=N(x)(B\pm A)$. Killing energy conservation gives $\nu_r/\nu_e=N(e)/N(r)$ for stationary emission and reception. All repeated windings multiply the corresponding times. A periodic resynchronization $t'=t+f(x)$ changes $\alpha$ by $f'$; exactly its period survives. A constant change of coordinate-time unit changes $N$ inversely and $q,\alpha$ proportionally. Normalize $N$ to one at a reference clock. The two laps then measure $B$ and $A$ in that clock's proper seconds.

To check that both offsets are physical durations, choose $k=A/B$ and the global time coordinate $T=t-\int^x(\alpha-kq)dx$. The integral has zero period. In this chart the inverse norm of $dT$ is $(k^2-1)/(c^2N^2)$. For $|k|<1$, $T$ increases along future causal curves and its level circles are spacelike. For $|k|=1$ each level is a closed null curve; $T$ still strictly increases on every future timelike curve. For $|k|>1$ the levels are closed timelike curves. Only the subcritical regime admits two positive laps. The synchronization obstruction refers to the fixed clocks.

A rotating detector on an ideal circular light guide in ordinary Minkowski space reproduces any such positive pair at one station. In the lab the reunion times are $2\pi R/(c\mp v)$. Converting them to detector proper time and inverting gives $v/c=(T_+-T_-)/(T_++T_-)$ and $R=c\sqrt{T_+T_-}/(2\pi)$. Guided paths and the specified moving detector are essential. This control does not reproduce arbitrary redshifts from the rest of the network. [Tartaglia & Ruggiero](https://arxiv.org/abs/gr-qc/0401005v3)

## A curvature degeneracy with every station reporting

Knowing $N(x)$, $A$ and $B$ predicts the entire stated record. It leaves the distribution of $q$ free. Take $N=1+\delta\cos x$ with $0<\delta<1$, a constant shift with $|\alpha|<Q$, and compare $q_1=Q$ with $q_2=Q(1+\epsilon\cos x)$, $0<\epsilon<1$, $Q$ in seconds. Both optical periods are $2\pi Q$. On a simply connected patch set $s=\int q\,dx$ and $u=t-\int\alpha\,dx$. The metric becomes $c^2N^2(-du^2+ds^2)$. Its scalar curvature in the convention giving positive curvature for de Sitter is
$$
R=-\frac{2}{c^2N^2q}\frac{d}{dx}\left(\frac{1}{q}\frac{d\log N}{dx}\right).
$$
At the unique maximum-rate clock $x=0$, $R_1=2\delta/[c^2Q^2(1+\delta)^3]$ and $R_2/R_1=(1+\epsilon)^{-2}$. The clock can be singled out by the observed ratios themselves. Every oriented lap time and redshift agrees even at that station. A coordinate resynchronization or a relabeling preserving the marked clocks cannot explain the differing scalar.

## Additional measurement that suffices

Send a pulse from $x$ to a specified stationary mirror at $y$ and back along the *same identified arc*. The emission clock reads $E(x,y)=2N(x)\int_x^y q\,dx$ in the positive orientation. Both shift terms cancel, while the spatial distribution of optical time survives. Exact echoes on arbitrarily short labelled arcs determine $q(x)$ by dividing by $2N(x)$ and the coordinate separation and taking a limit. Recover $h=(cNq)^2$ and choose $\alpha=(A/B)q$ as a representative. This recovers the intrinsic metric up to synchronization and clock normalization. A finite set of mirror intervals generally fixes only their integrals. No material refractive index, clock-dependent rate error, off-path curvature or stable recovery with finite timing precision follows from this ideal inverse problem.

In fact, even all-arc approximate echoes do not uniformly control curvature. Keep the same lapse and use $q_n=Q(1+\epsilon\cos nx)$ for positive integer $n$. The echo difference from constant $q$ on every arc has magnitude at most $4(1+\delta)Q\epsilon/n$ seconds. At the unique maximum-rate clock the curvature ratio remains $(1+\epsilon)^{-2}$ at every $n$. Moreover all exact echoes on arcs of fixed length $2\pi/n$ agree with constant $q$, regardless of emitter density. The positive inverse requires intervals shrinking to the points of interest, or a dense set of such points and continuity. A uniform smoothness assumption independent of $n$ could restore a finite-error bound. [Radar construction](https://arxiv.org/abs/0708.0170v1)
