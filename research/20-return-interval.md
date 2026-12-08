# How tightly can one calibrated light return bound acceleration?

Use the same comoving clock, emitted and received line standard, and flat isotropic metric as in the [stability analysis](19-winding-stability.md). Record $W=H_e\Delta t$ and $Z=\ln(1+z)>0$, with $H_e>0$ independently calibrated. The emission circumference is unspecified. Impose a known bound $|dq/du|\le M$ almost everywhere on the absolutely continuous deceleration $q$, where $u=\ln(a/a_e)$. The constant-q result is the $M=0$ baseline. Decide whether the emission sign is fixed over every admissible history before assigning errors. For an illustrative coasting record take $W=1$, $Z=\ln2$ and $M=1/2$. These numbers are a theoretical stress test. Power-law backgrounds and the relation between $q$ and $H$ are established. [Constant-q cosmology](https://academic.oup.com/mnras/article/422/3/2532/1047901)

## Exact bounds before measuring errors

The definition of $q$ implies $d\ln H/du=-(1+q)$. For $Q(u)=\int_0^u q(v)dv$,
$$
 W=\int_0^Z e^{u+Q(u)}du.
$$
For a candidate $s=q(0)$ the pointwise extremal rates are $s-Mu$ and $s+Mu$. If the model also requires flat Einstein gravity with a total source satisfying the dominant energy condition, use $-1\le q\le2$ and clip the two trajectories at those bounds. Call the duration functionals on the resulting lower and upper trajectories $F_-(s,Z)$ and $F_+(s,Z)$. An exact feasible emission value satisfies
$$
 F_-(s,Z)\le W\le F_+(s,Z).
$$
Necessity follows by integrating the order between trajectories twice, using the monotonicity of the exponential. For sufficiency interpolate the two trajectories at fixed $s$. Every convex combination obeys the slope and value restrictions; its duration sweeps the interval continuously. Both envelopes are strictly increasing in $s$ because different starting values are separated on a positive initial segment. The lower endpoint is therefore the generalized inverse of $F_+$ and the upper endpoint is that of $F_-$, restricting to the physical interval when imposed. The full physical feasibility check is $Z\le W\le(e^{3Z}-1)/3$. The endpoints of the feasible set are included for a Lipschitz stress history. A prior demanding smooth transitions at clipping points would require a separate endpoint-attainment convention.

For an unclipped linear trajectory the integrand is $\exp[(1+s)u\pm Mu^2/2]$. The benchmark gives **$-0.1221541\le q_e\le0.1215934$**: both acceleration signs survive even with exact time and redshift and known emission expansion rate. Both extremizing ramps stay inside the dominant-energy bounds. An independent physical circumference $L_e$ would supply $H_e L_e/c=\int_0^Z e^{Q(u)}du$, a different functional of the history. The two extremizers give 0.691621 and 0.694671 respectively. Measuring the coasting value $\ln2$ would reject both. The interval above is sharp for the two named observables alone.

## Conditioning and covariance

At fixed finite constant-q solution $s_0$ away from the physical boundaries, the endpoints are $s_0\mp MZ/3+O(Z^2)$ for short paths and fixed $M$. The first-order change in duration from a ramp is $\pm MZ^3/6$, while its derivative in $s$ is $Z^2/2+O(Z^3)$. Shrinking the path helps suppress evolution bias while worsening measurement conditioning.

At a regular interior endpoint the derivative in measured coordinates $(\ln W,Z)$ is $g=(W,-\partial_Z F)/\partial_s F$, using its own extremal envelope. For a clipped ramp $\partial_s Q(u)$ is the lesser of $u$ and the time in log scale to the clipping point. The conditional first-order variance is $g^T Cg$ for a joint covariance $C$. Shared clock calibration in $H_e$ and $\Delta t$ must also enter the uncertainty in $W$. In the benchmark, illustrative errors 0.01 in $\ln W$ and 0.003 in $Z$ yield lower-endpoint error scales of 0.0397, 0.0303 and 0.0161 for correlations −0.8, 0 and +0.8. Upper-endpoint scales are 0.0392, 0.0301 and 0.0167. These are two correlated endpoint responses to the same data; adding them as independent measurements would be invalid. For a specified joint error region one instead takes the union of the feasible sets over that region. Marginals or covariance alone do not specify deterministic support or confidence coverage. The short-path data derivatives approach $2/Z$ and $-2/Z^2$. [Numerical replay with clipping](../experiments/return_interval.py)
