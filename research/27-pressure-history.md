# Can material acceleration start on a regular pressureful branch?

Decision before the sign search. Retain the [local fluid model](21-fluid-cones.md) and expanding root. The pressureless model has past sign persistence. Test that implication for a single isentropic fluid with positive pressure, energy, enthalpy and 0 < dp/de ≤ 1. A regular trajectory crossing q_m = 0 with dq_m/d ln a < 0 suffices to refute persistence. A sign restricted to one family will be identified as such. No timing exclusion without a path hypothesis.

The material and Einstein metrics share a scale factor. Their proper times obey $d\tau=b\,dt_E$, with $b^2=1+ku^2$, $D=-k<0$ and $u=d\phi/dt_E$. Positive pressure and energy imply $q_E\ge1/2$. The [local equations](21-fluid-cones.md) preclude material acceleration for $D\ge0$ or a stationary field. We treat rolling branches of either orientation. Earlier work studied homogeneous disformal dynamics and singularities in the two frames. Here the question is the sign over an entire trajectory for general causal barotropic stress. [Sakstein, Jordan-frame analysis](https://doi.org/10.1103/PhysRevD.92.123005)

## Which way can a solution cross zero acceleration?

Write $s=b^{-2}$, $t=1-s$, $y=ke/b^3$, $h=kp/b$, $K=1-y$, $G=1+h$ and $c_a^2=dp/de$. All are dimensionless. On the regular branch $0<t,y<1$, $h\ge0$. A prime means $d/d\ln a$. Number conservation, $e'=-3(e+p)$ and $u'=-3uG/K$ give
$$
t'=-6stG/K,\qquad y'=-3(y+sh)+9ytG/K,\qquad
h'=-3c_a^2(y/s+h)+3htG/K .
$$
The sign of material deceleration equals the sign of
$$
F=K(t+2y)q_m=K(2t+y+3h)-3tG(t+2y).
$$
On $F=0$, $G F_h=K(3-2t-y)>0$. Also $F_h/3=1-y-t^2-2ty$ decreases with $y$ and is negative at $y=s$. Hence $y<s$. Only $h'$ depends on sound slope. Differentiating $F'$ with respect to $c_a^2$ gives $-3(y/s+h)F_h<0$, so the smallest crossing derivative occurs at $c_a^2=1$.

Set $A=t/(s-y)$ and $B=y/(s-y)$, so $t=A/(1+A+B)$ and $y=B/(1+A+B)$. Clearing the positive denominator in $F=0$ gives $BD=N$ where
$$
D=(3h+5)A-3h-1,\qquad N=-A^2+(6h+2)A+3h .
$$
If $D\le0$, then $0<A<1$ and $N>0$, inconsistent with $BD=N$. Thus $D,N>0$. For each $h\ge0$, $A$ lies between $L=(1+3h)/(5+3h)$ and the positive root $U$ of $N=0$. Since $N(2)=15h$, write $U=2+x$ with $x\ge0$ and $h=xU/(6U+3)$. Every interior $A$ is $(L+Uz)/(1+z)$ for some $z>0$.

At unit sound slope, before substituting the chart, form
$$
P=(Ks/3) F'=-2s^2tG F_t
 +s[-K(y+sh)+3ytG]F_y
 +[-K(y+sh)+shtG]F_h .
$$
After substituting $B=N/D$ its reduced denominator is $[D(1+A+B)]^4>0$. Under the $(x,z)$ chart the remaining numerator is a rational function whose expanded numerator and denominator contain respectively 233 and 171 nonzero monomials. Every coefficient is positive, and both contain a monomial independent of $x$. This proves $P>0$ including $x=0$. The [exact coefficient replay](../experiments/pressure_certificate.py) differentiates $F$, checks the boundary and denominator identities, and inspects all coefficients. This is a written proof with computer algebra. Proof-assistant formalization remains open.

At every zero, a differentiable trajectory crosses from negative to positive deceleration as $\ln a$ increases. A zero followed eventually by a negative value would require a last zero on that compact interval with nonpositive right derivative. Consequently $q_m<0$ at reception implies $q_m<0$ at every earlier point of the same regular expanding interval.

## Does the regular interval cover the path?

For a global statement suppose the equation of state is continuously differentiable and obeys the stated conditions at every density above reception. Put $m=y/s=ke/b$. The flow gives $m'=-3(1-m)(h+sm)/K$. The sign of $1-m$ is preserved. Going backwards, $m\le1$ if it starts below one, and $m\le m_o$ if it starts above one. Since $s$ decreases into the past, $K\ge\min(1-s_o,K_o)>0$. The rolling field keeps its sign. Causality implies $p(e)\le p_o+e-e_o$ and conservation then bounds $e,p$ on every finite past interval in $\ln a$. Hence $G$ and $|(\ln|u|)'|$ stay bounded there. The Friedmann root remains positive and finite, and the solution continues to every finite past redshift. For a fluid model supplied only over a finite density range, verify path coverage independently.

## Observational consequence

The [finite-redshift timing bound](12-gravitating-dust.md) needs $q_E\ge1/2$, $q_m\le0$ throughout the path and a tensor cone slower than material light. Pressure preserves the first condition. Persistence supplies the second for acceleration at reception, and $r=1/b<1$ supplies the third. With the same host redshift 0.00980, burst lag ceiling 10 s and one-year allowance to host imaging, the angular-distance ceiling is about 411 light-years. The surface-brightness-fluctuation distance calibration gives about 130 million light-years after transfer. This excludes the stated branch as today's acceleration **if** the model describes the path and source clocks, host redshift, photon transport and stellar calibration transfer as in D9. The observation is reused. Changing the potential, disformal coefficient or equation-of-state domain reopens the argument. [Timing and host inputs](../data/ngc4993.json)
