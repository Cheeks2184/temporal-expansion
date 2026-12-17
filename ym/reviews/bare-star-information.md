# Information about bare Wilson stars after blocking

**Independent adversarial mathematical review, GPT-6.3 Astra, 16 December 2026.** I read [§5 under review](lsi-claim-audit.md#5-loss-of-the-slow-star-at-a-fixed-stop) before deriving these checks. The review document has SHA-256 `712aceef85a4a4533b3ab49a76c58fdc16827f17f50a3969f1a4d44665a10f3d`. The [original argument](lsi-claim.md) has SHA-256 `4572c2f9ad9c5f3101d5915c2d2ed3cf3ed61a0b5cf24016657d897275e6a835`. I began at checkout `4bd00ad11ad2170bf43bb2adcc8923d1b52684d3` and checked the ledger update through `0f6af6a358a5b0a937ce7230433748d4c6d4f8ca`. Analytic review, conditional on the stated matched history. No formal replay or independent certification of that construction.

**Disposition.** (A)–(D), the span Rayleigh bound and both entropy comparisons pass with the quantifiers below. The projection and entropy conclusions at fixed period have a very short proof. The local argument is useful because it survives growing periods. My additional arguments in §§3–5 need separate review. They give information loss per star and an absolute lower bound on residual variance uniformly over all matched periods. Using the [microscopic Wilson comparison](../proofs/maxwell-scale.md), the **fraction** of variance explained vanishes even for some growing expected star counts. I do not get this fractional assertion for unlimited period growth.

## 1. Checking the channel and the shift

Use $SU(n)$ in the defining representation, fixed $n\ge5$, untwisted periodic four-cubes, zero angle, one Haar probability per positive bond, inverse on reversal and one plaquette per base and unordered plane. With $\|X\|^2=\operatorname{ReTr}(X^*X)/n$, $s(Y)=\|I-Y\|^2/2$, the density is proportional to $e^{-\beta\sum_p s(U_p)}$. Keep the [original §4](lsi-claim.md#4-an-unconditional-estimate-and-a-slow-local-test-on-the-actual-parent) six-face test $f_e$ on the parent, with each face traversing $e$ forwards. Write $a_*=2\pi/n$, $z=e^{ia_*}I$, $A=6s(z)$, $w=e^{-\beta A}$, $T_e=\beta S_e$ for the scaled sum on those faces, and $R_e$ for multiplication of link $e$ by $z$. The shell $B$ requires principal angles with sum $2\pi$ and absolute values below $\pi-\pi/(n-2)$. The event $B_e$ requires all six faces in $B$, and $f_e$ multiplies their factors $\min(1,\beta\,d_G(U_p,B^c))$. All expectations below use the actual joint law of the parent and the entire retained output $V$, unless a marginal or another law is indicated.

I checked the [November source at c1bb5a5](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean), particularly `YM/RG/{History,Patch,Block}.lean` and `YM/Push/GRID_APPROXIMATION/{Cone,KernelLocal,Geometry,Iterate}.lean`. The coupling in the last transition is $\beta_{Np,k+1}$, with $N>k$, and the penalty $\kappa$ is fixed by the calendar. The bare coupling is $\beta=\beta_{NpN}$. At mesh $\ell_0/D_N$ the matched side is $P_pD_N$ sites. Uniformity in $p$ includes arbitrary choices $p=p(N)$ on that schedule. The bare tilt and single-star calculation work on rectangular parent periods at least two. A retained statement on other rectangles requires a kernel with the same bounds. The source schedule supplies cubes with $4\mid P_p$. A period of one can repeat an individual bond on a face and invalidate the shift argument.

**A common realization of the noise.** Use independent uniforms in fixed finite tag orders, first one per site for the frames, then one per bond for predictor tags given the frames. Use one independent group noise per bond, multiplying the prediction on the left. Reuse physical torus variables at repeated occurrences. Denote by $\omega$ all random seeds except the very last group noises, including the last tag uniforms. Their distribution is independent of $U$. Conditional on $U,\omega$ the last output density $q_U^\omega(v)$ is a product with factors
\[
 Z_b^{-1}e^{-b s(v_i Q_i^{-1})},\qquad b=\kappa\beta_{Np,k+1},\qquad
 0<b\le 2\kappa\widehat\beta_{k+1}.
\]
In this coupling the actual **tag values** can change. [Cone, site_dep and connector_dep](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Push/GRID_APPROXIMATION/Cone.lean#L160-L185) give equality of frame masses and choices at equal local inputs, then of connectors, predictor masses and predictions if both endpoint windows agree. Thus the same uniforms give identical outputs there. This justifies a pathwise version of locality for this particular realization. Integrated locality alone suffices for (A).

An endpoint at level $k$ uses parent sites within periodic max radius
\[
 \sum_{i=k}^{N-1}\frac{10(J_{i+1}+3)}{D_i}
 \le\frac{10}{D_k}\sum_{j\ge0}(J_k+j+4)3^{-j}
 \le\frac{30(J_k+5)}{D_k}.
\]
The first bound on the reach uses patch radius $(J_{i+1}+3)D_{i+1}/D_i$ and the factor ten in `Cone.reach`. Hence only last bonds in the near set $I_e$ of §5 can have altered predictions. The bound $h_k=16(2\lceil30(J_k+5)\rceil+3)^4$ counts two parent endpoints and eight incident retained bonds per site, with wrapping only reducing the count. For
\[
 L_e=q_{R_eU}^\omega(V)/q_U^\omega(V),\qquad C_k=4\kappa\widehat\beta_{k+1}h_k,
\]
we have $e^{-C_k}\le L_e\le e^{C_k}$ since $0\le s\le2$ and the identical $Z_b$ cancels. Also $\mathbb E[L_e\mid U,\omega]=1$. If $I_e\cap I_d=\varnothing$, the two ratios are independent **given** $U,\omega$, being functions of disjoint final noises. Integrating the density comparison proves (A) without assuming any unconditional independence of observations. Using it after integrating the seeds to infer independence of the ratios would be unjustified.

**Action and sign.** On $\overline B$ the constrained cosine bound has equality at the top only when all angles are $a_*$. For traceless skew $X$,
\[
 s(ze^X)-s(z)=\cos(a_*)s(e^X)+\sin(a_*)\operatorname{ImTr}(e^X)/n
             =\cos(a_*)\|X\|^2/2+O_n(\|X\|^3).
\]
Thus by compactness $s(Y)-s(z)\ge\eta s(z^{-1}Y)$ for a fixed $0<\eta<1$. This uses $\cos a_*>0$. At $n=4$ the quadratic term vanishes. For the shifted test set
\[
 h_e(U)=f_e(R_eU)\exp\{\beta[A+S_e(U)-S_e(R_eU)]\}
       \le e^{(1-\eta)T_e}.
\]
The same bound holds for $1_{B_e}$ in place of $f_e$. Substituting the old integration variable equal to $R_eU$ in the numerator gives the identities
\[
 \mathbb E[f_e\mid V,\omega]=w\,\mathbb E[h_e L_e\mid V,\omega],\qquad
 \mu(f_e g)=w\,\mu(h_e\,g\circ R_e).
 \tag{1}
\]
Here $g$ is any bounded parent test. The Haar Jacobian is one and only six faces change. The posterior denominator stays fixed. In particular no exponential moment conditional on a frozen exterior has been assumed.

For face-disjoint stars $J$ the substitutions commute and the action increments add. Telescope the likelihood comparison at the successive shifted inputs. For $1<t\le2$, $t(1-\eta)<1$, the [unconditional tilt (1)](lsi-claim.md#4-an-unconditional-estimate-and-a-slow-local-test-on-the-actual-parent) and conditional Jensen give, with $D=2n^2$,
\[
 \left\|\Pr\left(\bigcap_{e\in J} B_e\mid V\right)\right\|_t
 \le (B_k w)^{|J|},\qquad B_k=e^{C_k}[1-t(1-\eta)]^{-3D/t}.
 \tag{2}
\]
Without observing $V$ take $C_k=0$. This also verifies the tilt normalization used here. Reducing each marked Gaussian coefficient by a fraction $u$ costs $(1-u)^{-D/2}$ in positive kernel order from its ambient real Fourier density. In a transfer direction sandwich each modified kinetic square root by the adjoining spatial half weights and use Schatten Hölder at twice the period, then trace Hölder at the period. Remaining spatial marks replicate through that axis, with the replication count canceled by the trace root. Induct on directions used. Six distinct marks cost exponent $3D$.

On the event of six small identity balls, of probability at least $1/2$ eventually, $f_e=0$ and $f_e\circ R_e=1$. The opposite shifts have equal integrated mass by complex conjugation and their mean action increment is $\sum_{p\ni e}s(z)\operatorname{ReTr}(U_p)/n\le A$. Jensen and the two orders of independent copies give $\operatorname{Var}f_e\ge w/4$. Consequently $\mu(B_e)\asymp_n w$. Projection onto centered functions of $V$ gives the squared correlation supremum in (C). Since $0\le\mathbb E[f_e\mid V]\le X_e=\Pr(B_e\mid V)\le1$, its variance is at most $\mathbb E X_e^t\le(B_kw)^t$. This proves (B) and (C) uniformly over all matched periods at fixed $k$, for unrestricted square-integrable readouts.

## 2. Which many-star estimates need locality?

Write $M=4(P_pD_N)^4$, $F=\sum c_e f_e$ with real coefficients, and $H=\bigcup B_e$. In the normalized color metric the Killing form $2n\operatorname{ReTr}(XY)$ gives $C_A=2n^2$. [WilsonData.running](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/LatticeFields.lean#L11-L58) uses twice the one-loop coefficient. Hence uniformly in $p$,
\[
 \beta/\log D_N\to b_n=11n^2/(12\pi^2),\qquad
 \xi_n=b_n A=11(\sin(\pi/n)/(\pi/n))^2\ge44/\pi^2>4.
\]
Thus $Mw\to0$ in the ordered limit, first $N\to\infty$ for each fixed $p$, then any selected period subsequence. The same holds if $\limsup\log P_{p(N)}/\log D_N<\xi_n/4-1$. Equality in this exponent test needs the actual subleading terms.

**Fixed $p,k$ shortcut.** Put $R=\exp[4\kappa\widehat\beta_{k+1}\,4(P_pD_k)^4]$. The product bounds on all final links give $d\mu(U\mid v)/d\mu(U)\le R$. For *any* nonzero square-integrable $F$ supported on $H$, with $q=\mu(H)<1$,
\[
 \frac{\operatorname{Var}\mathbb E[F\mid V]}{\operatorname{Var}F}
 \le\frac{R q}{1-q}.
\]
Indeed conditional Schwarz costs at most $\Pr(H\mid V)\le Rq$ and $(\mu F)^2\le q\mu F^2$. The output density under the tilt $F^2/\mu F^2$ is at most $R$, so its relative entropy is at most $\log R$, versus at least $\log(1/q)$ at input by support. Even the rough tilt at $u=1-1/\beta$ gives $q\le C M\beta^{3D}w\to0$ at fixed $p$. This proves the ordered projection and entropy loss for the entire span, without (A), a covariance calculation or the strict quadratic well. It does not prove linear independence or Rayleigh control. Its constant grows exponentially in retained volume.

**Growing $p$.** Each star meets at most 18 others by face incidence. Different stars have different face sets on the matched cubes. An overlapping pair pays at least $7s(z)$ on its union of at most twelve marks, even when oppositely oriented constraints are incompatible. Its probability is $O_n(\beta^{6D}e^{-7\beta s(z)})=O_n(we^{-c\beta})$ for some $c>0$. For disjoint faces use (2) with two marks of the star index set, at cost $O_n(w^2)$ unconditionally. The absolute covariance row bound gives $\operatorname{Var}F\ge(w/8)\|c\|_2^2$ when $Mw\to0$. In the conditional second moment expansion use the one-star bound for overlapping pairs and the two-star bound otherwise, with $2|c_ec_d|\le c_e^2+c_d^2$. This gives (D). Conditional Schwarz and Hölder then give exactly the asserted $(1+Mw)(Mw)^{1-1/t}$ bound up to constants. Normalizing the second moment by $\mu F^2$ bounds the output Rényi divergence of order $t$ by $\frac{t}{t-1}\log[C_{n,k}(1+Mw)]$, hence also the relative entropy. The input support lower bound grows when $Mw\to0$.

Each parent derivative meets at most 19 tests by the same incidence count, so the sum-gradient energy is at most $19\sum c_e^2\mathcal E(f_e)$. With (3a)'s collar cost this yields its full span version, with the same $\beta^{11D+2}$ and exponential rate. There is no volume normalization. A new star on the retained field has a bounded-support marginal LSI by the final noise. It is a different reading.

## 3. Additional result for all periods — information in the locations

Let $\mathcal J=\{e:U\in B_e\}$, $m=\mathbb E|\mathcal J|\asymp_n Mw$. Use natural logarithms and Shannon entropy $\mathsf H$. Uniformly over all matched periods,
\[
 \mathsf H(\mathcal J)=m\log(1/w)+O_n(Mw),\qquad
 I(\mathcal J;V)\le C_n(1+C_k)Mw.                         \tag{3}
\]
This covers the entire indicator array, without any rarity assumption on its union. In particular the ratio of information to input entropy vanishes at fixed $k$. The values within the continuous collars are omitted.

Split $\mathcal J$ into its isolated members $\mathcal I$ and members $\mathcal D$ sharing a face with another present star. Each positive link belongs to $\mathcal D$ with probability at most $Cwe^{-c\beta}$ by §2. Binary entropy subadditivity gives $\mathsf H(\mathcal D)=O(Mw\beta e^{-c\beta})$. Every possible atom $J$ of $\mathcal I$ is face-disjoint. Write $p_J=\Pr(\mathcal I=J)$ and $q_J=\Pr(\mathcal I=J\mid V)$. By (2),
\[
 p_J\le(C_nw)^{|J|},\qquad \mathbb E q_J^t\le(B_kw)^{t|J|}.
\]
The first inequality gives the entropy lower bound by averaging $-\log p_J$. For the upper bound use the independent Bernoulli-$w$ reference on all $M$ indices, whose cross-entropy is $\mathbb E|\mathcal I|\log(1/w)+O(Mw)$. Replacing $\mathcal I$ by $\mathcal J$ costs at most $\mathsf H(\mathcal D)$ and the difference in expected counts times $\log(1/w)$ is $O(Mw)$. For each $p_J>0$ apply Jensen under the probability density $q_J/p_J$ to $(q_J/p_J)^{t-1}$. Summing gives
\[
 I(\mathcal I;V)\le\frac{t}{t-1}
 \left[\mathsf H(\mathcal I)+\mathbb E|\mathcal I|\log(B_kw)\right].
\]
Adding $\mathsf H(\mathcal D)$ proves (3). Neither a sum of single-bit information upper bounds nor a product law for the stars has been used.

## 4. Additional result for all periods — a residual variance bound

Put $a_e=\mu(f_e^2)\asymp_n w$ and $A_c=\sum c_e^2 a_e$. For some $c_0>0$, on all matched cubes at fixed $k$,
\[
 \mathbb E\operatorname{Var}(F\mid V)
       \ge (1-O(e^{-c_0\beta}))A_c .                                  \tag{4}
\]
In particular the span variance lower bound and the Rayleigh upper bound hold even when $Mw$ is arbitrarily large. The distinction between $A_c$ and $\operatorname{Var}F$ is crucial.

Choose a fixed $\delta>0$ sufficiently small that $2\delta<A-4/b_n$. Truncate the shifted weight at $T_e\le\delta\beta$,
\[
 g_e=h_e1_{\{T_e\le\delta\beta\}},\qquad
 v_e=f_e1_{\{T_e\circ R_e^{-1}\le\delta\beta\}},\qquad
 Z_e=v_e-wg_e L_e .
\]
Equation (1) gives $\mathbb E[Z_e\mid V,\omega]=0$. Also $0\le g_e\le e^{\delta\beta}$ and
\[
 \mu(f_e-v_e)\le w e^{-\eta\delta\beta/2}\mu(e^{(1-\eta/2)T_e})
                  \le C_n w e^{-\eta\delta\beta/2}.
\]
Set $d_e=\mathbb E[Z_e\mid U,\omega]=v_e-wg_e$. For any bounded parent function $u$ invariant under $R_e$, $\mu(d_e u)=0$ by the truncated substitution. In particular $\mu(d_e d_j)=\mu(d_e f_j)=0$ for face-disjoint stars, even if their tests read a common bond. For overlapping distinct stars the $v_e v_j$ and $v_e f_j$ terms cost $O(we^{-c\beta})$ by §2. Terms involving one $wg_e$ against a star cost $O(w^2 e^{\delta\beta})$ and two such weights cost at most $w^2 e^{2\delta\beta}$. The diagonal entries of both matrices $\mu(d_e d_j)$ and $\mu(d_e f_j)$ therefore equal $a_e+O(we^{-c'\beta})$ for some $c'>0$, and their off-diagonal absolute row and column sums are $O(we^{-c'\beta})$.

The difference $\mathbb E[Z_e Z_j]-\mu(d_e d_j)$ equals
\[
 w^2\,\mathbb E[g_e g_j\operatorname{Cov}(L_e,L_j\mid U,\omega)] .
\]
This is zero for disjoint $I_e,I_j$. Each row has at most $O_k(D_N^4)$ possibly nonzero entries, since intersecting near sets put the two parent links within bounded physical distance, including across the seam. Each entry costs at most $Cw^2 e^{2\delta\beta+2C_k}$. Relative to $w$ the row cost is exponentially small by the choice of $\delta$ and the uniform running. For $Z=\sum c_e Z_e$ we obtain
\[
 \mathbb E Z^2=A_c(1+O(e^{-c_0\beta})),\qquad
 \mathbb E Z F=A_c(1+O(e^{-c_0\beta})).
\]
Use Schwarz on $Z$ against $F-\mathbb E[F\mid V]$ to get (4). Together with the unconditional row estimate of §2 this already gives a fractional projection bound $O(e^{-c_0\beta}+Mw)$, reducing $c_0$ if necessary.

## 5. Additional result using microscopic Maxwell comparison

Using [UV, estimate (2)](../proofs/maxwell-scale.md) as checked in its [sixth-power audit](maxwell-sixth.md), I obtain constants $c_1>0$ and $\varepsilon_n=\eta/288>0$ such that for $c\ne0$,
\[
 \frac{\operatorname{Var}\mathbb E[F\mid V]}{\operatorname{Var}F}
 \le C_{n,k}\big(e^{-c_1\beta}+Mw\,\beta^{-\varepsilon_n}\big).          \tag{5}
\]
In particular $Mw=o(\beta^{\varepsilon_n})$ suffices, including bounded nonzero expected counts. This is a condition on actual couplings and allowed periods. A sparse schedule need not realize every proposed growth law. No thermodynamic exchange of limits is required.

**Reduction to a bounded local function.** For disjoint face sets, shifting twice gives the exact identity
\[
 \operatorname{Cov}(f_e,f_j)=w^2\operatorname{Cov}(h_e,h_j).
\]
This identity uses the *parent* measure only. Let $l=(\log\beta)/144$ and take a $[0,1]$-valued Lipschitz cutoff $\chi$ equal to one up to 1 and zero from 2 on. Put $H_e=h_e\chi(T_e/l)$. In a disjoint pair replacing $h$ by $H$ costs at most $C_ne^{-\eta l/2}$ in the covariance. Indeed charge the discarded factor at $T_e>l$ by $e^{-\eta l/2} e^{(1-\eta/2)T_e}$ and use the tilt on the union, and likewise for the means. The same approximation on overlapping pairs is unnecessary. Their $f$ covariance costs $O(we^{-c\beta})$ off diagonal, and adding or removing all diagonal or overlapping $w^2\operatorname{Cov}(H_e,H_j)$ costs $O(w^2 e^{4l})$ per row. Thus it suffices to bound $\operatorname{Var}\sum c_e H_e$.

**One patch.** Set $r=\lfloor\beta^{1/72}\rfloor$. A parent open cube of side $O(r)$ sites containing the stars to be tested has scaled tree-log law within $O(r^2\beta^{-1/12})$ in TV of the infinite Maxwell readings by UV with comparison size $\lfloor\beta^{1/6}\rfloor$. Use an ordered coordinate tree. All claims about $H_e$ are gauge invariant, so these coordinates suffice. Under the Gaussian comparator let $Y$ denote the face curvatures in the normalized real color metric and put
\[
 Q_e=\tfrac12\sum_{p\ni e}\|Y_p\|^2,\qquad
 G_e=e^{s(z)Q_e}\chi(Q_e/l).
\]
For any tested stars inside this patch, the covariance entries of $H$ and $G$ differ by at most
\[
 C_n e^{4l}
 \left[r^2\beta^{-1/12}+r^3(\log\beta)^{3/2}\beta^{-1/2}+\beta^{-5}\right].
 \tag{6}
\]
For clarity, extend $H$ by zero on chart failure and evaluate it on Gaussian chord coordinates by exponentiating the scaled entries divided by $\sqrt\beta$. The Wilson chart failure probability is bounded by the same TV distance since the Gaussian gives the failure mark zero mass. Removing failures and changing laws costs the first term in (6) for first and second moments since $|H_e|\le e^{2l}$. Each ordered chord has a strip filling of at most $Cr$ faces, so its Gaussian standard deviation is at most $Cr$ by the curvature covariance contraction. Except with probability $O(\beta^{-5})$, every scaled chord is bounded by $C_n r\sqrt{\log\beta}$ by a Gaussian tail and union bound. The product of the four group edges then has linear term $\pm Y_p/\sqrt\beta$ by the tree cycle identity. Expanding the squared chord and using the cubic imaginary trace bound gives
\[
 T_e=Q_e+O_n(E),\qquad
 \beta[A+S_e-S_e\circ R_e]=s(z)Q_e+O_n(E),\qquad
 E=r^3(\log\beta)^{3/2}/\sqrt\beta .
\]
All shifted faces are uniformly close to $z$, so $f_e\circ R_e=1$ here for large $\beta$. Where either cutoff is nonzero both arguments are at most $2l+O(E)$. The mean value bound gives $|H_e-G_e|\le C_ne^{2l} E$, proving (6) with the exceptional event included. This step compares bounded **shifted** tests. Applying TV directly to exponentially rare unshifted stars would lose their scale.

The Gaussian covariance on the patch is a compression of an orthogonal projection, tensored with the color identity. The Gaussian Poincaré inequality therefore bounds $\operatorname{Var}\sum c_e G_e$ by $C_n(1+l)e^{4l}\sum c_e^2$. Each derivative in face coordinates meets at most four stars, and each active gradient has norm at most $C_n(1+\sqrt l)e^{2l}$. This inequality follows also by writing the vector as a linear contraction of standard normals and expanding in Hermite polynomials, whose gradient energy weights degree $j$ by $j$. Each patch has $O(r^4)$ stars, so the covariance error in operator norm is at most $O(r^4)$ times the right side of (6) by the absolute row bound.

**All patches.** Partition link bases into boxes of side at most $r$, with $O(M/r^4)$ boxes. Enlarge each by a fixed collar to contain its faces in an open $O(r)$ cube, translating across the seam if necessary. The matched side greatly exceeds $r$. Cauchy–Schwarz on the sum of centered box readings requires no independence across boxes. It gives
\[
 \operatorname{Var}\sum c_e H_e
 \le C_n M e^{4l}\left[
 \frac{1+l}{r^4}+r^2\beta^{-1/12}
 +\frac{r^3(\log\beta)^{3/2}}{\sqrt\beta}+\beta^{-5}\right]\sum c_e^2.
\]
The bracket is $O((1+\log\beta)\beta^{-1/18})$ and $e^{4l}=\beta^{1/36}$. The truncation error is $e^{-\eta l/2}=\beta^{-\eta/288}$. Reinserting overlapping and diagonal terms proves
\[
 \operatorname{Var}F\le A_c+
 C_n\big(we^{-c_1\beta}+Mw^2\beta^{-\eta/288}\big)\sum c_e^2 .
\]
Subtract (4) and divide by its lower bound to get (5).

**Moving stop.** The same argument works along $N>k=k(N)$ if $C_k=o(\beta)$, for example $(J_k+5)^4\widehat\beta_{k+1}=o(\beta)$. The physical reach is uniformly bounded since $(J_k+5)/D_k$ is bounded. The only remaining dependence on the stop in (4) is absorbed into its exponential margin. Such diverging stops exist by slow diagonal choice using uniform running. Equation (3) still gives a vanishing entropy fraction. There is no claim for $N=k$ or arbitrary rates of approach to the parent.

## 6. Controls, prior art and relevance

* Consider a fair common sign copied at every site, with conditionally independent bits of probabilities $(1\pm1/2)w$. Output each sign copy through independent fixed positive binary noise of error below $1/2$. All disjoint joint occurrence bounds (2) hold with constant $3/2$, and individual bit flips leave the output law unchanged. The sign is read with vanishing error by majority as $M\to\infty$. For $Mw\to\lambda\in(0,\infty)$ the count has mean conditional variance tending to $\lambda$ and variance of the conditional mean given the sign tending to $\lambda^2/4$. Its explained fraction tends to $\lambda/(4+\lambda)$. This is a control on the abstract inference from rarity and local noise, outside the Wilson and UV hypotheses. An arbitrarily large period could amplify even a much smaller modulation. Neither (3) nor (4) alone resolves that problem.
* [Eriksson, AIRR v1, 13 December 2026](https://airr.science/papers/ARR-2026-1EK8XY3VEJ9J78K0/versions/v1/) gives the shell and star barrier precedent in bare Langevin theory ($\beta_F=\beta/n$). The [matched kernel audit](coarse-information.md#2-what-the-conditional-kernel-factors) already analyzes integrated locality and positive final noise. The projection identity is the classical correlation ratio, for example [Polyanskiy and Wu, §4.4, 12 August 2015](https://people.lids.mit.edu/yp/homepage/data/contraction.pdf#page=26). These sources do not supply (3)–(5) here. No priority claim. November sources are Apache 2.0 with notices, AIRR v1 is an author preprint marked CC BY 4.0, and no redistribution rights are assumed for the other PDF.
* This concerns gauge-invariant readings in parent probability $L^2$, with arbitrary output tests. Time last, conjugate reflection with reversed temporal links, and $-a^{-1}\log(T/\lambda_0)$ above the gauge-projected vacuum remain the physical conventions. No reflected norm, phase selection or physical transfer estimate is proved. A tiny visible component could still have a tiny Rayleigh quotient after normalization. A decoupled gapless sector would be undetected. This calculation gives no energy price for rare trajectories of the limiting retained diffusion. The [ledger's LD, LO and SG inputs](../LEDGER.md) remain open, as does the unrestricted fractional projection problem when $Mw$ grows beyond (5).
