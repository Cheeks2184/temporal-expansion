# Independent review of the crossing constraints and acoustic selection

**Revision examined** `3ecdea624391b8bcb8fd81190ededcacc736eddc`. **Assignment** Independent referee for notes 202 and 203, LV2/D42 and LV1/D47. **Method** Analytic rederivation and targeted primary-source search. The reviewer ran in a Codex GPT-6 agent. No finer model or effort identifier was exposed to the reviewer.

## Note 202. Crossing initial data

The clock charge gives $Q=\int N\rho\,dV$. Substituting the local density into this equation fixes the single multiplier on the connected slice. For $y=s/s_0$, $x=A/(b^2s_0^2)$, write $L=\sqrt{1+x}\sqrt{1+x/y^2}$ and $B=1+x/y$. The energy ratio is $\langle L\rangle/\langle B\rangle$ in proper volume. Direct subtraction of the squares gives

    L − B = x(1 − 1/y)²/(L + B).

This proves strict positivity of the excess for every nonconstant profile. It recovers the reported variance coefficient $x/[2(1+x)^2]$ for $y=1+\epsilon f$ with mean-zero $f$. A compensated profile with fixed support and amplitude bounded away from the singular density has an integrated excess of order unity at fixed background densities as the box grows. The same argument supplies no bound on curvature or shear outside its support.

With $U=D^2u$, the three-curvature vanishes and the ADM Hamiltonian has extrinsic part $3H^2-2H\operatorname{tr}U+[(\operatorname{tr}U)^2-\operatorname{tr}(U^2)]/2$. The momentum equation follows by commuting the flat derivatives. For every Fourier mode the squared norm of its wavevector dyad equals the square of its trace. Parseval therefore cancels the integrated quadratic invariant exactly. On the mean-zero subspace the linearized operator is $-2H_0\Delta$, invertible on a fixed torus with $H_0>0$. This checks the small-data implicit-function argument within the specified Hessian family.

For first variations $U_f=d_f\hat k\hat k^T$, $U_g=d_g\hat l\hat l^T$, the mixed quadratic term is $d_fd_g[1-(\hat k\cdot\hat l)^2]$. In the fluctuating expansion equation it enters with a minus sign because $\theta=3H-\Delta u$. Parallel harmonics have zero geometric term and perpendicular harmonics have the full product. Orthogonality of distinct Fourier modes removes the spatial mean of their product. This is an initial gravitational response for zero matter momentum. Its coefficient alone gives neither the sign of the total mixed density response nor a scattering amplitude.

**Objection and decision.** An ordinary GR initial slice with the same $E(x)$, vanishing momentum, flat metric and chosen scalar extrinsic-curvature data returns exactly this angular term for any source of $E(x)$. Retain the dark fixed-charge excess and the existence result as supporting, conditional mathematical results. The angular invariant is standard constraint geometry. A universal lower bound on mean expansion across other free gravitational data, global-in-time wave evolution, and a cutoff all lie outside this construction.

## Note 203. What selects the offset?

Put $c=\sqrt C$ in the instantaneous rest frame. The characteristic variation combines $\delta u=-\delta\chi/\tau$, $\delta\tau=-c\delta\chi$, and $\delta c=\tau C'\delta\chi$. Differentiating the laboratory velocity gives $\delta\xi=[\tau C'-(1-C)/\tau]\delta\chi$. With $X=-\tau^2$, vanishing yields $XC'=C-1$. The speed and the constitutive relation then give $C=1+AX$ and $2(1+AX)P''=-AP'$. The connected regular subluminal branches are affine $P$ for $A=0$ and $P=d+e\sqrt{1+AX}$ for $A>0$, $e\ne0$.

The necessity argument uses fewer independent assumptions than listed. If the future conformal time is infinite and the future acoustic distance finite, there is a sequence tending to the future on which $c\to0$. This excludes the affine case. On that sequence $N^2=A/(1-c^2)\to A$, so $1/v=N(d+ec)\to\sqrt A\,d$. Since $v\to\infty$, $d=0$. An independently specified limiting lapse is redundant. For the selected positive branch $c=(1+Ae^2v^2)^{-1/2}$. On the stipulated matter-like history the acoustic integrand scales as $a^{-7/2}$ and is integrable. The exact history is used here for sufficiency. Necessity needs only the divergence of the light integral and divergence of $v$. Even the weaker constitutive endpoint $\liminf_{v\to\infty}c=0$ selects the same offset in this family.

**Attempted counterexample.** With $A=e=1,d=-1/2$, set $r=\sqrt{1+X}$. For finite $v>0$, $1/v=(r-1/2)/\sqrt{1-r^2}$ is strictly increasing in $r\in(1/2,1)$ from zero to infinity. Thus the counterexample extends across the positive-volume interval. Write $q=Q/W>0$. The homogeneous charge and stress yield

    ρ = q(r−1/2) > 0,       2XP′−P = 1/2−1/r < 0,       λ = ρ/(1/2−1/r) < 0.
    −λ P′ = −λ/(2r) > 0,    −λ(P′+2XP″) = −λ/(2r³) > 0.

These are the positive gradient-energy and time-kinetic coefficients for the frozen scalar in the sign convention $X=-\dot\phi^2+|\nabla\phi|^2$. The pressure is negative and $\rho+p=2X\lambda P'>0$. As $v\to\infty$, $N\to2/\sqrt3$, $\rho=q/(Nv)\propto v^{-1}$, and $c\to1/2$. Thus positivity, frozen hyperbolicity, and dustlike dilution all coexist with an infinite remaining sound horizon in the assumed history. Both quadratic coefficients vanish in the infinite-future limit. The finite-volume signs give no uniform interacting-theory control there.

**Objection and decision.** Accept the conditional shape selection. The premise that the acoustic speed becomes arbitrarily small already encodes which root of the constitutive law is reached. A finite horizon in the reference future supplies that premise. Its observational or microscopic justification is open. GR with the same clock, reference volume, winding, charge, constraint and material criteria repeats the derivation exactly. There is an economy relative to supplying an arbitrary $P$ by hand once those premises are given. No comparative saving over the equivalent material, selection of the physical density or transition scale, or removal of an independent vacuum coefficient follows. Record this as a supporting corollary for LV1. For both notes empirical adequacy is unchanged and no observation was withheld. Neither comparison yields predictive superiority.

## Primary-source search

I searched for planar simple-wave exceptions in k-essence, the covariant generalized-unimodular reduction, and the averaged second invariant of a periodic velocity gradient. Mukohyama, Namba and Watanabe derive the canonical and DBI simple-wave cases on fixed Minkowski spacetime. Barvinsky, Kolganov and Vikman provide the constrained-material comparator. Buchert and Ehlers treat cancellation under periodic averaging for Newtonian cosmology, a precedent for the kinematic identity. The relativistic calculation above follows directly from the ADM constraint. The papers supply neither the acoustic endpoint used here nor empirical grounds for imposing it. [Mukohyama et al.](https://arxiv.org/abs/1605.06418v2) · [Barvinsky et al.](https://arxiv.org/abs/2011.06521v1) · [Buchert and Ehlers](https://arxiv.org/abs/astro-ph/9510056v3)
