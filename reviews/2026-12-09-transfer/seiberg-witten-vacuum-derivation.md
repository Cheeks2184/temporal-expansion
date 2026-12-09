# Does a one-flavor Seiberg–Witten vacuum stay Minkowski when the mass moves?

Independent derivation for LV1/D49, 2026-12-09. Revision examined `cfb2a37a119961f2da5b159358ce776834d40c6a`. Assigned model GPT-6.2 Astra, high effort. The registered test would earn a conditional vacuum-selection result if fixed ultraviolet data enforced an isolated common zero of the superpotential and its field derivatives across an open interval of flavor masses. The baseline is ordinary Einstein supergravity with identical material. This is a derivation in a specified effective theory. No observational data enter.

## Motion of the singularity in the original normalization

Let $m$ be the holomorphic hypermultiplet mass, $L=\Lambda_1^3\ne0$ the fixed one-flavor scale cubed, and $u=\langle{\rm Tr}\,\Phi^2\rangle$. The adjoint perturbation is $\mu u$, with fixed nonzero $\mu$ small enough to isolate one light hypermultiplet. Seiberg and Witten's Eq. (12.8) is

$$
y^2=F(x,u,m)=x^3-ux^2+\tfrac14 m L x-\tfrac1{64}L^2 .
$$

Here $m,\mu,\Lambda_1$ have mass dimension one, $x,u$ dimension two, and $y$ dimension three. Their Eq. (12.5) fixes the scale convention by $\Lambda_0^4=m\Lambda_1^3$ upon decoupling. In particular the heavy quark singularity is near $u=m^2$. [Seiberg and Witten, §§11–12, Eqs. (12.5)–(12.8)](https://arxiv.org/pdf/hep-th/9408099v1#page=46)

At a node $F=F_x=0$. Its double root $t$ is nonzero since $F(0)=-L^2/64$. Eliminating $u$ or $m$ gives a rational parametrization of all three singular branches,

$$
 u(t)=2t+\frac{L^2}{64t^2},\qquad
 m(t)=\frac{4t^2}{L}+\frac{L}{8t}.
$$

At a simple singularity, differentiation of $F=0$ kills the $dt$ term. Therefore

$$
 \frac{du_i}{dm}=-\frac{F_m}{F_u}=\frac{L}{4t_i}\ne 0.
$$

This is local in the complex $m$ plane and also applies to variation along a real mass interval. Even switching which vacuum is selected cannot maintain a fixed value $u_*$ across an interval. At that value the possible $t$'s obey $128t^3-64u_*t^2+L^2=0$, and each gives only one $m$.

## Local isolation and the absolute vacuum condition

Choose the vanishing special coordinate $A$ in a local electromagnetic duality frame, including the flavor-mass contribution to the particle central charge. The vanishing period is simple, so $u=u_i+s_iA+O(A^2)$ with finite $s_i\ne0$. Keep the oppositely charged chiral fields $H,\widetilde H$ of the light hypermultiplet. In the stipulated minimal embedding the material superpotential is

$$
 W=\sqrt2 A H\widetilde H+\mu u(A,m)+C(m).
$$

The common holomorphic contact $C$ includes all field-independent contributions in the chosen Kähler gauge. A fixed complex number $C_0$ and a prescribed function of external couplings are physically distinct matching assumptions. At a supersymmetric Minkowski solution the field equations require $W=0$, $\partial W=0$, and all gauge moment maps zero. In this patch the holomorphic equations give $A=0$, $P=H\widetilde H=-\mu s_i/\sqrt2\ne0$. With standard charged kinetic terms and zero Fayet–Iliopoulos source, the D equation sets $|H|=|\widetilde H|$, and gauge equivalence removes their relative phase. More generally require a regular D-flat representative on this Higgs orbit, a positive nonsingular Kähler metric with the light fields retained, and a positive finite gauge kinetic coefficient at the regulated Higgs scale. The Kähler quotient coordinates are $A,P$. Their superpotential Hessian has mixed entry $\sqrt{2}$, $W_{PP}=0$, and determinant $-2$. The remaining vector is Higgsed. Thus there is local isolation at each tuned flat solution. No adjustable continuous condensate survives the field and gauge equations. The metric and gauge coupling are needed for physical masses. The Hessian alone gives no calibrated gap. [Gorsky, Vainshtein and Yung, §§2–3](https://arxiv.org/pdf/hep-th/0004087v2)

In two-derivative Einstein supergravity with fixed reduced Planck mass $M_P$, $D_IW=\partial_IW+K_I W/M_P^2$. At a supersymmetric solution the energy density is $-3e^{K/M_P^2}|W|^2/M_P^2$. Regularity makes flatness equivalent to $W=0$ there. Consequently any flat supersymmetric solution must already lie on the holomorphic critical locus above, where $W_i=\mu u_i+C$. Tuning $C_0=-\mu u_i(m_0)$ flattens one vacuum. Thereafter $dW_i/dm=\mu L/(4t_i)\ne0$. Field relaxation or a different regular $K$ cannot move a supersymmetric Minkowski point off that critical locus. At a nearby supersymmetric AdS solution, if followed, fields satisfy the covariant equations and generally shift. Substitution of the old rigid field values alone would not compute its energy. A regular Kähler transformation multiplies $W$ by a nowhere-zero holomorphic factor, preserving its zero set. An additive shift changes the gravitational theory. [Blanco-Pillado, Kallosh and Linde, §2](https://arxiv.org/abs/hep-th/0511042)

For a rigid BPS wall, when one exists, $T_{ij}=2|\Delta W_{ij}|=2|\mu(u_i-u_j)|$. The common contact cancels identically for two vacua of the *same* theory at the same $m$. Holomorphy fixes this central-charge difference as a function of the mass. It generally varies with the mass. Neither a protected wall bound nor the vanishing particle period specifies $C$. The wall formula here is the rigid one. [Gorsky, Vainshtein and Yung, §4, Eq. (55)](https://arxiv.org/pdf/hep-th/0004087v2#page=16)

## Objections and boundary cases

1. **Could an exact R symmetry of the massive microscopic theory forbid the contact?** Allow even a flavor interchange. Write the one flavor as two fundamental chiral doublets. The mass uses their antisymmetric flavor form and the adjoint Yukawa uses a nonsingular symmetric form $h$. For an ordinary linear internal R transformation let $W\mapsto wW$, $Q\mapsto GQ$ in flavor space, and $\Phi\mapsto r\Phi$ up to a gauge transformation. At fixed nonzero masses and Yukawa coupling, the three microscopic terms require $r^2=w$, $\det G=w$, and $rG^ThG=wh$. Taking the determinant of the last equation gives $r^2(\det G)^2=w^2$, hence $r^2=w=1$. This includes disconnected flavor matrices. Such a symmetry permits a constant. A spurionic rotation of $m,\mu$, or of the strong scale, relates different inputs. A special symmetry at $m=0$ alone cannot protect an open interval. The nodal slope is nonzero there as well. [Microscopic superpotential, Gorsky, Vainshtein and Yung, Eq. (1)](https://arxiv.org/pdf/hep-th/0004087v2#page=4)

2. **Could holomorphic matching do the job once and for all?** On a chosen simple branch the exact conditions are $C'(m)=-\mu L/(4t_i(m))$ and one matching value. Together they give $C(m)=-\mu u_i(m)$ throughout that patch. This is a genuine local way to obtain an isolated supersymmetric Minkowski family if an independent microscopic sector supplies it. The curve fixes no such common term. Indeed two different simple branches have different slopes. Even a globally single-valued holomorphic contact on the mass plane with all collision values removed cannot track one sheet throughout an open interval. The rational map $t\mapsto m$ is a connected degree-three cover away from its branch values. Its source is the punctured $t$ plane with finitely many further points removed. Continuation around loops permutes the sheets transitively, while a globally single-valued contact returns to itself. This global observation places no restriction on a merely patchwise matching function. A change of operator convention $u\mapsto u+f(m)$ changes $C\mapsto C-\mu f(m)$ for the same physics. Holding $\Lambda_0$ fixed as $m$ moves instead varies the ultraviolet scale by Eq. (12.5).

3. **Does a collision or a modulus restore the family?** At $dm/dt=0$, $64t^3=L^2$, $u=3t$, $m=12t^2/L$, and $F_{xx}=0$. The fiber has a triple root. For real positive $\Lambda_1$, the positive collision is at $m=3\Lambda_1/4$, $u=3\Lambda_1^2/4$. Two vacua meet there with generally nonzero common $W$. The colliding states are mutually nonlocal. A single local light hypermultiplet no longer establishes isolation or masses. The third simple vacuum still obeys the slope test. Taking $\mu=0$ restores the Coulomb modulus. If $m$ were promoted to a chiral field with constant $C$, its extra F equation on this locus would read $\mu L/(4t_i)=0$, which fails at finite $t_i$. A dynamical gauge coupling, additional stabilizer, independent flux choice, or ordinary-sector superpotential introduces further equations and matching inputs. [Collision and vanishing condensates, Gorsky, Vainshtein and Yung, §§3–4](https://arxiv.org/pdf/hep-th/0004087v2)

## Judgment and reopening

**Empirical viability.** This calculation has no cosmological data, rolling state, or measured threshold. It tests exact flatness in the minimal low-energy theory. Physical comparisons hold $M_P/m_{\rm ref}$ fixed for an independently calibrated ordinary matter mass $m_{\rm ref}$. Holomorphic masses and scales require kinetic normalization and matching to express pole masses or wall tensions in those units. Ordinary supersymmetry breaking, quantum-gravity corrections, and finite-density stress are outside this construction.

**Predictive superiority.** Conventional supergravity with the same material predicts the identical critical locus, wall differences, and response of the flat vacuum to the threshold. No discriminating observation follows. **Explanatory superiority.** Both accounts supply the gauge group, field content and Yukawa normalization, $\Lambda_1,\mu,m$, admissible Kähler and gauge data, branch, total contact, ordinary matter standard and Einstein coupling. Both derive the condensate and the rigid differences. Neither derives an absolute vacuum zero across the threshold for a constant contact. The original D49 theorem concerns a different classical four-volume mechanism and retains its own hypotheses.

**Relevance and novelty.** Supporting conditional obstruction for LV1/D49. The strong dynamics, wall charge, and gravitational vacuum criterion have primary antecedents. The combination supplies a short decision test for this candidate. Reopen with an independently fixed ultraviolet matching law or an anomaly-consistent symmetry of the *full* material and gravity theory that enforces the value and slope above on an invariant isolated branch. Alternatively supply a dynamical threshold sector and solve all its F and D equations, including stabilization, across an independently varied physical threshold at fixed Newton and matter calibration. Either proposal must survive the ordinary-sector vacuum contribution and be granted identically to conventional supergravity before assigning cosmological explanatory credit.
