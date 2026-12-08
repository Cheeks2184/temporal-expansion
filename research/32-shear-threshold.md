# When does the sheared material metric extend across its past light cone?

The [radiation counterexample](29-material-past.md) leaves a threshold at $w=2/3$. The open test is sufficiency: can all incoming ray directions, including oblique directions, be covered by regular charts? Bounded Ricci curvature on the axes is necessary but cannot answer this question. We retain the same zero-charge rolling constant-disformal fluid solution, noncompact spatial cover, nonzero trace-free homogeneous shear, and $p=w e$, $0<w<1$. The reference comparison is the exactly isotropic chart. Prior Bianchi I work identifies parallelly propagated curvature obstructions to extensions. [Nomura & Yoshida, §4](https://arxiv.org/abs/2105.05642v2)

## The ray coordinates

Set $d=3w$ and keep the normalization of the previous calculation. Rescale spatial coordinates so $l_i=a_i/a\to1$ with $\prod_i l_i=1$. Let $H=H_m$, $H_*>0$, and $\lambda=\int_0^a da'/H(a')$. The exact equations are
$$
H^2=H_*^2(1+a^{6+2d}/B^2)+a^{2d}\textstyle\sum_i C_i^2/6,\qquad
\ln l_i=C_i\int_0^a t^{d-1}\,dt/H(t).
$$
For unit Euclidean direction $n$ put $\chi(a,n)=(\sum n_i^2/l_i^2)^{1/2}$ and $J_i=n_i/(l_i^2\chi)$. The ingoing null ray has conserved covariant spatial momentum $-n_i$ and $d\tau/ds_{\rm aff}=\chi/a$. Its spatial velocity in $\lambda$ is $-J_i/a^2$. At $d\ge2$ the following coordinates integrate that velocity for bounded $v$ and angular position $n$:
$$
x_i=v n_i+\frac{n_i}{aH_*}-
\int_0^a \left[\frac{J_i(t,n)}{H(t)}-\frac{n_i}{H_*}\right]\frac{dt}{t^2}.
$$
The integral is $O(a^{d-1})$. For fixed small $a$ the map $(n,v)\mapsto (x/|x|,|x|-1/(aH_*))$ is a small $C^1$ perturbation of $(n,v)$ on a bounded angular patch. Shrinking the patch gives an embedded collar of the original spacetime. Translation invariance allows changing the spatial origin for any given ray.

Treat $\chi$ as a degree-one homogeneous function of a nonzero momentum. Then $J=\nabla_n\chi$ and the Hessian annihilates $n$, hence $n\cdot\partial_\theta J=0$ for any angular derivative. It follows that $n\cdot\partial_\theta x=0$ exactly. Define $Z_i=ax_i$. Substitution into the material metric gives
$$
g_{\lambda\lambda}=g_{\lambda\theta}=0,\quad g_{\lambda v}=-1/\chi,\quad
g_{vv}=a^2\sum l_i^2 n_i^2,\quad
g_{v\theta}=a\sum l_i^2 n_i\partial_\theta Z_i,\quad
g_{\theta\psi}=\sum l_i^2\partial_\theta Z_i\partial_\psi Z_i .
$$
At $\lambda=0$ the angular block is $H_*^{-2}$ times the unit round metric and $g_{\lambda v}=-1$. This limit is Lorentzian and nondegenerate. Since $d\lambda/ds_{\rm aff}=\chi\to1$, the material rays cross at finite affine parameter.

## Regularity at and above the threshold

For $2<d<3$, $H-H_*=O(a^{2d})$, $l_i-1=O(a^d)$, and $Z_i-n_i(H_*^{-1}+av)=O(a^d)$. These estimates hold after up to two scale derivatives, lowering the exponent by the order differentiated, and after angular differentiation uniformly on compact patches. Indeed the exact positive-root formula for $H$ has convergent local expansions in $a^{2d},a^{6+2d}$; integration of its reciprocal against $t^{d-1}$ and the definition of $J$ preserve the stated derivative bounds. The integrand in $x_i$ starts at $t^{d-2}$. Finally $a=H_*\lambda+O(\lambda^{2d+1})$ with the corresponding derivative bounds. Thus each metric coefficient differs from the isotropic de Sitter coefficient by $O(\lambda^d)$ or smaller, through two derivatives. A de Sitter metric on $\lambda<0$ joins with two continuous derivatives.

At $d=2$ that last difference can have a nonzero quadratic term. Instead use the actual formulas: $H$ is positive even analytic in $a$, $\ln l_i$ is even analytic, and $J_i/H-n_i/H_*$ vanishes to second order. Removing its $a^2$ factor leaves an analytic integrand. Both $Z_i$ and the metric coefficients are analytic in signed $a$ in each analytic angular chart. The inverse $a(\lambda)$ is analytic at zero. Extending these coefficients through zero keeps the second-order shear terms and supplies a local analytic material metric.

For $2<d<3$ and $C_i\ne0$ the [principal-axis curvature](29-material-past.md) behaves as a nonzero constant times $s_{\rm aff}^{d-2}$, with affine origin at the past endpoint. Its limit is zero and its first difference quotient diverges. A $C^3$ extension continuing that affinely parametrized ray would make the Ricci contraction $C^1$ there. Thus the $C^2$ result is sharp among integer regularities for a continuation admitting all these rays. For $0<d<2$ the existing nonzero-axis divergence already rules out such a $C^2$ continuation. These arguments leave open whether special individual directions below threshold admit other continuations.

The threshold concerns the metric measured by matter on this branch. Along every ray $d\phi/ds_{\rm aff}=(u/b)\chi/a$ diverges while $e\propto a^{-3(1+w)}$ diverges. Attaching a regular material metric therefore does not give regular initial data for the scalar, fluid and Einstein metric together. Finite charge, changing high-density sound slope and inhomogeneous shear require their own analysis.
