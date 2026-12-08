# Does a small error in winding-clock data imply a small error in acceleration?

The [exact inverse](18-winding-clocks.md) determines an isotropic scale history from two known incommensurate winding lengths with appropriate continuous coverage. Test continuity of acceleration recovery at the coasting solution. Data errors are uniform **log ratios** of return durations and endpoint frequency ratios, with the emission clock, comoving lengths, local scale and Hubble rate calibrated. The target is $t_0^2\ddot a(t_0)/a(t_0)$. To disprove continuity, find a sequence with vanishing data errors and a fixed error in this target. The argument uses no parameter fit or astronomical sample.

## A family with matched local rulers and expansion rate

Use the flat $3+1$ GR setup of A4 with $y=\ln(t/t_0)$, and reference $a_0=t/t_0$. For every positive integer $n$ let $\epsilon=1/50$ and define
$$
 g_n(y)=1+\frac{\epsilon}{n^2}(\cos 2ny-\cos ny),\qquad
 a_n(t)=\frac{t/t_0}{g_n(y)}.
$$
The conformal distance divided by $ct_0$ is
$$
 B_n(y)=y+\frac{\epsilon}{n^3}\left(\tfrac12\sin 2ny-\sin ny\right).
$$
Its derivative is $g_n>0$. At $t=t_0$ every model has $a=1$, $H=1/t_0$. Since $g_n'(0)=0$ and $g_n''(0)=-3\epsilon$, every perturbed model has **$t_0^2\ddot a_n/a_n=3/50$** there. The reference value is zero. The comoving tidal relative acceleration separates the clocks' surroundings even with identical instantaneous ruler and expansion calibrations.

These solutions expand with positive density and obey the dominant energy condition. For all $n$, $g_n\ge24/25$, $|g_n'|\le3\epsilon$ and $|g_n''|\le5\epsilon$. Write $J=1-g_n'/g_n$, so $|J-1|\le1/16$, $|J'|\le5/48+1/256<1/8$. Then $H=J/t$ and $0<-t^2\dot H=J-J'<3J^2$. In units $c=1$, one explicit homogeneous source for each member is a minimally coupled canonical scalar in Einstein gravity with reduced Planck mass $M$. Set $\dot\phi=\sqrt{-2M^2\dot H}$ and $V(\phi(t))=M^2(3H^2+\dot H)>0$. The positive root gives a single-valued potential on the traversed field interval. Einstein conservation gives the scalar equation. This is a reconstruction with a potentially different potential for each $n$; it does not prove stability for all perturbations, a common effective-theory cutoff, or viability of one prescribed potential.

## Uniform control of the clock observations

For any labeled path length $L>0$, let $\ell=L/(ct_0)$. If $Y=\ln(F_n(t)/t_0)$ is the reception log time, then $B_n(Y)-B_n(y)=\ell$. The coasting solution gives $Y_0=y+\ell$. Boundedness of the sine terms implies
$$
 |Y-Y_0|\le3\epsilon/n^3,\qquad
 \left|\ln\frac{1+z_n}{1+z_0}\right|
 \le3\epsilon/n^3+\ln\frac{1+2\epsilon/n^2}{1-2\epsilon/n^2}.
$$
The redshift ratio follows from $a_n(F_n)/a_n(t)=e^{Y-y}g_n(y)/g_n(Y)$. These bounds hold for all emission times and path lengths, including multiple windings. The first bound compares reception epochs counted from a common origin.

The actual elapsed proper times $\Delta_n=F_n(t)-t$ also converge in relative error without choosing a clock origin. Set $u=Y-y>0$. Then $\ell/u$ is the mean of $g_n$ over that interval, between $1-2\epsilon/n^2$ and $1+2\epsilon/n^2$. Since $d\ln(e^u-1)/du\le1+1/u$,
$$
 \left|\ln\frac{\Delta_n}{\Delta_0}\right|
 \le |u-\ell|+|\ln(u/\ell)|\le 3\epsilon/n^3-\ln(1-2\epsilon/n^2).
$$
At $n=100$, all relative timing and redshift log errors are below $4.07\times10^{-6}$ and $8.07\times10^{-6}$ respectively. Both bounds tend to zero while the local acceleration gap stays at 0.06. On any compact time and path range this also implies ordinary absolute convergence. An unbounded absolute timing-error metric on the entire future is a different observation model.

Thus even where the exact inverse is unique, evaluation of acceleration at the calibration event is **discontinuous at the coasting record** in this data norm. The construction changes the stress law and its higher derivatives; it makes no generic claim about conditioning inside a fixed finite-dimensional dynamical theory. Direct geodesic deviation probes the missing curvature locally. A quantitative smoothness or matter prior may control the sensitivity to rapid variations. [Offline calculation](../experiments/winding_stability.py) · [Mathematical context](18-winding-clocks.md)

[Observation-error bounds and acceleration gap as the variation becomes faster](winding-stability.png). The two decreasing curves bound errors in natural logarithms. The horizontal line gives the actual absolute difference in $t_0^2\ddot a/a$ at the marked event. No data points or uncertainties in this figure come from an observation.

## Positive control with a matter prior

Take instead one flat GR fluid of unknown **constant** $w=p/\rho$, with zero separate cosmological constant and $H_e>0$ calibrated at emission. Then $q=(1+3w)/2$ is constant on the measured interval. Writing $x=a/a_e$ gives $H=H_e x^{-(1+q)}$. The time and endpoint redshift of one return satisfy
$$
 W=H_e\Delta t=\int_1^R x^q\,dx,\qquad R=1+z>1 .
$$
For every finite $q$, $J_q=\int_1^R x^q\ln x\,dx>0$. Thus $W$ determines $q$ uniquely within the model when the observed pair lies in its allowed range. At $q=-1$ the integral is $\ln R$. The loop length is absent because the clock records both endpoints.

Linearizing gives $dq=[W\,d\ln W-R^{q+1}d\ln R]/J_q$. At coasting and $R=2$, $J_q=2\ln2-1$; the coefficients are approximately +2.59 and −5.18. For short paths, $J_q\sim(\ln R)^2/2$, so absolute log-redshift errors are strongly amplified. A free $H_e$ can reproduce one duration at any $q$ by adjusting the local expansion scale and the unspecified loop length. This identifies precisely where the positive result draws on a matter prior and an independent calibration. [Power-law FLRW background](https://academic.oup.com/mnras/article/422/3/2532/1047901)

In the constant-q family the sign is particularly simple: $q<0$ exactly when $W<R-1$. For example at $R=2$ the same duration is attainable in both de Sitter expansion and radiation domination when $H_e$ and the physical circumference are free. Set $H_e\Delta t=\ln 2$ and $3/2$, respectively; the corresponding emission circumferences are $c\Delta t/(2\ln 2)$ and $2c\Delta t/3$.
