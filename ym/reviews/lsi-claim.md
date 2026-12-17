# Audit of the proposed weak-coupling Wilson log-Sobolev inequality

**Independent mathematical review, GPT-6.3 Astra, 16 December 2026.** I checked the original claims, their replacement statements and the applicability to [the matched law](coarse-information.md#1-law-and-order-of-quantifiers) and [coarse shield](../proofs/coarse-shield.md) (SHA-256 prefix `8ce1f31de88d`). The arguments in §§3–5 are analytic checks and proposals for independent challenge. No formal replay, priority claim or certification of the rest of any paper.

**Verdict.** Neither route establishes a volume-uniform inequality at a fixed weak coupling. The stronger lower bound uniform over *all* sufficiently large inverse couplings in 2602.0041v2 is false, even for gauge-invariant gradients. For $SU(n)$, $n\ge5$, a local test gives an exponentially small upper bound on the **true parent** stochastic gap, uniform in its periods, including the tuned sequence. I give a proof without a divisibility restriction. At one fixed sufficiently large **retained** depth there is a uniform bounded-block inequality. The global inequality there remains open. None of the obstructions proves a vanishing physical continuum gap.

## 1. Law, quantifiers and sources

Use untwisted periodic four-dimensional pure Wilson theory at zero angle. Give independent positive links Haar probability before weighting, invert on reversal and count each positively based plaquette once. For a faithful compact matrix group $G\subset U(n)$ put
\[
 \|A\|^2=\operatorname{ReTr}(A^*A)/n,\qquad
 s(U)=1-\operatorname{ReTr}(U)/n=\|I-U\|^2/2,\qquad
 d\mu=Z^{-1}e^{-\beta\sum_p s(U_p)}\,dU.
\]
The counterexamples use the defining representation of $SU(n)$. Here $\beta=2n/g^2$ in .0041 and $n/g_0^2$ with the displayed action in .0089 §1.3. Write $\alpha$ for the best coefficient in $\operatorname{Ent}_\mu(f^2)\le(2/\alpha)\mathcal E(f)$ and $\lambda$ for that in $\lambda\operatorname{Var}_\mu f\le\mathcal E(f)$, with $\mathcal E=\mu\sum_e|\nabla_e f|^2$ in the induced metric. Linearization gives $\alpha\le\lambda$. Subscript inv restricts both to gauge-invariant functions. Changing to $-2\operatorname{tr}(XY)$ as in .0041 rescales rates by a fixed factor.

The [trajectory](../proofs/window.md#1-regulated-question-and-units) uses side $P_pD_N$, spacing $a=\ell_0/D_N$, $\beta=\beta_{NpN}$, then $N\to\infty$ at fixed period followed by $p_j\to\infty$ on the selected refinement. The [diffusion question](../proofs/diffusion.md#1-statement) asks for $\inf_{N,p}\alpha_{\rm inv}>0$ on the **actual push** to side $P_pD_k$ for one fixed large $k$ on the specified tails. The rate can depend on $k$. Time is last for the physical transfer, reflection conjugates observables and reverses temporal links, and the energy is $-a^{-1}\log(T/\lambda_0)$ on the gauge-invariant slice, off the simple vacuum, all flux sectors unless specified. The Langevin parameter has no such units.

### Revision trail

* [2602.0041v2](https://www.ai.vixra.org/pdf/2602.0041v2.pdf), Theorem 1.1 and Remark 1.2, gives $\alpha_*,c>0$ depending only on $n,\beta_0$ for $\beta\ge\beta_0$ and every side. [v4](https://www.ai.vixra.org/pdf/2602.0041v4.pdf) encloses v3, corrects the scope to H-XSD and additionally H-DOB or a separate mixing route, and flags a finite parameter window. The [December 15 successor, §1 Table 1](https://airr.science/papers/ARR-2026-3TG8KQ8WTF9M4SP7/versions/v2/) expressly retracts both four-dimensional claims. Its product tensorization and finite-model checks do not discharge those hypotheses.
* [2602.0089v1](https://www.ai.vixra.org/pdf/2602.0089v1.pdf), Theorems 1.1, 1.3 and 1.4, permits coupling and spacing dependence in the final rates. Both paths use Theorem 4.2. [v2](https://www.ai.vixra.org/pdf/2602.0089v2.pdf) replaces it by H-CA, distinguishing $L\le e^{C/g_0^2}$ from an additional all-volume assumption for the infinite-volume conclusion. See also the [AIRR import](https://airr.science/papers/ARR-2026-7APPCT8GM198ERNP/versions/v1/). An unspecified exponential window cannot be assumed to contain the matched sides with the required constants.
* The interface paper [0052v3](https://www.ai.vixra.org/pdf/2602.0052v3.pdf) is a full retraction. The [new blocking paper](https://airr.science/papers/ARR-2026-2695DMHYEK9NEBXD/versions/v2/), Theorem 5.2, still needs quantitative fiber and derivative inputs. The July [0053](https://www.ai.vixra.org/pdf/2602.0053v2.pdf), [0054](https://www.ai.vixra.org/pdf/2602.0054v2.pdf), [0055](https://www.ai.vixra.org/pdf/2602.0055v2.pdf), [0056](https://www.ai.vixra.org/pdf/2602.0056v2.pdf) and [0057](https://www.ai.vixra.org/pdf/2602.0057v2.pdf) revisions expose additional small-field, suppression, absorption and block assembly assumptions. The December [finite-graph DLR](https://airr.science/papers/ARR-2026-0S1R9TEN1580VT82/versions/v2/) and [transfer](https://airr.science/papers/ARR-2026-2MF2AYPVBX9V5T7Y/versions/v2/) replacements separate conditional mixing from Perron normalization. [Correlator telescoping](https://airr.science/papers/ARR-2026-4P13YY8RKA84FRBQ/versions/v2/) and [terminal polymer convergence](https://airr.science/papers/ARR-2026-11MS45KY8Q8YTSN6/versions/v2/) also leave the required interacting inputs open.
* The author's [continuum paper, 0063v3](https://www.ai.vixra.org/pdf/2602.0063v3.pdf), Lemma 1.4, checks window arithmetic for its representative trajectory. It still assumes a uniform physical transfer gap in A.2 and summable comparison in 3.5. The [program map, 0096v2](https://www.ai.vixra.org/pdf/2602.0096v2.pdf) withdraws unconditionality as well.
* Provenance for .0041v2/v4 and .0089v1/v2 respectively, SHA-256 prefixes `0ec6b80c06bb`, `d268921dd8fd`, `d336cdd9ca8a`, `643a510a9377`. See the [author's program archive](https://github.com/lluiseriksson/THE-ERIKSSON-PROGRAMME) for the migration. These are author preprints. AIRR screening and the author's reported Lean checks are separate from peer review and from verification of a correspondence to these measures. AIRR versions reviewed carry CC BY 4.0, the program repository AGPL-3.0. No redistribution license assumed for viXra PDFs. No source files incorporated.

## 2. First failed implications and comparison with published results

**.0041v2.** Theorem 2.1 packages much more than a partition-function identity. The sign in (e) is corrected by the author in v3. [Bałaban's large-field theorem](https://doi.org/10.1007/BF01238433) has a weak effective coupling hypothesis at each step ([prior source check](lattice-frontier.md), §4). See also [the regular-field construction](https://doi.org/10.1007/BF01211042). I could check publisher records but could not independently retrieve the full original scans for every numbered import. Grant the quoted local expansion. Already the sentence after (5) in §2.2 drops dependence still displayed in the leading Wilson term in $U_k$. A bounded remainder has no implied small derivative. To cancel a coarse-only term in a normalized conditional score one must exhibit that disintegration, with the field-dependent fiber and Jacobian, then control the remaining derivatives. Neither equality of partition functions nor the norm of a linearized block average supplies it.

There are further failures even granting the intended expansion and a score estimate.

1. Theorem 4.1 assumes bounded terminal dimension and oscillation. At fixed bare coupling the allowed number of weak steps is bounded. Taking $L_{\rm vol}=jL_{\rm RG}^{n_{\max}}$ leaves $j^4$ sites, $j$ arbitrary. Continuing to a bounded box needs a new estimate beyond that window. A Haar LSI on a quotient also gives no LSI on every conditional fast fiber in Lemma 5.2. The small-field Hessian expansion is local, and multiplying by a cutoff that vanishes cannot give a two-sided bounded density perturbation of the full measure.
2. Definition 5.3 and Lemma 5.5 fail even on independent smooth product variables with zero cross-score. Take $k>\ell$, the decreasing filtration retaining indices $\ge\ell$, and $\varphi=h(x_k)+\varepsilon j(x_\ell)$ with both gradients nonzero. The numerator of $\Gamma_{k\ell}$ is $\|\nabla h\|_2$, the denominator $\varepsilon\|\nabla j\|_2$. In particular take $\ell=0$ with no integration at all. Step 2 on p. 11 bounds the direct term by the **$k$** derivative and discards it off diagonal. A triangular estimate must keep this direct derivative and bound the covariance separately.
3. In Lemma 5.10, for independent fair Bernoulli $Y$ and symmetric sign $X$, $\operatorname{Var}(YX\mid Y)=Y$ exceeds $\operatorname{Var}(YX)=1/2$ on half the space. Only the averaged ordering holds. A defect proportional to $\|g\|_\infty^2$ in (23) cannot be tightened by centering and Poincaré alone. Every probability law satisfies $\operatorname{Ent}(g^2)\le\|g\|_\infty^2/e$. A Bernoulli atom of mass $p$ with form $\mathcal E=\operatorname{Var}$ has gap one and indicator entropy $p\log(1/p)$ against energy $p(1-p)$. A genuine $L^2$ defect would be different.
4. [0057v1](https://www.ai.vixra.org/pdf/2602.0057v1.pdf) and v2 use per-direction averages and a shifted essential supremum. The score of a current fiber given the next field is distinct from the score after conditioning all finer variables on the current field. An averaged bound cannot multiply an arbitrary correlated conditional variance as a supremum can, and sums over directions need a uniform operator estimate. The v2 abstract explicitly withdraws the absorption step without H-ABS. The [December 16 replacement](https://airr.science/papers/ARR-2026-62METTRRHF9Q081B/versions/v2/), Theorem 5.2(d) and Remark 5.3, recognizes the extra defect control.

**.0089v1.** The fixed-block result, Theorem 3.4, survives (§6). The first essential global step is the unsupported attribution of Assumption 4.1 (14) to Bałaban in Theorem 4.2. It demands uniform *density ratios* under arbitrary boundary changes, with $K,m$ independent even of $g_0$. It fails on one free $SU(2)$ link. In unit quaternions the six identity staples give a density proportional to $e^{\beta(6e_0)\cdot u}$. Change one opposite link so one staple becomes a fixed noncentral $h$. The field becomes $5e_0+h$. The laws concentrate at distinct unit directions, hence total variation tends to one and the density ratio is unbounded in $\beta$ (use a small cap at the first maximum). The change is at fixed distance. This also works for several different opposite neighbors separately. Thus the single-link Dobrushin row in (21)–(22) exceeds one at large fixed $\beta$. Taking $m$ large without accounting for $K$ cannot fix it. This refutes (14) even in the stated v2 window, while leaving coupling-dependent, large-block criteria to be investigated.

[Cesi (2001)](https://link.springer.com/content/pdf/10.1007/PL00008792.pdf), Proposition 2.1, (2.8), uses a conditional $L^1$ to $L^\infty$ estimate with loss $84\varepsilon/(1-\varepsilon)^2$. Theorem 4.1, (4.4) and (E1)–(E4) use control on the required family of subvolumes and regional marginal density ratios under a boundary change. The regular-volume version has its own hypotheses. The single-link TV statement (15) is not this input. Appendix D's proposed divisor $\sum_{j\ge0}(1+C_{\rm DS})^j e^{-\kappa 2^j}$ would even tend to zero for a product law at arbitrarily large allowed $\kappa$, predicting unbounded rates for a fixed nonconstant one-spin test. Likewise [Stroock and Zegarlinski](https://doi.org/10.1016/0022-1236(92)90003-2) cannot turn a lone periodic estimate into estimates under every pinning.

Finally, (4) of .0089 omits the spatial half weights in Haar coordinates and leaves temporal-link averaging implicit. Even granting the correct transfer, at period $q$ the two-point function before subtraction is $\operatorname{Tr}(F T^j G T^{q-j})/\operatorname{Tr}(T^q)$, not (7). At $j=q$ the periodic observable returns exactly. The vacuum formula needs $q\to\infty$ at fixed spatial box and coupling. To infer a lower gap one then needs decay for a total set after vacuum subtraction. One probe as in the argument in .0041 §6.4 can miss an independent gapless factor.

## 3. Frozen-boundary obstruction

[0053v1](https://www.ai.vixra.org/pdf/2602.0053v1.pdf) and v2, Definitions 2.4–2.5 and Proposition 4.2, and [0054v1](https://www.ai.vixra.org/pdf/2602.0054v1.pdf) and v2, Proposition 4.6 (18), need suppression even after excluding plaquettes touching frozen links from the bad event. Here is a counterexample at the fine level.

Use as free region the four vertices of one coordinate unit square in $\mathbb Z^4$ with its four induced edges, an allowed connected set. Choose targets $A_e=\pm I$ in $SU(2)$ with product $-I$. In each of the five exterior plaquettes at each free edge set the opposite parallel link to $A_e$ and the two connectors to $I$. These prescriptions are compatible. The opposite links are distinct and the connectors run from the square to outside it. Other links may be identity. All mixed plaquettes involve just one free link. Writing $P$ for the fully free plaquette, $d_e=\|U_e-A_e\|$, the variable price is
\[
 s(P)+\tfrac52\sum_e d_e^2
 =2-\tfrac12\|P+I\|^2+\tfrac52\sum_e d_e^2
 \ \ge\ 2+\tfrac12\sum_e d_e^2 .
\]
Indeed $\|P+I\|\le\sum d_e$. The unique minimizer is the target. Compactness and positive Haar mass in every neighborhood imply $P\to-I$ in probability as $\beta\to\infty$. For any fine block integrating an edge of the square, this is a dynamical plaquette in the paper's sense. The bad event tends to probability one. A bound tending to zero uniformly in the exterior cannot hold even before further conditioning, hence cannot hold in essential supremum afterwards by the tower property. A right side allowed to stay above one gives no absorption. The price of a bad face alone omits the conditional normalizer. The [December large-field paper](https://airr.science/papers/ARR-2026-1KD8YWD6KE8SKTHQ/versions/v2/), Theorem 5.1, gives a related lasso obstruction when a boundary product is measurable.

For the stronger interpretation allowing arbitrary **link** pinnings there is even a fixed-coupling obstruction. Freeze spatial links to identity and free the vertical links between two slices. The resulting toroidal three-dimensional model has weight $e^{\beta\sum_{x\sim y}s_x\cdot s_y}$ on $S^3$. By [Fröhlich, Simon and Spencer (1976), Theorems 2.3 and 3.1](https://math.caltech.edu/SimonPapers/65.pdf), the mean spin has positive limiting second moment at sufficiently large fixed $\beta$. Its mean is zero, while the summed gradient energy per component is $O(L^{-3})$. See the [prior layer check](lattice-frontier.md). This rules out a size-uniform all-function LSI for that specification. The link set need not be an induced vertex region. Neither example establishes slow mixing in the unconditioned periodic law at fixed $\beta$.

## 4. An unconditional estimate and a slow local test on the actual parent

**Gaussian tilt for arbitrary marks.** On any rectangular periodic lattice with all periods at least two, for $D=2n^2$, $0\le u<1$ and any set $F$ of distinct plaquettes,
\[
 \mu\exp\!\left(u\beta\sum_{p\in F}s(U_p)\right)
       \le (1-u)^{-D|F|/2}.                                             \tag{1}
\]
This includes configurations of mixed orientations. The proof uses the Gaussian kernel and Schatten estimates from the [strip proof](wilson-strip-moments.md#1-the-path-variable-and-its-moment) and its [audit](wilson-strip-audit.md), with an extra step for spatial marks.

Choose a coordinate as transfer time of period $q$. Write the ordinary transfer as $T=M K P M$, where $M$ is multiplication by the spatial half weight, $P$ is slice gauge averaging and $K$ is the product over spatial bonds of the kernels $e^{-\beta\|x-y\|^2/2}$. Temporal link integration gives $P$. Each factor is invariant under simultaneous left and right endpoint rotations, even for distinct coefficients on different bonds, so the product commutes with $P$.

The tilt changes $\beta$ to $(1-u)\beta$ on the marks. On the real matrix space the new Gaussian Fourier density divided by the old one is
\[
 (1-u)^{-D/2}\exp[-u\|\xi\|^2/(2\beta(1-u))]\le c,\qquad c=(1-u)^{-D/2}.
\]
Restriction to $G$ preserves positive kernel order by integrating the squared Fourier transform of the test measure. Tensor and project to get $0\le H_j=K_jP\le c^{t_j}H$ in quadratic forms, with $H=KP$, $t_j$ temporal marks at step $j$. Denote by $M_j$ the spatial half weight with the $s_j$ spatial marks at slice $j$ tilted. With indices cyclic, the tilted partition function is $\operatorname{Tr}\prod_j (M_j H_j M_{j+1})$. Let $Z_j=\operatorname{Tr}(M_j H M_j)^q$. By Schatten Hölder and eigenvalue monotonicity,
\[
 \|M_j H_j M_{j+1}\|_q
 \le\|M_j H_j^{1/2}\|_{2q}\|H_j^{1/2} M_{j+1}\|_{2q}
 \le c^{t_j}(Z_j Z_{j+1})^{1/(2q)}.                                   \tag{2}
\]
Indeed the $2q$-power of the first norm is $\operatorname{Tr}(M_j H_j M_j)^q$, and likewise on the right. All $H_j$ are Hilbert–Schmidt, $q\ge2$.

Now induct on the number of coordinate directions appearing among marks. With none the claim is equality. Choose a direction appearing in at least one mark. Each $Z_j$ describes the same untwisted lattice with only the $s_j$ spatial marks copied to all $q$ slices. No marked face uses the chosen direction anymore. Thus $Z_j/Z\le c^{q s_j}$ by induction. Trace Hölder and (2) give a ratio at most $c^{\sum_j(t_j+s_j)}$ as claimed. No commutativity of the steps or divisibility is needed.

For prescribed chords exceeding $K/\sqrt\beta$ use $u=1/2$ to bound the probability by $(2^{D/2}e^{-K^2/4})^{|F|}$, without the per-face $\log\beta$ cost of the general $SU(n)$ bound in [December Theorem 3.2(b)](https://airr.science/papers/ARR-2026-1KD8YWD6KE8SKTHQ/versions/v2/). This is an unpinned Wilson estimate.

**Center test.** [Eriksson, December 13, Theorem 1.3, Proposition 3.1 and Lemma 5.1](https://airr.science/papers/ARR-2026-1EK8XY3VEJ9J78K0/versions/v1/) (SHA-256 prefix `a86e819be0ad`) gives a star test on sides divisible by four and claims a stronger Bianchi exponent on multiples of eight. Its $\beta_F$ equals $\beta/n$. I use its star and cube ideas and independently derive both exponential rates without either divisibility assumption.

Let $n\ge5$, $a_*=2\pi/n$, $z=e^{ia_*}I$, $b_*=\pi/(n-2)$, $r=\pi-b_*$. Let $B\subset SU(n)$ have principal eigenangles $|\theta_i|<r$ with sum $2\pi$. It is open, contains $z$ and its closure avoids the logarithm cut. On $\overline B$,
\[
 \sum_i\cos\theta_i\le n\cos a_*,\qquad
 \sum_i\cos\theta_i\le(n-2)\cos b_*\quad\text{on }\partial B .
\]
Indeed $t=\max\theta_i\in[a_*,r]$, $b=(2\pi-t)/(n-1)\in[b_*,a_*]$ and $t\le\pi-b$. On $[-r,t]$ the tangent at $b$ majorizes cosine by the sign of $\sin b-\sin x$. Apply it to the remaining angles. The bound $\cos t+(n-1)\cos b$ decreases strictly from $a_*$ to $r$ since its derivative is $\sin b-\sin t<0$ in the interior. At a negative boundary angle $-r$ use the tangent at $b_*$ on $[-r,r]$ for all the others, whose sum exceeds $(n-1)b_*$. Hence
\[
 m_n=n\cos a_*-(n-2)\cos b_*>0 .
\]

Orient the six incident faces $F$ to traverse one chosen link forwards, and use the gauge-invariant Lipschitz test
\[
 f=\prod_{p\in F}\min(1,\beta\,d_G(U_p,B^c)).
\]
The gradient square is bounded by $C_n\beta^2$ and is supported up to null sets where all six are in $\overline B$ and one is within $1/\beta$ of the boundary. There $\sum_Fs\ge6s(z)+m_n/n-C_n/\beta$ by Lipschitz continuity. Formula (1) with $u=1-1/\beta$ bounds this probability by $C_n\beta^{3D}e^{-\beta(6s(z)+m_n/n)}$.

For the denominator take a conjugation-symmetric event $A$ that all six lie in a sufficiently small fixed ball about $I$. By (1) with $u=1/2$, $\mu(A)\ge1/2$ eventually. Multiplying the chosen link by $z$ maps $A$ into $f=1$, whereas $f=0$ on $A$. The images under $z$ and $z^{-1}$ have equal mass by complex conjugation. The arithmetic mean of the shifted Boltzmann weights is at least $e^{-6\beta s(z)}$ times the original, since
\[
 [s(zU)+s(z^{-1}U)]/2-s(U)=s(z)\operatorname{ReTr}(U)/n\le s(z).
\]
Haar invariance and independent copies give $\operatorname{Var} f\ge e^{-6\beta s(z)}/4$. Smooth approximation in the product Sobolev norm followed by gauge averaging preserves the test limit at each finite volume and coupling. Thus
\[
 \alpha_{\rm inv}\le\lambda_{\rm inv}
 \le C_n\beta^{3D+2}\exp(-\beta m_n/n).                                \tag{3}
\]
Only finitely many links enter the test, independently of volume.

**Including the cube cost.** For periods at least three the stronger exponential rate in that paper's (14) follows too. Here are the details to check the additional input. Put $\delta=r-a_*$, and for $0\le g\le\delta$ write
\[
 d_+(g)= n\cos a_*-\cos(a_*+g)-(n-1)\cos(a_*-g/(n-1)),
 \quad
 J_n=\min_{0\le g\le\delta}\{d_+(g)+4(1-\cos((\delta-g)/4))\}.
\]
The tangent calculation makes $d_+$ increasing from zero to $m_n$, so $J_n>0$. Write $\gamma(U)$ for the maximum absolute principal eigenangle. It is subadditive on products by taking the maximum real-sphere angle between a unit vector and its image (diagonalize to see equality).

For $U\in\overline B$ the excess $n(s(U)-s(z))$ is at least $d_+(\min(\gamma(z^{-1}U),\delta))$. To check this, set $g$ equal to that minimum. Some angle differs from $a_*$ by at least $g$, even allowing for wrapping. For positive deviation apply the maximum-angle estimate above. For $x\le a_*-g$ fix that angle and maximize the cosines of the others. At a boundary the total deficit is at least $m_n$. At an interior maximum their sines are equal and positive since their sum of angles is $2\pi-x>0$. Any unequal angles would be supplementary. Two angles above $\pi/2$ give a positive second variation moving them oppositely. With only one large angle, move it by $h$ and all the others by $-h/(n-2)$, again a positive second variation. Thus the others are equal. The resulting cosine sum $\cos x+(n-1)\cos((2\pi-x)/(n-1))$ increases up to $a_*$ on $[-r,a_*]$ by differentiation. At $x=a_*-g$ its deficit exceeds $d_+(g)$ by $2\sin a_*[(n-1)\sin(g/(n-1))-\sin g]\ge0$.

An exiting face within $1/\beta$ of $\partial B$ has $\gamma(z^{-1}U)\ge\delta-O_n(1/\beta)$ by the triangle inequality and comparison with the group distance. There are four cubes on this face. Aside from that face their faces are mutually disjoint, with one other star face and four nonstar faces per cube. The based product around a cube is identity after parallel transport and consistent orientation (cancel the edges as in the paper's §4.3 (21)). The two star faces traverse the chosen edge oppositely, so their central factors cancel. Thus in each cube the partner angle $\gamma(z^{-1}U_{\rm partner})$ plus the four nonstar angles $\gamma(U_j)$ sum to at least $\delta-O_n(1/\beta)$. The four nonstar prices in units of $1/n$ pay at least $4(1-\cos((\delta-g)/4))-O_n(1/\beta)$ with $g$ the truncated partner angle. Indeed reduce the four angles to the required nonnegative sum at most $\pi$, then average in pairs twice using $\cos x+\cos y\le2\cos((x+y)/2)$ for $x+y\le\pi$.

Consequently the six star and sixteen extra faces pay in total at least $6s(z)+(m_n+4J_n)/n-O_n(1/\beta)$. Use (1) separately for each possible exiting face and the same variance bound to obtain
\[
 \lambda_{\rm inv}\le C_n\beta^{11D+2}\exp[-\beta(m_n+4J_n)/n].           \tag{3a}
\]

On the [matched one-loop convention](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/LatticeFields.lean#L11-L19), the adjoint Casimir for $-\operatorname{ReTr}/n$ is $2n^2$ by the Killing form. Consequently $\beta_{NpN}/\log D_N\to 11n^2/(12\pi^2)$ uniformly in $p$, and (3a) gives $D_N^{-11n(m_n+4J_n)/(12\pi^2)+o(1)}$.

For clarity this exponent in magnitude exceeds two already for every $n\ge10$. Here are loose analytic bounds with decimals denoting rationals. We have $m_n\ge m_{10}>0.699$ (differentiate in $n$ using that $\cos x+x\sin x$ increases up to $\pi/2$), and $\delta\ge27\pi/40>2.12$. For $0\le g\le h=1.3$,
\[
 d_+(g)/g^2\ge
 \cos a_*\left(\tfrac12-\tfrac{h^2}{24}+
 \tfrac1{n-1}(\tfrac12-\tfrac{h^2}{24(n-1)^2})\right)-\sin a_*\,h/6
 >0.26
\]
by the sine and cosine Taylor bounds, with the continuous value at zero. For $n=10,11$ use $\cos a_*>0.809$, $\sin a_*<0.588$ and $9\le n-1\le10$. For $n\ge12$ drop the positive last term in parentheses and use $a_*\le\pi/6$. For $g\ge h$ use monotonicity. Since $4(1-\cos(x/4))\ge(1/8-\pi^2/1536)x^2>0.118x^2$ for $0<x\le\pi$, minimizing the two quadratic terms gives
$J_n\ge\min(0.26h^2,0.26\cdot0.118\cdot2.12^2/0.378)>0.364$.
Thus $11n(m_n+4J_n)>110(0.699+4\cdot0.364)=237.05>24\pi^2$. This excludes even a lower bound $c_nD_N^{-2}$ for those gradient tests. A link resampling jump can cross the barrier. Equation (3a) leaves the heat-bath rate, the smoothed fixed-$k$ law and the physical gap undecided.

## 5. All ranks in a different regime

[December residual-derivative paper, Theorem 5.2](https://airr.science/papers/ARR-2026-1M72VBGYEF9TX8KW/versions/v2/) leaves a Polyakov-loop variance in its $SU(n)$ ceiling. The following finite family avoids assuming that variance. For every $n\ge2$, $L\ge3$, $\beta\ge C_n L^3$, I get
\[
 \lambda_{\rm inv}(L^4,\beta)\le C_n/L^2,\qquad
 a\Delta_{\rm transfer}(L^3,\beta)\le C_n L/\beta .                    \tag{4}
\]
The second bound is for all gauge-invariant slice states together, allowing winding sectors.

At a base $x$, let $A_x,B_x$ be full spatial windings in directions 1 and 2. By [strip estimate (2)](wilson-strip-moments.md), moving the base by one link and conjugating back costs at most $C_n\sqrt{L/\beta}$ in $L^2$ chord for either holonomy. This is exactly a $1\times L$ strip, or zero along the winding itself. The estimate is uniform in the fourth period $q\ge2$. Moving $A$ around the entire second period gives $\|A_x B_x-B_x A_x\|_{L^2}\le C_n L\sqrt{L/\beta}$ by telescoping.

Use normalized complex traces of $A^j$ for $1\le j<n$ and $A^{-j}B$ for $0\le j<n$. Each is centered by the center symmetry on a transverse seam. For a commuting pair the sum of their absolute squares has a strictly positive minimum. Otherwise $I,A,\ldots,A^{n-1},B$ would be $n+1$ mutually orthogonal diagonal vectors in $\mathbb C^n$ in a common eigenbasis. By compactness the bound persists for sufficiently small commutator. Markov's inequality therefore gives a uniform positive lower bound on the expected sum when $C_n$ in the hypothesis is large enough.

For $q=L$ average each trace over all $L^4$ bases. Each average differs in $L^2$ from its value at one base by at most $C_n L\sqrt{L/\beta}$, again by telescoping. Increase the threshold constant once more. Some real or imaginary component still has variance at least $c_n>0$. Each link occurs with multiplicity $O_n(L)$ across the average and one occurrence costs a bounded derivative. Thus its total gradient square is $O_n(L^4(L/L^4)^2)=O_n(L^{-2})$.

For the transfer assertion keep the unaveraged slice tests and send the auxiliary $q\to\infty$ at fixed $L,\beta$. The strictly positive compact kernel with spatial half weights has a simple principal eigenvector $\Omega$. Normalized powers converge to its projection in trace norm by the Hilbert–Schmidt bound. The preceding one-base variance sum and one-step strip estimates pass to the vacuum with bounded insertions. For a real component $H$ of positive variance, $H\Omega\perp\Omega$, and
\[
 1-\frac{\langle H\Omega,(T/\lambda_0)H\Omega\rangle}{\|H\Omega\|^2}
 =\frac{\mathbb E_{\rm vac}|H_1-H_0|^2}{2\mathbb E_{\rm vac}H_0^2}
 \le C_n L/\beta .
\]
Apply the variational principle and $-\log(1-x)\le2x$ for $x\le1/2$. This proves (4) in lattice units. The auxiliary period limit does not change the project witnesses.

Thus the literal joint uniformity of .0041v2 Theorem 1.1 fails at every rank. Its Theorem 2.1 imposes additional divisibility that may exclude the small boxes in (4), while (3) has no such restriction. Equation (4) is outside the matched scaling, and its winding probes do not imply a light particle in the local continuum algebra. Neither (3) nor (4) rules out the weaker fixed-$\beta$ conclusion sought by .0089.

## 6. What can be used at fixed depth

For a compact connected simple group choose a positive Haar LSI rate $\rho_G$ by Ricci curvature and tensorization. For example $\operatorname{Ric}=-\mathrm{Killing}/4$ gives $n/4$ in the $-2\operatorname{tr}$ metric for $SU(n)$. On any $h$ links the oscillation of the conditional Wilson action is at most $12\beta h$ by incidence and $0\le s\le2$. Holley–Stroock yields $\alpha\ge\rho_G e^{-12\beta h}$ for every exterior. This is the valid local seed of .0089. By [coarse shield (2)](../proofs/coarse-shield.md#2-what-is-used-from-the-construction), the actual retained law instead gives
\[
           \alpha_{\text{conditional block}}\ge\rho_G e^{-CX_k h},
           \qquad X_k=\bar\beta+b_G\log D_k .                          \tag{5}
\]
The bound on relative densities survives integrating any subset of the exterior, so the same holds for the corresponding marginal. For fixed $h,k$ it is uniform in the parent cutoff and period. Taking $h$ extensive loses the estimate.

A precise reopening condition is approximate tensorization
\[
 \operatorname{Ent}_\mu(f^2)
 \le A_k\sum_e\mu\big[\operatorname{Ent}_{\mu(\,\cdot\,|V_{\ne e})}(f^2)\big]
\]
for gauge-invariant $f$ with $A_k$ uniform on the matched tails. Equation (5) then gives $\alpha_{\rm inv}\ge\rho_G e^{-CX_k}/A_k$. The shield conditions on the entire separator. Even a finite-range critical system or a symmetric ordered mixture can have zero conditional information across a separator and long-range unconditional correlations. Cesi's stronger hypotheses do not follow. Nor does a positive bound given a hidden input imply a bound after mixing over it. For a blocking kernel $K$ one still owes control of $\operatorname{Ent}_{\nu}(K f^2)$ in addition to $\nu\operatorname{Ent}_{K}(f^2)$, including the dependence of $\sqrt{K f^2}$ on the parent and the random tags. A newly initialized Wilson action at $X_k$ is a different law.

For perspective, [Shen, Zhu and Zhu, Assumption 1.1, Theorem 1.4 and §4](https://arxiv.org/pdf/2204.12737) give a published stochastic functional-inequality and clustering baseline in four-dimensional $SU(n)$ at $|\beta|/n^2<1/48$ here. The author's subsequent [all-rank](https://airr.science/papers/ARR-2026-7AMMR2RJT19NSB7N/versions/v1/) and [Hessian](https://airr.science/papers/ARR-2026-2PP2F51Q8488RAMM/versions/v1/) papers concern finite strong-coupling ranges. [Piazza and Shen](https://arxiv.org/abs/2610.35286) treat periodic two-dimensional theory at fixed coupling. None supplies a four-dimensional weak-coupling bound on the matched pushes. **Disposition** — retain (5), challenge (1)–(4) independently, and keep the fixed-depth global rate open.
