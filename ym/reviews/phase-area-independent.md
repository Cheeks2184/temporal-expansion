# Swapping finite regions and testing one retained component

Independent review, GPT-6.3 Astra, 16 December 2026. I derived the cut estimate, a likelihood moment and the weighted-translate argument before consulting the concurrent phase-area draft. Inputs at initial HEAD `292aea307a4f9b4dd488e04b3d0260a4b8beb3b1` were [coarse shield](../proofs/coarse-shield.md) (`8ce1f31de88d`), [local repair](../proofs/plaquette-healing.md) (`a5d45380a685`), [signed locality](../proofs/signed-locality.md) (`b456e73989a0`) and the [shell audit](coarse-shield-audit.md). Hashes in parentheses are SHA-256 prefixes. I subsequently examined [phase area](../proofs/phase-area.md) through §5 at `6527fb974b2f`.

**Verdict.** Both entropy assertions and the positive-measure implication pass under the stated history estimates. The draft's uniform comparison between every pair on a common conull set also passes. I give a different limit argument below. It retains both entire exteriors, yields **triviality of the full exterior tail**, and allows a reference in the weak support of the component laws. Sections 4–5 are further conditional arguments for review. Even a logarithmic Sobolev inequality with a finite additive defect suffices on one such reference. I find a route from the limiting inequality to the physical criterion using only diffusions on the original finite tori. **No successful Wilson inequality is established here.**

Fix the compact connected simply connected simple matrix group, faithful unitary representation of dimension $d_0$, Haar probability and actual selected blocking history of the shell proof. Use all positive links, no gauge fixing, the full periodic Wilson measure at $\beta_{NpN}$ with action per plaquette $\beta_{NpN}(1-\operatorname{ReTr}U_p/d_0)$, side $P_pD_N$, and one sufficiently fine fixed stop $k$ of spacing $\ell_0/D_k$. Take $N\to\infty$ at each selected period before the period limit, with the same refinement throughout. Write $\mu=p\,dV$ for a finite retained law and $\nu$ for the limit. Time is last, and $S$ translates by $D_k$ time sites, one reference unit. Entropies use natural logs. I checked the [law, positivity and translation rule](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/OPE/Therm/Law.lean#L31-L55) and [last noise](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean#L39-L74) in the local November pin (Apache 2.0 with notices). I import the matched estimates of the shell proof. No new kernel replay or certification of the construction.

## 1. A deterministic comparison with a random upper bound

Let $A$ be any set of positive links, $B=A^c$, $\Gamma$ the sites incident to both colors, $s=|\Gamma|$. Take $s>0$, the remaining cases being identities. Let $P=\mu\otimes\mu$, $Q=(S_A)_*P$ for the involution exchanging $A$, and $D=\log(dP/dQ)$. Use $X,\ell,M,t,R,w,B_*,\theta,\lambda,U_k,u,\sigma,\delta$ from the shell proof, and $\epsilon=X^{-2}$. In particular $B_*/\delta\le1/\epsilon$ eventually. Constants subscripted $k$ may change but are uniform in both parent indices and in $A$.

Mark every mixed plaquette, of which there are at most $C s$ by a turn between the two colors. On all other plaquettes mark the union of hot faces of the two inputs, at the repair threshold $c_*t$. This covers all hot faces of all four fields. The common box selection uses these marks even if a mixed face is cold in all four. The repair lemma applies to arbitrary box unions with the prescribed cool interface. Assign each mark to its component, giving disjoint connected footprints $B_i$ of size $b_i\le B_* n_i$ for $n_i$ marks. All subset restorations in the four fields use the same mask and conventions for the local fills.

Let $Z$ be the $(w+2)$-neighborhood of $\Gamma$, so $z=|Z|\le C_k s$. While a connected set $T$ **meeting $Z$** satisfies
\[
 \sum_{i\text{ remaining}:\ B_i\subset T} b_i>\delta |T|,
\]
fill all those components permanently, using a deterministic order. If $H$ sites and $n$ marks were removed, the witnesses obey
\[
 \sum_j |T_j|\le H/\delta\le B_* n/\delta\le n/\epsilon .             \tag{1}
\]
This counts the sizes of overlapping witnesses with multiplicities. Their charged marks are disjoint.

Here is my check of the log estimate after deletion. Form the two square-zero polynomials of [shell §3](../proofs/coarse-shield.md#3-two-copies-with-a-common-exterior) on the remaining list. Their difference of logs cancels on clusters avoiding one enlarged endpoint set, by identity or copy exchange for every restoration. Enlarge by $w$ as there, including the reads of fills on permanently deleted components. A surviving connected hull union $T$ meets $Z$. Indeed connect its two contact points within the hull, extending each end by at most $w$ to the respective original endpoint set. Every such path meets $\Gamma$, possibly on one of the extensions. Consequently the log monomial with index $J$ has $b(J)\le\delta |T|\le\delta h$ for total hull size $h$.

**Rooting detail.** A separator hit can be on a connecting path alone. The rooted coefficient bound is given at actual reads. For a term with coefficient $c$ put $a=|c|e^{-\sigma b(J)+\theta h}$. At a given read site $y$ the sum of these $a$'s costs at most $2\theta$ for the two logs. After recovering the deletion weight,
\[
 |c|e^{2u b(J)}\le a e^{-\theta h/2}
 \le a e^{-\theta d(y,Z)/2}.
\]
Sum over all possible $y$ using $\sum_y e^{-\theta d(y,Z)/2}\le C z\theta^{-4}$. This costs $O(z\theta^{-3})$. Extract the full coefficient in both directions using the two positive complete densities and the submultiplicative weighted norm, exactly as in shell (7). This bounds the absolute log ratio of the forced terms without any smallness requirement on the area. A regular term meeting both enlarged sets has a read within its diameter of $Z$ by the same shortest-path argument. The regular hit bound therefore costs at most $C U_k z\lambda^{-4}$. Undoing permanent fills costs at most $C X H$ by the one-link log oscillation. Altogether
\[
                         |D|\le C_k(s+n).                             \tag{2}
\]
In particular a root estimate at an arbitrary hull hit without paying for the distance to a read would require justification.

For each witness in (1) take a traversal from a site of $T_j\cap Z$ and back of length at most $2|T_j|$. Record the bases and planes of its assigned marks, concatenating traversals at the same root. Let $M_A$ be the largest number $m$ of distinct marked faces admitting lists at these $z$ ordered roots of total travel at most $2m/\epsilon$, counting the first jump from each used root and dropping the returns. Include zero. Thus $n\le M_A$. This upper bound depends only on the two initial fields, with no need to recover the repair mask.

For $m$ entries there are at most $2^{z+m}$ allocations among roots. Summing jumps with weight $e^{-\epsilon d}$ gives at most $486\epsilon^{-4}$ per entry including the plane, and removing weights costs $e^{2m}$. Any prescribed list pays at most $e^{-K(m-Cs)_+}$, $K=\ell^3/3-\log 2$, by assigning the nonmixed faces to originals and using the larger list in the hot-face bound. Apply the probability estimate only to lists with distinct faces. Since $K/2$ dominates $4\log(1/\epsilon)+O(1)$, summing the resulting geometric series gives
\[
 P(M_A\ge m)\le \exp(C_k s-c_k m),\qquad
 P(e^{q|D|})\le e^{C_k s}                                         \tag{3}
\]
for some $q=q_k>0$. The tail calculation works for arbitrary dependence between inputs if each has the prescribed-face bound. The likelihood interpretation of $D$ here uses independent inputs.

Since $P(D)$ equals twice the sum of the forward and reverse KL divergences between $\mu$ and $\mu_A\otimes\mu_B$, this proves the first assertion. Equivalently use Rényi divergence $D_{1+q}(P\Vert Q)=q^{-1}\log P(e^{qD})$, reverse by the involution and project onto the first field. This yields both directions at order $1+q$. In contrast, separating off a collar by the chain rule for ordinary conditional mutual information does not directly control the reverse divergence.

## 2. Passing the swap to whole component laws

Let $\mathcal T$ be the intersection of all completed finite-set exterior sigma fields under $\nu$. The $S$-invariant sigma field $\mathcal I$ lies in $\mathcal T$, since approximating cylinders can be shifted beyond any finite window. Realize $\mathcal I$ by a standard label $\xi$, writing $\nu=\int \nu_\xi\,d\rho(\xi)$. Use countable determining lists throughout. Every finite vertex gauge fixes $\mathcal T$ pointwise modulo null sets by exterior measurability. Thus the component laws are gauge invariant a.s. by disintegration, a countable dense subgroup and continuity on cylinders.

For the requested averaged assertion alone, pass (3) to the two infinite fields for fixed finite $A$ by projection onto growing finite windows, weak lower semicontinuity and exhaustion. Project further to both labels (read from their respective exteriors) and the first interior. The two projected laws have the same label law $\rho\otimes\rho$, with first interior conditionally distributed as $\nu_{\xi,A}$ and $\nu_{\zeta,A}$ respectively. This even bounds
\[
 \iint \exp\{qD_{1+q}(\nu_{\xi,A}\Vert\nu_{\zeta,A})\}
      \,d\rho(\xi)d\rho(\zeta)\le e^{C_k s}.                       \tag{4}
\]
Jensen and monotonicity in order give the averaged KL bound. For the limiting component comparison I take finite windows. For a cofinite $A$ the component label need not be readable in the finite exterior, and distinct ergodic components remain singular on cofinite sets. The finite-torus cut estimate itself is symmetric under complementation.

**A stronger conclusion.** Let $\mathscr K$ be the weakly closed convex hull of the support of the distribution of the probability measures $\nu_\xi$. In particular $\nu\in\mathscr K$. I get, for every $\alpha,\beta\in\mathscr K$ and finite $A$,
\[
 D_{1+q}\big(\alpha\otimes\beta\ \Vert\ (S_A)_*(\alpha\otimes\beta)\big)
             \le C_k s .                                            \tag{5}
\]
The swapped density includes both entire exteriors. Here are details independent of conditioning finite tori on approximants to rare events.

1. On $P_\infty=\nu\otimes\nu$ define $M_A$ by the same lists on the infinite lattice, taking a supremum. The bound (3) on its tail passes by counting, since every fixed list inherits the price. For $Q_\infty=(S_A)_*P_\infty$ the two measure inequalities
   \[
       e^{-C_k(s+M_A)} P_\infty\le Q_\infty\le e^{C_k(s+M_A)}P_\infty    \tag{6}
   \]
   follow as follows. For integers $J<L$ restrict to the event of no admissible list of size $J<m\le L$. It depends on a fixed finite window, since all such lists stay within $2L/\epsilon$ of $Z$. On sufficiently large tori the possible lists there coincide after lifting. In integrating a bounded nonnegative continuous cylinder against either measure on this event, the missing exception $M_A>L$ costs at most its probability under $P$ times the cap and $e^{C X|A|}$, by the crude finite-energy ratio for swapping $A$. On the rest use (2) with $J$ in place of $n$. Pass to the ordered limits at fixed $J,L$, using uniform convergence of all fixed Haar densities from the last noise, also for the swapped cylinder tests. Let $L\to\infty$. This gives both constant-factor comparisons on $\{M_A\le J\}$ by testing continuous cylinders. The crude ratio itself passes, so $M_A$ is finite for both laws a.s. Partition by its integer value to get (6).
2. Both labels are unchanged by the swap, using exterior versions. Disintegrate (6) over them. One may first use $\{M_A=j\}$, all $j$, and a countable generating algebra with arbitrary label restrictions. This yields the same bounds for almost every pair and all finite $A$. For the price inside a component let $B_m$ specify $m$ distinct hot faces. Expand the $r$th power of the long average of $1_{B_m}\circ S^j$. At fixed $m,r$ only a vanishing fraction of the tuples overlap, and the others cost $e^{-2\ell^3 m r/3}$. Mean ergodicity and boundedness imply $\int\nu_\xi(B_m)^r\,d\rho\le e^{-2\ell^3 m r/3}$. Take $r\to\infty$ and all finite lists. Thus (3) for $M_A$ holds at the same price for every pair of typical components. Apply (6) on the disintegrated pairs, decreasing $q$ if needed, to obtain (5) almost everywhere.
3. The product and finite swap are weakly continuous as maps on probability laws on these compact metric spaces. The divergence sublevel set is closed, hence contains the product of the two supports, since the independent pair has precisely this support. Finite convex combinations follow by joint convexity of $\exp(qD_{1+q})$ (convex perspective or conditional Jensen), then use weak closure. This proves (5). The reverse direction follows by involution.

**Draft check.** The weighted proof in phase-area §3 also works. Its finite inverse-event factor is used only for a uniformly integrable tail at fixed events. At each fixed count, the finite list implication, followed by the limits and the repeated-list price, removes that factor. Projection can keep any fixed part of both exteriors before exhaustion. In §2 of that draft the connector to the enlarged root set costs $O(|T_j|)$ with a numerical constant, since the additive $O(w_k)$ can be absorbed in the enlargement. Its §1 roots at actual reads, which avoids the hull issue above. In contrast the separate [component diffusion review, §7](diffusion-ergodic.md) at `9a7f048e026a`, line 132, charges $2\theta |Z|$ at hull hits. I would replace that intermediate bound by the $O(\theta^{-3}|Z|)$ actual-read sum in §1 here. Its area conclusion survives unchanged.

## 3. Testing inhomogeneous components and the full tail

Take any $\beta\in\mathscr K$. More generally allow a reference $\gamma=\beta(\cdot\mid H)$ for an event $H$ of positive $\beta$-probability $h$ measurable modulo $\beta$ outside every finite set. Use an exterior version for each $A$ separately. In (5) take $\alpha=\nu$ and restrict both measures to $H$ on the second exterior. Its probability is $h$ on both sides, and the Rényi integral increases by at most $1/h$. Projecting to the first field and taking KL gives
\[
 \int D\big(\nu(dV_A\mid V_{A^c})\Vert\gamma_A\big)\,d\nu
   =D(\nu\Vert \gamma_A\otimes\nu_{A^c})
   \le C_k s+q^{-1}\log(1/h).                                    \tag{7}
\]
The conditional law on the left is that of the original mixed law. Even if $\beta$ itself is a limit point, there is no need to condition $\nu$ on a prescribed null label.

Let $A_R$ be all outgoing links in a radius-$R$ site cube. Suppose on an unbounded sequence the reference satisfies, for all smooth gauge-invariant real functions there,
\[
 \log\gamma e^{F-\gamma F}\le\tfrac12 C_R
                    \big\|\textstyle\sum_e|\nabla_e F|^2\big\|_\infty,
 \qquad C_R=o(R).                                                \tag{8}
\]
Use the bi-invariant metric $-\operatorname{ReTr}(AB)/d_0$ of [diffusion](../proofs/diffusion.md). The ordinary inequality $\operatorname{Ent}_\gamma f^2\le2C\gamma\sum_e |\nabla_e f|^2$ implies (8) with $C_R=C$ by differentiating $t^{-1}\log\gamma e^{t F}$ and applying the inequality to $e^{t F/2}$.

For a fixed smooth invariant real cylinder $a$, use all translates $a_x$ fitting inside $A_R$, $N_R\asymp R^4$ in number. The squared gradient supremum for $F=\sum_x w_x a_x$ costs at most $L_a\sum_x w_x^2$, by Cauchy–Schwarz and bounded overlap. For each exterior apply the entropy variational inequality and (8) with weights proportional to the individual mean differences. Optimizing the proportionality constant and integrating (7) gives
\[
 \begin{aligned}
 N_R\operatorname{Var}_\nu(\mathbb E_\nu[a\mid\mathcal T])
 &\le \sum_x\nu\left|\mathbb E_\nu[a_x\mid V_{A_R^c}]-\gamma a_x\right|^2\\
 &\le 2L_a C_R\big(C_k|\partial A_R|+q^{-1}\log(1/h)\big).
 \end{aligned} \tag{9}
\]
For the first line project each difference onto $\mathcal T$, discard the squared bias and use translation invariance of $\nu$ and of the tail as a sigma field. The reference can have an arbitrary spatial pattern. Allowing signed weights separately for every translate prevents cancellation of that pattern. Gauge averaging any smooth cylinder preserves its conditional expectation on $\mathcal T$ by the finite-gauge observation in §2. Density now shows $\mathcal T$ is trivial, hence so is $\mathcal I$. Thus $\mathscr K=\{\nu\}$. In particular a positive-measure family with possibly different ordinary constants suffices, and a single successful law anywhere in the support suffices as well. An arbitrarily reassigned null component has no such implication. The reference may even vary with $R$ in $\mathscr K$, since for $h=1$ the right side of (9) depends on that choice only through $C_R$.

Conversely, a nontrivial full tail supplies a fixed $a$ with positive variance in (9), so every reference in $\mathscr K$ has optimal Gaussian and ordinary log-Sobolev constants at least $c R$ on every sufficiently large cube, uniformly over references. The bound for a fixed exterior tilt has the same eventual order. If one asks *only* for time ergodicity from the averaged KL assertion, apply the same weights to two components, integrate the first over all labels and the reference over a positive-measure subset with a common finite constant. This costs its inverse probability just once. The lower bound then uses $\mathcal I$ instead of $\mathcal T$. Such a subset exists by countable $C^1$-dense tests on the finite windows and exhaustion by integer constants.

## 4. A finite entropy defect suffices

This extension uses the whole-field estimate (5). Suppose for **one** $\beta\in\mathscr K$ and finite $C,B\ge0$,
\[
 \operatorname{Ent}_\beta f^2\le 2C\,\mathcal E_\beta(f)+B\beta(f^2),
 \qquad \mathcal E_\beta(f)=\beta\sum_e|\nabla_e f|^2               \tag{10}
\]
on smooth cylinders. Invariant tests suffice. Indeed $\beta$ is gauge invariant by weak closure. Decompose entropy into the entropy of the gauge average of $f^2$ and the average entropy on each gauge orbit. Apply (10) to the square root of the average plus a positive regularizer inside the root. Cauchy–Schwarz bounds its energy by the original energy. The orbit term costs at most $2(16 C_G)\mathcal E_\beta(f)$ by product Haar log-Sobolev with constant $C_G$, eight incident links per vertex and two endpoints per link, as in [the orbit calculation](diffusion-independent.md#1-precise-implication). Send the regularizer to zero. The defect stays $B$.

For any finite $A$ the conditional law under $\beta$ given its exterior is bounded above and below by positive multiples of product Haar depending only on $k,|A|$. Indeed the corresponding measure inequalities against $dV_A\otimes\nu_{A^c}$ follow from the finite log oscillation and fixed-window limits. Disintegrate using exterior versions of the invariant labels. The inequalities for typical components are weakly closed and linear in the component law, hence persist in $\mathscr K$.

Close the gradient form from smooth cylinders in $L^2(\beta)$. It is closable since along any graph-convergent sequence with input tending to zero one may pass for each link to a subsequence converging in conditional $L^2$ on almost every exterior, both for the input and that derivative. The Haar comparison and closability of the compact group gradient force this derivative limit to vanish. Smooth normal contractions give the Markov property, and constants give conservativeness. Lower semicontinuity extends (10) to this closed symmetric Dirichlet form. Every zero-energy function is measurable modulo $\beta$ outside each finite $A$, by the conditional Poincaré inequality on the connected product $G^A$ and approximation in form norm. No converse about the form domain of all tail functions is needed.

The zero-energy functions are exactly the $L^2$ of a sigma field. For detail, truncations and Lipschitz level approximations stay at zero energy, and the kernel is $L^2$-closed. This gives level indicators and their countable Boolean operations. Applying (10) to such an indicator of mass $h>0$ gives $\log(1/h)\le B$. The sigma field therefore has finitely many atoms. Pick one, $H$. Multiplication by $1_H$ preserves the form domain and sends the gradient to $1_H\nabla f$. First prove this for bounded smooth cylinders $f$ by multiplying form approximants of $1_H$ by $f$, then extend by the resulting contraction in form norm. The restricted form on $H$, normalized by $h$, is densely defined, closed, Markov, conservative and irreducible, since an element of its kernel extended by zero is constant on that atom. It obeys (10) for $\gamma=\beta(\cdot\mid H)$ with defect $B+\log h\le B$.

Apply [F.-Y. Wang, Corollary 1.3](https://arxiv.org/pdf/1305.4460#page=6) with $\phi(p)=2-p$. For $\|f\|_2=1$, convexity of $\log\gamma|f|^p$ at $2$ gives
\[
 \frac{1-\|f\|_p^2}{2-p}\le \operatorname{Ent}_\gamma(f^2)/p,
 \qquad
 \lim_{p\uparrow2}\frac{1-\|f\|_p^2}{2-p}
       =\tfrac12\operatorname{Ent}_\gamma(f^2).
\]
Thus the defective inequality is of Wang's required type and its tightened version gives an ordinary finite log-Sobolev constant, including on restricted cylinders with their actual gradient. The exterior measurability of $H$ permits (7)–(9). Hence $\nu$ has trivial tail, $\beta=\nu$, and $h=1$. The limiting law itself satisfies ordinary log-Sobolev. Invoking irreducibility at the outset, or merely dropping $B$ in the exponential test, would leave a gap.

## 5. A finite-torus route from the limiting inequality to the spectral test

Here I use the additional short-path estimates of [diffusion §§2–4](../proofs/diffusion.md) (checked at `4fbaf94d3ff3`) and the three-way event decomposition of [the independent diffusion proof, §4](diffusion-independent.md#4-one-step-reach-and-successive-times) (`35fb24e62738`). I derived the conditional-gradient argument before reading [the separate construction with frozen exteriors](diffusion-ergodic.md). The argument here keeps the original finite path laws and requires no infinite-volume diffusion or identification of its form core.

Assume the limiting $\nu$ has ordinary constant $C$, using the full inequality by orbit averaging. Index a sequence of actual finite tori approaching this law on all fixed windows by $n$. This is available by diagonal approximation of the same ordered limits on countably many determining tests, since only the fixed-window law is needed here. Each fixed marginal density converges uniformly to its strictly positive limit by the compact last-noise bounds. Write $\mu_n$, $F_n=\log p_n$ and $P_t^{(n)}$ for the finite measures, log densities and reversible diffusions of that proof. All estimates before the use of functional inequalities are uniform in these parents. The time parameter $t$ is auxiliary.

**Localization on bounded times.** Let $Q_R$ denote conditional expectation on the links based in the site cube of radius $R$ about the origin in the finite law. Use bounded arrays $v_n$ satisfying, for some $a,K>0$,
\[
 \limsup_n\|(1-Q_R)v_n\|_2\le K e^{-aR}.                            \tag{11}
\]
Uniform families use the supremum over the family inside the limsup. Products of a fixed number of bounded such arrays have (11), by approximating each factor by $Q_R$ and using optimality of conditional expectation. Bounded Lipschitz compositions work as well.

For the short time $\tau$ of the path proof, $P_s^{(n)}v_n$ obeys (11) uniformly for $0\le s\le\tau$, with possibly smaller $a$. Replace $v_n$ by $Q_{\lfloor R/2\rfloor}v_n$, using $L^2$ contraction. Draw two starts conditionally independently given the radius-$R$ window and use the one-step recoupling. Both starts are marginally stationary. By conditional variance and Jensen the squared localization error for this replacement is bounded by twice the squared cap times the probability a component from the inner window reaches outside the outer one. This costs $O_k((1+R)^4e^{-c_k R})$ by the one-step reach estimate. The same parameters work at smaller durations by bounding motion up to $\tau$ and the integrated potential by its $\tau$ cap. For each fixed $R$ the window fits eventually. Iteration gives uniformity on every fixed bounded time interval, without a rate uniform in the length of that interval.

**Transferring entropy only where it is needed.** For smooth arrays satisfying (11), put $u=Q_R v_n$. In an invariant frame for a link $e$ in the cube,
\[
 \nabla_e u=Q_R\nabla_e v_n+Q_R[(v_n-u)\nabla_e F_n].
\]
This follows by differentiating the conditional density including its normalizer. With $\mathcal E_n$ the finite energy and fixed $\eta>0$, summing gives
\[
 \mathcal E_n(u)\le (1+\eta)\mathcal E_n(v_n)
       +C_{k,\eta}(1+R)^4\|(1-Q_R)v_n\|_2^2 .                       \tag{12}
\]
Use the same-link first derivative bound. The marginal on this fixed cube inherits the limiting inequality up to a factor tending to one, by two-sided density comparison with the limiting marginal, using the nonnegative entropy integrand minimized over constants. The entropy difference between $v_n^2$ and $u^2$ tends uniformly to zero in the successive limsup $n\to\infty$, $R\to\infty$, by boundedness, uniform continuity of $x\log x$ at zero and (11). The same holds for variance. For any $C'>C$ choose $\eta$ small, take $n\to\infty$ first and then $R\to\infty$ in (12). The result is
\[
 \operatorname{Ent}_{\mu_n}v_n^2\le 2C'\mathcal E_n(v_n)+o(1),
 \qquad \operatorname{Var}_{\mu_n}v_n\le C'\mathcal E_n(v_n)+o(1).   \tag{13}
\]
The positive errors tend to zero uniformly on bounded families with common (11). There is no uniform inequality asserted for arbitrary functions on the tori.

For bounded nonnegative $v_n$ satisfying (11), set $p=1+e^{-\tau/C'}$, $p_*=1+e^{\tau/C'}$. Apply (13) to $(P_s^{(n)}v_n+\delta)^{p(s)/2}$, $p(s)=1+(p-1)e^{2s/C'}$, $\delta>0$. These arrays have common (11) for $0<s\le\tau$, and are smooth by finite ellipticity. In the Gross derivative of the log norm the energy terms cancel and the error is $o(1)$ uniformly for fixed $\delta$, since the denominator stays bounded below. Integrate from positive times, use strong continuity at zero, then send $\delta\downarrow0$ after taking limsup. Similarly integrate the variance differential using (13) on any fixed interval. Thus
\[
 \|P_\tau^{(n)}v_n\|_{p_*}\le\|v_n\|_p+o(1),\qquad
 \operatorname{sd}_{\mu_n}(P_t^{(n)}v_n)\le e^{-t/C'}\operatorname{sd}_{\mu_n}(v_n)+o(1). \tag{14}
\]
The second bound also holds for signed arrays.

**Why (14) suffices despite the additive error.** For a single step use the upper events of the independent diffusion proof §4. A component from a tile to distance $r$ is witnessed by the first starting field, the second starting field or fresh randomness (driftless excursions and activation uniforms). Each upper event costs $p_r\le\min(1,K_0 e^{-\kappa r})$. For fixed tile and $r$, each starting-field indicator satisfies (11). In detail take the event defined by chains of tripled balls with disjoint untripled balls and a witnessing subset of total dyadic size at least a third of the chain size $L$. At each designated ball use existence of a warm-face witness contained in the padded ball, with no requirement that it be globally maximal. The cost for chains of size $L$ is at most $A_1^L e^{-\Lambda L/3}$ as in that proof. Truncating $L$ at $l$ leaves an exponentially small probability and the remaining event reads only a radius $O_k(l)$ about the tile. For fixed $l$ a terminal scale covering a large torus cannot enter the truncated event. This also proves uniform localization for any bounded set of tile positions and thresholds.

Let $\sigma=1/p-1/p_*>0$. For every fixed list of such single-start events the probability on one stationary skeleton is at most $\prod_i p_{r_i}^{\sigma}+o(1)$. Iterate Hölder and (14) backwards on the functions formed by multiplying an indicator by the short semigroup of the next function, starting from one. Skipped times use the sure event. All intermediate functions are bounded by one and satisfy (11). Fresh upper events are independent across steps. For a fixed $m$-step path, Hölder across the three causes and the union bound over assignments give an upper bound
\[
              (3K_0^{\sigma/3})^m e^{-\kappa\sigma\sum_i r_i/3}+o(1)
\]
with $K_0\ge1$. The common-start insertion of [diffusion (11)](../proofs/diffusion.md#6-the-insertion-and-the-physical-rate) may use Cauchy–Schwarz between the insertion event and its suffix, halving the exponent. Only unconditional stationarity of both suffix starts is needed.

To sum, fix $m$ and the two cylinder supports first. Truncate every displacement at $L$. A first jump longer than $L$ must originate within tile distance $mL$ of the starting support, so its total cost is at most $C m(1+mL)^4 |B|p_L$ by the one-step bound alone, with $B$ the starting support. At fixed $L$ there are finitely many paths uniformly in large tori. The additive errors therefore disappear before $L\to\infty$. The exponential displacement sum bounds the limiting reach by $|B|D_0^m e^{-c_0 d}$ with $D_0<\infty$, $c_0>0$ independent of $m$ and $d$, using half the exponent for the net distance $d$ in retained sites and summing the rest in tile units. One can fix the tiling near the origin and distribute any excess width at the far seam. This order of truncation prevents multiplication of an uncontrolled convergence error by the torus volume.

Finally telescope the centered covariance as in diffusion §6 with $J$ insertions. For fixed $d$ and fixed $J$, take the limit just proved for each path of length $1+2j$, $0\le j<J$, and use (14) at $2J\tau$ for the remainder. For caps one the total costs are bounded by $2|B|\sum_{j<J}D_0^{1+2j}e^{-c_0d}$ and $e^{-2J\tau/C'}$. Taking $J$ proportional to $d$ with sufficiently small positive coefficient gives exponential clustering in $\nu$, with some rate $c>0$. This step needs the actual short-path locality estimates. Neither (5) nor the static inequality alone proves such propagation in an arbitrary field.

For the physical implication use time reflection through zero with conjugation and reversal of oriented time links, and the buffered gauge-invariant polynomial cylinders $f$ of [retained band §1](../proofs/retained-band.md#1-inputs-and-spaces). Apply clustering to the reflected and $j$-translated readings of $f-f\circ S$, with the shift taken forward on observables. Separation is $jD_k-O_f(1)$ at fixed $k$. The positive spectral integral of $(1-x)^2 x^j$ for the unit-time contraction is at most $C_f e^{-cD_kj}$. This removes the stationary atom and excludes $(e^{-cD_k},1)$ by positivity and density. Under the matched whole-word inclusion and its full-support hypotheses the physical edge is at least
\[
       \ell_0^{-1}\min\{cD_k,3D_k/(8X^2)\}
\]
in every covered character. The [character factor](retained-factor-audit.md#2-ordinary-stationary-information-and-the-product-lift) and tail triviality already force a single observable character on this refinement. Nonzero finite excitations and identification of the continuum fields remain separate requirements. No equality of the stochastic and physical generators is used.

## 6. Controls and prior art

* A half-mixture of two smooth strictly positive product laws with different one-site means has uniformly good component inequalities, but volume-order component KL. The phase label itself carries at most $\log 2$ forward information. This tests why the reverse comparison matters. A bounded nearest-neighbor interaction at coexistence permits even a deterministic boundary bound for swaps, so the boundary estimate alone cannot exclude multiple phases. A critical nearest-neighbor law likewise need not have exponential decay. Dropping an independent gapless sector from the retained readings would violate the required whole-band inclusion.
* [Wolf, Verstraete, Hastings and Cirac, (2)–(3)](https://arxiv.org/pdf/0704.3906v2#page=2) give classical and thermal mutual information area estimates. [Scalet et al., Theorem 1](https://arxiv.org/pdf/2103.01709#page=4) bound maximal Rényi information for commuting thermal Hamiltonians by the norm of the cut interaction. Here there is no supplied deterministic boundary norm for the logarithm of the forced signed sum. [Van Erven and Harremoës, Theorems 9, 19 and 21](https://arxiv.org/pdf/1206.2459) cover Rényi data processing, weak lower semicontinuity and increasing coordinate algebras.
* [Chazottes and Redig, Theorem 3.1 and Proposition 4.2](https://arxiv.org/pdf/2112.11326v1#page=5) separate distinct translation-invariant laws by relative entropy density under Gaussian concentration. The position-dependent weights and projection onto the full tail in (9) avoid a spatial invariance assumption on the reference or the individual components. [Wang, Corollary 1.3](https://arxiv.org/pdf/1305.4460#page=6) requires irreducibility, supplied here on a positive atom of the closed form. The norm derivative in (14) is [Gross's argument](https://doi.org/10.2307/2373688) with the displayed localized error. External papers are cited as references only. No priority claim.

The outstanding dynamical input can therefore be posed on one limiting reference, subject to separate review of the extensions. Finite-volume inequalities with constants diverging in period do not supply (10). No conclusion here identifies distinct tunings or unrelated subsequences.
