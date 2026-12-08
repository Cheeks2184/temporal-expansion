# Does finite scalar charge change the past shear threshold?

The baseline is the [zero-charge metric extension](32-shear-threshold.md). A second regular high-density balance, a charge contribution at lower order than shear, or a cancellation of the leading affine curvature would change its threshold. Keep diagonal Bianchi I, noncompact flat spatial cover, trace-free nonzero homogeneous shear, expanding branch and a comoving isentropic fluid with constant $p=w e$, $0<w<1$. Assume the classical matter law to unbounded density. Use natural units and dimensionless mean scale factor $a$. Prior work tests extendibility by curvature along incomplete rays. [Nomura & Yoshida, §4](https://arxiv.org/abs/2105.05642v2)

## Which charge roots describe regular matter?

Let $v=\sqrt{k}u$, $b=(1+v^2)^{1/2}$, $E=ke=B a^{-3-d}$, $d=3w$, $B>0$. Matter number conservation fixes $E$ and the shift symmetry fixes $P$. On a homogeneous slice the exact charge equation and derivative are
$$
a^3v(1-E/b)=\sqrt{k}P,\qquad
\partial_v[v(1-E/b)]=K=1-E/b^3 .
$$
The regular rolling sector requires $K>0$. Its gradient coefficient $G=1+wE/b$ is positive. For $E>1$ the two stationary points of the charge curve are at $b=E^{1/3}$. Their unsigned charge is $P_f=a^3(E^{2/3}-1)^{3/2}/\sqrt{k}$. Written as $B a^{-d}(1-E^{-2/3})^{3/2}/\sqrt{k}$, this increases without bound into the past. The odd curve tends to signed infinity at either end. For any finite charge it has precisely three roots sufficiently far into the past. The middle root has $v\sim-\sqrt{k}P a^d/B$ for nonzero $P$ and $K<0$. At zero charge it is stationary. The outer roots have opposite rolling orientations. For nonzero $P$ the same-sign root exists at every scale. The opposite-sign regular root terminates toward the future at its fold. Neither encounters a fold toward the past from regular rolling initial data. The expanding Friedmann root below stays positive on every compact interval reached by these solutions. [Conserved charge and regularity](27-pressure-history.md)

## Curvature and extension

On either outer root set $X=b/E$, $z=E^{-2}$ and $p_0=\mathrm{sgn}(v)\sqrt{k}P/B$. The unsquared relation becomes
$$
(X-1)\sqrt{1-z/X^2}=p_0a^d.
$$
The implicit derivative with respect to $X$ at $(X,z)=(1,0)$ is one. The analytic solution there gives each outer root by its orientation and the preceding root count; $X=1+p_0a^d+O(a^d z)$. Write $C_i=\Sigma_i/B$, $S=\sum_i C_i^2$, $H_*^2=1/(6kM^2)$. The material mean Hubble rate $H$ and directional excess $D_i$ obey
$$
H^2=H_*^2[1+zX^{-2}(2/X-1)]+S a^{2d}/(6X^2),
\qquad D_i=H_i-H=C_i a^d/X .
$$
These follow by dividing the Einstein constraint and shear by the appropriate powers of $b$. The scalar energy contribution $1-b^{-2}$ is nonnegative and the fluid contribution $2E/b^3$ positive. An overdot refers to material proper time. With unit covariant axis momentum,
$$
a_i^2 {\rm Ric}(l,l)=-2\dot H+\dot D_i+3H D_i-\sum_jD_j^2
=(3+d)H_* C_i a^d+O(a^{2d}).
$$
Analytic dependence on $a^d,z$ controls differentiated remainders. The ratios $a_i/a\to L_i>0$ since $D_i/H$ is integrable in $d\log a$. Affine distance to the endpoint is asymptotic to $L_i a/H_*$. On a nonzero-shear axis the Ricci contraction therefore has nonzero leading term proportional to affine distance to the power $d-2$. Finite charge cannot remove it.

For sufficiency reuse the [general ray coordinates](32-shear-threshold.md) after constant rescaling to $L_i=1$. Directional scale ratios now satisfy $\partial_a\log l_i=C_i a^{d-1}/(XH)$. The angular integrand $J_i/H-n_i/H_*$ is $O(a^d)$, with each scale derivative costing one power and smooth angular derivatives on compact patches. At $d=2$, $a^d$ and $z=a^{10}/B^2$ are even analytic. The apparent division by $a^2$ under the radial integral is removable. The signed analytic chart has the same nondegenerate limit and finite affine crossing as before.

For $2<d<3$, subtract the de Sitter metric in that chart. The remainder and its first three scale derivatives are $O(a^{d-j})$, $j=0,1,2,3$, including angular derivatives. This follows by expanding the preceding analytic functions, integrating the anisotropy and the ray correction term by term, and using $a=H_*\lambda+O(\lambda^{2d+1})$. Join to de Sitter on the other side. A third derivative bounded by a constant times $\lambda^{d-3}$ gives a $(d-2)$-Hölder second derivative, by integration over any subinterval up to the join. Angles and the bounded ray label vary smoothly. Conversely, a $C^{2,\alpha}$ continuation with $\alpha>d-2$ would make Ricci contracted with the continued affine tangent $\alpha$-Hölder. Its nonzero principal-axis asymptote contradicts that estimate. Thus the exact Hölder exponent here is $3w-2$. Below threshold the same axis obstructs a $C^2$ extension admitting all the rays. This leaves special individual directions below threshold open.

The Einstein and material metrics still have different clocks. On both regular roots $u/b\to\mathrm{sgn}(u)/\sqrt{k}$ and the scalar derivative along a material light ray diverges as $1/a$. Density also diverges. The local metric continuation supplies no regular coupled matter initial data. The result is conditional on the homogeneous model and supplies no measured cosmological boundary. The limit of zero disformal coupling is singular for this high-density balance.
