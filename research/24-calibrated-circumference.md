# Can a causal barotropic fluid reproduce both coasting return observables?

Before numerical evaluation, fix a compact, spatially flat isotropic GR background, one measured winding, an independently calibrated physical circumference at emission, the calibrated emission Hubble rate, return duration, and standard endpoint redshift. The baseline is coasting. Ask whether a single isentropic barotropic fluid of positive enthalpy and $0\le dp/d\rho\le1$ can match that record at a fixed redshift ratio $R>1$. An admissible matching history would falsify strict separation. Test a canonical scalar with a free potential as a control for the restriction on matter. This is an exact thought experiment.

## The two calibrated observables

One comoving observer in a flat expanding FLRW spacetime emits and receives a photon after one known winding. A common proper time and a common comoving frequency standard define $H_e>0$, the elapsed $\Delta t$, and $R=1+z=a_o/a_e$. Independently measure the emission proper circumference $L_e$. With $u=\ln(a/a_e)$, $Z=\ln R$, $y=\rho/\rho_e=(H/H_e)^2$, set $f=e^{-u}/\sqrt y$. Then
$$
W=H_e\Delta t=\int_0^Z e^u f(u)du,\qquad
V=H_e L_e/c=\int_0^Z f(u)du,\qquad
q=\frac{d\ln f}{du}.
$$
All three recorded quantities $W,V,R$ are dimensionless. The circumference comes from the null integral with the emission scale, while $W$ comes from proper time. A constant rescaling of comoving coordinates preserves both. A coasting scale factor gives $f=1$, $W=R-1$ and $V=Z$. Distance and time bounds based on energy conditions and phase-flow inequalities for barotropic fluids have established precedents. Here the two integrals share their endpoints, emission normalization and time history. [Santos et al.](https://arxiv.org/abs/0706.1779) · [Scherrer](https://doi.org/10.1103/PhysRevD.73.043502) · [Linder and Scherrer](https://doi.org/10.1103/PhysRevD.80.023008)

## Two attainable bounds at a fixed duration

In this section set $c=1$ in the stress equations. Assume a single differentiable total pressure $p(\rho)$, $\rho>0$, $\rho+p>0$ and $0\le c_a^2=dp/d\rho\le1$ throughout the observed interval. Spatial flatness relates the total density to $H^2$. Conservation gives $\rho'=-3(\rho+p)$ in $u$. With $x=e^{-3u}$ and subscripts denoting derivatives in $x$, this implies $y_x=(\rho+p)/(\rho_e x)>0$ and
$$
xy_{xx}/y_x=c_a^2 .
$$
Consequently $y$ is convex in $x$ and concave in $x^2$, since the second derivative in $x^2$ is $(xy_{xx}-y_x)/(4x^3)$. These curvature statements concern the total source. Positive principal sound speed for each of several independent components alone need not imply them for the total pressure history.

Compare with $y_k=1-B+B e^{-3ku}$ for $k=1,2$. The corresponding equation of state is $p=(k-1)\rho-k(1-B)\rho_e$, so its sound speed squared is $k-1$. For each $k$, choose $B_k$ to give $W=R-1$. The duration increases continuously and strictly with $B$. At $B=0$ it is $Z<R-1$. At $B=1$ it is the integral of $e^{3ku/2}$, exceeding the integral of $e^u$. Thus $0<B_k<1$ exists uniquely. Each endpoint fluid has positive density and enthalpy and obeys the dominant energy condition on the interval.

For the lower bound use the secant $S=(1-y)/(1-x)$. By convexity this increases with $x$, hence decreases from emission to reception. The difference $y-y_1=(1-x)(B_1-S)$ can only cross from negative to positive. The difference $f-f_1$ can only cross from positive to negative. Equal $W$ gives zero integral of $e^u(f-f_1)$. Unless the histories coincide, the difference takes both signs. Choosing any crossing $u_*$ then gives
$$
 V-V_1=\int_0^Z(1-e^{u-u_*})(f-f_1)du>0.
$$
Concavity in $x^2$ reverses these signs for $k=2$. Thus $V_1\le V\le V_2$. Equality on either side requires the corresponding affine density throughout the interval. Every intermediate value occurs, by the same duration matching with $k$ varying continuously from one to two. The bound is sharp even within the dominant energy condition. Strictly positive sound speed replaces the lower endpoint with an infimum.

To compare with coasting, conservation and $q=(1+3p/\rho)/2$ give $dq/du=(1+q)(2q-1-3c_a^2)$. Wherever $q=0$ its derivative is strictly negative. Thus $q$ can cross zero only downward. Since $f(0)=1$ and $f'/f=q$, a history matching the coasting duration must start above coasting in $f$ and cross below it once. An identically coasting fluid would require $dp/d\rho=-1/3$ along the history. The same signed integral with $f_1$ compared to one proves $V_1>Z$. The lower bound already follows for nonnegative $dp/d\rho$ without a causal upper limit. The sharp upper bound uses $dp/d\rho\le1$.

At $R=2$ and $W=1$ the two extremizers have $B_1=0.81124336$ and $B_2=0.64082281$. The sharp dimensionless circumference interval is **$[0.69616807,0.70296169]$**. Its lower end exceeds the coasting value $\ln2$ by **0.00302089**, about 0.44% of the coasting circumference. With $W$ and $R$ fixed, a smaller measured $V$ than the lower end contradicts this fluid class.

For short paths the separation deteriorates rapidly. For either affine extremizer let $g=1+3(k-1)$. Duration matching gives $q_e=gZ/3+O(Z^2)$, by expanding $f-1=q_e u-gu^2/2+O(Z^3)$ uniformly for $0\le u\le Z$. Here the matching $B_k$ tends to $2/(3k)$ by the first nonconstant term in the duration, so $q_e=O(Z)$ and $q'_e=-g+O(Z)$. Subtract the zero weighted integral: $V_k-Z=-\int_0^Z(e^u-1)(f-1)du=gZ^4/72+O(Z^5)$. This is a finite-$R$ separation, with no redshift-independent precision margin.

For uncertain measurements, fit neither integral twice. In a neighborhood of the benchmark the same secant comparison applies at measured $W,Z$ with $B$ retuned. For the lower residual $V-V_1(W,Z)$ the gradient in $(W,V,Z)$ is $(-V_B/W_B,1,-V_Z+V_BW_Z/W_B)$, with the partials of the lower comparator taken before retuning. Propagate a measured joint covariance by this gradient or test the full joint error region against the feasible set. $V$ and $W$ share $H_e$. No measured covariance, winding identification or astronomical exclusion is assumed.

## Why a canonical scalar can pass the same test

For arbitrary $Z>0$ take $g(u)=u^3(Z-u)^4$ and $f=1+\epsilon(g''+g')$. The endpoint conditions $g=g'=g''=0$ fix $f=1$ at both ends. Integration by parts gives $\int(g''+g')=0$ and $\int e^u(g''+g')=[e^ug']_0^Z=0$. Both observables and both endpoint Hubble rates therefore match coasting exactly. Yet $q_e=6\epsilon Z^4$ can have either sign, and $q_o=0$ in both cases. At fixed $Z$, sufficiently small nonzero $|\epsilon|$ keeps $f>0$, $-1<q<2$ and even $|dq/du|$ below any prescribed positive bound. The two geometries can use the same calibrated circumference and emission scale.

Taking $H=H_e e^{-u}/f$, one obtains a monotone canonical scalar with $d\phi/du=M\sqrt{2(1+q)}$ and potential $U(\phi(u))=M^2H^2(2-q)$, with $M$ the reduced Planck mass. This provides a local, regular, positive-potential solution of flat GR and stress conservation. Its characteristic speed is luminal even though the background derivative $\dot p/\dot\rho$ can be negative. The potential can differ between histories. The obstruction above thus tests a particular physical description of matter, while a freely reconstructed scalar leaves the sign ambiguous. [Canonical scalar precedent](https://doi.org/10.1103/PhysRevD.57.4686) · [Calibration model](20-return-interval.md)

![The sharp fluid interval lies above the coasting circumference at fixed duration, with the gap growing over the plotted redshifts.](circumference-band.png)
