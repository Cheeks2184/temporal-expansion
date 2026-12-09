# Independent review of note 218

Reviewed revision `8820274fa04bc747bc8644a4dbd2611edc16f446`, GPT-6.2 Astra, high effort. **Accept the scoped obstruction.** At fixed ordinary volume, the auxiliary lapse responds even to an exchange of dust for radiation at fixed total density. The physical expansion also has a mixed dust–radiation response that the restricted Einstein source lacks. LV1 remains open. This is supporting evidence and a corollary of known cosmological field equations. The comparison uses no validation data. [Note 218](../../research/218-affine-volume-clock.md)

## Clock and expansion

Choose ordinary proper time along the common fluid worldlines. With positive lapse and spatial scale ratios $u,y$, the volume ratio is $uy^3$. The temporal and spatial eigenvalues of the metric equation give $y^3/u=A$ and $uy=B$, where $A=\lambda +\epsilon \rho /M^2$ and $B=\lambda -\epsilon p/M^2$. Thus $u=(B^3/A)^{1/4}$, $y=(AB)^{1/4}$, and the auxiliary null speed measured with ordinary lengths and time is $u/y=\sqrt{B/A}$. Holding $m+r$ fixed while replacing dust by radiation leaves $A$ constant and changes $B$ by $-\epsilon \,\delta r/(3M^2)$. This isolates the effect of pressure with every ordinary rod and clock still coupled to $g$. Choosing auxiliary proper time as a coordinate transforms both metrics and preserves their lapse ratio. The determinant action supplies no matter oscillator whose ticks are counted in auxiliary proper time. [Bañados and Ferreira](https://arxiv.org/abs/1006.1769v2) · [Escamilla-Rivera, Bañados and Ferreira](https://arxiv.org/abs/1204.1691v2)

For the independent expansion check, use the mixed Einstein tensor of the auxiliary metric. From $q=g+\epsilon R(q)$, its temporal component is $G^0{}_0(q)=[-2-u^{-2}+3y^{-2}]/(2\epsilon )$. Spatial flatness makes this $-3H_q^2$. Applying the chain rule to the auxiliary scale $ay$ gives $uH_q=HD$, with $D=1+d\ln y/d\ln a$. For separately conserved dust $m$ and radiation $r$,

    D = 1 + ε[−(3m+4r)/A + 4r/(3B)]/(4M²),
    6εH² = [1 + 2u² − 3B/A]/D² .

Both the expansion rate and the densities here refer to the ordinary metric. To extract the cross term independently, set $\lambda =1$, $x=\epsilon m/M^2$, $z=\epsilon r/M^2$, and evaluate the exact formula along three rays. Each entry gives the expansion of $\epsilon H^2$ through second order in $s$.

| $(x,z)$ | $\epsilon H^2$ |
| --- | --- |
| $(s,0)$ | $s/3+s^2/8$ |
| $(0,s)$ | $s/3$ |
| $(s,s)$ | $2s/3+17s^2/72$ |

For example, on the diagonal the numerator is $4s-119s^2/12+O(s^3)$ and $D=1-17s/12+O(s^2)$. Subtracting the two axis values gives $17/72-1/8=1/9$. The dimensionful mixed derivative of $H^2$ at zero is therefore $\epsilon /(9M^4)$ for either sign of nonzero $\epsilon$. Evaluating the derivative by continuation to zero is legitimate because $A=B=D=1$ there. Its sign persists on sufficiently small rectangles of positive physical densities.

## Scope, vacuum and equal inputs

In flat Einstein gravity at fixed volume, $3M^2H^2=m+r+\rho _{\rm clock}(a,Q,W)$. The four-corner difference cancels exactly for independent abundances. The affine mixed derivative is real analytic wherever $A,B>0$ and $D\ne 0$. If it vanished throughout any open patch of the connected analytic component adjoining the origin, the identity theorem would force it to vanish near the origin too. This establishes incompatibility of the two exact history families on that component for $\lambda =1$. The proof permits isolated zeros, special trajectories and arbitrarily close agreement as $\epsilon \to 0$. It supplies no bound on $\epsilon$. On any one expanding history one can define $\rho _{\rm eff}(a)=3M^2H^2(a)-m(a)-r(a)$. That construction requires a new function or an abundance-dependent prescription when histories change.

For a constant vacuum $T^a{}_b=-\Delta \delta ^a_b$, both eigenvalues equal $C=\lambda +\epsilon \Delta /M^2>0$. Then $q=Cg$ has the same connection, and $R_{ab}(g)=(C-1)g_{ab}/\epsilon$. The invariant vacuum response is $dR(g)/d\Delta =4/M^2$ with $\lambda ,\epsilon ,M$ held fixed. A compensating change $\delta \lambda =-\epsilon \,\delta \Delta /M^2$ is precisely a retuning. This check applies to constant vacua and leaves the dynamics of a finite phase transition unexamined.

Give both affine descriptions identical ordinary matter, diffeomorphism symmetry, $M,\epsilon ,\lambda$, branch and abundance data. The auxiliary Einstein equations with their induced nonlinear matter source then recover the physical result when rods and clocks are transformed along with the field variables. In restricted GR the clock law, charges and normalization enter independently of those spectators. Counting the connection as a new clock degree of freedom would double-count a variable already solved by metric compatibility. Empirically both descriptions of the affine theory agree, and the low-density limit recovers the GR spectator response at leading order. Predictive superiority over the restricted cosmology is untested. Explanatory superiority for the restricted clock law, its transition scale and its vacuum protection is unsupported in this action. [Afonso, Olmo and Rubiera-Garcia](https://arxiv.org/abs/1801.10406)

## Prior art and a test of a stronger premise

The closest primary antecedent explicitly sums independent fluids. Scargill, Bañados and Ferreira, Eqs. (12) and (14)–(18), give $U=u^2$, $V=y^2$ and the same expansion law with curvature and an optional scalar. In their units $M^2=1$, their exact Eqs. (15)–(17) and their Eq. (21) yield $H^2=m/3+\epsilon m^2/8+O(\epsilon ^2m^3)$ for flat pure dust. Their printed Eq. (19) instead gives $7\epsilon m^2/48$ for the quadratic term after squaring. Cite the exact equations for the coefficient. The project-specific result is the use of the mixed response to test the identification at fixed dark charges. [Scargill, Bañados and Ferreira, v2](https://arxiv.org/html/1210.1521v2) · [Avelino and Ferreira](https://arxiv.org/abs/1205.6676v1)

A stronger premise worth testing in other affine proposals is that *both* the clock and the measured radiation response are protected from spectator composition. Trace-only Palatini gravity gives a useful control. For minimally coupled dust and radiation on a regular trace branch, $F=f'(R)>0$ depends on $m$ alone since radiation is traceless. The auxiliary lapse $\sqrt{F}$ thus passes the fixed-dust radiation variation. Yet the published flat Friedmann equation gives

    3M² ∂H²/∂r = 1/[F(1−3m ∂ₘ ln F/2)²] .

On the GR-connected branch with $F(0)=1$, the required unit response sets $h-3mh'=1$ for $h=\sqrt{F}$, so $h=1+C m^{1/3}$. Differentiability in $m$ at vacuum forces $C=0$, and the auxiliary clock then ticks at the ordinary rate throughout that interval. If vacuum differentiability is dropped, the nonconstant solution introduces a free scale and a dust-abundance dependence at fixed volume. This is a scoped counterexample to generalizing the determinant's radiation-sensitive *lapse* to every independent connection. It also shows why a different affine action needs an independent way to select a clock state and read its phase. Neither construction reviewed here provides that premise. [Fay, Tavakol and Tsujikawa, Eqs. (5)–(10)](https://arxiv.org/pdf/astro-ph/0701479)
