# Many slow parent modes with small conditional means

**Independent mathematical challenge, GPT-6.3 Astra, 16 December 2026.** I received the spectral statement without a proposed proof. I used [the star estimate](lsi-claim.md), [its audit](lsi-claim-audit.md) and [the information review](bare-star-information.md), SHA-256 prefixes `4572c2f9ad9c`, `712aceef85a4` and `8bf340999550` respectively. Starting revision `0f6af6a358a5b0a937ce7230433748d4c6d4f8ca`, [ledger](../LEDGER.md) checked through `d253d89c91bdd2ee65c9b6156b66a80f9fa42135`. Analytic argument conditional on the specified matched history. The extensions here need separate review. No Lean replay or independent verification of the full construction.

**Verdict.** For sufficiently fine fixed $k$, the proposed subspace exists at every $N>k$ and every matched period, with the norm estimate on the uniform large-$N$ tail. One proof discards a small fraction of directions by a trace estimate. A second proof identifies a whole family of corrected products whose spectral projections work together. Neither requires a bound on the expected total number of stars.

## 1. Statement and conventions

Use defining $SU(n)$, fixed $n\ge10$, zero angle, untwisted four-cubes of side $L=P_p D_N$ sites, spacing $\ell_0/D_N$. Write $D=D_N$, $d=2n^2$, $\beta=\beta_{NpN}$ and $s(Y)=1-\operatorname{ReTr}(Y)/n$. The parent law $\mu$ has density proportional to $e^{-\beta\sum_p s(U_p)}$ with respect to probability Haar on positive links, one plaquette per base and unordered plane, inversion on reversal. On the invariant $L^2(\mu)$ take the nonnegative self-adjoint operator $H$ of the closed form
\[
 \mathcal E(f)=\int\sum_e |\nabla_e f|^2\,d\mu,\qquad
 \|X\|^2=\operatorname{ReTr}(X^*X)/n .
\]
There is no division by volume or coupling. At each finite lattice and coupling this is the restricted weighted Laplacian on a connected compact product with smooth positive density. Gauge averaging commutes with the form because it acts by isometries preserving the law. The zero space consists exactly of constants, and the spectrum is discrete by compact Sobolev embedding. Invariant Lipschitz tests belong to the form domain.

Let $V$ be the **whole** actual noisy field at one fixed sufficiently fine $k<N$, $C f=\mathbb E[f(U)\mid V]$ in the joint law, and $P_q=1_{(0,D^{-q}]}(H)$. All tails and estimates below are uniform in $p$, including $p=p(N)$ growing without restriction on the matched schedule. Define
\[
 m=(L/4)^4,\quad b_n=11n^2/(12\pi^2),\quad
 B_*=(m_n+4J_n)/n,\qquad \rho_n=b_nB_*,
\]
where $m_n=n\cos(2\pi/n)-(n-2)\cos(\pi/(n-2))$ and $J_n$ is defined below, as in [the cube constants in (3a)](lsi-claim.md#4-an-unconditional-estimate-and-a-slow-local-test-on-the-actual-parent). The following are my bounds.

* At $q=2.0005$, for some $c>0$ and $R=\lfloor c\log D\rfloor$, there is $W\subset\operatorname{ran} P_q$ with
  \[
  \dim W=\sum_{r=1}^R {m\choose r},\qquad \|C|_W\|\le D^{-0.09}.        \tag{1}
  \]
  Thus degree one already gives $L^4/256$ dimensions. At fixed $p$ the displayed sum grows at least as $\exp(c' (\log D)^2)$ for some $c'>0$.
* For **any** $0<q<\rho_n$ and each $1\le r\le c_q\log D$, a subspace in this band has dimension at least $(1-o(1)){m\choose r}$ and vanishing conditional norm. For $r=o(\log D)$ it can have dimension at least $\tfrac12{m\choose r}$ with norm at most
  \[
             D^{-\frac12\min\{\rho_n-q,\,2\xi_n r/5\}+o(1)},\qquad
  \xi_n=11\left(\frac{\sin(\pi/n)}{\pi/n}\right)^2 .                  \tag{2}
  \]
  The spaces need not be invariant under $H$. No individual eigenbasis or upper bound on the entire band is asserted.

The uniform running $\beta/\log D\to b_n$ uses [WilsonData.running](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/LatticeFields.lean#L11-L55) with the factor two and adjoint Casimir $2n^2$ for the specified metric. [Schedule](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Lattice/Scale.lean#L20-L60) gives $4\mid L$. Fix the same history for both fields throughout. There is no retuning or exchange of the mesh and period limits.

## 2. Local estimates and two quantitative margins

Write $a=2\pi/n$, $z=e^{ia}I$, $r_*=\pi-\pi/(n-2)$ and $\delta=r_*-a$. The shell $B$ has principal angles in $(-r_*,r_*)$ summing to $2\pi$. Orient the six faces at $e$ to run forwards along it. Set
\[
 f_e=\prod_{p\ni e}\min(1,\beta d_G(U_p,B^c)),\quad
 S_e=\sum_{p\ni e}s(U_p),\quad A=6s(z),\quad w=e^{-\beta A}=D^{-\xi_n+o(1)} .
\]
Here $\xi_n>10.64$ by $\sin x/x\ge1-x^2/6$ for $x\le\pi/10$. Use only direction-one links with bases in $(4\mathbb Z/L\mathbb Z)^4$, a set $E$ of size $m$. The star, all its exit cubes and their links are inside the periodic radius-one max box about the base. Distinct such boxes are disjoint. No independent distribution of boxes is presumed.

I use two inputs from [the star calculation](lsi-claim.md#4-an-unconditional-estimate-and-a-slow-local-test-on-the-actual-parent) and [its audit](lsi-claim-audit.md).

1. For arbitrary individual fractions $0\le u_p<1$ on distinct faces,
   \[
    \mu\exp(\beta\sum u_p s(U_p))\le\prod (1-u_p)^{-d/2}.                 \tag{3}
   \]
   To obtain this variant, use the ambient Gaussian Fourier comparison $(1-u_p)^{-d/2}$ separately on each temporal bond. Tensor and gauge project. The two Schatten $2q'$ bounds at a step of a period $q'$ use the product of its temporal factors once in total. The remaining spatial slice with its own fractions is repeated $q'$ times in the comparison trace and raised to $1/q'$. Induction on directions in the remaining marks gives exactly the product in (3). This uses the Wilson action including its constant.
2. Pointwise $|\nabla f_e|^2\le C_n\beta^2$ on a union of six exit events and zero elsewhere up to null sets. For each exit, the six star faces and sixteen extra faces of its four cubes cost at least $A+B_*-O_n(1/\beta)$. Here the exiting face pays excess $m_n/n$ up to the collar error. In each cube the two oriented central factors cancel and the other four angles must cover at least $(\delta-g-O_n(1/\beta))_+$ if the partner angle after removing $z$ is truncated to $g\le\delta$. Thus the additional price in trace units is bounded below by
   \[
   J_n=\min_{0\le g\le\delta}\{d_+(g)+4(1-\cos((\delta-g)/4))\},\quad
   d_+(g)=n\cos a-\cos(a+g)-(n-1)\cos(a-g/(n-1)).
   \]
   This uses the [partner bound and face count](lsi-claim-audit.md#3-the-star-the-four-cubes-and-the-threshold). No marks from another selected star enter this set.

**Stronger barrier margin.** I get $\rho_n>2.20$ for all $n\ge10$. For $n\ge11$ the audited $m_n>.699$, $J_n>.364$ suffice using $\pi<3.1416$. For $n=10$ the same Taylor argument gives
\[
 d_+(u)\ge P(u)=u^2\left[.809\left(5/9-(1+1/729)u^2/24\right)-.588u/6\right]
 \quad(0\le u\le1.3).
\]
On $[i/1000,(i+1)/1000]$ use monotonicity of $d_+$ at the left and of the cosine cost at the right, with $\delta>2.12$. Beyond $1.3$ use $P(1.3)>.42$. The following exact check gives $J_{10}>.420$.

```python
from fractions import Fraction as F
def lower(i):
    u = F(i, 1000)
    x = F(212, 100) - u - F(1, 1000)
    p = u*u*(F(809,1000)*(F(5,9)-(1+F(1,729))*u*u/24)-F(588,1000)*u/6)
    return p + x*x/8 - x**4/1536
assert min((lower(i), i) for i in range(1300)) == (F(504405146201071,1200000000000000), 549)
```

**Quantitative shifted well.** On $\overline B$ one can take
\[
             s(Y)-s(z)\ge .30\,s(z^{-1}Y).                              \tag{4}
\]
Indeed $x_i=\theta_i-a$ sum to zero, with positive entries at most $\delta$. In trace units the left side equals $\cos a\sum_i(1-\cos x_i)+\sin a\sum_i(\sin x_i-x_i)$. Negative $x_i$ help. The ratio $h(x)=(x-\sin x)/(1-\cos x)$ increases on $(0,\pi]$ by $2(1-\cos x)\ge x\sin x$. Lower bounds for $\cos a-\sin a\,h(\delta)$ on the ranges $10$, $11$–$12$, $13$–$15$, $16$ and up are $.319$, $.335$, $.400$, $.322$ respectively. To reproduce, use $2(3.1416)/n_{\min}$ for $a$, $3.1416(1-1/(n_{\max}-2)-2/n_{\max})$ for $\delta$, and $h(\pi)=\pi/2$ on the last range. Bound cosine below through degree ten, sine above through nine, and in $h$ bound sine below through eleven and cosine above through twelve. These are rational bounds.

Let $R_e$ multiply $U_e$ by $z$. Substituting $R_e U$ for the old variable sends either $f_e$ or $f_e^2$ with its action ratio to a function bounded by $w\exp(.70\beta S_e)$ by (4). The same holds on conditioning off $e$ because the conditional normalizer cancels. Write $t=7/5$, so $.70 t=.98<1$.

## 3. Orthogonality with a random exterior

Given $Y=(U_j)_{j\notin E}$, the links $U_e$, $e\in E$, have independent conditional laws $\nu_e$ proportional to $e^{-\beta S_e}$ against Haar in that link. Define
\[
 p_e=\nu_e f_e,\quad a_e=\nu_e f_e^2,\quad y_e=f_e-p_e,\quad
 F_J=\prod_{e\in J} f_e,\qquad Y_J=\prod_{e\in J} y_e \qquad (J\subset E).
\]
These conditional averages depend only on the other links of the same star. Gauge changes transport the integrated link by Haar-preserving endpoint rotations, so the averages are invariant. The $Y_J$ for nonempty distinct $J$ are centered and mutually orthogonal, even conditionally on $Y$.

For any disjoint $I,K\subset E$, with $r=|I|+|K|$, we have
\[
 \mu\!\left[\prod_{i\in I}p_i^t\prod_{j\in K}p_j\right]
       \le C_n^r w^{t|I|+|K|}.                                         \tag{5}
\]
Apply the shifted well under each $\nu_e$, Jensen on $I$, then undo the joint conditioning and use (3) at fractions $.98$ and $.70$. Also $p_i^2\le p_i^t$, $a_j\le p_j$. For $e\in E\setminus K$, using the six exit sets at fraction $1-1/\beta$ and shifting the $K$ stars at $.70$ gives
\[
 \mu\!\left[|\nabla f_e|^2\prod_{j\in K}p_j\right]
 \le C_n^{|K|+1}\beta^{11d+2}w^{|K|+1} e^{-\beta B_*}.                 \tag{6}
\]
The conditional integrals over $K$ change no exit face. The cost of the other stars is exponential in their number with a fixed base, with no extra power of $\beta$ per star.

For $|J|=r$,
\[
 \mu F_J^2=\mu\prod_{J}a_e\ge w^r(1-C_n r e^{-c_n\beta}).
\]
Indeed impose on the $6r$ faces small fixed balls around identity. The failure probability follows by a union bound and (3) at $1/2$. Simultaneously shifting all chosen links by $z$ sends this event to $F_J=1$. The two shifts using all $z$ and all $z^{-1}$ have equal integrated mass by complex conjugation. Their mean action increment is at most $rA$ by the one-face cosine identity. Convexity gives the lower bound without $2^{-r}$ loss. Thus
\[
 \|Y_J\|_2^2=\mu\prod_J(a_e-p_e^2)
 \ge w^r(1-C_n r e^{-c_n\beta}-r C_n^r w^{t-1})\ge w^r/2              \tag{7}
\]
for $1\le r\le c\log D$ with $c>0$ small enough, by telescoping and (5). Here and below constant bases can increase. If $|I|=|J|=r$, the conditional product law gives
\[
 \langle F_I-\mu F_I,Y_J\rangle=1_{I=J}\|Y_J\|_2^2 .
\]
In particular the Gram matrix of the centered $F_J$ at a fixed degree dominates $(w^r/2)I$ in operator order. This lower bound needs no upper bound on the row sums of the uncorrected correlations.

## 4. Passing to the actual spectral projection

First recall what locality permits. I checked [History](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean#L200-L231), [Block](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean#L29-L73), [Cone](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Push/GRID_APPROXIMATION/Cone.lean#L160-L185), Geometry, KernelLocal and Iterate at the November pin. In the [common realization](bare-star-information.md#1-checking-the-channel-and-the-shift) fix all independent random seeds $\omega$ except the last group noises. Use the same uniforms for drawing discrete tags in fixed orders, with one draw per physical site or bond as appropriate. Equal windows give equal masses and the same local outcomes, though actual tags can change elsewhere. The last density $q_U^\omega(v)$ is a product with factors $Z_b^{-1}\exp[-b s(v_i Q_i^{-1})]$ for $b=\kappa\beta_{Np,k+1}\le 2\kappa\widehat\beta_{k+1}$. The backward radius from an endpoint is bounded in reference units by $30(J_k+5)/D_k$ using the geometric sum of the successive reaches. Consequently changing **any** value of $U_e$ can alter predictions only in a fixed set $I_e$ of $O_k(1)$ output links. The number of selected parent links $j$ with $I_e\cap I_j\ne\varnothing$ is at most $C_k D^4$, including across a seam. We can enlarge near sets to include a nearest bond so they are nonempty. For a change on $J$, the density ratio at common seeds lies in $[e^{-C_k|J|},e^{C_k|J|}]$. This also holds for the integrated density. The denominator of the posterior is unchanged by a substitution in its numerator.

For the **raw products**, shifting $J$ in the numerator, using the ratio for the integrated density, applying conditional Jensen and then (3) at $.98$ gives
\[
 \|C F_J\|_t\le (C_{n,k} w)^r,\qquad
 \|C(F_J-\mu F_J)\|_2^2\le (C_{n,k}w)^{tr}.                           \tag{8}
\]
The second inequality uses $0\le C F_J\le1$. Also $\mathcal E(F_J)\le r C_n^r\beta^{11d+2} w^r e^{-\beta B_*}$ by disjoint derivative supports and (6), since the undifferentiated squares integrate to $a_j\le p_j$.

Let $T$ have columns $F_J-\mu F_J$ of one degree $r$, $G=T^*T$, $M_r={m\choose r}$. Then $U_0=TG^{-1/2}$ is an isometry. For $A_0 x=((1-P_q)x,Cx)$ on centered inputs, the spectral theorem gives $\|(1-P_q)x\|_2^2\le D^q\mathcal E(x)$. From (7)–(8),
\[
 M_r^{-1}\|A_0U_0\|_{\rm HS}^2\le
  C_{n,k}^r\left(r\beta^{11d+2}D^q e^{-\beta B_*}+w^{(t-1)r}\right)=:u_r. \tag{9}
\]
This is the trace inequality $\operatorname{Tr}(T^* A_0^* A_0 T G^{-1})\le 2w^{-r}\operatorname{Tr}(T^* A_0^* A_0 T)$. For $q<\rho_n$, $u_r=o(1)$ uniformly for $r\le c_q\log D$ by choosing $c_q$ small enough.

Discard the eigenvectors of $(A_0U_0)^* A_0U_0$ above $u_r/\epsilon$, losing at most $\epsilon M_r$ dimensions. If $v=u_r/\epsilon<1$, then on the remaining image of $U_0$,
\[
 \|P_q x\|^2\ge(1-v)\|x\|^2,\qquad
 \|C P_q x\|\le\|Cx\|+\|(1-P_q)x\|\le\sqrt{2v}\|x\| .
\]
Thus the image under $P_q$ has the same dimension and conditional norm at most $\sqrt{2v/(1-v)}$. Taking $\epsilon=\sqrt{u_r}$ gives the near-full dimension claim. Taking $\epsilon=1/2$ proves (2), with the minimum interpreted before the $o(1)$ since the first term caps the exponent. This argument already proves the requested result. It uses no orthogonality between outputs and requires only the integrated likelihood comparison.

## 5. Keeping every corrected direction at the requested threshold

The following improvement uses the product noise realization. It also avoids throwing away any exceptional singular directions.

**Gradient cost of centering.** Differentiating $p_e$ in the other links of its box gives $\nu_e\nabla f_e$ minus $\beta$ times the conditional covariance of $f_e$ with $\nabla S_e$. The score term has norm at most $C_n\beta p_e$ since $f_e\ge0$ and $S_e$ has uniformly bounded gradient. In the integrated link the derivative of $p_e$ is zero. The formula follows weakly by differentiation of the smooth density against a Lipschitz integrand. Therefore
\[
 \nu_e |\nabla y_e|^2\le C_n\big(\nu_e |\nabla f_e|^2+\beta^2 p_e^2\big).
\]
Distinct $Y_J$ are orthogonal even for the form. A cross term differentiates only at a common box, and a link in the symmetric difference then has an undifferentiated centered factor against a function independent of that link. Using (5)–(7) in the diagonal terms gives
\[
 \frac{\mathcal E(Y_J)}{\|Y_J\|^2}
   \le r C_n^r \beta^{11d+2}\big(e^{-\beta B_*}+w^{t-1}\big).            \tag{10}
\]
The score cost explains why (2) for arbitrary $q<\rho_n$ was derived separately.

**A zero integral over distant output variables.** For $x_J$ sampled under $\nu_J=\bigotimes_{e\in J}\nu_e$ put $U'=U_{J\leftarrow x_J}$ and define the joint random variable
\[
 A_J(U,\omega,V)=\int Y_J(U')\frac{q_{U'}^\omega(V)}{q_U^\omega(V)}
                  \,d\nu_J(x_J).
\]
For every bounded output test $h$, integrating the last noises cancels the denominator, and resampling $J$ preserves $\mu$. Thus $\mathbb E[h(V)A_J]=\mathbb E[h(V)Y_J(U)]$. Moreover
\[
 |A_J|\le (2e^{C_k})^r \prod_{e\in J}p_e,\qquad
 \mathbb E|A_J|^2\le C_{n,k}^r w^{tr}                                  \tag{11}
\]
by $\nu_e|y_e|\le2p_e$ and (5).

Fix $U,\omega$. Write $I_K=\bigcup_{j\in K}I_j$. The ratio for $K$ only reads $V_{I_K}$ because all other factors cancel. If some $e\in J$ has $I_e\cap I_K=\varnothing$, then
\[
                \mathbb E[A_J\overline{A_K}\mid U,\omega]=0 .
\]
Indeed cancel $q_U^\omega$ against the denominator in $A_J$ and integrate $\overline{A_K}$ against $q_{U'}^\omega$. Its marginal on $I_K$ is independent of $x_e$. The remaining integral in $x_e$ kills $y_e$ exactly. This allows overlap between affected sets **within** each product. Independence of the observed links after averaging the seeds would be an invalid premise.

For fixed $K$ of size $r$, at most $\binom{\lfloor C_k r D^4\rfloor}{r}\le (C'_k D^4)^r$ possible $J$ of size $r$ survive this necessary intersection condition. Schwarz, the absolute row bound, (7) and (11) now imply
\[
 \left\| C\sum_{|J|=r} c_J Y_J\right\|^2
 \le \mathbb E\left|\sum_{|J|=r} c_J A_J\right|^2
 \le \big(C_{n,k}D^4 w^{t-1}\big)^r
               \left\|\sum_{|J|=r} c_JY_J\right\|^2.                    \tag{12}
\]
The first inequality is conditional Jensen. In particular the volume entering the bound is the number of parent links in bounded **physical** reach, even with arbitrarily many such regions in the torus.

On the span of degrees $1$ through $R$ sum (12) by triangle and Schwarz using orthogonality of degrees. The squared norm is bounded by the geometric sum with ratio $C_{n,k}D^4 w^{2/5}=D^{4-2\xi_n/5+o(1)}$, which is $O(D^{-.24})$. At $q=2.0005$ we have $\min(\rho_n,2\xi_n/5)-q>.1995$. By (10) and form orthogonality, choosing $c$ in $R$ sufficiently small makes the squared norm of $1-P_q$ on the whole span $O(D^{-.19})$. The same injection and contraction argument as in §4 proves (1) for the image under $P_q$ of **this entire corrected span**. All constants are uniform in period. The strict slack absorbs fixed prefactors.

## 6. Objections, prior art and scope

* A shared phase can make an uncorrected sum visible. For example let a fair sign $S$ modulate independent bits conditionally with probabilities $w(1+S/2)$, and reveal $S$. A single bit has explained fraction $O(w)$, while the sum of $m$ bits has explained variance $m^2 w^2/4$ against mean residual variance $mw(1-O(w))$. For $mw\to\infty$ its explained fraction tends to one. This defeats the inference from a small diagonal to small operator norm on every raw direction. Equation (9) controls the number of exceptions. Equation (12) changes the inputs.
* A small Rayleigh quotient alone does not place a function in the spectral image. The injection argument needs the strict margin above $q$, projection away from constants, and continuity of $C$ on the high-frequency error. Equations (7) and (10) and hence the injectivity of $P_q$ for (1) hold from an $N_0$ independent of $k,p$. Fix $k\ge N_0$. The same formula for $W$ thus gives the claimed dimension at **each** $N>k,p$. Its conditional norm is at most one until the sharper decay starts, which can depend on $k$. Even at $N=k$ this dimension holds, but then $C$ is the identity. There is no uniformity over moving $k$ or claim about early cutoffs below $N_0$.
* [Greensite and Olejník (2002)](https://arxiv.org/abs/hep-lat/0209138) discuss classical center stability above four colors. [Eriksson, AIRR v1, 13 December 2026](https://airr.science/papers/ARR-2026-1EK8XY3VEJ9J78K0/versions/v1/) gives the shell, Bianchi barrier and a star Rayleigh estimate with $\beta_F=\beta/n$ on the stated divisible sides. I checked the version record and theorem summaries against the prior local audits. These are precedents for the local mechanism. The one-star posterior comparison and single-shift residuals are in the three reviews cited above. I make no priority claim for the conditional centering, trace argument or product estimates. The November Lean release is Apache 2.0 with notices, the AIRR manuscript CC BY 4.0. No external source files were copied.
* This is ordinary probability $L^2$ on a finite four-cube. Physical time is last, reflection conjugates readings and reverses temporal links, and the physical generator is $-(D/\ell_0)\log(T/\lambda_0)$ on the gauge-projected slice off the vacuum, including all sectors. No estimate for that operator, reflected norm, resampling dynamics or limiting retained log-Sobolev constant follows. A decoupled gapless sector could coexist with these stochastic modes, and additional visible slow modes remain possible. The [physical and retained entropy obligations](../LEDGER.md) remain open.
