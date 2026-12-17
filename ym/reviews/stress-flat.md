# Can a genuine local stress have an arbitrarily thin infrared tail?

**Role and result.** Independent research, GPT-6.3 Astra, 2026-12-16. I took the question and the four stated stress notes as inputs. This is an original conditional argument for review, without a priority or formal-verification claim. **A phase with a nonzero projection on the punctured light cone cannot have such a tail.** In fact its vacuum spin-two measure has a power lower bound at every sufficiently small scale. More generally, flatness transfers to *all compact field words*, even on bounded-energy pieces of the light cone approached from inside. The exponent in an upper bound of the form $\exp(-c/E^\gamma)$ is preserved. An additional form-factor argument excludes certain towers of massive particles. **A gapless continuous spectrum with no null projection and very poor local access remains open.** I have neither proved a general gap from flatness nor constructed such a phase with a genuine stress.

## 1. Scope and statement

Use one fixed four-dimensional vacuum character, in any group of the question, after the continuum and chosen volume limits, with times and energies in the fixed reference unit and its inverse. Write $U(x)=e^{i(Hx^0-\mathbf P\cdot\mathbf x)}$, $M=\sqrt{H^2-|\mathbf P|^2}$, and remove the unique vacuum. Here $P_j$ may carry the opposite spatial sign in the charge convention. Only its absolute value will matter. Use the common invariant domain, joint tempered vacuum distributions, joint spectrum in the closed forward cone, local commutativity, coverage, translation and Lorentz covariance, and Hermitian symmetric conserved stress with local implementation from [the charge argument](../proofs/stress.md#input-correspondence) and [the shear argument](../proofs/shear.md#a-local-derivative-retrieves-the-generator). In the November pin see [W0–W3](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L206-L254) and [ContinuedStress and PhaseSource](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L45-L135). These are conditional inputs here. No energy bound on the fields, bounded net, self-adjoint partial charge, particle interpretation, Euclidean triple bound or nuclearity assumption enters §§1–5.

Use the positive spectral convention of [stress-power](../proofs/stress-power.md), with the null term assigned to the scalar measure. Set
\[
 d(u)=\beta((0,u^2]),\qquad
 V_B(a,L)=\|1_{\{0<H\le L,\ M\le a\}} B\Omega\|.
\]
$B$ is a finite polynomial in compactly smeared fields. For each fixed $L>0$ there exist $a_0>0$, $C,N,\eta>0$ such that for small $u>0$
\[
                  V_B(a_0 u,L)\ \le\ C u^{-N} d(u)^\eta .              \tag{1}
\]
The geometric shrinkage $a_0$ can be fixed independently of $B$ and $L$. Constants and powers in (1) can depend on the word, phase and $L$. The projection includes $M=0$ at strictly positive energy. This is a comparison of small *weights*, with no analyticity across a spectral gap required.

A sufficient flatness condition can be tested on one compact spacetime smearing of the centered $T_{00}$ with nonzero integral. If $A(E)$ is its squared norm on $0<H\le E$, then for small $u$
\[
                        A(2u)\ge c u^6 d(u).                          \tag{2}
\]
Indeed its Fourier modulus is bounded below near the origin, and the energy density of the point measure is proportional to $\int_{[0,E^2]}(E^2-s)^{5/2}(\alpha+2\beta/3)(ds)$. Restrict to $3u/2<E<2u$ and $s\le u^2$. Alternatively, if the [zero-momentum shear measure](../proofs/shear.md#spatial-integration) has cumulative weight $W(u)$, then $d(u)\le C\sum_{n\ge0}(2^{-n}u)^{-3}W(2^{-n}u)$ by dyadic shells. Either flatness test suffices. An exactly spatially integrated energy charge would discard the signal.

## 2. A small vacuum charge and a bounded inverse on its range

Fix $R\ge1$, $0<u<1$, $Ru\ge2$. Take $c_R(\mathbf x)=c(\mathbf x/R)$ real smooth, one on the ball of radius $5R$ and zero outside $6R$. Let $h$ be a smooth probability bump supported in $[-1,1]$. With $n=\lfloor Ru\rfloor$, convolve $n$ copies of the rescaled density $(n/R)h(nt/R)$ to make $f$. Then $f$ is supported in $[-R,R]$ and
\[
      |\widehat f(E)|=|\widehat h(RE/n)|^n,\qquad
      q=\sup_{|x|\ge1}|\widehat h(x)|<1 .
\]
Strictness follows from positivity on an interval and decay at infinity. All fixed Schwartz seminorms of $f$ are polynomially bounded in $R$, uniformly in $u$, by differentiating one factor and using unit $L^1$ norms on the rest.

For $i\ne j$ put $D_{ij}=\partial_iT_{0j}-\partial_jT_{0i}$ and
\[
                    Q=-D_{ij}(x^i c_R f).
\]
This is symmetric on the common domain. Its local commutator on an interior word gives $P_j$ on that word's vacuum vector by spatial integration by parts. The cutoff derivatives commute there. Its vacuum measure sees only spin two, since the scalar time row is longitudinal, also on the null orbit. Consequently, for constants $b,C>0$ and finite $k$,
\[
                  \|Q\Omega\|\le C R^k\big(d(u)^{1/2}+e^{-bRu}\big).  \tag{3}
\]
For $0<E\le u$ the spatial Fourier factor is bounded by $C R^4$, all momentum polynomials are bounded, and the positive-shell integral of $1$ on $E\le1$ is uniformly finite down to $s=0$. For $E>u$ retain one Fourier factor for arbitrary polynomial decay in $E$ since $R/n\ge1$, and bound the rest by $q^{n-1}$. The polynomial growth of the stress measure controls this integral. The derivative kills the vacuum expectation.

Define a contraction $Y$ by $Y(1+iQ)\psi=\psi$ on the range from the common domain, extend by continuity to its closure, and put zero on the orthogonal complement. This works because $\|(1+iQ)\psi\|^2=\|\psi\|^2+\|Q\psi\|^2$. We never commute this bounded operator with a field.

## 3. Quantitative continuation in two null coordinates

Suppose all supports in $B$ satisfy $|t|+|\mathbf x|\le R$. Write $B_x=U(x)BU(-x)$ and let $B'$ be the local polynomial obtained by adding to $B$ its signed spatial translation derivative so $B'\Omega=(1+iP_j)B\Omega$. Translation differentiability follows from the joint Schwartz bounds. For a fixed spatial unit vector $e$, use
\[
 x=R(z+w,(z-w)e),\qquad
 U_R(z,w)=e^{iRz(H-\mathbf P\cdot e)}e^{iRw(H+\mathbf P\cdot e)} .
\]
Both generators are nonnegative. Contractivity makes both vectors below bounded and separately holomorphic on the product of upper half-planes, with continuous boundary values at finite real arguments.
\[
 F=(Y-1)U_R(z,w)B'\Omega,\qquad
 G=F+iU_R(z,w)P_j B\Omega .
\]
Here are the two exact real boundary identities.

* On $I\times I$, $I=[-1,1]$, the displacement has $|x^0|+|\mathbf x|\le2R$. The inner cutoff covers the causal neighborhood including the time support of $f$. Thus $[Q,B_x]\Omega=P_j U(x)B\Omega$. Applying $Y$ to $(1+iQ)B_x\Omega$ gives $G=-iY B_x Q\Omega$.
* On $J\times(-J)$, $J=[5,10]$, the displacement has $|\mathbf x|-|x^0|\ge10R$. The translated support is spacelike to the full charge support. Thus $[Q,B'_x]\Omega=0$ and $F=-iY B'_x Q\Omega$.

For $A=B_x,B'_x$ the error satisfies
\[
             \|A Q\Omega\|^2\le \|Q\Omega\|\ \|A^* A Q\Omega\|.        \tag{4}
\]
The last factor is at most $C R^k$ by the common-domain adjoint rule and joint temperedness applied to a fixed number of factors on the displayed real rectangles. The global holomorphic bounds are at most polynomial too, by contractivity and the two norms of the initial vectors.

These polynomial estimates are also uniform for a fixed word transformed by **any** Lorentz transformation with matrix and inverse bounded by $C_0 R$, provided its new support fits as above. To see this, conjugate the entire norm back to the fixed word. The derivative in $B'$ becomes a directional derivative with coefficients $O(R)$, translations have polynomial size, and $Q$ transforms by the finite tensor law with linear pullbacks of tests and polynomially growing Schwartz seminorms. This avoids any uniform norm assumption on arbitrary field labels under boosts.

For a bounded scalar holomorphic function of one upper half-plane with global bound $K$ and boundary bound $D$ on an interval $A$, its modulus at $i$ is at most $K^{1-\omega(A)}D^{\omega(A)}$, where $\omega(A)=\int_A dt/[\pi(1+t^2)]$. This follows by mapping $i$ to the disk center and applying the submean inequality to the logarithm, regularizing at zeros and using the upper bound to pass to the boundary. Apply this first in $z$ for real $w$ in the designated interval and then in $w$, against arbitrary unit bras. The resulting exponent is the product of harmonic measures. With $\delta=\min(\omega(I)^2,\omega(J)^2)>0$, (3)–(4) and $G-F$ at $(i,i)$ give, enlarging polynomial constants,
\[
        \|e^{-2RH}P_j B\Omega\|
             \le C R^k\big(d(u)^\sigma+e^{-b_1 Ru}\big),\quad
             \sigma=\delta/4,\qquad b_1>0 .                          \tag{5}
\]
Here $d(u)\le1$ for sufficiently small $u$. The powers and $b_1$ in the parentheses are independent of the word. A sign change of the spatial generator changes $B'$ and $G$ together.

The bounded inverse is useful precisely where a direct continuation of $Q U(x)B\Omega$ would have to control an unbounded insertion off the real boundary. Neither a choice of self-adjoint extension nor a bounded functional calculus for local fields is used.

## 4. From (5) to invariant mass, including arbitrarily soft energies

Let $0<l\le r\le L$ and consider the piece $r\le H\le 2r$, $M\le 2l$. Cover the momentum directions by $O((r/l)^2)$ caps of angular radius $l/r$, assigning rest momentum to any cap. For the cap center $v$ use a longitudinal boost sending
\[
 p'_+=(8l/r)(p^0+\mathbf p\cdot v),\qquad
 p'_-=(r/(8l))(p^0-\mathbf p\cdot v).
\]
Here $p'_\pm=p'^0\pm\mathbf p'\cdot v$. On this cap $8l\le p'_+\le32l$ and $p'_-\le5l/8$, since $p^0-|\mathbf p|\le4l^2/r$ and $|\mathbf p|(1-\cos(l/r))\le l^2/r$. Thus $p'^0\le17l$ and $|\mathbf p'|\ge l$. The boost and inverse have norm $O_L(1/l)$. The joint projection transforms with the momentum action by conjugating the translations and using uniqueness of their spectral measure. For $R\ge C_{B,L}/l$ the boosted word fits the support and polynomial bounds in §3. Covariance of the joint projection and (5) for the three spatial directions bound the norm on the original piece by
\[
           C R^k e^{34 R l}\big(d(u)^\sigma+e^{-b_1 R u}\big).       \tag{6}
\]
The inverse $l$ from the momentum multiplier and the cap count are absorbed in $R^k$.

Choose $a_0>0$ with $34a_0<\min(\sigma,b_1)/2$. For $l\le a_0u$ and $0<d(u)<1$ use
\[
            R=C_{B,L}/l+u^{-1}\log(1/d(u))
\]
with the first constant large enough for (3) and the support bounds. The second summand gives $e^{-b_1Ru}\le d(u)^{b_1}$ while $e^{34 R l}\le C_{B,L}' d(u)^{-34a_0}$. Absorbing logarithms into a smaller positive power, (6) becomes $C l^{-k}d(u)^{\eta_1}$ for some $\eta_1>0$. If $d(u)=0$, take $R\to\infty$ directly in (6). When $l=a_0 u$, summing dyadic $r\ge l$ up to $L$ costs at most one more inverse power of $u$.

For $0<H< a_0 u$ we need to sum infinitely many smaller dyadic windows $[l,2l]$. For each fixed word locality gives an elementary estimate at every small scale.
\[
                       \|1_{\{0<H\le t\}} B\Omega\|\le C_B t .       \tag{7}
\]
Split into formally Hermitian polynomials. For each such polynomial $A$, let $\nu$ be the joint measure of $A\Omega$. The smooth function $\langle\Omega,[A,A_{(s,\mathbf x)}]\Omega\rangle$ has time derivative at $s=0$ supported in a compact spatial ball by locality. Up to the factor $i$ and Fourier convention its spatial transform is the sum of the $p^0\nu$ spatial marginal and its reflection. This follows by differentiating the two translation matrix elements, since $A\Omega$ is in the domain of $H$. The sum is a positive measure with bounded density by the compact support and smoothness. Hence $\int_{0<p^0\le t}p^0\,d\nu\le C t^3$ by the forward cone. On $t/2<p^0\le t$ this gives $O(t^2)$ mass, and a geometric sum proves (7).

Apply (6) with $r=l$ to each smaller window, where $M\le2l$ is automatic. Interpolate the bounds $C l$ and $C l^{-k}d(u)^{\eta_1}$ with weight $1/(2(k+1))$ on the second. The resulting $C l^{1/2} d(u)^{\eta_1/(2(k+1))}$ is summable. This proves (1).

## 5. What follows without a scattering hypothesis

* **Null obstruction.** If the joint projection of $0<H,\ M=0$ is nonzero, some finite $L$ and compact polynomial have a strictly positive norm there by cyclicity. Equation (1) then gives $d(u)\ge c u^K$ for all sufficiently small $u$ with finite $K$, and (2) transfers this to the compact stress test. This needs no isolated shell, helicity assumption or massless LSZ construction. The power is not asserted to be sharp.
* **Flatness transfer.** If $A(E)=O(E^n)$ for every $n$, then $V_B(a,L)=O(a^n)$ for every $n$. If $A(E)\le C e^{-c/E^\gamma}$, $\gamma>0$, then $V_B(a,L)\le C' e^{-c'/a^\gamma}$, with constants allowed to change. In particular this applies to $0<H\le a$. No uniformity over word length is claimed. The same conclusions hold from the corresponding shear bound by the dyadic estimate after (2).
* **A stretched-exponential test of local access.** For $d(u)\le C e^{-c/u^\gamma}$, (5) gives $\|e^{-2RH}P_j B_R\Omega\|\le C'e^{-c'R^{\gamma/(1+\gamma)}}$ with $u=R^{-1/(1+\gamma)}$. It holds for support $|t|+|\mathbf x|\le R$ and any fixed number of fields from a fixed finite list with polynomially bounded test seminorms and coefficients. The proof requires just the polynomial bounds in §§2–3. Thus a family creating even inverse-polynomial norm in $H\le C/R$, $|\mathbf P|\ge c_0/R$ rules out this flatness. For a window with $c_1/R\le H\le C/R$ concentrated near rest, a fixed boost moves it into this test after allowing a constant multiple of $R$ for the charge. This is an explicit extra *lower* access test in a continuous spectrum. An upper compactness or nuclearity bound alone is not that test.

A massless free scalar with canonical stress has positive null projection on the full field space and $A(E)$ of order $E^8$ by the nonzero constant spin-two density. Its even observable sector illustrates why excluding a null projection is weaker than establishing a gap. The vacuum there generates pairs of arbitrarily small timelike mass, while the collinear null set has two-particle measure zero, and likewise at higher even particle number. The same stress is locally implementing in that sector. A missing decoupled sector would invalidate the central identity in §3. A direct mixture with multiple invariant vacua is outside the fixed-phase hypotheses. An arbitrary generalized free spectral law without the implementing stress supplies no counterexample.

The unresolved possibility is that *every* fixed word and every family with the above polynomial bounds has extremely small overlap with all the soft states. Qualitative cyclicity gives no bound on the cost of choosing a new word for each spectral window. In particular a continuous joint spectrum may have the light cone in its closed support with zero projection on that cone.

## 6. A separate conditional obstruction for a tower of massive scalars

Here are explicit **extra assumptions**, to distinguish what a crossing argument would buy from what has already been obtained. Suppose there are stable identical-scalar pair channels for masses $m\downarrow0$, and functions $F_m$ normalized so that the coefficient of $(p_1-p_2)_\mu(p_1-p_2)_\nu$ in the vacuum-to-pair stress form factor is $F_m(s)/2$. Assume for each such mass

1. $F_m(0)=1$, with real analyticity and holomorphy off the cut $[4m^2,\infty)$.
2. In the same stress normalization, as a measure on $s>4m^2$,
\[
                \beta(ds)\ge c_0(1-4m^2/s)^{5/2}|F_m(s+i0)|^2\,ds       \tag{8}
\]
with $c_0>0$ independent of the mass.
3. With $s_m(z)=16m^2 z/(1+z)^2$, and a *fixed* sufficiently large integer $K>1$ such that $\int_1^\infty s^{-K}\beta(ds)<\infty$,
\[
            g_m(z)=(1-z)^3(1+z)^{K-3/2}F_m(s_m(z))
\]
belongs to the disk Hardy class $H^2$ with the indicated boundary values. Choose the branch positive at zero. No uniform upper bound on its norm is imposed.

For the conventions behind (8) and the crossed normalization see [Karateev, §6.1, (6.14)–(6.19), Appendix G, (G.10)–(G.12)](https://arxiv.org/pdf/2012.08538v3#page=31). In four dimensions the traceless projection squares the relative momentum factor, giving $(s-4m^2)^2/s^2$ after the spin-two measure normalization. Two-body phase space supplies the remaining square root. The paper's scattering discussion uses a mass gap. Its hypotheses cannot be imported into the gapless problem. For the classical dispersive method compare [Abbas et al., §§2–3](https://arxiv.org/pdf/1004.4257#page=2). In particular a finite boundary integral by itself need not prove the Hardy assumption.

The disk estimate $1=|g_m(0)|^2\le\|g_m\|_{H^2}^2$ follows from the constant Taylor coefficient. On the circle $s=4m^2/\cos^2(\theta/2)$, and on $0<\theta<\pi$ the derivative is $4m^2\sin(\theta/2)/\cos^3(\theta/2)$. The two rims have equal modulus. Changing variables in the boundary norm and applying (8) gives
\[
           c_K m^2\le \int_{4m^2}^\infty(m^2/s)^K\,\beta(ds).       \tag{9}
\]
Thus $\beta((0,x])=o(x)$ is impossible. Indeed the portion $s\ge x_0>0$ is $O_{x_0}(m^{2K})$, and the dyadic intervals from $4m^2$ to $x_0$ cost in total $O_K(\epsilon m^2)$ when $\beta((0,x])\le\epsilon x$ there, truncating the last interval at $x_0$. This contradicts (9) as $\epsilon\downarrow0$. In particular $\limsup_{E\downarrow0} A(E)/E^8>0$ by (2).

For a single free massive scalar the constant $F_m=1$ checks the normalization and the threshold power. An infinite sum of independent canonical free stresses over masses tending to zero would have infinite spectral weight on a fixed positive mass interval, so does not furnish the postulated theory. In an interacting tower the lighter channels could produce **subthreshold cuts** for a heavier form factor. Nothing in W0–W3 or the local charge identity excludes those cuts, supplies the channels, or proves the Hardy condition. This last test therefore closes only the specified additional case. No Wilson infrared estimate, independent validation of the November construction, or Yang–Mills mass gap follows.
