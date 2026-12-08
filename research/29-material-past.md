# What reaches the past boundary in the disformal fluid model?

The [history test](27-pressure-history.md) gives evolution to every finite redshift for a rolling expanding solution and an equation of state valid at all higher densities. Here the question is whether a material light ray can reach a regular metric boundary at infinite redshift. The baseline is the flat slicing of de Sitter spacetime. A divergent curvature component in an affinely transported frame rules out a twice continuously differentiable extension along that ray. Test exact isotropy first, then perturb the geometry by homogeneous shear at fixed fluid law. No astronomical or laboratory measurement enters. The flat FLRW extension criterion and the Bianchi I tidal test are established. The calculation below applies them to the two metrics and their source fields. [Yoshida & Quintin](https://arxiv.org/abs/1803.07085v2) · [Geshnizjani, Ling & Quintin](https://arxiv.org/abs/2305.01676v2) · [Nomura & Yoshida](https://doi.org/10.1088/1475-7516/2021/07/047)

## Different past limits of the two metrics

Work on the noncompact flat spatial cover, with dimensionless scale $a$, in units $c=\hbar=1$. Use the global fluid hypotheses of D12, $k=-D>0$, either sign of rolling field and any conserved charge. The Friedmann constraint in material proper time gives
$$
3k M^2 H_m^2=(1-s)/2+y,\qquad H_*=(6kM^2)^{-1/2}.
$$
Since $G/K\ge1$, the scalar equation implies $|u|\ge |u_o|(a_o/a)^3$. Thus $s=(1+ku^2)^{-1}=O(a^6)$. Charge conservation gives $m=ke/b=1-P/(a^3u)$ bounded, so $y=sm=O(a^6)$. The pressure bound $p\le e+\mathrm{const}$ also bounds $h=kp/b$. Substituting into the [deceleration formula](27-pressure-history.md) gives $q_m+1=O(a^6)$ uniformly in bounded $h$: the terms independent of $s,y$ cancel for every $h$. Consequently $H_m=H_*+O(a^6)$ and $dH_m/d\tau=O(a^6)$. The material FLRW curvature tends to de Sitter curvature. This is an early-time limit and allows later deceleration.

Comoving material proper time $\int da/(aH_m)$ diverges logarithmically toward the past. A radial material light ray normalized by $d\tau/d\lambda=1/a$ has finite affine length $\lambda=\int_0^a da/H_m$. By contrast $H_E=H_m/\sqrt{s}$ diverges at least as $a^{-3}$, its past comoving proper time is finite, and the Einstein Kretschmann scalar is at least $12H_E^4$. Timelike source density obeys $e\ge e_o(a_o/a)^3$. These are distinct physical diagnostics.

## Local material extension and the scalar obstruction

Use conformal time $d\eta=d\tau/a$ and $v=r+\eta$. At bounded $v$, the material metric is
$$
-2d\lambda\,dv+a^2dv^2+R^2d\Omega^2,\qquad R=a(v-\eta).
$$
Here $a=H_*\lambda+O(\lambda^7)$ and $\eta=-1/(H_*a)+C+O(a^5)$. Derivatives are controlled by the dynamics, independently of differentiating a remainder estimate. In the affine coordinate $a'=H_m$, $a''=(dH_m/d\tau)/a=O(a^5)$, $R'=H_m(v-\eta)-1/a$ and $R''=a''(v-\eta)=O(a^4)$. The limit of $R'$ is $H_*(v-C)$, and $\partial_v R'=H_m$. For negative $\lambda$ choose $a_d=H_*\lambda$ and $R_d=H_*^{-1}+H_*\lambda(v-C)$ in these metric coefficients. Their values and derivatives through order two match, the radial block has determinant $-1$, and the sphere has finite nonzero radius. This gives a local $C^2$ Lorentzian extension across the ray's past endpoint.

The extension is nonunique and purely geometric. Along this normalized null ray $d\phi/d\lambda=u/(ba)$ diverges as $\pm1/(\sqrt{k}\,a)$. Even allowing constant scalar shifts cannot extend its gradient continuously along the ray. The diverging matter density independently obstructs a regular coupled-fluid continuation. Nothing here decides global extension after spatial identifications.

## How fragile is the boundary to anisotropy?

Consider the diagonal Bianchi I Einstein metric with directional scale factors $a_i$ and mean $a=(a_1a_2a_3)^{1/3}$. Homogeneous scalar and comoving fluid give isotropic spatial stress because the disformal derivative is purely temporal. Subtracting two spatial Einstein equations gives $H_{E,i}-H_E=\Sigma_i/a^3$ with $\sum_i\Sigma_i=0$. The $00$ constraint is $3H_E^2=\rho_E/M^2+\sum_i\Sigma_i^2/(2a^6)$. The spatial volume preserves the same number and scalar charges. Choose the rolling $P=0$ branch with $p=w e$, $0<w<1$, on $ke>1$. Then $b=ke=B a^{-3(1+w)}$ for constant $B>0$, $u^2=(b^2-1)/k$, $K=1-b^{-2}>0$, $G=1+w$. These equations follow also by taking $e(n)\propto n^{1+w}$. Take the expanding root. Write $C_i=\Sigma_i/B$, $d=3w$, $S=\sum_i C_i^2$, and a dot for material proper time. Exactly,
$$
H^2=H_*^2(1+a^{6+2d}/B^2)+Sa^{2d}/6,\qquad
H_i=H+C_i a^d .
$$
The ratios $a_i/a$ approach positive constants $L_i$, since the integral of $C_i a^d/H$ in $d\ln a$ converges. All directional Hubble rates tend to $H_*$. Each comoving orthonormal curvature component tends to its de Sitter value. Nevertheless the material affine norm of a photon tangent grows toward the past.

Choose an axis $i$ with $C_i\ne0$ and normalize its conserved spatial momentum to one. The affine energy is $1/a_i$ and $d\lambda=a_i\,d\tau$, giving a finite past endpoint. In signature $(-,+,+,+)$ with $R_{00}=-\sum_j(\dot H_j+H_j^2)$, the null tangent $l$ gives
$$
a_i^2 R_{\mu\nu}l^\mu l^\nu
=-2\dot H +(3+d)H C_i a^d-S a^{2d}.
$$
This follows by adding $R_{00}$ and $R_{ii}/a_i^2=\dot H_i+3HH_i$. Since $\dot H=O(a^{2d})$, the leading contraction is $(3+d)H_* C_i a^{d-2}/L_i^2$. In particular radiation ($w=1/3$) gives an inverse-scale divergence along that axis for every nonzero shear of this type, however small its initial amplitude. A $C^2$ metric continuation of that affine ray would give finite continuous Ricci components and finite tangent there. This counterexample rules out stability of the isotropic extension against homogeneous shear. For $w\ge2/3$ this particular divergence disappears. Bounded Ricci along one axis alone cannot establish extendibility.

All speeds, clock readings and extension statements refer to their specified metric. The limit $D=0$ removes the lapse difference and the rolling zero-charge high-density branch used for the shear example. The homogeneous past limit requires extrapolating the same classical fluid and constant disformal theory to unbounded density.
