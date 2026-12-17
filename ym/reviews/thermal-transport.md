# Integer-period response and transport along a coupling path

**Independent review by GPT-6.3 Astra, 16 December 2026.** The shared checkout changed during review. I examined the following text, pinned by SHA-256.

| Text | SHA-256 |
| --- | --- |
| [Integer-period proposal, §5](thermal-dynamics-audit.md#5-proposed-strengthening-for-the-logarithmic-period) | `c8b422c8c31dc3dc7878b1a28e9300c9f7249a688fef8a97608268f25f7fee3f` |
| [Response and variance bound](thermal-dynamics.md) | `560f15ca9f0ab5e90a64b12cd23913673f766ba7dc33b419847332dbe2090476` |
| [Three-direction packing](../proofs/log-packing.md) | `ddebf1873d917116a75d2d8ba0b4ecbfd22536fbb02dfd4b2d1ffd4a39db4018` |
| [Base criterion](../proofs/log-period.md) | `2448aedb81074703d11ef784094abc6402c85c1ddb24e0b02979b40b13a5e760` |

**Verdict.** Equations (A), (B), the sparse progression constants and the conditional gap implication pass. The stronger left side with $R_b$ also passes. A fixed finite list of integrated responses has a genuine saturation problem. Section 2 gives an obstruction and an extra input that removes it. Sections 3–5 propose a different integer comparison. It follows a growing time period as the coupling varies, uses data only in a band around that path, and has leading cost one quarter of an integrated squared response. It can remain useful far beyond the cutoff in (A). I test it analytically on decoupled planes of the anisotropic $SU(2)$ Wilson law. **The isotropic four-dimensional estimate is open.** These extensions need independent review.

## 1. Audit of the proposed implication

Keep one fixed faithful $G\subset U(d)$, positive Lie dimension, normalized Haar, full gauge-invariant transfer including flux, untwisted periodic spatial section with each side at least four. Time counts sites. Use one face per positive base and direction pair, cost $u(1-\operatorname{ReTr}U_f/d)$, through-slice time reversal with inversion of reversed links and conjugation, and the symmetric half spatial action at each endpoint. Write $f_t=\log\operatorname{Tr}T^t$ for the raw transfer, $X_t=f_t-t\log\lambda_0$ where the simple top fixes zero energy. All period differences hold the volume of the spatial slice, bare coupling and transfer fixed. No state is deleted from the thermal sum. For the unscaled one-step cost $A_i$ (temporal faces starting at $i$ and the two spatial halves), set $K_t(u)=\operatorname{Cov}_u(A_0,A_{\lfloor t/2\rfloor})$ on the period-$t$ torus.

**Regularity and the variance input.** At finite cutoff $T$ is analytic in Hilbert–Schmidt norm by the bounded action, positive semidefinite by the positive character expansion and commuting gauge projection inside the spatial sandwich. Pointwise strict positivity gives simplicity at the top. At zero it is rank one. For $B=-\partial_u T$ and the spectral projector $P_\lambda$ of a distinct positive eigenvalue of multiplicity $m_\lambda$, put
\[
 p_t(\lambda)=m_\lambda\lambda^t/e^{f_t},\qquad
 a(\lambda)=\frac{\operatorname{Tr}P_\lambda B}{m_\lambda\lambda}.
\]
Cyclicity after differentiating products of Hilbert–Schmidt factors gives $f_t'=-t\mathbb E_t a$. There is no eigenvalue-label differentiability assumption. In the centered midpoint trace the powers on the two sides of $B_c=B-(\mathbb E_t a)T$ are $\lfloor t/2\rfloor-1$ and $\lceil t/2\rceil-1$, both positive for $t\ge4$. Every pair contributes nonnegatively. Retaining equal eigenvalues and using $|\operatorname{Tr}P_\lambda B_c|^2\le m_\lambda\|P_\lambda B_c P_\lambda\|_{\rm HS}^2$ proves $\operatorname{Var}_t a\le K_t$ including degeneracies. This also gives finiteness without a uniform bound on $a$. The polynomial filters in [§1](thermal-dynamics.md#1-conventions-and-the-one-torus-comparison) retain that entire equal-eigenvalue contribution. Use any measurable upper bound $\widehat K_t$ on this variance. Only the choice of $a$ is block averaged. The entropy counts each individual state with multiplicity.

**Constants.** On $I=\{s,s+j,\ldots,b\}$, $s\ge4$, $j\ge1$, let $h_t=(t+j)/j$, $H=h_s$, and take fixed nonnegative $w_t$ summing to one. Define
\[
 R_t=h_t f_t-(t/j)f_{t+j},\quad
 d_t=f_t+f_{t+2j}-2f_{t+j},\quad
 \Delta_t=R_t-R_{t+j}=h_t d_t .
\]
Then $R_t\ge X_t\ge0$ by monotonicity of the normalized log, $d_t\ge0$ by log convexity, and $\sum p_{t+j}^2/p_t=e^{d_t}$ directly. Zero eigenvalues have zero mass at both times. Hence
\[
 |R_t'|=t h_t|\mathbb E_{t+j}a-\mathbb E_t a|
 \le t h_t\sqrt{\widehat K_t(e^{d_t}-1)}.                              \tag{1}
\]
In particular derivatives at a crossing of eigenvalue branches cause no singularity. The ratio is the same on each whole block.

Let $R=R_b(\beta)$ and $r_t=\min(R,R_t)$. These clipped functions are absolutely continuous on the finite interval. Their derivatives vanish almost everywhere on the level set $r_t=R$, including any part where $R_t=R$. On $R_t<R$ both adjacent entropies are unclipped, so
\[
 h_t e^{-r_t/H}(e^{d_t}-1)
 \le H(e^{-r_{t+j}/H}-e^{-r_t/H}).
\]
Indeed $x(e^{z/x}-1)$ decreases with $x>0$ for $z\ge0$. Apply (1) to $2H(1-e^{-r_t/(2H)})$, average with the prescribed weights and use Cauchy–Schwarz. The squared factor containing the adjacent differences telescopes to at most $H(1-e^{-R/H})$. All terms start at zero and end at $2H(1-e^{-R/(2H)})$. With
\[
 \mathcal A=\int_0^\beta
 \left(\sum_I w_t^2 t^2 h_t\widehat K_t(u)\right)^{1/2}du
\]
this gives $4H\tanh(R/(4H))\le\mathcal A^2$, including $R=0$ separately. The periods $b+j,b+2j$ need no covariance estimates. For $x=\mathcal A^2/(4H)<1$, inversion costs $\operatorname{artanh}(x)/x$ times $\mathcal A^2$, with limiting factor one. For $x\le1/2$ that factor is at most $\log 3<2$.

**Passage to packing.** At $j=1$, $s=\lceil b/2\rceil$, $B_0=\sum_I 1/h_t\to\log 2$. Choosing $w_t=1/(B_0 h_t)$ gives precisely (B). With $J\ge2$ points, $j=\lfloor b/(2J)\rfloor\ge1$ and $s=b-(J-1)j$, $H=b/j-J+2\ge J+2$. Thus $J\ge C^2 L^\alpha$ gives $x\le1/4$ if the new progression satisfies the stated bound. There is no deduction of those sparse data from (B) for a prescribed grid.

Use $L=P_p$ in units of $\ell_0$, $a=1/D_N$, $n=LD_N$, $b=\lceil cD_N\log L\rceil$, $c>0$, endpoint $\beta_{Np}$ and spatial side $n$ in all three directions. For $\mathcal A^2\le C^2 L^\alpha$, $0\le\alpha<1$, on arbitrarily fine meshes for each $L$ of an unbounded subsequence of the selected periods, first refine **at each fixed $L$** so that $x\le1/2$ for the dense grid. This gives $X_b\le 2C^2 L^\alpha$ on the required witnesses. Uniform constants and this order of limits matter. The same reasoning applies to an ordered inner lower limit after enlarging the constant. Then [packing](../proofs/log-packing.md) gives $3(1-\alpha)/(c\ell_0)$ in every covered phase, subject to all the [original hypotheses](../proofs/log-period.md#5-a-fixed-time-passage-with-no-moving-time-continuum-assumption). These include rotations of the same cube, bounded substitutes for all ordered words, convergence for literal pairs, continuity and full phase support, totality, the forward cone, boosts and the unique vacuum in each phase. Nontriviality and identification remain separate. A soft two-level tensor factor can have log at most $\log 2$ even as its energy vanishes. This shows why the finite statement alone cannot exclude a spectator or distinguish phase labels.

## 2. Saturation and a finite nonsaturating alternative

**Objection to a universal finite bound from $\mathcal A$ alone.** Use the proposal's $(m+1)$-symbol ferromagnetic transfer with entries $e^{-u1_{x\ne y}}/(m+1)$. Fix $I$ and stop at a fixed ratio $0<\rho_*<1$ of the common excited eigenvalue to the top. The ratio increases from zero as $\rho=(1-e^{-u})/(1+m e^{-u})$. The transfer commutes with its derivative. Set $z=-\log\rho$. Then
\[
 X_b=\log(1+m\rho_*^b),\qquad
 t\sqrt{K_t}\,|du|=\frac{t\,|dz|}{2\cosh((tz-\log m)/2)} .
\]
Each integral tends to $\pi$, yet the peaks at $(\log m)/t$ separate pairwise. In the variable $z$ restrict each term to the interval of radius $\sqrt{\log m}$ about its center. Eventually these intervals are disjoint, lie above $-\log\rho_*$ and miss only vanishing tails. The Euclidean norm dominates each component on its own interval and is bounded by their sum everywhere. Thus
\[
 \mathcal A\longrightarrow\pi\sum_I w_t\sqrt{h_t},
 \qquad X_b\longrightarrow\infty .                                  \tag{2}
\]
In particular even a bounded simultaneous norm, with the coupling integral outside the square root, admits no bound on $X_b$ finite on all bounded budgets. For the dense grid, taking separate integrals first would give squared cost at most $\pi^2/B_0=O(1)$ uniformly in $b,m$. Choosing $m$ sufficiently large for each $b$ contradicts the resulting putative small-$x$ implication. The true cost in (2) is of order $\sqrt b$ in that iterated regime. This is an obstruction in the class of analytic transfers, with a growing alphabet. The fixed-group Wilson trajectory has additional structure.

**An extra scalar that suffices.** Define $\Phi(d)=(e^d-1)/d$ with $\Phi(0)=1$. Using (1) directly on $r_t$ gives
\[
 X_b\le R_b\le
 \left[\int_0^\beta
 \left(\sum_I w_t^2 t^2 h_t\widehat K_t\,\Phi(d_t)\right)^{1/2}du\right]^2 . \tag{3}
\]
Indeed the other squared factor telescopes to $r_s-r_{b+j}\le R$. One may upper bound $d_t$ only on the active set $R_t<R$, or use a uniform upper bound everywhere. These are local second differences of integer log traces at unchanged action, invariant under a scalar per step. No large absolute vacuum scalar is needed. Without such extra control, (2) blocks simply dropping the correction.

## 3. A moving band of integer periods

**New analytic comparison.** Take $j=1$, $H=s+1$ and $b\ge s\ge4$. Parameterize the coupling by a nondecreasing continuously differentiable $u(r)$ on $0\le r\le A$, $u(0)=0$, $u(A)=\beta$. Piecewise smooth absolutely continuous paths work as well with measurable majorants. Choose $0<\eta<1$ and require
\[
 (1+\eta)He^A\le b+1,\qquad
 I_r=\{s\le t\le b:\ |(t+1)e^{-r}/H-1|\le\eta\}.
\]
Take Borel majorants and set
\[
 C=\frac14\int_0^A u'(r)^2\max_{t\in I_r}t^2\widehat K_t(u(r))\,dr,
 \qquad \delta=2e^{-H\eta^2/8}.                                    \tag{4}
\]
A maximum over no sites may be set to zero. If $\delta e^{C/H}<1$, then
\[
 \boxed{\quad
 X_b(\beta)\le R_b(\beta)
 \le C+ H\log\frac{1-\delta}{1-\delta e^{C/H}} .\quad}               \tag{5}
\]
The loss is at most $C\delta e^{C/H}/(1-\delta e^{C/H})$. Thus $H\eta^2\to\infty$, $C=o(H^2\eta^2)$ suffice for $R_b\le(1+o(1))C$. This uses only integer responses and needs no overlap estimate. The finite escape term is important.

**Proof.** Put $Y_t(r)=\exp[-R_t(u(r))/H]$, so $0<Y_t\le Y_{t+1}\le1$. For $s\le t\le b$, (1) and $h_t=t+1\ge H$ give
\[
 Y_t'\ge-|u'|t\sqrt{\frac{h_t\widehat K_t}{H}Y_t(Y_{t+1}-Y_t)} ,
 \qquad
 Y_t'+h_t(Y_{t+1}-Y_t)\ge
 -\frac{u'^2t^2\widehat K_t}{4H}Y_t .                                \tag{6}
\]
The second inequality completes the square. The first uses
$h_t(e^{\Delta_t/h_t}-1)\le H(e^{\Delta_t/H}-1)$ *before* completing the square. The forward sign of the difference determines which way the period moves.

Let $Q_0=s$ and let $Q_r$ jump from $t$ to $t+1$ at rate $t+1$ in the auxiliary variable $r$. Stop at first exit from the band or at $A$. This process is just an averaging device over periods. If $c(r)$ denotes the integrand in (4), including $1/4$, the expectation of
\[
 \exp\left(H^{-1}\int_0^r c(v)\,dv\right)Y_{Q_r}(r)
\]
cannot decrease up to stopping. Indeed its conditional drift is the exponential times the left side of (6) plus the exponential times $c(r)Y_t/H$. Equivalently integrate the finite forward equations on each interval between deterministic changes of band membership, freezing contributions on exit. An exit jump needs no values beyond $Y_{b+1}$. If $p$ is the exit probability, the initial value one is therefore at most
$e^{C/H}[p+(1-p)Y_b(A)]$. On survival this uses $Q_A\le b$ and monotonicity. On exit it uses only $Y\le1$. In particular no action covariance is evaluated outside the prescribed band.

For completeness the unrestricted $Q_r+1$ is the sum of $H$ independent unit-start linear birth processes. Each has law $\Pr(G=k)=p_r(1-p_r)^{k-1}$ for $k\ge1$, $p_r=e^{-r}$, by substitution in the forward equations, with total mass one. The conditional mean makes $M_r=e^{-r}(Q_r+1)$ a martingale. For $p_A=p_*$, the log moment generating function of $p_*G-1$ vanishes to first order at zero and has second derivative
\[
 \frac{p_*^2(1-p_*)e^{\theta p_*}}{[1-(1-p_*)e^{\theta p_*}]^2}\le4
 \quad (|\theta|\le1/4).
\]
Indeed the denominator before squaring is at least $1-e^{-3p_*/4}\ge p_*/2$ by concavity. Hence $\mathbb E\exp(\pm\theta(M_A-H))\le\exp(2H\theta^2)$. Apply the nonnegative submartingale maximum inequality to both exponentials with $\theta=\eta/4$. It gives $p\le\delta$, uniformly even for growing $A$. The endpoint condition ensures crossing $b$ entails leaving the band. Rearranging the expectation and using $p\le\delta$ proves (5). Finally $\log(1+x)\le x$ and $e^x-1\le xe^x$ yield the claimed loss.

**Averaged option.** Replace the maximum in (4) by
\[
 \sum_{t\in I_r}\binom{t}{s}e^{-(s+1)r}(1-e^{-r})^{t-s}
                       t^2\widehat K_t(u(r))
\]
and call the resulting cost $C_{\rm av}$. The weights are the unrestricted law just computed. By (6), $Y\le1$, and integrating the stopped drift without the exponential,
\[
 (1-\delta)(1-e^{-R_b/H})\le C_{\rm av}/H .                          \tag{7}
\]
The probability at a site before exit is bounded by its unrestricted probability. Thus if $\delta=o(1)$ and $C_{\rm av}=o(H)$ the same leading bound holds with $C_{\rm av}$. This can ignore costly sites of small occupation probability. The average is of squared responses at the **current** coupling.

## 4. A specific remaining test on the physical trajectory

At the $n,b,\beta$ of §1 take any fixed $0<\gamma<1$, $H=\lfloor b^\gamma\rfloor$, $s=H-1$, $\eta=H^{-1/4}$ and
\[
 A=\log\frac{b+1}{(1+\eta)H},\qquad u(r)=\beta r/A .
\]
At each fixed $L$, $\beta/A\to 2 b_W/(1-\gamma)$ by the [running hypothesis](../proofs/window.md#1-regulated-question-and-units). The ratio is bounded by a common constant on sufficiently fine meshes there. The actual integer periods tested satisfy
\[
 \left|\frac{t+1}{H\exp(Au/\beta)}-1\right|\le H^{-1/4},
 \qquad s\le t\le b .
\]
The following is sufficient on the same witnesses as §1, with a common constant and $0\le\alpha<1$,
\[
 \int_0^{\beta_{Np}}
 \sum_{t\in I_{Au/\beta}}
   \binom{t}{s} e^{-(s+1)Au/\beta}(1-e^{-Au/\beta})^{t-s}
   t^2\widehat K_t(u)\,du=O(L^\alpha).                              \tag{8}
\]
Indeed $C_{\rm av}$ is the left side times $\beta/(4A)$. At fixed $L$, $\delta\to0$ and $C_{\rm av}/H\to0$, so (7) gives the input to packing. A maximum in place of the weighted sum also suffices. Varying $\beta$ in the path formula independently of the actual endpoint can change the periods appreciably. No fractional-time transfer, coupling derivative of the scale choice or continuum covariance at a moving point is used.

Unlike (B), test (8) needs estimates near a changing period over many scales. For comparison, on a fixed band where $t\sqrt{\widehat K_t(u)}\le g(u)$ for every $t$, choose $r$ proportional to the integral of $g$ from $0$ to $u$ (use $g+\epsilon$ and pass down for continuous $g$). Then $C\le (\int g)^2/(4A)$ in the limit. For $s\sim b/2$, $\eta\to0$ with $H\eta^2\to\infty$ and maximal allowed $A$, this tends to the coefficient $1/(4\log 2)$ on $(\int g)^2$ instead of the bound $1/\log 2$ obtained by substituting that same envelope in (B). This comparison assumes bounded cost at fixed $L$ in the mesh limit. The [integrated Wilson estimate (1)](thermal-dynamics.md) has an extensive factor even for a single fixed period. It supplies neither the uniform envelope nor (8). Integrating different periods separately and then following the period with the largest response need not preserve that estimate.

## 5. Analytic test on anisotropic Wilson planes

**Control, no simulation.** Take fundamental $SU(2)$ on a periodic four-dimensional lattice of spatial sides $n,n,n$ and keep only the $(0,1)$ Wilson faces at coupling $u$. All other couplings vanish. This is $m=n^2$ independent periodic two-dimensional gauge systems plus unused Haar links. It tests a nonabelian gauge transfer with infinitely many levels. It lacks rotations of the isotropic cube and uses a different tuning.

On each active spatial circle invariant functions are class functions of the holonomy, with one character for each dimension $k\ge1$. The single-link normalized convolution multiplier is $I_k(u)/I_1(u)$ with $I_k$ the modified Bessel function. Indeed with eigenangles $\pm\theta$, Haar density $2\sin^2\theta/\pi$ and character $\sin(k\theta)/\sin\theta$, the coefficient of $e^{u\cos\theta}$ is $I_{k-1}-I_{k+1}=2kI_k/u$. Divide by $k$ and by the trivial coefficient. The scalar $e^{-u}$ cancels. The circle character uses the same representation once on each of $n$ links, hence multiplier $(I_k/I_1)^n$. Unused spatial links are projected to constants. Thus the log trace and midpoint are computed on a coupling-independent diagonal basis. Distinct-step covariance equals the variance of the diagonal logarithmic derivative on that basis, even when energies coincide.

Here are uniform estimates so the high representations cannot silently spoil the response. For integer $\nu\ge1$, put
\[
 d_\nu=-\log(I_{\nu+1}/I_\nu),\qquad q_\nu=-d_\nu',\qquad
 D_k=\sum_{\nu=1}^{k-1} d_\nu,\qquad
 c_k=\sum_{\nu=1}^{k-1} q_\nu/q_1 .
\]
These $d_\nu$ concern Bessel ratios only. The ratio $I_{\nu+1}/I_\nu$ is the mean of $x$ on $[-1,1]$ under density proportional to $e^{ux}(1-x^2)^{\nu-1/2}$ by logarithmically differentiating $u^{-\nu}I_\nu$. It increases strictly from zero to one by positive variance and concentration. It decreases in $\nu$ since increasing the order by one reweights $|x|$ by $1-|x|^2$ and the conditional mean $|x|\tanh(u|x|)$ is increasing. Thus $d_\nu\ge d_1>0$, $q_\nu>0$. The Bessel recurrences yield
\[
 d_\nu'=(2\nu+1)/u-2\sinh d_\nu,\qquad
 q_\nu'=(2\nu+1)/u^2-2\cosh(d_\nu)q_\nu .
\]
Compare $q_\nu/(2\nu+1)$ with $q_1/3$ by the integrating factor. The forcing is identical, the damping is larger for $\nu>1$, and $q_\nu\sim1/u$ at zero for each fixed $\nu$ by the power series. Integrating the comparison up to infinity also bounds $d_\nu$. Hence
\[
 k-1\le D_k/d_1\le(k^2-1)/3,\qquad
 0\le c_k\le(k^2-1)/3,\qquad c_1=0,\quad c_2=1 .                    \tag{9}
\]

Use $z=nb\,d_1(u)$ decreasing from infinity, $y_t=(t/b)z$ and single-plane probabilities proportional to $e^{-y_tD_k/d_1}$. Then
\[
 X_t=m\log\sum_{k\ge1} e^{-y_tD_k/d_1},\qquad
 t^2 K_t(u)\,du^2=m(t/b)^2\operatorname{Var}_t(c_k)\,dz^2,\qquad
 \operatorname{Var}_t(c_k)=e^{-y_t}(1+O(e^{-y_t})) .                 \tag{10}
\]
The last estimate is uniform as $y_t\to\infty$ by (9), summing the higher terms against $k^4 e^{-(k-1)y_t}$. The two leading states have weights $1,e^{-y_t}$.

Take $n=b\to\infty$ and fix the endpoint by $z=z_0\to\infty$ with $z_0=O(\log b)$. At this endpoint
\[
 X_b\sim m e^{-z_0},\qquad R_b\sim m z_0 e^{-z_0}.                   \tag{11}
\]
For the difference in $R_b$, the one-plane ratio of normalized sums at $b+1$ and $b$ is $1-\mathbb E_b(1-e^{-(z_0/b)D_k/d_1})$. Its deficit is asymptotic to $(z_0/b)e^{-z_0}$ by (9). Bounding the two logs separately with an $O(e^{-2z_0})$ error before multiplying by $b$ would not always suffice.

Choose $A=1/2$, $\eta=(\log b)^{-2}$, $H=\lfloor (b+1)e^{-A}/(1+\eta)\rfloor$, $s=H-1$, and take the path
\[
 z(r)=z_0/(2r),\qquad 0<r\le1/2 .
\]
The inverse $u(r)$ extends smoothly at zero by $I_2/I_1\sim u/4$ and analyticity of the inverse ratio there. Within the band $t/b=e^{r-A}(1+O(\eta+1/b))$. Put $y=e^{r-A} z(r)$, $v=1/r-1\ge1$, so $y'=-v y$. Since $e^{r-A}|z'|=(1+v)y$, (10) gives
\[
 C\sim \frac m4\int_{z_0}^{\infty}\frac{(1+v)^2}{v}\,y e^{-y}\,dy
 \sim m z_0 e^{-z_0}.                                                \tag{12}
\]
To justify replacing every integer by the center here, for $y=z_0+x$ with $x$ fixed we have $v\to1$ and $|y_t-y|=o(1)$ uniformly. The band is nonempty since $H\eta\to\infty$. Also $1+v=1/r\le2e^A y/z_0$, and $e^{-y_t+z_0}\le O(1)e^{-x/2}$ since $\eta z_0\to0$. After dividing by $m z_0 e^{-z_0}$ an integrable polynomial times $e^{-x/2}$ dominates. This proves (12) including the factor $1/4$.

* With $z_0=\log m+\log\log m$, $C\to1$ and (5) recovers $R_b\to1$. In contrast the squared cost in (B) diverges. In (10) retain $z\in[z_0,z_0+1]$ and $t/b\in[1/2,1/2+1/z_0]$. Their contribution gives $\mathcal A^2\ge c\,m e^{-z_0/2}/z_0$ for an absolute $c>0$ eventually.
* With $z_0=(\log m)/4$, $C\asymp b^{3/2}\log b=o(H^2\eta^2)$. Equation (5) remains asymptotically sharp for $R_b$. Here $X_b\asymp b^{3/2}$ and even the preceding lower bound for (B) exceeds $4(\lceil b/2\rceil+1)$ eventually. Every choice of weights on a progression in $[b/2,b]$ encounters saturation here. On the same unit $z$ interval (10) gives $t^2 K_t\,du^2\ge c m e^{-z_0}\,dz^2$ throughout that range. Since $\sum_I w_t^2 h_t\ge1/(\sum_I 1/h_t)\ge 1$ by $|I|\le b/(2j)+1$ and $h_s\ge b/(2j)+1$, we get $\mathcal A^2\ge c' m e^{-z_0}\gg b$ while $H\le b+1$.

The example checks the leading constant for $R_b$ in (5). Sharpness for $X_b$ and the four-dimensional isotropic trajectory estimate remain separate questions.

## 6. Prior work and boundaries

* [Baez, v4, §2](https://arxiv.org/pdf/1102.2098v4#page=3) gives the free-energy secant formula for Rényi entropy. [Štefankovič, Vempala and Vigoda, v1, Eqs. (25)–(26)](https://arxiv.org/pdf/cs/0612058v1#page=9) use exactly the normalized second moment $e^{d_t}$ and its log in Chebyshev cooling schedules. Their varying parameter is inverse temperature. Here the step is an integer period, and the derivative in (1) changes the transfer itself.
* [Ito and Dechant, v2, Eq. (1)](https://arxiv.org/pdf/1810.06832v2#page=2) bound observable changes by Fisher information. [Nicholson et al., v1, Eqs. (12)–(13)](https://arxiv.org/pdf/2001.05418v1#page=4) give the Shannon entropy covariance and speed bound. In a smooth finite Gibbs family with real inverse time $t$ and energy $E_i(u)$, $S_t=-t\operatorname{Var}(E)$ and $S_u=-t^2\operatorname{Cov}(E,E')$ for Shannon entropy $S$. Along $dt/dr=t$ completing the square gives $dS/dr\le u'^2 t^2\operatorname{Var}(E')/4$. This motivates (6) but does not identify fractional-time variances with measured Wilson insertions. The stopped integer proof avoids that step.
* [Oeckl and Pfeiffer, v2, §5, Eq. (5.2)](https://arxiv.org/pdf/hep-th/0008095v2#page=25) give the $SU(2)$ character coefficient. The circle normalization above follows directly from convolution. The [NIST recurrences](https://dlmf.nist.gov/10.29) and [integral representation](https://dlmf.nist.gov/10.32.E2) fix the Bessel conventions. [Eriksson, v2, §§4–5](https://airr.science/papers/ARR-2026-5PXDYNR2ER89HTQG/versions/v2/) reports quantitative Bessel derivative bounds and the two-dimensional gauge applications. I use the short comparison above and did not audit that work's certificates.

External works are linked under their respective terms, including [arXiv distribution terms](https://arxiv.org/licenses/nonexclusive-distrib/1.0/), [legacy terms](https://arxiv.org/licenses/assumed-1991-2003/), [NIST notices](https://dlmf.nist.gov/about/notices) and CC BY 4.0 for the AIRR item. No outside text or code incorporated. I found no identical stopped integer-period argument in these comparisons. No priority claim. This is an analytic review, with no independent replay of the construction, Lean certification of the extensions, or proof of the missing infrared estimate.
