# Can all three wave speeds agree during material acceleration?

The [dust background](12-gravitating-dust.md) permits the tensor and photon speeds to approach each other at one accelerating epoch. Ask whether the scalar that drives their difference can approach the same speed. The baseline is the regular, expanding, spatially flat GR solution with a canonical shift-symmetric scalar, positive cold dust, zero potential and constant disformal coupling. The discriminant is a sequence of accelerating initial data on which the fastest-to-slowest *propagating* speed ratio tends to one. Compare the three characteristics before assigning any emission or clock model. Koivisto, Mota & Zumalacárregui give the disformal particle action and effective scalar principal tensor in Eqs. (4) and (7). Their example with varying couplings and a potential has different background dynamics. [Primary source](https://arxiv.org/pdf/1205.3167v2)

## Short-wavelength equations on a rolling dust background

Use a local Einstein orthonormal rest frame with $c=\hbar=1$, scalar velocity $u$, $b^2=1-Du^2>0$ and material proper time $d\tau=b\,dt_E$. The instantaneous spatial rods of the two metrics agree. Write $\sigma=\mu/a^3$ for material rest mass per physical volume and $\rho_d=\sigma/b$ for Einstein dust energy density. No dust particles enter or leave the material labels. For particle location $x=q+\xi(t,q)$ and scalar perturbation $\pi$, the pullback along a worldline is
$$
 \frac{d\phi(t,q+\xi)}{dt}=u+\dot\pi+\partial_t(\xi\cdot\nabla\pi)+O(3).
$$
The evaluation at the displaced position supplies the $\xi\cdot\nabla\dot\pi$ term. Expand the dust action $-\sigma\sqrt{1-|\dot\xi|^2-D(d\phi/dt)^2}$ per unit reference volume. The bilinear mixing is $(\sigma Du/b)\partial_t(\xi\cdot\nabla\pi)$, a boundary derivative at frozen coefficients for compactly supported variations. A varying coefficient leaves a lower-derivative contribution. With the canonical scalar, the principal quadratic Lagrangian is
$$
 \mathcal L^{(2)}_{\rm pr}
 =\tfrac12 K\dot\pi^2-\tfrac12|\nabla\pi|^2+\tfrac12\rho_d|\dot\xi|^2,
 \qquad K=1+D\rho_d/b^2 .
$$
The principal tensor of the independent covariant field equation is $g^{\mu\nu}-DT_d^{\mu\nu}/b^2$, which gives the same coefficients for comoving dust. Pressureless displacement has zero sound speed in its rest frame. The GR tensor travels at Einstein unit speed, test photons at $b$, and the scalar at $1/\sqrt K$ for $K>0$. Ratios to material light speed are therefore $r=1/b$, $1$ and $r/\sqrt K$. These local ratios are invariant under common time relabeling. For $D\to0$ at fixed regular background all three approach one. Positive $K$ gives a positive scalar principal energy; $K=0$ is degenerate and $K<0$ gives an imaginary high-frequency scalar speed. The result tests the high-frequency principal part on frozen metric and matter coefficients. Jeans growth, metric constraints at finite wavelength, caustics, nonlinear stability and a microscopic completion require additional analysis.

## A sharp lower bound on the spread

Acceleration on the regular branch requires $D=-k<0$. Put $s=r^2$. A rolling state has $0<s,K<1$, $ku^2=(1-s)/s$ and $k\rho_d=(1-K)/s$. The background equations give
$$
 q_m=\frac{3-K-2s}{3-2K-s}-\frac{3(1-s)}{K}.
$$
The tensor is slowest, so the squared ratio of the fastest to slowest of the three waves is $1/\min(s,K)$. To have a ratio at most $2/\sqrt3$ requires $s,K\ge3/4$. Let $A=4(1-K)$ and $B=4(1-s)$, both in $[0,1]$ on this square. For the numerator $Q=K(3-K-2s)-3(1-s)(3-2K-s)$ the exact identity
$$
16Q=3A(1-B)+5B(1-A)+A(1-A)+3B(1-B)
$$
makes its nonnegativity explicit. The denominator $K(3-2K-s)>0$ in the physical interior. Hence strict material acceleration requires a fastest-to-slowest speed ratio **strictly above $2/\sqrt3=1.1547005\ldots$**.

The constant is optimal. Set $K=s<3/4$ and approach $3/4$ from below. The scalar and photon agree, $q_E=1$, and $q_m=4-3/s<0$. At any such state take $k,\mu>0$, $a^3=k\mu s^{3/2}/(1-s)$, the positive rolling $u$ above and the expanding Friedmann root. These initial data satisfy the charge constraint with the charge evaluated at that state. The limiting state coasts. This construction varies admissible initial data and need not trace one solution. In the opposite limit, on accelerating sequences with $r\to1$, $K<6(1-s)$ forces the scalar speed relative to matter to diverge at principal order.

The Lean theorem checks the numerator sign on the closed square in a linearly ordered commutative ring. The particle expansion, existence of regular local backgrounds and physical interpretation have written proofs. No scalar arrival time was observed in GW170817. The speed spread therefore supplies a conditional mathematical obstruction to a common characteristic speed in this model. Interpreting the limit as a received high-frequency signal would require a scalar source and detector, and a range of scales shorter than the coefficient evolution time (including $K/|\dot K|$) within the validity of the effective dust model. Such a frequency range is not assured near degeneracy. [Kernel-checked inequality](../formalization/Dust.lean)
