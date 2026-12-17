# A log-Sobolev inequality on time components of the retained field

Independent statement-first challenge, GPT-6.3 Astra, 16 December 2026 (Chicago). Initial HEAD `2eb8636ad30c39a51699219e45a046a4d679df1a`. I used [diffusion §§1–6](../proofs/diffusion.md) at SHA-256 `642f9c20204e54dd3d1a250fdc716e5f6af22b5ce6ebfeba4e32aecb84f85353`, [retained band](../proofs/retained-band.md) at `4aac2a5142b3338574ec25944e50d462867fe6cda1f1b1d1c8e94a765398773f` and the [factor audit](retained-factor-audit.md) at `52bf8d9424b6e368cc46cc5b6efacfa4e8f515013fa6cc088b931df32e95cbf9`. I did not use a proposed infinite-volume proof.

**Verdict.** Yes, conditionally. The argument below gives a gap in the physical character of almost every successful time component. It needs neither a finite-period functional inequality nor a log-Sobolev bound for any pinned law. The hardest issue I found was the domain of the infinite-volume form. A single short diffusion step, *before* any use of hypercontractivity, resolves it. Section 7 gives a separate, stronger conclusion for review using the full repair and signed-history inputs. No successful component of the matched Wilson field has been exhibited here.

## 1. Exact hypothesis

Use one compact connected simply connected simple matrix group, fixed faithful unitary realization, metric and probability Haar of the diffusion proof. Use the full periodic Wilson law at $\beta_{NpN}$ with mesh $\ell_0/D_N$, the same nested blocking, the same scalar extraction as in the band proof, first $N\to\infty$ at fixed selected period $P_p$, then $p\to\infty$. Fix a sufficiently fine stop $k$, with all the uniform finite-law derivative, warm-array and deterministic sparse estimates of diffusion §2 and the matched word and band inputs. Time is last. Disintegrate the resulting probability $\nu=\nu_k$ on **all positive links** of the infinite grid over the invariant sigma field $\mathcal I$ of translation $S$ by $D_k$ time sites, writing $\nu=\int\mu_\omega\,d\lambda(\omega)$. All statements about versions below are up to null sets. Separate the component index $\omega$ from the field configuration.

For $C>0$ let $G_C$ be the components satisfying
\[
 \operatorname{Ent}_{\mu_\omega}(f^2)
 \le 2C\,\mu_\omega\sum_e|\nabla_e f|^2
\]
for **all** smooth real gauge-invariant cylinders on all of spacetime. Here invariance in the test class is under vertex gauges. Testing only time-invariant functions would be vacuous. The sets are measurable using countable $C^1$-dense lists on finite footprints followed by gauge averaging. Uniform approximation controls entropy at zeros by continuity of $s\log s$. Positive probability of some finite component constant is equivalent to $\lambda(G_C)>0$ for some positive integer $C$. Fix that $C$. Success on separate positive-measure sets for separate probes would not suffice for this argument.

## 2. Conditioning and prices

Every $L^2(\mathcal I)$ function lies in the closed space of functions outside *each* finite link set. Translate approximating cylinders far forward, exploiting invariance. It follows also that the full invariant sigma field agrees modulo null sets with the invariant field in the observable algebra of the factor audit. Indeed all finitely supported vertex gauges fix these functions (translate beyond their incident links), hence so does the whole product group by strong continuity on $L^2(\nu)$, first checked on continuous cylinders. Average the cylinder approximations over gauges. Each component is gauge invariant a.s., by testing a countable dense subgroup and countably many continuous cylinders, and is $S$-stationary. Spatial translations can permute components.

Consequently the conditional kernel of $\nu$ on any finite $\Lambda$ given the entire exterior is also a conditional kernel of $\mu_\omega$ a.s. Test against exterior sets times invariant indicators and disintegrate, using countable generators. This works simultaneously for all finite $\Lambda$. It is why a reversible evolution of just $\Lambda$ with frozen exterior preserves the component. Translation equivariance of an arbitrary stochastic kernel alone would not prove this.

**The conditional price does not lose an exponent.** Let $A$ specify that $m$ distinct faces are warm as in diffusion §2. Finite lists retain the bound $e^{-Km}$ in $\nu$, where $K=(2/3)(\log X_k)^3$. For a fixed integer $q$ expand the $q$th power of the average of $1_A\circ S^j$ over $1\le j\le n$. All but $O_{A,q}(n^{q-1})$ tuples consist of disjoint face lists and cost at most $e^{-Kmq}$. The bounded averages converge in every finite $L^q$ to the conditional mean by the mean ergodic theorem. Thus
\[
 \int \mu_\omega(A)^q\,d\lambda\le e^{-Kmq}.
\]
Let $q\to\infty$ and intersect the conull sets for the countably many finite lists. The conclusion prices even widely separated lists *inside one component*. No independence in Euclidean time or assumption of spatial stationarity of that component entered. A lone mixed probability bound without its repeated-list versions would not justify this step.

## 3. Local approximations for the frozen-exterior processes

Here and below work in an a.s. component $\mu=\mu_\omega$. For finite $\Lambda$ the exterior conditional density $q_\Lambda$ is positive smooth in the live links, uniformly bounded above and bounded away from zero for fixed $\Lambda$, with the one-link log derivative bounds of diffusion §2 independent of $\Lambda$. To see this, first condition on finitely many exterior coordinates. The last noise gives the bounds also after integrating over other links, for each mixed derivative of fixed order on a fixed set. At the ordered limits compactness gives uniform convergence of each fixed marginal density and its fixed derivatives, by uniqueness of the limiting density. Divide by the exterior marginal. Exhaust the exterior and use martingale convergence on a countable dense family of tests and compactness in each $C^j$ to obtain the claimed kernels a.s. The same argument applies to unconditional finite marginals in a component by mixing its exterior kernels. Null exterior exceptions are immaterial. The log ratios and single-link $U_e$ for $q_\Lambda$ agree with those from the full one-link conditional $q_e$ by consistency and cancellation of the other normalization.

**Why sparse locality survives.** This step is needed because arbitrary weak limits of conditional laws are problematic. Write $q_e(a\mid v)$ for the density with the tested link omitted from the background. On a finite torus two sparse backgrounds at $e,r$ agreeing in the radius-$r$ window have
\[
 \|q_e(\cdot\mid v)-q_e(\cdot\mid v')\|_\infty\le A_k e^{-\alpha_k r}.
 \tag{A}
\]
Indeed the log-ratio oscillation bound (3) and normalization give this, with a changed prefactor. The same statement holds a.s. for two backgrounds sampled independently from $\nu$ conditional on their common local window, when both are sparse. Here are details of the limit.

* Fix $s\gg r$. In the finite pair replace both full conditional densities by the respective radius-$s$ conditional densities. These are conditional averages over the remaining backgrounds. Test sparsity only for connected sets of size from $r/8$ to $\lfloor s/2\rfloor$, which fits the $s$ window including plaquette reads. The expected positive part of the excess in (A) for the averaged densities, multiplied by the indicator that both pass, is at most $C_k e^{-c_k s}$. Apply conditional Jensen to (A) and pay the two probabilities of a larger violation by the traversal estimate of [signed locality §5](../proofs/signed-locality.md#5-from-deterministic-to-mean-bounds). Each original marginal is unchanged by this pairing.
* At fixed $s$ the coupled finite-window density is the product of the two marginal densities divided by the density of their common window, in the coordinates with the shared window included once. All converge uniformly with positive denominators. Hence the estimate passes to $\nu$. Let $s$ increase, using the single-link martingale and the decreasing passing events. This proves (A) for the conditional pair in the limit.
* Given the radius-$r$ window, average $q_e$ on sparse completions under $\nu$ when they have positive conditional probability, using density one otherwise. This gives a common local density with (A) accuracy on a.s. sparse backgrounds by the pair estimate. It has uniform one-link smoothness and positivity. Taking log ratios and the centered differences of diffusion §2 therefore gives common measurable local $L_{e,r},U_{e,r}$ with (3), allowing smaller $\alpha_k$. They obey the global caps there even on nonsparse inputs. Disintegrate these a.s. conclusions from $\nu$ to $\mu$.

For a typical exterior of $\Lambda$, these identities and bounds hold for Haar-a.e. assignment of all live links, by strict positivity. This qualification suffices in the path calculation. Each preliminary stationary start has law $\mu$. A hybrid using an arbitrary subset of its live endpoint values and the remaining start values is absolutely continuous conditional on the exterior, since the joint law of start and endpoint has a density there. At intermediate times use Fubini for the integrated potential. These are one-copy assertions, so arbitrary dependence between starts causes no difficulty. No uniform exceptional set for every deterministic initial field or every possible path is needed.

Run the elliptic diffusion of the log of $q_\Lambda$ on $\Lambda$, leaving the rest fixed. Denote its self-adjoint Markov semigroup on $L^2(\mu)$ by $P_t^\Lambda$. Use the paired paths, endpoint telescope and motion record of [diffusion §3](../proofs/diffusion.md#3-a-positive-two-path-density-at-short-time) only on the live links. Keep the *whole* lattice for testing warm faces, determining $R_e$, and reading windows, including fixed exterior starts. The motion test for frozen links is false. The following details matter when the two exteriors differ.

1. There is no last scale. Almost surely $R_e<\infty$ at each live root, by the warm-list bound, the conditional Brownian motion bound and the same traversal sum as in diffusion §4. For $r_j=2^jb$ start at the first $r_j>8R_e$. The successive differences telescope absolutely by (3) on the actual path pairs. The record enforces sparsity for both paths and their hybrids at the required scales.
2. With finitely many live links, $\sum_{e\in\Lambda,j\ge1}2a_j<\infty$. Only finitely many split factors activate a.s. The record of motion bits and the finite subset of activated indices takes countably many values. Given starts and motion bits, initial indices are determined. For each such record the conditional-density calculation is exact also for the inactive infinite tail, whose constant factor is a positive convergent product of $e^{-a_j}$. This follows by multiplying the conditional Bernoulli probabilities into the telescoped density. Off the record one can use positive parts. The a.s. approximation statements above hold on the preliminary law and hence on every positive-probability record, with the same null-set qualification for the reference law by positive path density.
3. Include all frozen read coordinates as vertices of kept windows. Given starts and a feasible record, the conditional law has density proportional to the motion constraints times the kept and activated local factors relative to the product of reference path pairs. Thus distinct components factor. On a component with equal starts throughout, exchange is a symmetry since the two local rules and update orders are identical. Recouple there as in diffusion §3. Frozen discrepancies can persist by a singleton hold. The common-start insertion can instead exchange all components hitting the target. The infinite exterior has no stochastic path factors.

In particular a crossing from tile $x$ to distance $r$ has the same three possible causes as in diffusion §4, with prices $p_r=\min(1,C_0 e^{-\kappa r})$ per cause. For later use one may majorize the conditional probability of each preliminary one-path cause by a **fixed** bounded gauge-invariant function $u_{x,r}$ of its own start, independent of $\Lambda$, with $\mu u_{x,r}\le p_r$. In the candidate chain event of that section replace every motion mark by an independent Brownian displacement flag on the full grid, threshold $\eta/2$, and average these flags at fixed start. This is an increasing event in the flags. The same-driver comparison gives domination on every live link, including simultaneous marks. The traversal and disjoint-ball counts still apply by §2 and independence of the flags. The coin cause already has a start-independent bound. These conclusions use no functional inequality.

## 4. The form domain objection

On $L^2(\mu)$ the closed forms for $P_t^\Lambda$ are sums of live weak gradient energies. Equivalently use the ordinary compact-manifold Sobolev form in each conditional slice and integrate over the exterior. Positivity and the fixed-block density comparisons identify this domain with existence of the indicated square-integrable weak derivatives. The forms increase on exhausting boxes to the closed form $\mathcal E_{\max}$ of all square-summable coordinate gradients, densely defined since it contains the cylinders. By [Simon, Theorems 3.1 and 4.2](https://www.tu-chemnitz.de/mathematik/analysis/kalmes/DAAD_Tunesien_2014_Simon.pdf#page=6), $P_t^\Lambda\to P_t$ strongly for each $t>0$, the semigroup of this form. For the upper form in Theorem 3.1 one can use the cylinder closure inside $\mathcal E_{\max}$. The semigroups commute with gauge averaging by form invariance. This construction is within each component, with no assumption that a weak path limit stays in it. On the mixed law the finite operators commute with invariant multipliers because they fix the exterior. The same holds in the strong limit.

**Cylinder density in form norm requires proof.** Fix one short $\tau>0$ as in diffusion §4 and a bounded cylinder $f$. Write $Q_R$ for conditioning on all links based in the site cube of radius $R$ about the origin. Sample starts conditionally independently given that cube and recouple for one step as above. Disagreement on the support of $f$ requires a crossing from there to the exterior. Conditional variance and Jensen give, uniformly in $\Lambda$ for large $R$,
\[
 \|(1-Q_R)P_\tau^\Lambda f\|_2^2
 \le \tfrac12\mathbb E |f(X_\tau)-f(X'_\tau)|^2
 \le C_f e^{-c_kR}.
 \tag{B}
\]
Take the strong limit, so $v=P_\tau f$ satisfies (B) and has finite energy by the spectral theorem. In an invariant frame let $s_e=\nabla_e\log q_e$, bounded by $C_k$. For each link in the cube,
\[
 \nabla_e Q_R v
 = Q_R\nabla_e v+Q_R[(v-Q_R v)s_e].
 \tag{C}
\]
Indeed integrate by parts against smooth local tests, using the conditional one-link density, and subtract the marginal score $Q_Rs_e$. This proves the identity weakly, including membership in the finite-dimensional Sobolev space. Off the cube the derivative is zero. The first term extended by zero converges in the gradient direct sum by martingale convergence and dominated summation. The total squared error from the other term is at most $C_k^2 O(R^4)\|(1-Q_R)v\|_2^2\to0$. The finite marginal is smooth and bounded above and below, so smooth cylinders approximate $Q_R v$ in form norm. Gauge average for invariant $v$.

Thus the cylinder closure contains $P_\tau f$ for bounded cylinders. The fixed operator $P_\tau$ maps $L^2$ boundedly to the form domain and has form-dense range, since on every bounded spectral interval of the nonnegative generator it has a bounded inverse. The same proof on the gauge-invariant subspace gives the needed core there. This avoids inferring a core merely from a formal generator or from convergence of forms.

## 5. Passing the history estimate

On a successful component, lower semicontinuity of entropy extends (1) to the invariant form domain. Linearization gives Poincaré there. The coordinate Sobolev chain rule and the form identity for $v=P_t f$ give the [Gross calculation](../proofs/diffusion.md#5-from-a-one-time-price-to-propagation) with $q(t)=1+e^{2t/C}$. For positive bounded data bounded away from zero, $v$ has those bounds and lies in the generator domain for $t>0$. Its powers are in the form domain by the chain rule, justifying differentiation and the pairing with $v^{q-1}$. Start at $0$ by strong continuity and boundedness, then use truncation and positivity. Thus on invariants
\[
 \|P_{h\tau}\|_{2\to4}\le1,\qquad
 \|P_t f-\mu f\|_2\le e^{-t/C}\|f-\mu f\|_2,\qquad
 h=\max(1,\lceil C\log(3)/(2\tau)\rceil).
\]
These statements concern $P_t$. At finite $\Lambda$ even a nonconstant function of the frozen exterior is fixed.

Run the insertion (11) and the subsequent couplings in diffusion §§5–6 using $P^\Lambda=P_\tau^\Lambda$, with both test supports inside $\Lambda$. For prescribed one-path causes $A_i$ along one preliminary copy on a subset of suffix steps, let $u_i=u_{x_i,r_i}$ from §3. Given the entire past their probabilities are bounded by $u_i(X_{i-1})$ for that copy's start. The product of $1_{A_i}/u_i(X_{i-1})$ has expectation at most one, using zero for zero denominators. Cauchy–Schwarz bounds the joint probability by
\[
 \left(\mathbb E_\Lambda\prod_i u_i(X_{i-1})\right)^{1/2}.
\]
These starts follow the stationary one-copy chain even when preliminary paths are subsequently replaced. At fixed times and tiles the expectation converges by strong convergence of the finitely many transition operators interspersed with **fixed** bounded multipliers. For that limiting product use Hölder on $h$ residue classes and iterate the $2\to4$ inequality backwards within each class. This gives a limsup for the probabilities of at most $\prod_i p_{r_i}^{1/(8h)}$. The initial common-start insertion involves a separate exchange. Its outputs are separately stationary, so the unconditional suffix estimate applies. As in diffusion §5, use Hölder with exponent three for the two paths and coins, and Cauchy–Schwarz to include the insertion. For any prescribed $m$ steps including it, the crossing limsup is at most
\[
 (3 C_0^{1/(48h)})^m\exp[-\rho\textstyle\sum_i r_i],
 \qquad \rho=\kappa/(48h).
 \tag{D}
\]

**Order of summation.** A limsup cannot be summed over infinitely many possible tile paths without a tail argument. At fixed $m$ start tracing from support $B$. The first step of length at least $L$ starts within $mL$ tiles of $B$. By §3 and stationarity its existence costs at most $3m|B|(2mL+1)^4 p_L$, uniformly in $\Lambda$. First sum over shorter paths, take the exhaustion limit, then let $L\to\infty$. Thus the sum of (D) really bounds the limiting insertion. This avoids both an infinite recoupled trajectory and functional inequalities at finite size.

For clarity put $C_2=3C_0^{1/(48h)}$, $\mathcal B=C_2\sum_{z\in\mathbb Z^4}e^{-\rho\|z\|_\infty/2}$. Each insertion costs at most $2|B|\mathcal B^m e^{-\rho d_*/2}$ in units of the original sup norms, where $d_*$ is the tile distance. The centered residual passes by strong convergence at fixed $J$ and costs $e^{-2J\tau/C}$. Choose $J=\lfloor\rho d_*/(8\log(2\mathcal B))\rfloor$. With tiles of side $b$ in retained sites this proves (2) for gauge-invariant cylinders in $\mu$ with, for example,
\[
 c_1=\frac1{2b}\min\left(\frac{\rho}{4},
             \frac{\tau\rho}{4C\log(2\mathcal B)}\right)>0 .
\]
All constants can be fixed on $G_C$. This is exponential decay in the ordinary configuration law, on any of the four axes.

## 6. Transfer to physical time

Use the buffered gauge-invariant polynomial list of the band proof with both endpoints at heights $\ge b_k$ in its **time buffer** notation. Write $\tau_n$ for displacement by $n$ reference units, $\Theta$ for time reflection at zero, with oriented link reversal where needed and complex conjugation. On the common conull set of [the factor audit §§2–3](retained-factor-audit.md#2-ordinary-stationary-information-and-the-product-lift), the conditional reflected moments are the matrix elements of the fiber time contraction $T_{k,\omega}$. The countable list is total there. Crucially, simultaneous translated product fits identify a measurable character $\pi(\omega)$ and embed its **whole** physical time band $0\le E<g_k=3D_k/(8X_k^2)$ into this fiber, intertwining $e^{-H_{\pi(\omega)}}$ and $T_{k,\omega}$, with $H=\ell_0 H_{\rm phys}$. Abstract inclusion of the mixed Hilbert spaces would not suffice. No spatial representation in an individual time fiber is needed.

For $\partial f=f-\tau_1 f$ the mean vanishes in the component. The conditional quantity $\mu[(\Theta\partial f)\tau_n\partial f]$ is bounded by $C_f e^{-c_1D_k n}$ from §5 and is the integral of $x^n(1-x)^2$ against the diagonal spectral measure of $[f]$ for $T_{k,\omega}$. On any closed interval inside $(e^{-c_1D_k},1)$ positive mass contradicts the bound for large integers $n$. Countable exhaustion and totality exclude this interval, leaving the stationary projection at one untouched. Thus for a.e. $\omega\in G_C$,
\[
 \boxed{\displaystyle
 \Delta_{{\rm phys},\pi(\omega)}\ \ge\
       \ell_0^{-1}\min\{c_1D_k,g_k\}>0 .}
\]
Nonempty finite excited edge uses the separate [word nontriviality and vacuum inputs](../proofs/window.md). The gap bound applies on the support of $\pi_*(1_{G_C}\lambda)$ by continuity of nonnegative heat bump tests on words. This measure has positive mass. The argument through this section alone would not give a common bound outside that support. A success postulated at a single null fiber has no such force. Neither diffusion time nor the stochastic spectral gap has been identified with physical energy.

## 7. Stronger consequence for review under the full matched history

I find a route to **triviality of the time-invariant sigma field** on this extraction if $\lambda(G_C)>0$. It needs the two-copy signed expansion and simultaneous local repairs themselves, beyond the one-link sparse estimate (3). This argument is independent of §§3–6. It should be audited separately.

**Cost of exchanging a cube.** Let $A$ consist of all positive links based in a cube of side $n$ in retained sites. Write $S_A$ for exchange of these links between two configurations. I claim
\[
 D_{\rm KL}\big((S_A)_*(\nu\otimes\nu)\,\Vert\,\nu\otimes\nu\big)
 \le C_k(1+n)^3 .
 \tag{E}
\]
This requires the reverse information cost, which does not follow from ordinary mutual information alone. To prove it, first work on the matched tori of side greater than $4n$ with two independent draws $V_1,V_2$ and swapped fields $V_3,V_4$. The left hand side there is the mean of the log ratio $D$ of [coarse shield (4)](../proofs/coarse-shield.md#3-two-copies-with-a-common-exterior) by the Haar-preserving involution. Put a fixed $k$-dependent collar $Z$ on both sides of the cut, wider than the local repair read radius plus the flag and endpoint margins. Its size is $O_k((1+n)^3)$.

* Use a common mask of all hot faces in the four fields. Besides faces hot originally, every possible newly hot face uses links on both sides and there are $O((1+n)^3)$ such faces. Assign each selected face once, with original hot faces taking precedence. Use the same [local filling rule](../proofs/plaquette-healing.md#4-ratios-and-exceptional-sets) and the same subset of components retained in all four fields. First fill permanently every component with more than half its assigned faces newly hot. Their total footprint size is at most $2 B_*$ times the number of possible crossing faces. Every other component of size $b_i$ has at least $b_i/(2B_*)$ **original** hot faces in its footprint. The mask stays fixed.
* At each $z\in Z$ impose (5) of coarse shield on these remaining components with $r_z=1$. Remove all footprints contained in any violating connected set through any such root. The argument of §4 there applies with $2B_*$ instead of $B_*$, using only the original two-copy hot union price. Indeed $\epsilon=X_k^{-2}\le\delta/(2B_*)$ eventually by the stated slack. The sum of expected removed sizes is at most $C_k|Z|$, by (9) there. The total change to the four-field log ratio from both rounds of removals is at most a fixed $C_k$ times the total removed size by the actual one-link log bound.
* In the remaining comparison of coarse shield (6)–(7), every log cluster whose **connected hull union** avoids $Z$ cancels. Such a union lies on just one side, with either identical or exchanged local data in every partial restoration. This uses the local rule with common mask even if a filled component is large. For surviving clusters root at a site of $Z$. Their contained retained footprints obey $b(S)\le\delta h$ with $h$ the summed hull size. The same weighted coefficient estimate gives $\mathcal L\le 2\theta |Z|$ and the positive full-coefficient extraction bounds the absolute forced log ratio by $\mathcal L$. For regular exponents an uncancelled read either touches the collar or spans the cut. Its diameter is at least the distance of a read site to $Z$ up to a fixed endpoint allowance. By coarse shield (3) their absolute contribution is at most $C_k\sum_x e^{-\lambda_{\rm reg} d(x,Z)}\le C'_k |Z|$, using the positive regular exponent $\lambda_{\rm reg}$ and summability uniformly on tori.

This bounds $\mathbb E|D|$. In particular, the argument does not apply the original hot price to a crossed sample. At fixed $n$ take the matched limits on any finite window including $A$, by data processing and lower semicontinuity of relative entropy. Exhaust the windows to obtain (E), or use the variational formula on continuous cylinder tests. Only then let $n$ grow.

**Separating components.** The invariant labels of both configurations can be read outside $A$ by §2. Under either law in (E) they have joint distribution $\lambda\otimes\lambda$. Keep both labels and just the first cube. Disintegration and data processing give
\[
 \iint D_{\rm KL}(\mu_\eta^A\Vert\mu_\omega^A)\,
                  d\lambda(\eta)d\lambda(\omega)\le C_k(1+n)^3.
 \tag{F}
\]
For a fixed smooth real invariant cylinder $f$ let $f_z$ be its translates with offsets $z$ in a cube of $N\asymp n^4$ sites fitting the supports inside $A$. For each pair $(\eta,\omega)$ sum them with signs chosen so the mean differences add in absolute value, obtaining $F$. Bounded overlap gives $\sup\sum_e|\nabla_e F|^2\le L_f N$. For $\omega\in G_C$, apply (1) to $e^{sF/2}$ and integrate the derivative of $s^{-1}\log\mu_\omega e^{sF}$ from zero. The centered log moment is at most $CL_f N s^2/2$. The entropy variational inequality optimized in $s$ yields
\[
 \sum_z |\mu_\eta f_z-\mu_\omega f_z|
 \le \sqrt{2CL_f N D_{\rm KL}(\mu_\eta^A\Vert\mu_\omega^A)} .
\]
The signs are deterministic for each compared pair, and the inequality holds simultaneously for every choice. Integrate over independent $\eta\sim\lambda$ and $\omega\sim\lambda(\cdot\mid G_C)$, using (F). Divide by $N$ to get $O_{k,C,f,\lambda(G_C)}(n^{-1/2})$. By the triangle inequality the same vanishing bound up to a factor two holds between two independent unrestricted labels, using that common good reference. But the unconditional label distribution is permuted measure-preservingly by every grid translation, because $\nu$ is stationary and translations commute with $S$. Hence the expected absolute difference of those two component means is **the same for every translate**. It is zero. Use a determining countable invariant cylinder list and gauge invariance to deduce $\mu_\omega=\nu$ a.s. This proves the assertion.

Thus with the full history hypotheses the proposed positive-probability test would already force (1) for the limiting mixed law and a single covered character by the factor and full support. This is a statement about the chosen matched run only. No uniqueness across distinct tunings or extractions follows. The proof through §6 uses the one-link locality estimate alongside the other §1 hypotheses and does not depend on (E).

## 8. Adversarial controls and prior art

* A mixture of distinct smooth product laws on a compact connected spin space can have component log-Sobolev bounds and different local means. Its intercomponent cube divergence is extensive, contradicting (F). Its conditional single-site density can read a remote phase. Merely replacing finite-law hypotheses by an a.s. conditional formula with phase-dependent local rules would lose essential information.
* An omitted decoupled massless sector would violate the whole-band transfer. A retained massless sector with spectral weight arbitrarily near zero is incompatible with the exponential bound on a total list. An additional frozen label alone is invisible to time differences. The stationary projection and the same-witness physical word embedding are essential.
* [Gross (1975)](https://doi.org/10.2307/2373688) supplies the classical norm argument. [Yoshida (2001)](https://numdam.org/item/AIHPB_2001__37_2_223_0.pdf) addresses log-Sobolev and mixing for ferromagnetic lattice spins. [Redig, Rœlly and Ruszel](https://arxiv.org/abs/0909.4640) treat short-time Gibbs preservation starting from bounded finite-range interactions. Those settings do not supply a component inequality or the rare long interaction estimate here.
* [Albeverio, Ma and Röckner, §5](https://arxiv.org/pdf/1404.2757#page=23) illustrate the danger of deducing semigroup uniqueness from cylinder generators. Section 4 identifies the specific increasing-volume form needed here. It claims no general pathwise uniqueness. [Neeb and Ólafsson, Proposition 3.8](https://arxiv.org/pdf/1312.6161v2#page=11) treat fixed vectors in continuous reflection-positive groups. The matched character factor requires the additional product fits.
* [Chazottes and Redig, Theorem 3.1](https://arxiv.org/pdf/2112.11326#page=5) prove positive lower relative entropy density against distinct translation-invariant laws under Gaussian concentration. Section 7 uses the same variational mechanism with signs and an averaged comparison because individual time components need not be spatially invariant. The surface estimate for the retained law is the extra input proved there conditionally on the signed history.

These are analytic arguments. No priority claim, kernel replay, proof of the log-Sobolev hypothesis, or independent verification of Yang–Mills identification is asserted.
