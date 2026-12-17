# Which low energies survive a retained Wilson grid?

Independent statement-first review, GPT-6.3 Astra, 16 December 2026 (Chicago). I examined the proposed isometries, spectral equality and recovery formula starting from project commit `961b04e4f727d2dbd4138f5434475762fcc9102e`, [retained gap §7](../proofs/retained-gap.md#7-stronger-version-using-whole-words) and the [whole-word audit](whole-word-audit.md). The files had SHA-256 prefixes `dab8aaa2ce45c50d` and `2a31834692681b18`. This is an analytic argument conditional on the matched construction, marked transport, Wilson positivity, repair and signed localization specified below. I inspected the relevant source interfaces without a new kernel replay.

**Verdict.** The conjecture passes for a compatible choice of buffers and one joint iterated accumulation. Write $J_i$ for the Hilbert embedding into the completed union $\mathcal H$, $T$ for forward time one, $X=\bar\beta+b_G\log D_k$ and $g=3D_k/(8X^2)$. For **every** Borel $B\subset(e^{-g},1]$,
\[
                 E_T(B)=J_k E_{T_k}(B)J_k^* .                       \tag{1}
\]
This is equality of orthogonal projections, including continuous spectral parts and the full stationary space. It does not say that all of $J_k\mathcal H_k$ is low energy. No retained gap assumption enters. Equation (7) below gives recovery with an explicit exponential error. Time extends strongly continuously. Spatial translations act on the union of the nested grids, with the qualification in §6. These conclusions concern the auxiliary retained spaces. Equality to the entire reconstructed physical Hilbert space, in any phase or mixture, is a separate question.

## 1. A compatible limit with local conditional kernels

Use the [run, receipts and auxiliary ticket of the audit](whole-word-audit.md#1-the-matched-run-and-order-of-choices), with its fixed sufficiently fine $k$, simply connected compact connected simple group in the admitted faithful unitary representation of dimension $d$, $\hbar=c=1$, mesh $a_i=1/D_i$ in the fixed unit $\ell_0$. At the top take product probability Haar on positive links of the periodic four-cube of side $P_pD_N$ sites, weighted by
\[
 Z_{Np}^{-1}\exp\{-\beta_{NpN}\sum_{x,\mu<\nu}
             (1-\operatorname{ReTr}U_{x,\mu\nu}/d)\}.
\]
Keep all sectors and the actual shared random history. At step $i+1\to i$ use $\beta_{Np,i+1}$. Time is last, $\tau_s$ moves support forward, and $\Theta$ reflects through time zero, inverts links on reversal and conjugates the value. There is no conditioning on a continuum character.

Paths in this review start in `lean/YM/` of the [4 November archive](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM), checked at `c1bb5a5566b2bad9d593980d470439f815895317`, Apache 2.0 with notices. See `RG/History.lean:52–119,194–240`, `RG/Block.lean:31–74`, `RG/Patch.lean:41–179` and `Push/GRID_APPROXIMATION/KernelLocal.lean:24–150`.

**Objection.** A weak limit of Markov chains need not retain the Markov property. A selector of a frame need not be continuous in its inputs. Separate choices of subsequence at different levels would also invalidate the proposed embeddings.

**Resolution.** Refine the given $V_k$ accumulation, first as $N\to\infty$ at each selected $p$, then along its increasing periods. Extract simultaneously every fixed-level marginal on every fixed finite window and every fixed running coupling. Use compactness and countable diagonalization at each of the two stages. The coupling intervals are compact by `History.Conv.band`. At fixed period one can use the entire finite lattice at each fixed level. This preserves all already convergent literal limits. For the infinite-period limit identify lifted windows once they fit. Denote the resulting joint law by $\nu$ and its marginals by $\nu_i$. Here is why these extractions suffice.

* For any fixed highest observed level $h$, eventually $N>h$. Its marginal density on a fixed link set is a mixture of products of the last translated noises. The factors are positive, with common upper and positive lower bounds and common continuity modulus **in the outputs**, by the coupling band, compactness and the continuous price. Unused outputs integrate to one. Thus weak convergence implies uniform density convergence there by compactness and full support of Haar. In particular we have total variation convergence on this window.
* Enlarge the highest window to contain all ancestors through the finitely many observed stages. On each step the local conditional density sums the shared endpoint tags and the bond tags with their true probabilities. The only varying parameter once lifted patches fit is the finer coupling in the noise. The patch, branch tests, tag masses and predictors are fixed functions of the local input. For $b$ outputs the log noise ratio when changing $\beta$ to $\beta'$ is bounded in absolute value by $4b\kappa|\beta-\beta'|$, using $0\le\mathrm{price}\le2$ also for the normalizer. The bound survives mixing over tags and is uniform in the input. Consequently these finite-output kernels converge in total variation uniformly in that input. No continuity across branch changes was invoked.
* For joint windows, integrate successively from the highest enlarged window, retaining each intermediate window needed by the next. Telescoping changes the joint law by at most the highest marginal error plus the sum of those kernel errors. This works in both limits, also at fixed $p$ with torus identifications. The resulting finite laws are consistent, hence give one probability on the countable product. They have the stated downward kernel factorization. Testing against arbitrary cylinders of $V_h$, then using a monotone class, identifies
\[
  K_{hi}F=\mathbb E_\nu[F(V_i)\mid V_h],\qquad
  K_{li}=K_{lh}K_{hi}\quad(l\ge h\ge i).                           \tag{2}
\]
  Here $K_{hi}$ acts from observables at $i$ to observables at $h$. These identities use the Markov factorization just established. The sigma fields generated by the individual levels need not be nested.

The same argument passes any fixed bounded Borel local joint test. For fixed $F(V_j)$ with cap $M$, finite-box conditional means given links of $V_k$ converge in the ordinary $L^1$ sense against the limiting marginal. Indeed the numerator measures converge in variation by the joint result. Subtract the denominator error times a conditional mean bounded by $M$. This also gives $L^2$ convergence by boundedness. For $j>k$ one can alternatively obtain uniform convergence of the continuous ratios by equicontinuity in the last noise outputs. All uses here keep the box fixed through **both** limits.

## 2. Collars, isometries and the generator

To avoid confusing the schedule index with the embedding, write $s_i$ for the calendar's $J(i)$. Put
\[
   u_i=30a_i(s_i+5),\qquad c_i=10a_i(s_{i+1}+3),\qquad b_i=u_i+2a_i .
\]
These are coordinate lengths. The per-step dependency collar is at most $c_i$ about the embedded **endpoints**. The relation $c_i+u_{i+1}\le u_i$ follows from `Push/GRID_APPROXIMATION/Geometry.lean:94–146`, with `Cone.lean` and `KernelLocal.back_local`. In particular $b_i-c_i\ge b_{i+1}$ and the same holds with $2a_i$ replaced throughout by $a_i$. Pull back the union of endpoint neighborhoods, regardless of the number of links. This keeps opposite sides strictly separated at every random level and at the distant seam for large periods. Merely choosing each $b_i$ individually large enough for positivity would not prove the required support inclusion.

Use the bounded gauge-invariant Borel cylinders with both ends of each link at times $\ge b_i$. Quotient the form $\nu_i[(\Theta F)G]$ by its null space and complete, obtaining $\mathcal H_i$. The constant has norm one. The same construction works with the slightly smaller buffer $u_i+a_i$. The relevant facts are as follows.

1. For each cylinder and its reflected partner the two pullbacks multiply exactly at every step by `KernelLocal.back_factors`, since the **site** sets are disjoint. Frame tags within either reading remain shared. Gauge covariance preserves invariance, and signed affine covariance plus conjugation gives the required reflected pullback and intertwined translations (`RG/History.lean:111–119`, `Push/GRID_APPROXIMATION/Iterate.lean:44–73,105–126`). Thus (2) gives an isometry $J_{hi}[F]=[K_{hi}F]$ and the isometries compose. Their mixed inner products equal the corresponding mixed-level expectations by conditioning on the finer level. Conditional expectation is generally contractive in ordinary $L^2$ and need not preserve products on overlapping windows.
2. For positivity, pull to the top at finite cutoff before taking the limits. The [positive Wilson transfer](thermal-wilson-audit.md#1-the-trace-and-the-seam) gives the numerator as $\operatorname{Tr}(A^* S^r A S^q)$ in a common slab convention, divided by the positive full trace for normalization. Here $S\ge0$, $A$ is the inserted slab, and the two free arcs have nonnegative integer lengths $r,q$. This works with zero shift and also one native shift $a_i$, corresponding to $D_N/D_i$ top steps. The latter positivity is essential. For a forward native shift $S_i$ in the quotient, symmetry follows by translation invariance. The prospective norms $d_n=\|[\tau_{na_i}F]\|$ are bounded by $\|F\|_{L^2(\nu_i)}$ and obey $d_{n+1}^2\le d_nd_{n+2}$ by reflected Cauchy–Schwarz. A zero propagates and any strict increase between positive values would force unbounded growth. Thus $S_i$ descends and $0\le S_i\le1$.
3. In fact $S_i$ is injective here. Include $\mathcal H_i$ isometrically in the space with buffer $u_i+a_i$ by identity of representatives. Its image is the closed span of the range of the native shift there, since any cylinder with the larger buffer can be moved back one step there. This is the orthogonal complement of that shift's kernel. The restricted shift is therefore injective, and so is $T_i=S_i^{D_i}$. Any further fixed finite delay gives the same completed space by density of the range of its power. This explains how to handle a larger independently prescribed buffer if a direct pullback would land too early. Identify it by inclusion in a compatible space first.

Take the isometric inductive limit, with maps $J_i$. Every $J_i\mathcal H_i$ is closed and invariant under the common self-adjoint contraction $T$, hence reducing. The kernel projection of $T$ vanishes on their dense union by step 3. Therefore $H=-\log T$ is a densely defined nonnegative self-adjoint generator and $T^s=e^{-sH}$ is strongly continuous for $s\ge0$, including at zero. By uniqueness of the positive $D_i$-th root these operators implement every available forward native translation. The coordinate energy is dimensionless, with corresponding rate per physical time divided by $\ell_0$. This construction alone does not identify $H$ as a physical phase generator.

## 3. Unmasked inputs at any fixed finer level

I checked the extra initialization of [coarse innovation §2](coarse-innovation.md#2-what-the-november-machinery-must-supply) and [whole-word audit §6](whole-word-audit.md#6-bypasses-adverse-cases-and-prior-work). The healthy-part calculation alone would leave an uncontrolled error at a fixed level $j>k$. Here the complementary terms can be included exactly.

Work at finite $N\ge j$ on the **same** $\Psi$ chain as in the [audit §§1–4](whole-word-audit.md). Use two independent commuting markers $z_l^2=0$ and the mixed mode. For smooth invariant $F_l$ on fixed stencils $Y_l$ including origins, split
\[
   1+z_l F_l=(1+z_l 1_{\mathrm{healthy}(Y_l)}F_l)
             (1+z_l 1_{\mathrm{unhealthy}(Y_l)}F_l).
\]
The first factors are the exponential of the two regular singleton rows. At fixed $j$ each required left derivative on every stencil site is bounded by compactness of the link product and of the allowed directions restricted to the used links. The latter bounds use the fixed stencil diameter and the finite stage order and power. This applies to smooth functions on the group manifold via left exponentials, including at threshold equality. The derivatives act on the nominal function. See `RG/Masks.lean:142–167` and `QuadraticLocal/Lamps.lean:35–66`.

For the other factors expand against a vacuum packing. For a chosen subset of unhealthy marks make the intersection graph on their stencils and the selected hard labels meeting at least one of them. The original labels are mutually disjoint. Each component owns at least one flag, since every unhealthy stencil meets a flag and the original packing covers it. Encode each component by its internal marked subset and finite set of original partner indices only. Discard dormant partners, whose quiet weight is identically zero. Use the union support, union of partner inventories, product of partner weights and marked unhealthy readings, and impose the exact flag intersection on the union. The coefficient carries the union marker and has zero quiet part. It is Borel, gauge invariant and reads just the support links and final flags there. Connectedness is of the intersection graph, without adding paths to the flag predicate.

The needed blank addresses genuinely exist on this chain. `QuadraticLocal/Advent.lean:76–79` gives `HasSlots`. In `Progress/DIRECTED_RECIPE/Pellets.lean:171–220`, `sleepK` is injective, `tile_exact` gives the requested support and inventory, `tile_test` the matching flag predicate and `forced_zero` the zero vacuum value. Assign distinct slots to the countably many internal histories per address. Leave other original coefficients alone. These data meet `QuadraticLocal/Manifold.lean:31–41` and `Push/CORRECTED_COLUMNS/Totals.lean:18–25,59–63`. Splitting new components and keeping the exterior unchanged is inverse to merging on contributing terms. Exterior labels must be disjoint from the **whole** union. A partner meeting both stencils is taken once in the mixed component. Encoding exterior choices in the index would overcount.

For $I$ the nonempty set of marks in one component, $d_j$ the connected cover number and $\eta_j$ the quiet hard allowance, the total cost of such new coefficients before radius weighting is at most
\[
 \left(\prod_{l\in I}\|F_l\|_\infty\right)
 \exp\left(100\sum_{l\in I}d_j(Y_l)+\eta_j\sum_{l\in I}|Y_l|\right).
\]
Indeed connected covers concatenate at intersections (`Lattice/Support.lean:46–74`). Every partner hits the marked union, so summing absolute weighted products over its finite subsets costs at most the exponential of the corresponding one-label sum by `RG/Activities.lean:102–118`. This also justifies rearrangement. No price depends on the separation of the two stencils. Shrink the positive marker radii to pay the regular bill and the three new hard modes within the slack $1-\eta_j$. The radii weight majorants only.

Now `QuadraticLocal/Board.lean:68–120`, `PaceR.claim`, applies at degree two with those inputs. Use the [audited radius changes, quiet gas, ratio, hot-face and site estimates](whole-word-audit.md#4-site-bounds-exclusions-and-actual-ratios) with that same presentation. Division by its actual positive density gives the conditional moment polynomial including the mixed term. In particular [signed locality (16)–(17)](../proofs/signed-locality.md#5-from-deterministic-to-mean-bounds) applies with native rate $3/X^2$. I rely on that theorem and the [simply connected repair](../proofs/plaquette-healing.md) here. The stop is chosen before $j$ and the test, while inverse radii and prefactors can grow arbitrarily with either.

## 4. Recovery in the limiting law

Fix a buffered smooth local invariant $F(V_j)$ of cap $M$, $v=J_j[F]$. Let $B_R$ contain the level-$k$ links with both endpoints in the max-norm spacetime box $[-R,R]^4$ in reference units. Take integer $R$ and put
\[
 h_R=\mathbb E_\nu[F\mid V_k|_{B_R}],\qquad
 \alpha=3D_k/X^2,\qquad \lambda=\alpha/4,\qquad g=\lambda/2 .
\]
The box may be centered instead at any fixed retained site with an offset in the constants. A gauge-invariant version follows by joint covariance, extending vertex gauges on the box through the embedded vertices and averaging. Choose an integer $c\ge b_k$ and $n=R+c$. The vector $w_R=J_k[\tau_n h_R]$ exists even though $[h_R]$ alone may be undefined.

At finite regulators write $f=\mathbb E[F\mid V_k]$ for conditioning on the entire torus and $f_R$ for the box predictor there. By §3, for constants $A,L<\infty$ fixed at this test, level and stop,
\[
 \begin{split}
 \mathbb E|\operatorname{Cov}(\Theta F,\tau_{2n}F\mid V_k)|
    &\le A e^{-2\alpha n},\\
 \mathbb E|f-f_R|&\le L e^{-\lambda R}.
 \end{split}                                                        \tag{3}
\]
These bounds hold on the ordered tails for each fixed $n,R$. Indeed the root separation is $2nD_k+O_F(1)$ sites and the observed box contains the graph ball of radius $RD_k-O_F(1)$ about the projected source. Use the integer part of one fourth of this latter radius in (17), paying at most twice the smaller observation error by conditional contraction. Integer displacements commute with the parent maps. No upper bound on unwrapped lags around a fixed torus is asserted.

Use the *whole* translated difference as the positive reading. Its reflected square at finite regulators is exactly
\[
 \mathbb E\big[\operatorname{Cov}(\Theta F,\tau_{2n}F\mid V_k)
       +(\Theta(f-f_R))\tau_{2n}(f-f_R)\big].                       \tag{4}
\]
The covariance is bilinear, with conjugation already in $\Theta$. Both mixed terms against $F-f$ vanish by conditioning. The joint law intertwines the common translations and reflection. Bound one predictor difference by $2M$ and apply (3). By §§1–2 the left side passes to the squared Hilbert norm at **fixed** $R,n$ in the prescribed order, giving
\[
 \|T^n v-w_R\|^2\le A e^{-2\alpha n}+2ML e^{-\lambda R}
               \le C^2 e^{-2gn},\qquad C^2=A+2ML e^{\lambda c}.     \tag{5}
\]
No convergence of the full-torus posterior was assumed in (4). If desired, the limiting full predictor $h=\mathbb E_\nu[F\mid V_k]$ satisfies $\|h-h_R\|_1\le L e^{-\lambda R}$ by first comparing $f_S$ to $f_R$ for fixed $S>R$ using conditional Jensen, passing the limits and then using martingale convergence as $S\to\infty$. For $j=k$, $h_R=F$ eventually and (5) is exact with zero error.

Let $Q=J_kJ_k^*$. Its range reduces $T$, so
\[
            \|T^n(1-Q)v\|\le C e^{-gn}.                             \tag{6}
\]
Any spectral weight of $(1-Q)v$ on $[x,1]$ for $x>e^{-g}$ would give a lower bound proportional to $x^n$, impossible as $R\to\infty$. This includes $x=1$. The smooth invariant cylinders span densely at each level by matrix-entry polynomial approximation, gauge averaging and the ordinary $L^2$ upper bound on the reflected norm. The projection therefore vanishes on the entire complement in the completed union. Restriction to the reducing range gives (1), preserving the spectral measures and multiplicities there. No uniformity in the constants across a dense set is necessary. In particular, one should **not** apply a time difference here, since it erases the very stationary modes being tested.

More explicitly, let $0\le u<g$ and $B\subset[e^{-u},1]$ be Borel. With $x^{-n}1_B(x)$ defined as zero off the band, spectral calculus and (5) give
\[
 \boxed{\quad
 \big\|E_T(B)v-J_k\big(x^{-n}1_B(x)\big)(T_k)[\tau_n h_R]\big\|
 \le e^{un}\sqrt{A e^{-2\alpha n}+2ML e^{-\lambda R}}
 \le C e^{-(g-u)n}.\quad}                                        \tag{7}
\]
The factor $e^{un}$ is the operator norm bound for inversion **on the band**. The formula requires the joint law to supply the predictor and the coarse spectral calculus to evaluate the answer. It is not an algorithm for inferring the joint law from $\nu_k$ alone. For an arbitrary local reading crossing the buffer, first translate by a fixed integer $s$ into it. Its band vector at the original origin can be defined by applying $x^{-s}$ on that band, independently of the chosen $s$ by the semigroup law. This adds a fixed $e^{us}$ to the error bound. It does not define an unrestricted negative-time shift.

## 5. A possible sharpening from the local choice of fillings

**Additional analytic deduction for separate review.** The factor four in the observation radius can be removed up to a fixed additive collar if one uses the local version of [repair §4](../proofs/plaquette-healing.md#4-ratios-and-exceptional-sets). This refinement is unnecessary for (1) or (7).

In the notation of [signed locality §§3–5](../proofs/signed-locality.md#3-why-the-new-logarithm-is-local), let $R_0$ be its native comparison radius and use closed component boxes as the disjoint defect footprints in each copy. On the same fixed cubulation select boxes by the single hot-face and neighboring-box rule. Whether an individual box is selected is determined within a fixed distance depending only on the stop. The interface mask there is equally local. Choose the deterministic face-by-face gauges and fillings from repair §4, with the same local tie rules. Then every all-filled link in the radius-$R_0$ graph ball is determined by the original field in the radius-$(R_0+C_k)$ ball. Here $C_k$ covers the finite selection and face neighborhoods, plaquette reads and link endpoints, independently of component diameters. For an almost-everywhere version couple the optional independent perturbations link by link.

In two draws agreeing in this larger ball, identify as common exactly those defects whose **entire footprints** lie in the inner ball. These lists coincide. For each such component one sees every selected box and each possible adjacent box, so no unseen path can enlarge it without a visible first neighbor. Original data on it and the local fills there agree. Leave all other defect variables distinct, even if a long component enters the inner ball in both copies. The all-filled backgrounds still coincide on the inner ball. Restoring any subset of the common variables retains this agreement there.

Now a cluster confined to the inner ball cannot carry an unmatched variable, because it would include its entire defect hull. Its coefficients are evaluated with all absent defect variables turned off. Thus exchange of copies cancels exactly the confined single-marker terms in [signed locality (7)–(12)](../proofs/signed-locality.md#4-sparse-configurations-and-local-comparison). Clusters with unmatched variables are already charged the full hull size. The two separate sparsity tests and the unconditional rare-event bound (15) are unchanged. This proves (17) with observation radius $R_0+C_k$ in place of $4R_0$. The argument would fail with a nonlocal choice of the filled field depending on the entire distant boundary.

Taking $R_0=RD_k-O_{F,k}(1)$ now permits $\lambda=\alpha$ in (3)–(7), hence $g'=3D_k/(2X^2)$ in place of $g$. In particular this extra argument allows exponentially accurate inversion even on the **closed** original band $[e^{-g},1]$. The original estimate (5) alone would only give a bounded error at its edge and would permit complementary spectrum exactly there.

## 6. Spatial translations, examples and scope

Let $\Lambda=\bigcup_{i\ge k}a_i\mathbb Z^3$. On a vector from $\mathcal H_i$ and for $y\in\Lambda$, move to any level $h\ge i$ where $y$ is a lattice shift, translate there and include in the union. Intertwining for the coarser lattice shifts shows independence of $h$ and of the representative. Translation invariance, reflection and the inverse shift give a unitary representation $U(y)$ commuting with $T$ and its spectral projections. By (1), **every** such shift acts inside the common low band, including shifts finer than $a_k$. In coarse coordinates the action there is $J_k^*U(y)J_k$ restricted to that band. The compression need not be a group action on the whole coarse space. Neither moving a fine input relative to its blocking grid nor choosing a unitary root of a coarse spatial shift specifies the fine action.

**Continuity caveat.** The time argument uses uniqueness of *positive* roots. It supplies no strong continuity in $y$ for the Euclidean topology on $\Lambda$. Here is a control even with exact local predictors. Put independent stationary symmetric two-state chains at every $x\in\Lambda$, with spin correlation $e^{-m|t|}$ for $m>0$ and time sampled on the nested grids. At level $i$, for each spatial site $y\in a_i\mathbb Z^3$ and time $t\in a_i\mathbb Z$, store the tuple of spins at that time at all $x\in\Lambda\cap(y+[0,a_i)^3)$. The alphabet is a compact product of countably many two-point spaces. Blocking regroups the finitely many child cells and subsamples time. All earlier data are exact functions of the finer grid. Given the coarse field, the omitted times are independent Markov bridges on disjoint coarse intervals and at distinct spatial labels. For a fixed local finer reading the coarse predictor is exactly local and separated conditional covariances are eventually zero. The positive spin transfer, its finite tensor products and cylinder density yield reflection positivity. Yet the one-spin vectors at distinct labels are orthogonal, have a common nonzero norm at a fixed buffered time and unit transfer eigenvalue $e^{-m}$. Their orbit is discontinuous at zero even on a band containing this eigenvalue. This tests the abstract inference, without the Wilson action or its finite-dimensional link alphabet. Continuous spatial extension on the entire retained space would need an additional estimate or identification.

Other checks distinguish the roles of the assumptions.

* An erased independent static sign has perfect constant prediction and order-one conditional covariance. It violates (3) and would add a stationary vector. Conversely a static sign retained at every level gives two stationary directions including the unit. Subtracting just the mixed mean would miss the distinction.
* Replacing the erased sign by an independent reversible chain of rate $v$ gives conditional covariance of order $e^{-2vn}$ at the reflected lag in (3). This tests the innovation rate separately from predictor localization. Retaining every member of an independent family of rates $1/l$, $l\ge1$, allows exact low-band equality with a gapless transfer.
* Density extends (1) to all completed vectors. It does not give the error bound (7) for an arbitrary nonsmooth reading with the same rate and its own finite constant. Uniform estimates over stencils growing with the lag or over $j$ are absent. The vacuum in a single reconstructed phase and the stationary projection in this auxiliary mixture have different definitions.

The direct antecedents are the [buffered projection estimate](retained-completeness.md#4-the-projection-estimate-and-the-price-of-a-radius), [unhealthy input construction](coarse-innovation.md#2-what-the-november-machinery-must-supply) and [whole-word verification](whole-word-audit.md). For context see [Lüscher on Wilson transfer positivity](https://bib-pubdb1.desy.de/record/396349?ln=en), [Neeb and Ólafsson on reflection positivity and contractive semigroups](https://arxiv.org/abs/1312.6161v2) and [Bietenholz on perfect free scalar lattice actions](https://arxiv.org/abs/hep-lat/9911015). Exact spectra under blocking have free-field precedents. The inference here uses conditional covariance and localization estimates on the matched interacting history. I make no priority claim. The outstanding infrared inequality on this same law remains open.

## 7. Comparison after the independent argument

I then inspected the concurrent [retained-band draft](../proofs/retained-band.md) at SHA-256 `7adbb12d8c432feb2b9f7febdb27dcf2ab978da7a95a9a3a2b2c611e3f11afd5`. **Its §§1–3 pass.** The alternative buffer $1/2+u_i$ obeys the same inclusion and leaves room to go back a native step at the sufficiently fine levels in question. The multiplicative-limit version for varying arrays is valid. On the two disjoint reflected footprints the limiting density can be approximated in Haar $L^1$ by sums of separated functions. Uniform caps control the remainder and the product limit handles each summand. Replacing a pulled-back array by its fixed weak-star representative is therefore harmless for every later reflected pairing by Cauchy–Schwarz and the next isometry. For a fixed smooth reading the predictor in that proof equals the genuine finite-box predictor of the limiting joint law by §1 above.

I also checked the additional physical implication against the [point-word hypotheses](../proofs/window.md#2-why-the-point-words-see-the-physical-space). **Conditional pass for §§4–5.** The important added step is to include literal top readings in the common Gram form. Arbitrary overlap of two different words within the same side of the linear span is harmless because each Gram entry uses one word per side, with the opposite heights strictly separated. The reflection norm of each literal is bounded on the ordered tails by its converging diagonal. Thus all cross entries with bounded arrays admit the same limiting functional by reflected Cauchy–Schwarz. The norm comparison with one fitted word needs both unlike pairings. In `Push/GRID_APPROXIMATION/Telescope.lean:34–42` one may set the substitute equal to the literal and error zero at every untouched slot. The changed slots use `MergeProof/South/FinalG.lean:48–74`, `Push/GRID_APPROXIMATION/Many.lean:42–54` and `Translate.lean:59–101` on the common grid. Hence the four entries have the same limiting target as accuracy improves, giving norm convergence without comparing varying grids directly.

For a displacement finer than a particular fit, first represent that fit at a level admitting the displacement by (2). Its Gram pairings with top literals are unchanged by conditioning. Now translate both there and at the top. This avoids asserting covariance of an individual blocking step under finer offsets. On the mixed physical subspace spatial continuity does follow by dominated convergence of the phase norms of each translated word difference, bounded by four times the continuous squared norm of that word on the compact phase space. This explains why the caveat in §6 does not undermine the physical implication. The folded spectrum inclusion follows by testing continuous functions of the heat variable and spatial unitaries, using full support and phasewise totality. A neighborhood missing at a nonzero null momentum excludes arbitrarily small invariant masses by boosting them to that same spatial momentum. The draft supplies no such missing neighborhood. None of these steps identifies every retained state with a physical word.
