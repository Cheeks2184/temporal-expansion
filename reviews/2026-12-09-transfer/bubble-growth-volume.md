# Independent review of causal bubble growth and the restricted pressure

**LV1/D47–D49.** Reviewed [note 269](../../research/269-bubble-growth-volume.md) at `4bb301572d109bb3a8c103727892ffe91639f7bb`. GPT-6.2 Astra, high effort, independent derivation and falsification. The baseline is flat GR with the same two vacua, transition products, stochastic law and preparation. I accept the finite cold-product obstruction and the conditional asymptotic extension. A stronger finite test gives a negative required rate already at $x=1/2$, for every mixture of the specified spectators. This falls within the accelerating interval of the project's illustrative history.

## Derivation and rate scope

Set light speed to one. In matter conformal time the spacetime intensity per unit comoving volume is $d\mu=\Gamma a^4 d\eta$. Here Γ is the deterministic proposal intensity per physical volume and proper time, equivalently the local intensity conditional on a point still being false. The accepted number per total physical volume and proper time is $f\Gamma$. Using that accepted rate in the cone integral would count survival twice. Earlier seeds cover every descendant of a proposal inside their sphere, by the spatial triangle inequality and additivity of the propagation distance. The ensemble survival probability is therefore the Poisson probability of zero proposals in the backward cone. On an initially false infinite Euclidean slice with common constant speed $0<v\le1$ and point seeds this gives

$$
I=-\log f=\frac{4\pi v^3}{3}\int (\eta-s)_+^3\,d\mu(s),\qquad
I''=8\pi v^3\int(\eta-s)_+\,d\mu(s),\qquad
I^{(4)}=8\pi v^3\mu .
$$

The last identity is distributional, including for seed bursts. The third derivative is a nonnegative cumulative measure evaluated up to the epoch, with a one-sided convention at atoms. Finite prehistory adds a cubic polynomial to the exponent on a later interval and leaves its fourth derivative there unchanged. All these conditions apply even to a rate chosen retrospectively. Spatially correlated or environment-dependent intensities, stochastic geometry with gravitational backreaction, or a bubble-age-dependent speed need a separate probability calculation. Classical primary prior art treats expanding bubbles, percolation and their size distribution. [Turner, Weinberg and Widrow (1992)](https://doi.org/10.1103/PhysRevD.46.2384)

With cold products at negligible wall stress and zero true-vacuum residual, pressure matching gives $I=\log(\Delta/\rho_e)+(3/2)\log(1+x)$. Write $N=\log a, u=x/(1+x), F=(aH)^2$. Then $u_N=6u(1-u)$, $I_N=9u$, and $I''=9Fu[1-\epsilon+6(1-u)]$. Positive dust or radiation admixed with the restricted fluid can only increase $\epsilon$ above its pure-dark value $3u/2$. This gives $I''<0$ at $u>14/15$, or $x>14$, as claimed. The additive normalization of $I$ has no effect on either derivative test.

## A negative required rate during the illustrative acceleration epoch

Write $F=M+R+D$, the dust, radiation and restricted-dark contributions to the squared conformal Hubble rate. They scale as $a^{-1},a^{-2},a^2/\sqrt{1+x}$, respectively. At $x=1/2$ one has $u=1/3$, and the first four $N$ derivatives of $I$ are $3,12,24,-144$. The first three $N$ derivatives of $F$ there are $-M-2R+D, M+4R-3D, -M-8R-19D$. Applying $d/d\eta=\sqrt F\,d/dN$ four times yields, with subscripts denoting $N$ derivatives,

$$
I^{(4)}=F^2 I_{NNNN}+3F F_N I_{NNN}
 +(2F F_{NN}+3 F_N^2/4) I_{NN}
 +(F F_{NNN}/2+F_N F_{NN}/4) I_N .
$$

Substitution gives

$$
I^{(4)}=-\tfrac34\big(247M^2+232R^2+221D^2
                 +488MR+508MD+540RD\big)<0 .
$$

Thus the required measure is negative on an open neighborhood of $x=1/2$. No nonnegative past or present proposal rate, including a singular rate, can generate the exact cold pressure across that neighborhood. This is a sufficient witness, with no claim that it is the first forbidden epoch. The sign holds for every allowed mixture. Acceleration at that epoch depends on the mixture, since $q=(M+2R-D)/(2F)$ there. For note 172's illustrative $y_0=0.85,\Omega_m=0.31,R=0$, it occurs at $a=1.18955$, $q=-0.26841$, before the reported return to deceleration at $a=1.41994$. These are future values in that example. I checked the six coefficients using exact rational arithmetic in Python, both by differentiating the three Friedmann components in the third-derivative expression and by applying the displayed fourth-derivative identity. [Benchmark and its validity limits](../../research/172-restricted-future-window.md)

## Energy and late-time limits

The required complementary cold density is $\rho_c=\rho u$; the false-vacuum density is $\rho(1-u)$. Direct differentiation gives $\dot\rho_c+3H\rho_c=9H\rho u(1-u)=-\Delta\dot f$, positive on the expanding rolling branch. This checks that local dilution and latent-heat release have been counted once in the mean energy. If the pressure and initial total energy are matched at a finite initial scale factor, conservation fixes the subsequent total energy. At a singular $a\to0$ preparation one must exclude an independent homogeneous $Ca^{-3}$ product density, for example by demanding finite initial dark density. Nonzero wall stresses, a nonzero true-vacuum density, and thermal products each require a new stress calculation.

For arbitrary product pressure $p_c\ge0$, pressure matching gives $\Delta f=p_c+\rho(1-u)\ge\rho_e(1+x)^{-3/2}$. Hence $I\le C+(3/2)\log(1+x)$. In the stated flat zero-residual late history $H^2\sim C_H a^{-3}$ with $C_H>0$, so $a\sim C_H\eta^2/4$. Any positive seed mass on a finite earlier time interval gives a cubic lower bound on $I$ in conformal time for constant $v>0$. It exceeds the logarithmic upper bound eventually. An identically zero rate in the pristine cold preparation produces no transition. The proof yields no uniform epoch for hot products from these bounds alone. A future event horizon, a residual vacuum, a different asymptotic background, or loss of validity of the target before the contradiction changes its physical interpretation. Applying the cold fourth-derivative test to the upper bound would be unjustified.

## Wall slowing and a reopening test

For a prescribed common positive speed $v(\eta)$, set $z=\int v\,d\eta$. The causal radius is $z-z_s$, and $d^4I/dz^4=8\pi\,d\mu/dz\ge0$ for a smooth rate (the measure version applies to bursts). The earlier sign in matter conformal time no longer follows. At $x>14$ the weaker necessary convexity condition already requires $v'/v\le I''/I'<0$. Moreover an earlier burst forces $I\gtrsim (z-z_1)^3$, so continued late matching with nonnegative product pressure requires $z=O((\log a)^{1/3})$. A speed bounded away from zero fails this condition.

One explicit kinematic control is a single spatial Poisson burst of comoving number density $n$ on a pristine slice. Its exponent is $4\pi n(z-z_s)^3/3$. Prescribing $z-z_s=(3I/4\pi n)^{1/3}$ matches any smooth increasing positive target on a compact interval and gives subluminal speed there for sufficiently large $n$. On such an interior interval the radius already has a prehistory. This calculation spends a function and a seed density and establishes no material origin.

A concrete reopening is a weakly supercooled hidden transition with deflagration walls whose driving pressure falls as latent heat reheats the plasma. Choose the effective potential, friction, energy partition and initial temperature independently. Solve the temperature, wall and nucleation histories together, then test the pressure including plasma and wall stress through $x=1/2$ for two spectator abundances with the same microscopic inputs. Check whether the assumed common temperature and Poisson intensity survive the reheating fluctuations before interpreting the mean. Slow transitions with reheating and time-dependent velocity have direct precedent. Dark-sector transitions producing massive relics also have precedent. Neither publication supplies the restricted late-time pressure. [Mégevand and Ramírez (2018)](https://arxiv.org/abs/1710.06279v2) · [Freese and Winkler (2023)](https://arxiv.org/abs/2302.11579v1)

**Disposition.** Supporting relevance, corollary of the established cone law applied to this target. Record a conditional mathematical rejection of this exact cold construction. Empirical adequacy of the cosmology remains a separate observational question. There is no held-out predictive comparison. Explanatory superiority is unsupported for this proposal. GR given the same geometry, vacuum difference and offset, products, wall propagation, rate and preparation reproduces the same obstruction. Neither the transition scale in matter units nor a measurable clock follows. Keep the broader LV1 row open.
