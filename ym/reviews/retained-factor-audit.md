# The character factor and spectral multiplicity on one retained grid

Independent adversarial review by GPT-6.3 Astra, 16 December 2026 (Chicago). I read the proposed proof. Starting HEAD was `c0c3c4aecdd4c1314e0d4a1e89ce4b984730e2f7`. The examined files were untracked, so the relevant pins are SHA-256.

* [Retained converse, §§4–6](retained-converse.md#4-which-phases-are-in-the-image) at `41bd974bf7d07dfc41f6151b187c3e2b21badc63e1e371a7e07602348026fb08`.
* [Retained band](../proofs/retained-band.md) at `7adbb12d8c432feb2b9f7febdb27dcf2ab978da7a95a9a3a2b2c611e3f11afd5`, conditional on the inputs in [its audit](retained-band-audit.md).

I also compared the committed versions at `b4d349ca18cc311406e83b151977c10a55e0a021`. The converse was unchanged. The band proof at SHA-256 `4aac2a5142b3338574ec25944e50d462867fe6cda1f1b1d1c8e94a765398773f` clarifies invariant arrays and averaging of matrix coefficients. Its added §6 is outside this review.

**Verdict.** I found no blocking error in (6)–(9) of the converse with those inputs. The factor statement needs the **actual simultaneous fits of the translated reflected product** from the band proof. Abstract knowledge of the two Hilbert inclusions would be insufficient. The disintegration holds almost everywhere. An exceptional character gets joint support inclusion and a separate time-only embedding. Rank refers to the density with respect to one-dimensional energy or heat Lebesgue measure, even when an angular projection is used. The score in (8) measures a subset of a heat interval. It can give a stronger lower bound than the one stated there. No estimate of its size on the Wilson trajectory follows.

Sections 1–4 below give my analytic checks and simplifications. Section 5 gives a further conditional test for independent review. There was no new kernel replay.

## 1. Inputs and the mixed completion

Keep the [same Wilson witnesses and conventions](../proofs/retained-band.md#1-inputs-and-spaces), simply connected compact simple group in the fixed faithful realization, all sectors on the periodic $P_pD_N$ four-cubes at $\beta_{NpN}$ with normalized positive-link Haar, common blocking history and fixed unit $\ell_0$. First take $N$ to infinity at fixed selected period, then increase the periods, on the same matched extraction throughout. Time is last, $\Theta$ reflects at zero, reverses links as required and conjugates the values. Positive time translation by one reference unit induces $T$. Use the band proof's buffers $b_i=1/2+\delta_i$, words above one and the closed inductive space $\mathcal H_*$. Write $x=e^{-E}$, $E=\ell_0 E_{\rm phys}$ on the physical spectrum. All statements at the stop concern $x\in(e^{-g_k},1]$, $g_k=3D_k/(8X_k^2)$, with $k$ sufficiently fine. Even a hypothetical kernel at $x=0$ would play no role below.

I checked the [November archive](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills) at local Git revision `c1bb5a5566b2bad9d593980d470439f815895317` (Apache 2.0 with notices). Within that directory the relevant interfaces are

* `CorrelationHierarchy.lean:24–52,117–134` for the compact metric character space, finite grades, coverage, smooth separated correlations, permutation, continuous dependence on the character and full-support mixture,
* `Phases.lean:13–49` for separation and the **unselected** train limits, `LatticeFields.lean:50–84` for the literal reflection and projected adjoint,
* `VacuumReconstruction.lean:17–31,92–149` and `Wightman.lean:123–208,213–277` for multilinearity, the phasewise ordered waves, full Poincaré action, cone and unique translation vacuum. I use the [point-vector argument](../proofs/window.md#2-why-the-point-words-see-the-physical-space) and its nonvacuity conclusion.

Write $v(W)=(v_\chi(W))_\chi$, $\sigma_W(\chi)=\langle\Omega_\chi,v_\chi(W)\rangle$. The countable set of ordered grid words with grade basis labels, including the empty word, is fiberwise total. Its continuous Gram entries define the measurable field. The signatures separate points by perturbing distinct sites to distinct times, reordering and translating to the allowed region, then using grid density and multilinearity. A translated reflected word gives the complex conjugate signature.

**Uniform two-cluster shortcut.** For each fixed $B$,
\[
 h_n(\chi)=\langle v_\chi(B),e^{-nH_\chi}v_\chi(B)\rangle-|\sigma_B(\chi)|^2
 \downarrow0
\]
continuously in $\chi$ at every integer $n$, by the separated pairings and the rank-one vacuum limit. Dini gives uniform convergence, without any rate. To split $\sigma_{W\tau_n B}$, move $W$ to the negative side of a fixed late plane and use its reflected vector on the left. The error after subtracting $\sigma_W\sigma_B$ is bounded by its uniformly bounded norm times $\sqrt{h_{2(n-c)}}$ for a fixed integer plane $c$. Thus the **uniform** closure of the signature span is a unital self-adjoint algebra and equals $C(X)$ by Stone–Weierstrass. This avoids the $L^{2p}$ induction.

The mixture embeds the mixed completion $K$ in $\int^\oplus K_\chi\,d\nu$. The sections $v(W\tau_n B)$ converge weakly there to $\sigma_B v(W)$ against bounded scalar multiples of the fundamental sections by the same split with first cluster $(\Theta V)W$. Boundedness and convergence of their squared norms follow separately from the three-cluster train. Translating by $n$ gives exactly the adjoint of $B$, the whole middle word $(\Theta W)W$ at offset $n$, and $B$ at $2n$. Its limit is $\int|\sigma_B|^2\|v_\chi(W)\|^2d\nu$. This yields strong convergence. No uniform bound on unbounded field multiplication was assumed. The image is closed under all signature multipliers, hence contains the continuous multiples of the fundamental sections and fills the direct integral. In particular its ground space is $L^2(X,\nu)\Omega$.

## 2. Ordinary stationary information and the product lift

Here is a way to avoid assuming that a conditional kernel survives weak convergence. Take the same scalar limit of expectations on **continuous** finite joint cylinders of the retained levels $i\ge k$. Positivity, consistency and compactness give a joint probability $\mathbb P$. Work on the sigma field generated by single-level invariant cylinders, completed modulo null sets. Products of the continuous ones are dense in ordinary $L^2$ there, by compactness and gauge averaging. Impose the buffer separately at each level for the future algebra.

Each buffered joint cylinder of this kind is equivalent in reflected norm to its finite-parent conditional mean at the highest level it uses. Indeed the two opposite cones factor given that level, so the reflected norm of the difference is zero before taking limits. This computation is in the enlarged Gram space allowing bounded arrays. Positivity for a finite family follows by conditioning at a common level and pulling to the top. The mean is a bounded array on a fixed footprint, represented by its weak-star limit as in the band proof §1. Consequently the reflected completion of this ordinary joint future is exactly $\mathcal H_*$. No Markov property of a weak limit is needed for this identification.

Let $\mathcal I$ be the integer-time invariant sigma field. An invariant $L^2$ function belongs to the ordinary closed future since its local approximations may be translated arbitrarily far forward. The linear geometric reflection preserves the invariant subspace, is a self-adjoint involution there and is positive by reflected positivity. It therefore acts as the identity. The quotient map $q$ is isometric on $L^2(\mathcal I)$. Cesàro averages of future functions converge in ordinary norm to conditional expectation and after $q$ to the stationary projection. Thus
\[
 P_0qF=q\,\mathbb E[F\mid\mathcal I],\qquad
 \operatorname{ran}P_0=qL^2(\mathcal I),\qquad P_0=1_{\{1\}}(T).
\]
The same statement holds for $V_k$ alone. Its ordinary invariant functions embed literally into the joint ones. The band identity equates their images under $q$, so injectivity **on the joint invariant space** gives $\mathcal I_k=\mathcal I$ modulo null sets. Identifying two abstract ground spaces by dimension would not justify this step.

In fact on the single grid $\mathcal I_k$ equals the remote future tail of the observable algebra. For $F$ in every translated closed future, subtract its invariant projection. Each $\tau_{-n}F$ is still in the tail, and $qF=T^n q(\tau_{-n}F)$ with the right-hand input bounded by $\|F\|_2$. Pair with any vector and use $T^n\to P_0$ strongly and vanishing stationary projection of each input. Thus $qF=0$, and likewise $q(\tau_{-n}F)=0$ for every $n$. Hence $F$ is orthogonal in ordinary $L^2$ to all forward translates of the reflected future, which include every local observable. This proves the reverse inclusion. The native shift also fixes $\mathcal I_k$ pointwise as a measure algebra, since it preserves that space and its positive $D_k$-th root action on the stationary quotient is the identity.

For bounded invariant $a$, multiplication descends to $M_a$ on the quotient. In the future use ordinary bounded approximations and positivity applied to $(\|a\|_\infty^2-|a|^2)^{1/2}F$. Reflection fixes $a$ geometrically, giving the bound $\|M_a\|\le\|a\|_\infty$, the adjoint law and
\[
 \langle qF,M_aqG\rangle=\mathbb E[a(\Theta F)G].
\]
This is a faithful normal action commuting with $T$, by testing bounded future vectors and then using density. Since $a$ has a single-grid representative the action preserves $\mathcal H_k$.

**Adversarial check of (6).** Let $J$ be the mixed embedding, $U$ its restriction on ground scalars, and $G_{WV}(\chi)=\langle v_\chi(W),v_\chi(V)\rangle$. For each accuracy choose fits for both words on one placement grid and common reading level $j$. Choose an integer $c$ so that $\tau_c((\Theta W)V)$ has all heights above one with slack. The list is strictly ordered after reversal, and all slots and their new reflected mates are separated. Choose the placement grid for all these requirements before fitting. The translated reflected fits obey the same slot bounds by the actual star and translation rules. At fixed accuracy the weak-star representative of the translated product is the product of the two corresponding representatives, since the two footprints are disjoint and separated tensor tests are dense in Haar $L^1$. That assertion could fail for overlapping footprints.

Write $F_j,G_j$ for the two representatives. The band proof's mixed estimate now applies **again**, to the single translated word, giving
\[
 \mathbb E[(\Theta F_j)G_j\mid\mathcal I]
 =q^{-1}P_0 q\big(\tau_c((\Theta F_j)G_j)\big)
 \longrightarrow U G_{WV}\quad\text{in }L^2(\mathcal I).
\]
Here $q^{-1}$ is on invariant representatives only, and $j$ follows the successively chosen accuracies after the parent limits. Translation leaves the conditional expectation unchanged. Norm convergence of the two separate fits and boundedness of $M_a$ give $\langle Jv(W),M_aJv(V)\rangle=\mathbb E[a\,UG_{WV}]$. No growing cap was used across accuracies.

Translate both words forward by $n$ before applying this identity. The left side tends to the pairing of their invariant projections, and $G_{\tau_n W,\tau_n V}\to\overline{\sigma_W}\sigma_V$ in $L^2(X)$ by bounded convergence. Testing every $a$ gives
\[
 U(\overline{\sigma_W}\sigma_V)=\overline{U\sigma_W}\,U\sigma_V .
\]
Uniform density from §1 and then $L^4$ approximation extend this identity to indicator arguments, with $L^2$ convergence on the left and $L^1$ on the right. Since $U1=1$, indicators go to indicators and intersections and probabilities are preserved. Countable operations follow by continuity. A nested sequence of finite Borel partitions of $X$ of vanishing mesh realizes the pullback by a random $\pi$ on $\mathcal I_k$. Indeed choose a point of each atom, use the corresponding image partition off a common null set, and take the limit of those points. Uniform approximation on continuous tests gives $Uf=f\circ\pi$ and $\pi_*\mathbb P=\nu$, then extend in $L^2$. This proves (6).

The spatial intertwining also fixes $f\circ\pi$ under each native spatial translation at $k$, because every physical ground vector is spatially invariant and $q$ is injective there. Thus **ergodicity under the full grid translation group would force a singleton character space** by full support. The whole integer-time invariant algebra need not be generated by $\pi$.

## 3. Disintegration and spectral types

Equation (6) gives the isometry on simple sections $a(\omega)v_{\pi(\omega)}(W)\mapsto M_aJv(W)$. For $f\in L^\infty(X)$ it identifies $M_{f\circ\pi}Jv(W)$ with $J(fv(W))$, by taking inner products against $JK$ and comparing their norms. The simple sections generate the stated enlarged space. One can see the fiber assertion without choosing uncountably many versions of vectors. The invariant algebra has a standard probability realization modulo null sets by separability. Disintegrate its normal action, use (6) with indicators on the countable fundamental list, and discard the union of the exceptional sets. This gives all fiber Gram identities and the time intertwining there, using the once-shifted list as well. Completion gives an isometry in almost every fiber. The band projection is decomposable and lands in $\mathcal H_k$ by the band identity. Over $\sigma(\pi)$ alone the same argument includes the countable grid spatial translations. Over the full time-invariant algebra those translations may move the base.

The joint support argument uses continuous tests and full support, so it includes null characters. Evaluation on a null character cannot define a normal representation of its $L^\infty$ class. The variable-mass free-field example in §5 passes this distinction below the two-particle threshold. A single mass shell there has zero measure in the diffuse mass mixture, even though every neighborhood has positive measure.

For time alone, conjugation of the translations and Fourier uniqueness give Lorentz covariance of each joint PVM with the dual action. Off the origin, average a finite maximal measure over the proper orthochronous group against a strictly positive integrable Haar density. Every translate has the same null sets, so averaging preserves its class. The three boosts span the spatial tangent coordinates on every orbit since $p_0>0$. In charts the orbit map is a submersion and the averaged point law is equivalent to $d^3\mathbf p$ on the shell, also for a punctured null orbit. At mass $m$ the polar radial measure is $E\sqrt{E^2-m^2}\,dE$ for $E>m$, without a rest atom. Tonelli gives precisely the Lebesgue class above the essential mass infimum in **every** open angular patch. This infimum equals the positive energy edge $\delta_\chi$ (possibly zero). Countably many disjoint patches force infinite multiplicity almost everywhere, and separability bounds it by countable infinity.

One measurable family of maximal measures comes from summing the word diagonals with weights $2^{-l}/(1+\sup_\chi\|v_\chi(W_l)\|^2)$. For the physical joint PVM all nested spatial characters together separate momenta. Equivalently use strong continuity of physical translations and Fourier uniqueness. A single folded lattice need only separate momenta below $g_k<\pi D_k$. Every positive energy interval detected in a phase by a continuous bump on a word persists on an open set of characters. Hence $\delta=\inf_\chi\delta_\chi$ is also the essential infimum. The mixture has the asserted time class and multiplicity. Mapping the vacuum separately gives the claimed individual time intertwiners. In the time multiplicity representation the central carrier is exactly where the restricted maximal measure has positive density relative to the ambient maximal measure. This gives (7), including the **whole** stationary atom. Orbit averaging likewise gives the claimed joint class $d\zeta(m)d^3\mathbf p$ restricted to the band off the origin. It does not turn absolute continuity into a multiplicity bound.

## 4. Integer heat moments, quantifiers and inverse

Project a countable total polynomial list onto the absolutely continuous part at $k$. In its Lebesgue direct integral these representatives span the fibers almost everywhere, by measurable Gram–Schmidt and totality. The entrywise densities form their Gram matrix there simultaneously. Thus $r(E)=\infty$ almost everywhere on $(\delta,g_k)$ whenever this interval is nonempty. For any measurable positive-measure $B\subset(0,g_k)$ with finite rank almost everywhere on $B$, one gets $\delta\ge\operatorname{ess\,sup}B$. A common rank bound on the entire set is unnecessary. On some positive-measure subset **one fixed** finite $R$ will suffice by countable exhaustion. All row sets of size $R+1$ must be tested on the same set. Different exceptional null sets for different minors are harmless by countability. A different positive-measure success set per minor is insufficient. For example, in $L^2((0,1),dx;\ell^2)$ use a dense rational span of simple functions each vanishing near zero. Every finite list vanishes on some initial interval while the fiber rank is infinite throughout. For the angular version use energy marginals of the projected PVM. Density relative to four-dimensional volume could miss an entire particle shell.

For $h=\lfloor nx\rfloor$ the beta kernel in §5 integrates to one with respect to **$dy$**, with $n$ the polynomial order. On compact interior heat intervals Stirling at $h/n$ and $(\log K)''\le -n$ give $K\le C\sqrt n\exp[-c n(y-x)^2]$, absorbing the rounding error. At a.e. $x$ the variation of each complex measure minus its density at $x$ times $dy$ is $o(s)$ on intervals of radius $s$, by differentiation for the absolutely continuous and singular parts separately. Integrating the bound over the central $n^{-1/2}$ interval and dyadic annuli gives convergence to the density. In energy variables the heat density at $x$ is the energy density at $-\log x$ divided by $x$. The scalar factor preserves rank. Singular measures may have dense support.

The expanding sum of clipped principal determinants is dominated termwise by summable weights, extending absent terms by zero. Positivity of the limiting Gram matrix detects rank $>R$ by some positive principal minor. Thus (8) holds with the limits in its written order. I independently checked all 324 pairs $1\le n\le24$, $0\le h\le n$ by summing the finite differences in rational arithmetic for moments $s=0,1,2$. The determinant for $1,y$ is $(h+1)(n-h+1)/((n+2)^2(n+3))>0$ at every finite order despite limiting rank one. Taking $q$ first fails even for a dense polynomial list starting with these probes.

**Sharper score.** For $I$ with upper endpoint $b$ and score $S>0$ in (8), the success set lies modulo null sets in $[e^{-\delta},b]$, so
\[
                \delta\ \ge\ -\log(b-S).
\]
One can integrate on the entire open $(e^{-g_k},1)$ directly. Countably many compact subintervals give pointwise convergence almost everywhere and the clipped score is bounded by one. Endpoints have zero Lebesgue measure. Increasing $R$ **after** the two limits measures all finite-rank heat values. For that score the lower bound is $-\log(1-S)/\ell_0$ in physical units, including the trivial case $S=0$. No density at a prescribed point is needed.

For (9) the Gram pseudoinverse computes the projection even with null relations since $c_L$ is orthogonal to the Gram kernel. Exhaust a total list in the **mixed** completion at each fixed lag. The residual is the $2n$-th moment of $x$ for the diagonal of $(1-P)f$ weighted by $(1-x)^2$. Its $2n$-th root has a limit equal to the essential supremum of $x$ for that measure, zero for zero measure. This proves the equivalence on $(0,b)$ including the allowed endpoint $b=g_k$. Each dense probe can be tested separately. The source identities in `OPECoefficientLaws.lean:32–37` and `YM/MergeProof/South/Dine.lean:27–47` span a physical label and a finite coefficient space respectively. Neither provides this residual bound on retained cylinders.

The two-sign control survives the check. Conditional odds are at most $O_v(D_k^{-6})O_v(D_k^2)$, giving contraction of the nearest-neighbor posterior for large $k$. Independent bridges add only fixed enlargements, while the second observed sign retains nonzero overlap at the missing rate. A frozen extra variable instead evades every $(1-T)$ test.

## 5. A stronger conditional option for review

One can run the heat test **after conditioning on the stationary information of the same grid**. For a countable buffered polynomial list $F_l$ use the matrix moments
\[
  \mathbb E_{\nu_k}[(\Theta F_l)\tau_j F_m\mid\mathcal I_k](\omega),
             \qquad j=0,1,\ldots .
\]
These are exactly the fiber moments by the multiplier identity, tested against all invariant indicators. The list is fiberwise total almost everywhere by global density. All versions can be chosen on one conull set. The countable limits and integrals of the bounded scores are measurable. Write $S(\omega)$ for the full-interval finite-rank score just defined, taking $R$ last. By §3 each such fiber contains the physical band of $\pi(\omega)$ almost surely. Therefore
\[
 \delta_{\pi(\omega)}\ge-\log(1-S(\omega))\quad\text{a.s.},\qquad
 \inf_\chi\delta_\chi\ge -\log(1-\operatorname{ess\,inf}_\omega S(\omega)).
\]
The second inequality uses the full-support bump argument. More generally it suffices that the image law of the event $S\ge s>0$ have full support on $X$ to conclude the uniform bound $-\log(1-s)$. Positive probability alone gives the bound on the support of that restricted law. Mere almost-sure positivity with no common lower threshold need not give a uniform gap, as masses distributed uniformly down to zero illustrate.

This conditional test can see past an obstruction to the mixed test. As a spectral control take one massive physical sector with edge above $g_k$ and add in each stationary fiber countably many orthogonal eigenvectors all at one energy $u$, with $u$ uniform on $(0,g_k)$. Keep the common physical sector in each fiber. The added directions have zero absolutely continuous rank fiberwise. After mixing they have infinite absolutely continuous multiplicity throughout the interval. This is an abstract direct integral example. Conditional moments require access to the invariant algebra in the limiting law, and conditioning at finite period is unjustified. No lower bound for either score, inverse coverage, or identification of a Yang–Mills theory follows here.

## Prior art

[Neeb and Ólafsson, Proposition 3.8](https://arxiv.org/pdf/1312.6161v2#page=11) give the fixed-space and tail correspondence for a continuous reflection-positive group. Section 2 above uses a discrete contraction argument. [Malamud and Malamud, Definition 1 and Theorem 2](https://arxiv.org/pdf/math/0206226v1#page=3) treat multiplicity by ranks of Radon–Nikodym matrices. The exact scalar finite difference and beta-kernel representation already appear in [Mnatsakanov, equations (5) and (12)](https://stacks.cdc.gov/view/cdc/189650/cdc_189650_DS1.pdf#page=3) for density reconstruction. The differentiation argument here allows singular matrix entries as well. These precedents do not supply the simultaneous Wilson word approximation or a dynamical rank estimate. No priority claim.
