# Wilson scores, exterior information and the cost of imposed flux

**Independent adversarial review.** GPT-6.3 Astra, extra-high reasoning, 16 December 2026 (Chicago). Both proposed arguments were disclosed. Intake checkout `4c0803ebd59d530b501e8a9992b5e69d0a7ab743`. The two reports were then uncommitted. Their SHA-256 hashes did not change through checkpoint `a16e1d603cd519d3891d4e7f566b3ae0b317b7b7`.

| Examined text | SHA-256 |
| --- | --- |
| [Q, §6](wilson-centered-quantitative-audit.md#6-proposed-strengthening-by-exact-differentiation-in-the-observed-coordinates) | `5467ddea863f61fd39c4b2f2e9eba41647489020a82a15486cba17e5c82c887d` |
| [H, §§5–6](wilson-interior-entropy-audit.md#5-proposed-improvement-at-a-specified-point-by-correcting-the-observed-derivatives) | `d70ca5c204e83c75cf7015b72fcfcae38f33d3123ced1c60c71105444f39ec15` |

**Disposition.** Conditional pass for both TV estimates, Q's forward relative entropy and mutual information estimates, and H's growing-collar lower bound. I found no loss of power or dimension. H's small-TV regime alone would not cover Q's KL range. The scores apply to the smoothly cut law. The entropy estimate for all group links needs the separate argument for the removed mass. Sections 1–4 audit the submissions. Sections 5–6 propose additional information bounds for independent review, including a bound per unit length of a contiguous bare strip.

I used the active charter, working state, roadmap and [ledger](../LEDGER.md), particularly WM, UV, CL and CS. I accept the [centered comparison](../proofs/wilson-centered.md) and the Wilson inputs conditionally. At intake the centered and [interior entropy](../proofs/wilson-interior-entropy.md) files had SHA-256 prefixes `b9c7fc3ed364` and `c9d814a5d56c`. The [moment theorem](../proofs/wilson-moments.md) had prefix `be92e55316ad`. I checked the use of their estimates, including where stronger probability norms are needed. The score and flux checks are analytic. Section 6.4 includes a small combinatorial regression. No Monte Carlo calculation or formal replay was performed.

## 1. The two powers and the two coordinate systems

Use a compact simply connected simple group of dimension $g$ in a fixed faithful unitary representation, normalized real Hilbert–Schmidt metric, $r(U)=|I-U|$, and $\pi$ the real algebra projection. The four-dimensional unit lattice has one positive copy of each edge and face, inverse on reversal. Freeze exactly tangential boundary links on $B_n=[-n,n]^4\cap\mathbb Z^4$. The free links have probability Haar weighted by $\exp(-\beta E)$ with $E=\tfrac12\sum_f r(U_f)^2$ on the closed box, normalized and unrestricted by sector. Use nats and TV equal to the supremum over events. Fix the chart and a deterministic spanning tree rooted at zero in $B_j$, $1\le j<n$. Constants may depend on the group, representation and chart. For the upper bounds take $\beta$ sufficiently large and $n\ge32a$. Write
\[
 a=\beta^{1/4},\quad m=\lfloor\beta^{1/1000}\rfloor,\quad
 T=\lfloor\min(n/16,a m^{1/16})\rfloor,\quad z=a/T,\quad
 \kappa=\sigma/(8-\sigma),\quad w=z^{2\kappa}.
\]
Here $\sigma\in(0,1)$ is from the interior entropy bound (1). This $a$ is a length in **sites**.

The two proposals balance the same errors. With $R=\lfloor a z^\kappa/2\rfloor$, the nonlinear cost is $O(R^2/\sqrt\beta)$ and the residual average costs $O((a/R)^2(R/T)^{\sigma/2})$ up to smaller terms. The exponents coincide because $-2\kappa+(1+\kappa)\sigma/2=2\kappa$. The half factor leaves $2R\le T$ even if rounding puts $T$ just below $2a$. For $j\le\beta^{1/32}$ we have $w\ge\beta^{-1/56000}$, $j+m=o(R)$ and $R>\beta^{1/5}$. Thus $m^{-1},m/R,m^4 R/\sqrt\beta$ are each $o(w)$. H uses $R$ twice as large and $3R\le T$ only when $T/a\ge4$, sufficient there by the trivial TV bound otherwise. For KL use Q's radius, or reduce H's radius by a fixed factor.

I checked the upgrade to $L^2$ independently. In the ordered frame, each scaled projected face $X_q$ has bounded fourth moment and each link in the test has fourth chord norm $O(R/\sqrt\beta)$ by WM and the path sweeps. The change from transported to ordinary differences costs $O(R/\sqrt\beta)$ in $L^2$ per unit coefficient by Hölder. The quadratic Bianchi remainder costs $O(1/\sqrt\beta)$ there. The Green test has total first-difference norm $O(R)$. For its average, interior entropy (4) bounds the squared $L^2$ norm of each block sum by $C m^4(1+D_{\rm block})$ via the entropy inequality. An overall random conjugation preserves this norm, and the relative rotations cost $O(m^4R/\sqrt\beta)$ after summation. The minimizing deterministic offset has $\sum D_{\rm block}\le\beta D_*(2R)$, yielding Q's bound by Cauchy–Schwarz. H instead sums overlapping blocks, with each face counted $m^2(m-1)^2$ times. The needed weighted second-moment bound also follows from the subset version by decomposing a signed weight into integrals of positive and negative threshold indicators and using Minkowski **after** passing to the $L^2$ estimate. No weighted supremum or fourth moment of a block sum is required. This proves the common error bound in probability $L^2$. The $L^1$ conclusion in the base comparison alone would be insufficient.

Let $S$ be the exact patch two-forms with colors, $C=\operatorname{res}P\operatorname{res}^*$ for the infinite exact projection $P$, and $M$ the ordinary curl after putting zero on the tree. It maps the vector of chord coefficients bijectively onto $S$. Indeed an exact gradient vanishing on the tree vanishes everywhere, and subtracting a gradient sets arbitrary tree entries to zero. For signed fillings $f_i$, the matrix $L$ of rows $(P_S f_i)^*$ satisfies $LM=I$, $ML=P_S$. These identities apply to **linear** cycles. Consequently
\[
 C=P_SC P_S,\qquad \Sigma=LCL^*,\qquad
 M\Sigma M^*=C,\qquad \|\Sigma^{-1/2}L\|\le c^{-1/2}.
\]
The last bound uses $C\succeq cP_S$. I checked the [extension argument, §3](../proofs/maxwell-local.md#3-a-dimension-independent-restriction-estimate), prefix `631a088d593a`. The co-closed primitive costs $O(j)$ by the product path spectrum, while reflection and an edge cutoff of slope $O(1/j)$ give a finite exact extension of norm $O(1)$ times the original norm. Pair with the extension to get the lower bound. Also $\Sigma\succeq c'I$ by bounded incidence and $LM=I$ on chord coordinates with $\|M\|\le C'$. A badly chosen filling outside $S$ cannot be carried through this estimate without the projection.

If $Y$ is the vector of scaled chord logs, H works with $MY$ and Q works with $Y$. In fact $M(CL^*)^*=C$. Thus after correcting the observed derivatives they use the same Gaussian directions and the same Fisher metric under an invertible linear map. This comparison does not identify the nonlinear projected face array $X$ with $MY$. Exact closedness can fail for $X$ even on one three-cube.

## 2. The corrected fields and the sign of the score

Use Q's scaled test field $B_q$ and let $D_l$ differentiate one scaled log coordinate by moving its original nontree link. Write $K=CL^*$, $H_{ql}=B_qY_l-K_{ql}$ and $Q_q'=B_q-\sum_l H_{ql}D_l$. Take $\Psi$ the product over group chords of a smooth factor supported strictly in the log chart and one on a smaller neighborhood, and $\mu'=\Psi^2\mu/(1-p)$ with $p=1-\mathbb E\Psi^2$. On the positive set $Q_q'Y_l=K_{ql}$. I checked three possible derivative losses.

* In the original free-link product the ordered frame's diagonal term is either left invariant or right invariant, because any use of the varied positive edge on the path to its base is a final backward step. The frame field has zero Haar divergence. H's weaker bound also suffices. Each $D_l$ has Haar divergence and speed $O(\beta^{-1/2})$ in the translated chart. Its Gibbs divergence has bounded $L^4(\mu)$ by WM at the incident faces.
* In the loop derivative, summing $O(j^4)$ insertions times a chord sum of $L^4$ size $O(j^5/\sqrt\beta)$ gives $\|H_{ql}\|_4\le Cj^9/\sqrt\beta$. On differentiating again every endpoint frame must be differentiated. A simple ordered path uses the varied link at most once. The insertion formula as an identity of functions therefore gives $|D_lH_{ql}|\le Cj^8/\sqrt\beta$ from the two positions in the product, including the second chart differential. H's sharper diagonal count for its unscaled $Y_l B_{hl}$ also works in raw link variables. There the varied nontree edge occurs only once in its own chord walk, and each insertion frame incurs at most one additional occurrence.
* The correction to minus the Gibbs divergence has **plus** terms $D_lH_{ql}+H_{ql}\operatorname{div}_\mu D_l$, and the change of measure adds $-2Q'_q\Psi/\Psi$. The denominator cancels in the squared tilted integral and $|Q'_q\Psi|\le Cj^8/\sqrt\beta$ by the constant observed derivative. With $O(j^4)$ coordinates the resulting $L^2(\mu')$ cost is $O(j^{13}/\sqrt\beta)=o(w)$. One must integrate the smooth unnormalized squared weight through its zeros.

Put $S'_q=-\operatorname{div}_{\mu'}Q'_q$. Then $\|S'_q-X_q\|_{2,\mu'}\le Cw$. In H's coordinates the Taylor errors in each component of $MY-X$ are $O(j^{10}/\sqrt\beta)$ in this norm. Indeed the observation-tree links in the ordered frame have loop chord norms $O(j^5/\sqrt\beta)$ in $L^4$, the log-to-face remainder is quadratic, and switching the face frame costs at most $O(j^5/\sqrt\beta)$ against a scaled face. Alternatively Q compares with an exact linear curl first.

For $Z=MY$ and its tilted law $\nu$ on $S$, the integration by parts identity is
\[
 \int C\nabla_S h\,d\nu=\mathbb E_{\mu'}[h(Z)S'],\qquad
 C\nabla_S\log(d\nu/d\Gamma_S)(Z)=Z-\mathbb E_{\mu'}[S'\mid Z],
 \quad \Gamma_S=N_S(0,C).
\]
All components are tested, including the null space, where the conditional right side vanishes. The density is smooth and compactly supported in the chart by conditioning off the nontree variables and changing each of these coordinates. Conditional Jensen and $C\succeq cP_S$ cost $C'j^4 w^2$ in the squared covariance-weighted score. The Gaussian logarithmic Sobolev inequality, applied on $S$ after whitening, bounds forward KL by half this. Mixing with $\epsilon\Gamma_S$ and using lower semicontinuity justifies densities with zeros. The result transfers back through $L$. Pinsker, or H's square-root Poincaré argument, gives the common TV order $C j^2 w$ before removing the cutoff. This dimension factor is the square root of the number of faces. For $j>\beta^{1/32}$ the TV bound is trivial.

## 3. Full group law, the discarded set and exterior data

Removing the tilt costs at most $p$ in TV by convex decomposition. The fourth-moment union bound gives $p\le Cj^{24}/\beta^2$ uniformly, small enough both for TV and for entropy. A second-moment estimate by itself would not justify Q's discard cost. The common failure mark is harmless for TV. A Gaussian with no mass at that mark generally gives **infinite** forward KL for the marked statistic.

Take the single reference $Q_j$ in Q, using the same tree for every exterior. Its chords are the correlated Gaussian readings exponentiated after division by $\sqrt\beta$. Append independent Haar tree links and undo the gauge. For $j\le\beta^{1/32}$ I get
\[
                 D(P_b\Vert Q_j)\le C j^4w^2                                      \tag{1}
\]
for the full law $P_b$ of all internal group links with any prescribed outer tangential data $b$.

To check absolute continuity, condition off all nontree links. The conditional action oscillation times $\beta$ is at most $C\beta j^4$, by incidence. Haar translations to the chords preserve this bound on log density relative to Haar. The normalized discarded law has density at most $e^{C\beta j^4}/p$ if $p>0$. Conversely $\Sigma\succeq cI$ and $\|\Sigma\|\le Cj^{14}$, the latter by summing squared filling norms, bound the scaled-down Gaussian density below by $e^{-C\beta j^4}$ on the product of fixed Lie balls covering the group. For a single ball the exponential map is onto by compact connectedness and minimizing geodesics in the bi-invariant metric. Its volume Jacobian is bounded above there. The area formula gives a lower bound by a constant times Haar for the pushforward, even at a cut locus in the sense of measures. Taking products only costs $e^{-Cj^4}$. Convexity and data processing for the good part leave an additional cost
\[
 p\big(C\beta j^4+\log(1/p)\big)=O(j^4w^2),
\]
using $\beta p=O(\beta^{-1/4})$ and $p\log(1/p)\le C\sqrt p$.

Strict interiority matters. Every patch vertex can be gauge transformed while keeping the outer data fixed. The root-fixed gauge group preserves the chords and acts transitively on tree assignments. Averaging the group action gives product Haar on the tree independently of the chords, also for the reference. This proves (1) after the inverse tree change of variables. Conditioning on all incident exterior links of the **patch itself** before invoking that symmetry would be invalid.

Let $\mathcal E$ be everything off the free links of $B_n$ in an embedded bare Wilson specification or a bare Gibbs state, including the tangential boundary. More generally take *any* distribution of exterior data and generate the free links by this kernel. For $A=U_{B_j}$,
\[
 I(A;\mathcal E)+D(P_A\Vert Q_j)=
 \mathbb E D(P_{b(\mathcal E)}\Vert Q_j)\le C j^4 w^2 .                \tag{2}
\]
This is uniform even over priors on the boundary. Conditional probabilities under a Gibbs state agree with the specified kernel almost surely. The specified kernel itself obeys (1) at every deterministic boundary. Reweighting the exterior or conditioning on exterior information preserves the same bound. With any exterior statistic $F$ one also has $I(A;\mathcal E\mid F)\le Cj^4w^2$, even within each posterior mixture for almost every $F$. Interior pins and conditioning on a retained field whose randomization uses the inside are different operations.

Useful consequences include a bound on $I((A_i)_i;\mathcal F)$ by $\sum_i C j_i^4 w_i^2$ if $\mathcal F$ and all previous $A_h$ lie off the free links of the $i$th collar. Apply the conditional form and the chain rule. This works for well separated readings. Arbitrary adjacent readings do not have that property. The common reference does not directly bound pairwise KL between different boundary laws. For example, two binary laws giving one event probabilities $\epsilon$ and $e^{-1/\epsilon^2}$ have small forward KL to the law assigning $\epsilon$ there, but the first-to-second KL diverges. This tests the inference, without claiming those laws arise in Wilson theory.

## 4. Growing-collar obstruction in H

Here $1\le t=n/a\le m^{1/16}$, so the argument must work even below the upper theorem's threshold. Take $g>0$. I checked the following points of potential failure in H's (D).

**Flux and choice of offset.** The vertical sides give $\exp H$ around each complete $12$ plane in $B_N$ for $N=Dn$. The stated background has bounded action, uniformly in $D$. WM (3) thus gives $\mathbb E E(B_N)\le C(1+N^4/\beta)$. In the entropy proof (5) is pointwise in tangential data. Its block packing needs strictly interior vertices, which exist on the full box with the same seam count. The central-half restriction is needed only for an ensuing estimate of the *random* minimum. Here the prescribed competitor bounds that minimum directly. For fixed $D$, $N^4/\beta\le D^4 m^{1/4}$, so after division by $\beta$ the three errors in H vanish, uniformly in $t$. The limiting constant can be chosen independently of $D$ with a threshold depending on it.

Write $k=\lfloor m/2\rfloor$. Each square based in $H_0=B_{N-2m}$ occurs in at least $c m^4$ strictly interior $m$-vertex blocks. Applying entropy test (3) to the **sum** in each block and dividing by that multiplicity gives
\[
 \sum_{z\in H_0}\mathbb E r(W_z)^2
 \le (C/\beta)\sum_x(D_{\rm block}(x)+m^2)
 \le C m^4+C m^2 N^4/\beta .
\]
The second term is $o(m^4)$. In the planar tiling the unit remainder divided by $N^2$ costs $O((m/N)^{1/2}(1+N^4/\beta)^{1/2})=o(1)$. The $O(\alpha N^4)$ possible bases in the outer layer thus contribute at most $C\sqrt\alpha N^2$ to the averaged perimeter bound after the $k^{-2}$ selection factor. Choose $\alpha$ small, then fix $D>8/\alpha$, then take $\beta$ large. This leaves $\sum\mathbb E r(W_z)^2\ge c k^4$ on the deeper set. The second random shift has pitch $k+1$ in vertices, and forces alignment in only the two planar coordinates. Both other coordinates always land in an interval with room for the whole block by the margin. The retained expected sum is therefore at least $c k^2$ for some **deterministic** shift. The two shifts need not agree.

**Preserving the thermal contribution.** On the kept blocks, translated WM and ordered sweeps give $O(k/\sqrt\beta)$ link chords in fourth norm. The sum of face expansion errors over a section is $O(k^4/\beta)$ in second norm, as is the perimeter error. Ordinary signed projected edge terms cancel. Over $O(N^4/k^2)$ sections the squared errors sum to $O(N^4k^6/\beta^2)=o(k^2)$. The reverse triangle inequality in the direct sum of the probability $L^2$ spaces verifies H's (E). The scalar section indicators have norm $k$ before normalization. Stokes makes every section orthogonal to every curl of a one-form with zero tangential boundary. This orthogonality is in a fixed ordinary array space after taking the common frame per block. It does not require stochastic independence.

For a unit curl $v$, the incoming forest leaves $4k(k-1)^3-(k-1)^4$ free scalar variables. The first-axis transport recursion followed by the last-layer second-axis recursion gives the claimed $O(k^2)$ maximum for its primitive $b$, hence $\|b\|_1=O(k^6)$. With $Y=\sqrt\beta\langle F,v\rangle$, $\|Y\|_2=O(k^2)$, the derivative of the energy differs after scaling from $Y$ by $O(k^7/\sqrt\beta)$ in second norm. All incident faces are in the block. Differentiating a framed observable also differentiates its conjugator. That cost after dividing $AY$ by $\sqrt\beta$ is at most $C\|v\|_1\|b\|_1/\sqrt\beta$ in expectation. The frozen product error is at most $C k\|v\|_1\|b\|_1/\sqrt\beta$. Along with the divergence these give
\[
 \mathbb E Y^2\ge \langle db,v\rangle-C k^9/\sqrt\beta
                 =1-C k^9/\sqrt\beta .
\]
This is a raw second moment. Summing over the forest-fixed curl directions costs $O(N^4 k^9/\sqrt\beta)$ and the missing dimension relative to $g/2$ per face costs $O(N^4/k)$. Both are $o(\beta)$ since $N^4/\beta\le D^4m^{1/4}$. H's additional $c\beta$ from orthogonal sections survives. Without a separate thermal argument, the flux by itself could be smaller than the ordinary thermal total.

Since $|\pi U_f|\le r(U_f)$, some deterministic face has expected $\beta r^2$ at least $g/2+c\beta/N^4$. Its radius-$n$ box fits. Average over its exterior and permute axes to extract some deterministic boundary data with
\[
 \mathbb E\beta r(U_{12}(0))^2\ge g/2+c' t^{-4}.                        \tag{3}
\]
By Fourier rank three and symmetry in six orientations the Maxwell second moment is $g/2$. Its scaled-down exponential has squared scaled chord bounded by the squared Gaussian norm. WM for all orders yields a tail $C e^{-cL}$ for the lost expectation on truncating at $L$. Outside a fixed identity chart the scaled squared chord is at least $c\beta$, so giving the mark value $L=C_1\log(2+t)$ works for sufficiently large $\beta$. Dividing the truncated difference by $L$ proves H's TV lower bound. This proves existence of adverse data, not a nonzero center color or a sharp upper exponent.

## 5. Proposed lower bound on information for an adversarial exterior

This section and the next give additional arguments **awaiting independent review**. Write $R=\beta r(U_{12}(0))^2$. For the range of (3) I obtain
\[
        \sup_{\text{boundary priors}} I(R;b)\ \ge\ c t^{-8}.          \tag{4}
\]
There is no logarithmic loss in (4). It concerns a binary prior, without a lower probability estimate for adverse data under the equilibrium exterior.

For low-expectation data take the [periodic comparison (2)](../proofs/maxwell-scale.md), prefix `fecdae7ce066`, on a cubic periodic lattice of side greater than $4n+4$ and $\beta^{1/6}$. A fixed three-vertex-per-axis patch with three prescribed tree edges in the square gives TV $O(\beta^{-1/12})$ by choosing $M=\lfloor\beta^{1/6}\rfloor$. Apply the preceding truncated test at $L=C_2\log\beta$ and use WM by conditioning in the embedded radius-$n$ cube. Thus
\[
 \mathbb E_{\rm per} R\le g/2+O(\beta^{-1/12}\log\beta)=g/2+o(t^{-4}).
\]
Some deterministic boundary for the same $n,\beta$ has at most this expectation. With (3) the two laws $P_+,P_-$ of $R$ have expectation difference $\Delta\ge c t^{-4}$ and uniformly bounded second moments by WM. Give the two input labels equal probability. For $P=(P_++P_-)/2$ and $h=(dP_+/dP-dP_-/dP)/2$, Cauchy–Schwarz yields $\Delta^2\le4\mathbb E_P R^2\,\mathbb E_P h^2$. The two-point entropy function $\big((1+h)\log(1+h)+(1-h)\log(1-h)\big)/2$ is at least $h^2/2$ by its second derivative. Integrate to prove (4). For fixed $n,\beta$ the kernels are continuous in the boundary, so small neighborhoods would also work. Their probabilities under any particular exterior can be very small.

## 6. Proposed information bounds for large interiors and long strips

The following uses (1) beyond its small-TV regime. It bounds **unconditional** information with a distant exterior, uniformly over the choice of exterior law. The length is arbitrary. All constants here are in bare lattice units.

Fix an integer collar radius $h\ge32a$ and write $w_h=(a/T_h)^{2\kappa}$ using $h$ for $n$. For a box $B_j$ allow any prior on the exterior $\mathcal E$ of the free links of $B_{j+h}$. For a rectangular strip $D$ of $J$ consecutive vertices in one direction and fixed transverse side lengths at most $b$ vertices, use the analogous exterior of the rectangle enlarged by $h$ in all directions. Inside use the unrestricted bare specification. These conclusions also hold in larger laws with those conditional kernels. I obtain
\[
 \begin{split}
 I(U_{B_j};\mathcal E)&\le C j^3 w_h\log(2/w_h) &&(j\ge1),\\
 I(U_D;\mathcal E)&\le C_b(1+J\sqrt{w_h}) &&(J\ge1).
 \end{split}                                                         \tag{5}
\]
All observed links have both endpoints inside the indicated set. For fixed short boxes use (2) as well. The strip estimate does not require gaps in the observations. Here are the details, since treating the successive exterior data as arbitrary pins in a local box would not prove (5).

### 6.1. One new piece and its past

Take an integer scale $L\ge2$, $8L\le\beta^{1/32}$ and a rectangular cell of side at most $2L$ vertices contained in the observed set. First suppose $L\ge b$ for strips. Reveal all links internal to the cell together with **one** connector to a vertex $c$ of a previously revealed neighboring cell. Denote this increment by $X$, the past by $W$. At this stage cells are vertex-disjoint and the only previously revealed connectors have both endpoints in old cells. For the first cell omit the connector and choose $c$ a cell vertex. Put $B=B_{8L}(c)$ and let $Y$ consist of the past edges internal to $B$ together with all tangential links of $\partial B$. In the box argument the cells lie on $\partial B_j$, and in the strip argument they are full transverse sections. Thus $c$ has a radius-$h$ box available and $X$ lies deep inside $B$. The Markov property of the original Wilson specification gives
\[
 I(X;\mathcal E\mid W)\le I(X;\mathcal E,W)\le I(X;Y).                \tag{6}
\]
Indeed, conditioning on the tangential links of $B$ separates its free links from everything else. Conditioning additionally on the local part of the past preserves this separation. The rest of the past and $\mathcal E$ are exterior to those free links. No information is charged to revealing the artificial separator in (6) beyond the information it has with $X$.

There is a choice of local tree for which, under $Q_{8L}$, $X$ and $Y$ can be generated from two sets of Gaussian **edge** values on their respective supports, using independent extra randomness on the two sides. To see it, root at $c$ and attach the new cell by the one connector. Use a spanning tree inside the cell. In its complement extend a spanning forest of the graph of $Y$ to a tree of the complement. The complement is connected since each vertex outside the cell has some coordinate outside the cell interval and can continue along that axis to the connected boundary of $B$. For the first cell root inside it and attach its complement by a single edge issuing from the root, choosing an exposed corner as root. In either case every nontree edge of $Y$ has its tree path between endpoints inside its own $Y$ component. Each new internal nontree edge has its path inside the cell. Root stems cancel in **linear** loop sums. Reconstruction of $Y$ uses only tree Haar variables in the complement and, in the first-cell case, the unobserved attachment. Reconstruction of $X$ uses only its own tree variables. Sharing $c$ in the one-connector case therefore costs no common random input. Several connectors at once would defeat this argument.

For the Gaussian input use independent colors and directions of the scalar lattice Gaussian field on edge bases with covariance $G=\Delta_0^{-1}$ in Fourier variables. Its ordinary curl has covariance $P$ by $d_1\Delta_0^{-1}d_1^*=P$. In dimension four the kernel is finite, $|G(x)|\le C(1+|x|_\infty)^{-2}$, and every finite compression is bounded below by $1/16$ since the Laplacian symbol is at most 16. Reading linear cycles from these edges thus realizes the required Gaussian. Exponentiation and the additional independent tree variables are separate channels on the two sides.

Let $P'$ be the actual joint law of $(X,Y)$ and $Q'$ that from this local tree, with $Q^\circ=Q'_X Q'_Y$. By (1), applied in the radius-$h$ cube and then averaged, $D(P'\Vert Q')\le C L^4 w_h^2$. Entropy duality on $\log(dQ'/dQ^\circ)$ gives
\[
 I_{P'}(X;Y)\le D(P'\Vert Q^\circ)
 \le 2D(P'\Vert Q')+\log\int (dQ'/dQ^\circ)^2\,dQ^\circ .            \tag{7}
\]
The last log moment can only decrease under the two channels, by conditional Jensen. For the original Gaussian edge vectors it is twice their mutual information. Indeed whitening each marginal and diagonalizing the cross matrix gives independent pairs with correlations $\rho$, $|\rho|<1$. For each pair direct Gaussian integration gives second moment $(1-\rho^2)^{-1}$. If $C_1$ is their original joint covariance and $C_0$ its block diagonal part, twice the information is $\log\det C_0-\log\det C_1$. Along the segment between the two the inverse norm stays at most 16, the derivative at the block diagonal end is zero, and the absolute second derivative is at most $16^2\|C_1-C_0\|_{\rm HS}^2$. This proves
\[
 I(X;\mathcal E\mid W)\le
 C\left(L^4 w_h^2+\sum_{e\in X,\,f\in Y}
                    (1+|x_e-x_f|_\infty)^{-4}\right),                \tag{8}
\]
where $x_e$ is the positive base of $e$. The argument uses KL to a common reference and its second likelihood moment. A TV comparison of the local laws would not suffice.

### 6.2. Links joining cells

Once three links of an elementary square are known, revealing its fourth link costs at most $C$ additional conditional nats about $\mathcal E$. Here the square lies in the observed region, so its base has a radius-$h$ cube available. Write $W$ for everything so far. Given all other links the conditional Haar density of the fourth link $U$ is bounded by $C\beta^{g/2}$. Indeed the unscaled action depending on that link has uniformly bounded Hessian and a minimum, so its integral over a ball of radius $\beta^{-1/2}$ around the minimum gives the bound. It persists under averaging conditional on $(W,\mathcal E)$. As reference given $W$ take the density proportional to $\exp(-\beta r(U_f)^2/2)$ for the known three sides of face $f$. Its normalizer is at most $C\beta^{-g/2}$ by the identity chart and compactness. Therefore
\[
 I(U;\mathcal E\mid W)\le
 \mathbb E D(P_{U\mid W,\mathcal E}\Vert Q_{U\mid W})
 \le C+\tfrac12\mathbb E\beta r(U_f)^2\le C'
\]
by WM. This last moment is unconditional under the chosen exterior prior. A uniform moment given the three known links and the rest of the past is unnecessary.

Between two adjacent product cells the possible connectors form a transverse rectangular grid. Once one is known, all others can be revealed using this rule along any spanning tree of that grid, since the two parallel internal links of each unit square are known. For four cells meeting in a coarse square the four common corner connectors can be taken as the edges of a single fine square, by using the endpoints of the two consecutive interval pairs in the varying directions and matching all remaining coordinates. Thus three completed coarse adjacencies allow the fourth to be completed at bounded cost per connector.

### 6.3. A contiguous strip

Choose $L=\max(2,b,\lceil w_h^{-1/2}\rceil)$ for fixed $b$ and sufficiently large $\beta$. This meets $8L\le\beta^{1/32}$. Partition the length into intervals of $L$ to $2L$ vertices, allowing just one shorter interval if $J<L$. Order cells along the strip. In the first pass use one connector to the preceding interval at each step. The artificial shell in (8) has $O(L^3)$ links at distance at least $cL$ from the $O_b(L)$ new links. The earlier strip contributes at most $C_b\sum_{r\ge0}(1+r)(1+r)^{-4}$, by counting pairs across a cut along the long axis, including a bounded shift for connectors. Thus (8) costs $O_b(1+L^4w_h^2)=O_b(1)$ per cell. In the second pass the remaining $O_b(1)$ connectors per interface use §6.2. Summing the conditional information by the chain rule proves the strip estimate in (5).

### 6.4. A large box

Given the tangential links of $B_j$, its free links are independent of $\mathcal E$. Thus it suffices to bound the information of this three-dimensional boundary graph. Choose $L=\max(2,\lceil w_h^{-1}\rceil)$, still with $8L\le\beta^{1/32}$. For $j<L$ use (2) in the radius-$h$ box, giving $Cj^4 w_h^2\le C'j^3w_h$. Otherwise partition each axis into its two singleton endpoints and successive intervals of $L$ to $2L$ vertices for the interior. Keep all product cells with at least one endpoint singleton. There are $O((j/L)^3)$, of dimension at most three. Their adjacency graph is the boundary graph of a four-dimensional rectangular grid. The number of between-cell tangential links is at most $C(j/L)^3 L^2$, since each such adjacency has at most two nonsingleton transverse directions.

For (8) the artificial shell contributes $O(L^2)$ by separation. The other past edges are on the original eight facets. Their number within distance $r\ge1$ of a fixed base is $O(r^3)$. Thus the contribution per new base at distance at least $d$ from past edges is $O(1/(1+d))$ by dyadic summation. Cells of dimension at most two and the extra connector cost $O(L^2)$ in total for this term. For a three-dimensional cell, past edges have endpoints outside it. The distance within the facet to the cell sides, up to a unit shift, is a lower bound for distance to earlier edges on this and intersecting facets. The opposite facet is at distance $2j$. At each depth there are at most $C L^2$ new bases. Hence (8) costs at most $C(L^4 w_h^2+L^2\log(2L))$ per cell.

For clarity, a cell ordering with the required connector rule can be built as follows. Take a tree of the first-coordinate lower wall of the coarse grid by ordered coordinate paths from one corner. Add all first-coordinate columns over the boundary of the transverse three-box. At the top wall, add the second-coordinate forest from its lower second-coordinate side to each strictly interior transverse vertex, omitting the last step to the opposite side. These edges give a spanning tree since each new column attaches at exactly one end. Order the cells parent first, using one connector for every tree edge. Complete the tree adjacencies by §6.2.

* In the lower wall, all remaining adjacencies follow by coarse squares. In an ordered path tree the last direction is present on every line. Complete the base slice inductively in dimension and propagate across those lines using squares.
* Propagate all lower-wall transverse boundary adjacencies along the first coordinate, using the known columns. This also completes the boundary of the top wall.
* On the top wall propagate the third- and fourth-direction adjacencies from the lower second-coordinate side up through the penultimate layer, using the second-coordinate forest and the completed boundary. The missing last second-coordinate links now follow by sweeping in direction three from its boundary. Both transverse sides required at every step are known.

Thus every remaining individual link costs at most a constant, including corners and ridges. This avoids paying a bare $\log\beta$ per cut link, which could dominate along a very slowly growing collar. The total is bounded by
\[
 C j^3\big(L w_h^2+L^{-1}\log(2L)\big),
\]
as claimed in (5).

As a finite check I enumerated the coarse boundary graphs with axis lengths in edges $(2,2,2,2)$, $(3,3,3,3)$, $(4,4,4,4)$, $(2,3,4,5)$ and $(5,4,3,2)$. Starting with the indicated tree, I checked connectivity and $|V|-1$ edges and repeatedly included the absent edge of every boundary square missing exactly one. This reached all $208,672,1568,952,952$ edges respectively. The general argument above is independent of this check.

### 6.5. Interpretation and failed inferences

The proposed bounds give vanishing information per boundary area and, for long strips of fixed lattice width, per lattice length as $\beta\to\infty$, $h/a\to\infty$. The information is with the entire distant exterior. They also apply when the exterior is randomized first and then further conditioned using only its own data. The proof conditions on nearby pieces **inside the chain rule** and estimates the resulting costs in the original mixture. It does not assert pointwise conditional estimates for arbitrary interior observations. Such a shortcut could even fail for independent fair bits when the exterior label is their parity.

At fixed $\beta$ the estimates saturate when $T_h$ reaches its cap. A bare strip of fixed lattice width is not a [strip at fixed retained depth](../proofs/coarse-line.md). The latter may require a growing transverse support in parent sites and a diverging number of sites per physical unit. The Gaussian comparison itself allows massless correlations. A hidden decoupled sector, or different phases indistinguishable at the tested resolution, also evade a deduction of a physical gap. There is no time reflection, vacuum selection or identification of a continuum Hamiltonian in these estimates. The missing input for CL is a decay rate in physical separation on the same retained witnesses after the prescribed limits.

## 7. Prior art and scope of sourcing

I checked [Ledoux, Nourdin and Peccati, arXiv:1403.5855v2, (1.1)](https://arxiv.org/pdf/1403.5855v2#page=2) for the Gaussian entropy normalization. [Chatterjee, arXiv:1602.01222v6, §§2 and 9](https://arxiv.org/pdf/1602.01222v6) treats weak-coupling free energy and axial gauge for $U(N)$ with unnormalized trace. [Brennecke, arXiv:2511.07297v2, §1](https://arxiv.org/pdf/2511.07297v2) addresses the Maxwell free-energy constant. These do not supply the conditional joint KL bound used here. [Huffmann and Mittelbach, arXiv:2105.03925v3](https://arxiv.org/abs/2105.03925v3) discuss the classical canonical-correlation representation for Gaussian information. The needed second moment and determinant estimate were calculated directly above. For the local precedents compare [the fixed-ratio extraction](wilson-centered-independent.md#6-sharpness-at-every-finite-positive-ratio), [the flux obstruction](wilson-entropy-interior.md#6-a-flux-obstruction-to-any-uniform-power-of-the-inverse-coupling-alone), [the periodic comparison](../proofs/maxwell-scale.md) and [the retained conditional estimate](../proofs/coarse-shield.md), which conditions on the whole intervening complement.

The arXiv records for Ledoux et al., Chatterjee and Huffmann–Mittelbach link the [arXiv distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/), and Brennecke's links [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No outside text or code was imported. This was a scoped check with no priority claim.
