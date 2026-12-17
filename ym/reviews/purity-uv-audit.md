# Thermal rank at a common bare coupling

**Independent audit by GPT-6.3 Astra, 16 December 2026.** I checked [the scalar proposal](purity-rg.md) at SHA-256 `0411783ef6f8e31587495c6cfc0f819ac3ba00fe7f71338ec7a76dc45dd61cf7` on project revision `7ccf703`. I saw the proposed arguments. This is an analytic review with source inspection and one small numerical check. The new estimates below need independent review.

**Verdict.** The two-cube reduction, the exact normalization and the objection to separate tuning hold. I find no fixed-physical-size upper bound independent of the cutoff in the cited results. Section 2 below controls the full scalar *before* a kinetic reset under explicit matching assumptions. The first missing step for iteration is to propagate the matched regular **and forced** input lists, on the calibrated schedule, through the reset. There is also a different way to get an unconditional but still divergent bound for the actual Wilson trace.

* For sufficiently large $\beta$, spatial side $s$ in sites, $s\ge\lfloor\beta^{1/4}\rfloor$, and time $u\ge\lceil\beta^{1/16}\rceil$, the argument in §§3–6 gives
  \[
       \log\operatorname{Tr}[(T/\lambda_0)^u]
                    \le C_G s^3\beta^{-3/16}.
  \]
  This saves a power of $\beta$ over a bound proportional to slice volume. It discards a very high energy tail at fixed physical time. The bound on the remaining number of states still grows with the cutoff.
* At shorter times $1\ll q\ll\beta^{1/16}$ the same calculation gives $\log\operatorname{Tr}[(T/\lambda_0)^q]\sim(\dim G)\pi^2 s^3/(45q^3)$ and $-\log P(q,s)\sim(\dim G)\pi^2s^3/(24q^3)$. The times here shrink in physical units on the tuned run. These are estimates of actual unmodified periodic integrals. The proof retains the time circle, including its holonomy, and uses no local total-variation limit.

## 1. The comparison and the original scalar

Use a fixed faithful compact matrix group $G\subset U(d)$ of positive Lie dimension $h$, in particular each group in the question with simple nonabelian Lie algebra. Use probability Haar, one positive link per site and axis, inverse on reversal, and one face per site and pair of axes in increasing order. The action is $\beta\sum v(U_f)$ with $v(g)=1-\operatorname{ReTr}(g)/d=\|1-g\|^2/2$ and the corresponding real normalized Hilbert–Schmidt metric. The torus is periodic and untwisted. Reflect through a spatial slice with conjugation and reversal of time links. Use the complete gauge-invariant slice space with all flux sectors. The [ordinary transfer](electric-test.md#1-the-two-derivatives) $T$ uses two spatial half-weights and gauge averaging of the temporal convolution. Positivity follows also by writing each temporal weight as the restriction of a positive Gaussian kernel on matrices, commuting with the simultaneous gauge action. Its continuous strictly positive kernel gives a simple top eigenvalue $\lambda_0>0$. Normalize by that eigenvalue, retaining the top level in every trace. No projection onto an infinite-volume phase enters.

Use physical time per step $1/D_N$ in the fixed reference unit, first $N\to\infty$ at each parent period $P_p$, then the prescribed period subsequence. On *every* auxiliary rectangle for this pair $(N,p)$ take $\beta=\beta_{Np}$ from that parent. Put $f(q,s)=\log Z(q,s,s,s)$, $X(q,s)=f(q,s)-q\log\lambda_0$ and $F(q,s)=2f(q,s)-f(2q,s)=-\log P(q,s)$. Ordinary positive trace powers at all integer lengths $\ge2$ give
\[
  0\le X(q,s)\le F(q,s)=2X(q,s)-X(2q,s)\le 2 X(q,s).
\]
The log partition per site $b$ decreases separately in each period because $Z^{1/q}$ is the $\ell^q$ norm of a single spectrum when the transverse sides are fixed. Rotations supply all directions. For integer $l\le\min(q,s)$, $B\ge\max(2q,s)$, $l\ge2$,
\[
  F(q,s)\le 2qs^3[b(l,l,l,l)-b(B,B,B,B)].                    \tag{1}
\]
At $q=l,s=B=2l$ the right side is $16\log Z(l^4)-\log Z((2l)^4)$, the negative log of the total ratio in [Grover §III](https://arxiv.org/pdf/2611.07400v1#page=4). The one-direction test can be easier. The reverse estimate from one directional factor is unavailable by this argument. In particular time $l$ on side $l$ is a different test. See the [equal-side control](purity-cube.md). A bracket of admitted physical cubes is needed for any use of (1) with the cited cube construction. No integrality of their ratio is needed.

I inspected the cached [4 November Lean archive](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) (Apache 2.0 with notices, paths below relative to `lean`) and [15 November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf) (no separate license found for the PDF). The following distinctions matter.

1. `YangMills/WilsonLattice.lean` lines 11–53 and `CutoffTrajectory.lean` lines 30–40 use a single cube side and two-index bare coupling. `YM/RG/History.lean` lines 155–241 supply the exponent $V_m v_m$ minus costs, the gas multiplier, a shared path array, unnormalized start, exact Markov push, running band and fixed coarse endpoint. `YM/RG/Block.lean` lines 40–74 retain the joint likelihood and one penalty normalizer per positive output bond. `YM/FullVolume/Arc.lean`, `Rods.lean` and `Cross.lean` give a retained interval for each $(N,p)$ covering common **coarse** readouts. The shooting of manuscript Lemma 16.2, pp. 196–197, also permits period dependence.
2. At identity, the regular costs vanish and only the empty forced family contributes. This is the statement of `flat_density` in `YM/SectorNext/VACUUM_NORMALIZATION/Stripped.lean`. With $V_m=(Q D_m)^4$, $L_m=D_m/D_{m-1}$, $\rho_m$ the unnormalized push, define $I_m=\int e^{-V_m v_m}\rho_m$ and $s_m=v_{m-1}-L_m^4v_m$. The start has $v_N=0$. Telescoping gives
   \[
    D_N^4 b((QD_N)^4)
       =\sum_{m>k}^{N} D_{m-1}^4 s_m(Q)+Q^{-4}\log I_k(Q).          \tag{2}
   \]
   Here and below a fourth power in the argument of $b$ or $Z$ denotes four equal sides. The stripped estimate $|\log I_k|\le C_k V_k$ at a fixed admissible stop follows from p. 197. The lower estimate uses positivity of the genuine push outside the no-flag test ball as well as the bound inside. A signed gas with only an absolute budget would not justify that lower estimate. See `YM/Vac/Shelter.lean` and `YM/FullVolume/Scalar.lean` lines 68–143. The latter proves the loss of the raw integral and divergence $v_k\to-\infty$ at fixed $k,p$ on the selected histories. This says nothing about the signed difference in (2).
3. For the manuscript representation, let $V=V_{m-1}$ and $B_0$ be the flat truncated precision with identity completion. Let $\mathcal L$ denote the logarithm (12.14) of the unrestricted regular gas at flat output. Equations (11.3)–(11.4), (11.9) and (12.14) give directly
   \[
   s_m=-4\log Z_{\kappa\beta_m}
     +(3L_m^4+1)\log[j(0)(2\pi/\beta_m)^{h/2}]
     -\frac{\log\det B_0}{2V}+\frac{\mathcal L}{V}.                \tag{3}
   \]
   There are $4V_m-(V_m-V)$ non-tree bonds. The coefficient of $\mathcal L$ in (3) is positive, so $z=-\mathcal L$ in the proposal. The determinant ratios, frozen chart factors and fine flagged components with *empty output inventory* are inside the component expansion. The clipped output base vanishes at identity. Subsequent scalar extractions and failed-indicator corrections must reproduce (3), with no extra copy of the identity costs. `Ledger.lean` lines 53–64 and 89–108 in the normalization directory require `Counter`, including `scanned` and `compiled`, and further summability hypotheses. This interface alone does not exhibit these data for the chosen history.
4. The disk in §19 controls the normalized interactions and kinetic error. Corollary 18.5 and Theorem 19.1 exclude the additive constant. Page 213 uses a one-link zero-free calculation. The common lists on pp. 206–208 are at **fixed period**. The files `YM/WilsonCoeffUV/Thermo/VacuumCalculus.lean` and `YM/WilsonCoeffUV/Winding/Vacuum.lean` concern formal coefficients at fixed orders. No estimate here allows us to discard the factor $D_{m-1}^4$ on the differences in (2).
5. The sensitivity argument of [§3](purity-rg.md#3-a-quantitative-obstruction-to-separate-tuning) works. There are $3V_N-3$ eliminable plaquettes by `YM/Next/RANK/Axial.lean` and $3V_N+1$ free links after tree fixing. The one-link chart bounds and these two counts give $f=-(3h/2)V_N\log\beta+O_G(V_N+\log\beta)$. Convex secants at $\beta/K$ and $K\beta$ for sufficiently large fixed $K$ give $-f'\asymp_G V_N/\beta$ when $\log\beta=o(V_N)$. An independent change on one cube at comparable couplings thus generally requires accuracy $O(\beta D_N^{-4})$ to cost $O(1)$ in (2). Correlated changes would need their own cancellation argument.

## 2. How far the one-step scalar comparison goes

**Conditional estimate from the manuscript's absolute expansions.** This step uses the stated component majorants, including their support reserves, not just the final norm bound of Theorem 7.1. It applies before the local curvature conversion. Write $n$ for the smaller output side in sites and $r$ for the coarse covering radius. Use identical kernels, cutoffs, local choices, lifted canonical paths, chart conventions and running input $\beta_m$ on the two tori. Allow the incoming additive constant to differ. Suppose the incoming regular and forced labels agree as translated lifted lists, with their functions and all eligibility tests, for fine cover numbers at most
\[
  H=\left\lfloor\frac{n}{1000(2r+1)}\right\rfloor .
\]
Each remaining incoming family obeys its own full norm bound. For sufficiently large $n/r$ compared with the fixed local stencils, the following estimate holds with the fixed-stage reserves of §§10–12
\[
 |s_m(Q)-s_m(Q')|
    \le C_L(1+r+\widehat\beta_m+\Upsilon_m)^{C_L}
       \left(e^{-a H}+e^{-a_{\rm in}H/4}\right).                    \tag{4}
\]
Here $a>0$ can be any common spare output exponent allowed in the determinant and connected sums. The subscript $L$ allows dependence on all stage data. The matching assumption is an input to (4).

* In the flat determinant, use the same repeated tree by the unit-Jacobian argument preceding (11.3). In (10.24) the zero-residual diagonal is a principal window logarithm. For large enough periods it agrees **exactly** after translation. For the other terms use the determinant bullet of Proposition 10.7, pp. 127–128. It controls the absolute hit sum after weighting by $e^{a d_r}$, even after integrating absolute resolvent envelopes. Thus the per-site error from $d_r>H$ is bounded by twice the hit bound times $e^{-aH}$. This avoids tracking the condition number of the full flat matrix along a changing schedule. It uses the determinant bullet, not the quadratic-Gaussian bound (10.25) alone.
* In the two connected sums mark every use of an incoming label with fine cover number $d>H$. The growth of the projected cover in (11.7) and (12.1) spends at most $a_{\rm in} d/2$ of its exponential weight up to fixed overheads. Charge an additional factor $e^{a_{\rm in}d/4}$ in the **majorant of the occurrence**, leaving $e^{-a_{\rm in}d/4}$ for old-cover polynomials. This is a bound on the original Mayer terms. It does not change their exponents or their predicates. In particular $|e^{-E_i}-1|\le |E_i|e^{|E_i|}$ charges the original bounded exponential only once. The incoming forced weights enter multiplicatively and keep the seed incidence condition. The same hit estimates with altered fixed constants apply in the two positive tree recursions (12.11)–(12.14), after the stipulated smallness delays. Undoing the factor costs $e^{-a_{\rm in}H/4}$ on every logarithm term using at least one unmatched input. For an exponent bounded away from zero the polynomial absorption uses only fixed-stage constants. This use of the projection reserve avoids taking a small tail in its own incoming norm.
* For the remaining logarithm terms with union cover number $>H$, use the output tree reserve and the first exponential in (4). For a cluster with cover number $\le H$, the entire connected covering union lifts uniquely after fixing one hit at the origin. Its diameter is at most $(2r+1)H$, with room for the final one-plaquette reads. The same lift works in both directions, including for any smaller proposed cover. The fine projected reads lie over those same cells. Incoming lists used here have their own small fine lifts. Repeated path visits and repeated labels are retained. On the local enumeration of Lemma 11.1, pp. 145–147, all seed, eligibility, overlap, covariance-window and tag decisions then agree. In particular the Gaussian integral is over the same marginal, and unused tags contribute mass one. An overlap graph in (12.14) has the same multiplicity and factorial. The complete path sums use true lengths for absolute convergence, even on small supports. For the per-site sum, split each term equally among the sites of its nonempty support and sum contributions hitting the origin. This removes any ambiguity about orbit sizes. No short contribution survives subtraction. The first two terms of (3) cancel, proving (4).

The argument also applies to the pre-conversion regular logarithm with its good-domain derivatives through the orders paid in (12.13)–(12.14), measured with a smaller output weight. The comparison here means matching the short cluster lists and charging the long tails separately on each torus.

**Perturbation at a fixed step.** With the extra disk assumptions of §§18–19 one may add $C_L(1+r+\widehat\beta_m+\Upsilon_m)^{C_L}\Delta$ to (4). Take $\Delta$ to be the sum of the absolute difference of running inverse couplings and the norm difference of the short input lists in the common normalized $(E/\delta,K/w)$ norm. Require the short lists to transport isometrically as lawful data on both tori with the same supports and predicates and norm at most $1/4$. For this assertion the fixed paths and local recipes are unchanged. First omit all the long incoming labels on each torus. Every changed cluster in the original logarithm uses at least one omitted label by the local enumeration, so the marked estimate above pays this removal. Transfer one truncated list to the other torus. On a single torus interpolate the two truncated lists and inverse couplings along their segments. The absolute two-tree estimates on the complex balls in §19 bound $\mathcal L/V$ there by a fixed-stage polynomial, by summing hits and dividing by $V$. In the physical displacement coordinates of pp. 213–214, hard arguments stay fixed and Gaussian factors vary holomorphically. The dominated regular cluster sums thus obey Cauchy's derivative bound along each list direction with radius $1/2$ for a unit normalized direction, and along the inverse coupling with the inscribed disk radius from §19. Only the regular logarithm at flat **output** is needed. The first two terms of (3) have real derivative bounded by $8\kappa+h(3L_m^4+1)/(2\beta_m)$ by the one-link price bound $0\le v\le2$, and the flat matrix is fixed. Integrating these estimates proves the asserted error. There is no logarithm of the full interacting partition function on a complex disk in this step.

A simultaneous application over a schedule requires the displayed prefactor and inverse exponents to be controlled there. For example, if the logarithm of the prefactor is $o(H^{1/2})$ and both exponents are bounded below, for fixed physical cube brackets $D_{m-1}^4$ times (4) is summable with a tail tending to zero. This is a comparison of the entire one-step scalar, including the interacting part, whenever its matching hypotheses hold.

**First unresolved transition.** Even starting from one bare action, the next inputs are the *post*-conversion arrays. A short output can depend on many remote coefficients after summing the affine Hessians into $\epsilon_{\rm kin}$ and reusing that number in the base, clipping and masked terms on pp. 187–189. A second example is an attachment whose old indicator is shrunk. Its failed part must remain on the union in the forced list. One must synchronize the lifted short recipes at startup and prove a uniform perturbation bound through these operations on the selected family. Within one torus the disk bounds permit Cauchy comparison of nearby normalized lists. They do not identify labels on another torus. A specific way to test the remaining step is to use an independent scalar parameter in place of $\epsilon_{\rm kin}$ **only in the last attachment formulas**, compare identical short histories at that common parameter, then bound the variation by the positive merger estimates on a disk in this parameter. This would need the same support and derivative reserves after every merger and a bound on the true parameter mismatch. I have not verified that joint statement for the calibrated history. In particular, a fixed-period convergence theorem or a new choice of extra delays does not by itself cover the numerical schedule of the original witness.

I find the flat Hessian readout in [§4](purity-rg.md#4-same-torus-calibration-to-winding-accuracy) sound as a same-germ check. On a small lift, constant single-color link increments are a gradient on every link read by a label. Thus its restricted Hessian kills the constant vector. Pairing against minus half the squared transverse displacement gives the affine test by expanding the square. The normalized direct and row terms give one, the loop terms zero by `metric_zero` and `loop_jets` in `YM/RG/PathActions.lean`, and the remaining short terms vanish by `RegularFamily.vanish`. The stated polynomial loss on wrapping terms suffices. This calculation can check the running coefficient of a complete germ. It cannot recover the discarded additive constant, or identify forced coefficients from flat derivatives. The source theorem in `YM/Integration/ActualRunKineticGerm.lean` likewise has a same-run line-equality premise. I do not infer that new choices of schedule or block kernel enjoying additional reserves represent the same Wilson calibration.

## 3. A direct Wilson estimate with time kept periodic

**New argument for review, independent of the RG assumptions.** Let $\beta$ be sufficiently large and $M=\lfloor\beta^{1/4}\rfloor$. Partition the spatial torus of side $s\ge M$ into open boxes $B$ with integer sides $m_i\in[M,2M]$, cutting every wrap, even for one interval. Keep time periodic with $2\le q\le M$. There are $b_0\le s^3/M^3$ boxes. In each spatial box let $v_B,e_B$ count vertices and edges, and let $\lambda_j>0$ be the scalar eigenvalues of the spatial curl squared $d_1^*d_1$ on the orthogonal complement of gradients, with multiplicity. Write
\[
 \omega_j=\operatorname{arcosh}(1+\lambda_j/2),\quad
 c_\beta=j(0)(2\pi/\beta)^{h/2},\quad
 A=3s^3\log c_\beta-\frac h2\sum_{B,j}\omega_j,\quad
 \Phi(q)=-h\sum_{B,j}\log(1-e^{-q\omega_j}).
\]
Here $j(0)$ is the density at zero of Haar measure in orthonormal exponential coordinates. The estimates to prove are
\[
 |f(q,s)-qA-\Phi(q)|\le C_G q s^3/M,\qquad
 |X(q,s)-\Phi(q)|\le C_G q s^3/M.                              \tag{5}
\]
The pressure comparison in (5) has a common term $qA$ with a specified normalization. In particular one may subtract at different times on the same spatial partition. The error is a boundary cost plus an explicit nonlinear error. Using cubes cut in time as well would lose the leading thermal correction.

### Exact gauge choice and Gaussian comparison integral

On $B$ take a rooted spatial tree, the same at each time. Gauge those links and all but the last temporal root link to one. This fixes a spanning tree on the cylinder. Haar measure on the other links and on the translated cut links remains product Haar, by conditioning on the tree. Denote the remaining root holonomy by $g$. Write temporal links as $W_{k,x}g_k$, with $g_k=1$ except $g_{q-1}=g$, and $W_{k,o}=1$ at the root $o$. For fixed $g$ this is Haar translation at the other vertices. In the small chart use spatial logarithms $a_k/\sqrt\beta$ and logarithms $b_k/\sqrt\beta$ of $W_k$, with the fixed entries zero. There are $q e_B$ scaled free Lie algebra vectors and one unscaled Haar variable $g$. The spatial link on the far side of a time face is conjugated by $g_k$. The quadratic energy in scaled units is exactly
\[
 Q_g=\frac12\sum_{k\bmod q}\big(\|d_1a_k\|^2+
       \|a_k+d_0b_k-\operatorname{Ad}_{g_k}a_{k+1}\|^2\big).      \tag{6}
\]
Here $d_0 b(x,y)=b(y)-b(x)$. The small chart is never assumed for $g$ in the upper bound.

Let $J_B(g)$ be the unrestricted Gaussian integral of $e^{-Q_g}$ with Lebesgue measure and factor $(j(0)\beta^{-h/2})^{q e_B}$. If $D$ is the spatial incidence with the root column deleted and $U$ embeds the chord coordinates with tree entries zero, then $|\det[U,D]|=1$ by tree elimination. For $\Pi$ the orthogonal projection off gradients, the map $\Pi U$ onto the transverse space has absolute determinant $\det(D^*D)^{-1/2}$ in orthonormal coordinates. Thus the Jacobian converting chord measure to transverse measure cancels the determinant from each $b_k$ integral. The remaining kinetic term is the difference squared on transverse space with one color twist. The curl has no transverse zero mode since $B$ is contractible.

For an eigenphase $\theta$ of the orthogonal adjoint action the scalar time determinant is
\[
 \prod_{l=0}^{q-1}\!\left(\lambda_j+2-2\cos\frac{2\pi l+\theta}{q}\right)
       =2(\cosh(q\omega_j)-\cos\theta).
\]
Factor each entry using $e^{-\omega_j}$ and the roots of $z^q=e^{i\theta}$. The formula includes $q=2$ with its two based time faces. Taking the real determinant via complexification with all phases counted gives
\[
 J_B(g)\le J_B(1)=c_\beta^{q e_B}
          \prod_j e^{-qh\omega_j/2}(1-e^{-q\omega_j})^{-h}.       \tag{7}
\]
The holonomy integral costs at most its Haar mass one in this upper estimate. Simply setting $g=1$ in the *original* integral would not give the claimed equality or its lower bound.

## 4. Upper bound using the true periodic marginal

I use only the following exact finite-lattice moment input from the [thin rectangle proof, §§1–3](wilson-strip-moments.md) and [independent check](wilson-strip-audit.md), read at respective hashes `22bfc66760a10ed15dc3d42f4a85433b0db2ea332dfa17b1b5f8ed9013c27539` and `49a8d01322445ef4ea780ca6f02cba3b6754076784bcfd53b86908a31de6fcab`. For each fixed $p\ge2$, every based $1\times l$ rectangle with $l$ at most its period satisfies
\[
    \big\|\|1-U_{1\times l}\|\big\|_{L^p}\le C_{d,p}\sqrt{l/\beta}.
                                                                    \tag{8}
\]
This is an inequality on the original Wilson torus, including short time periods. At revision `b2d500e` the strip statement and its moment derivation still have this form. The proof transports a direction with the two long sides, compresses the angular variable to polynomials through the desired even moment order and bounds the differentiated trace by Gaussian Fourier positivity and Schatten Hölder. The endpoints impose the constant angular projection. No factorization or Gaussian distribution of the Wilson links is assumed.

For the upper estimate choose the tree of coordinate-ordered paths from the corner of $B$. A spatial chord in this gauge is a product of a bounded number of conjugated thin rectangles. Indeed insert the differing unit step in the ordered path and move it past the later coordinate runs. A temporal $W_{k,x}$ compares the link at $x$ with the root link along two copies of the same ordered path on adjacent slices. It is a product of at most three such strips, also across the temporal seam because we removed the root holonomy on the right. The estimates are insensitive to the dependent conjugations by bi-invariance. Thus each of the free chart candidates has $L^p$ distance from one at most $C_{G,p}\sqrt{M/\beta}$. The actual face chord has $L^p$ norm $O_{G,p}(\beta^{-1/2})$.

Let $\nu_B$ be the actual cylinder marginal in the gauge-fixed variables. On the event $\mathcal G_B$ that all those candidates lie in the fixed small chart, form (6). The bad probability is at most $C_{G,p}qM^3(M/\beta)^{p/2}$ by the union bound. Taking $p=16$ makes this $O_G(M^{-20})$. Conditioned on $\mathcal G_B$, all bounds on the required fourth moments hold with a fixed extra factor. For a face let $a_*$ be the maximum of the four **unscaled** log norms in its product, after conjugating the far spatial link when needed. Its linear circulation is $l_f$. By the matrix product expansion,
\[
  |v(U_f)-\|l_f\|^2/2|\le C_G(\|1-U_f\|a_*^2+a_*^4).
\]
The expected absolute difference after scaling by $\beta$ is at most $C_G(M/\sqrt\beta+M^2/\beta)\le C_G/M$ on this event by Cauchy–Schwarz. The log Haar density relative to $j(0)$ costs $O_G(\sqrt{M/\beta})$ per variable in mean. In particular the total error on the cylinder is $O_G(qv_B/M)$.

Here is the entropy step which avoids bounding an unweighted bad integral relative to a tiny partition function. For the cut spatial links write $H$ for their Haar integral of the exponential of minus the crossing action, conditional on all internal links. With $\pi_B$ product Haar on each set of free group variables including $g$, $S_B$ the internal unscaled action, and expectation under the true law, subadditivity of entropy relative to product measure gives
\[
  f(q,s)\le \mathbb E\log H+
      \sum_B[-D(\nu_B\Vert\pi_B)-\beta\mathbb E S_B].             \tag{9}
\]
Indeed the joint internal density is $H\prod_B e^{-\beta S_B}/Z$. Tree variables integrate out because $H$ is invariant under internal gauge changes accompanied by translations of the cut links. For each cylinder split the entropy at $\mathcal G_B$, paying at most $\log 2$ for the binary entropy. Drop the bad conditional contribution since its entropy relative to $\pi_B$ and its action are nonnegative. On the good conditional law use the estimates above and the Gibbs variational inequality with the Gaussian weight and constant chart density. Its integral over the good chart and $g$ is at most $J_B(1)$ by (7). This yields an upper bound of
\[
 \log 2+\nu_B(\mathcal G_B)\log J_B(1)+C_Gq v_B/M .
\]
The probability can be replaced by one in this bound with another $O_G(qv_B/M)$, since $|\log J_B(1)|\le C_G qv_B\log\beta$ by the frequency bounds in §6.

There are $Q=q(3s^3-\sum_B e_B)=O(qs^3/M)$ cut links. For each oriented spatial interface the parallel cut links are indexed by a connected transverse rectangle times the time circle. Retain the crossing faces connecting them along one spanning tree of that transverse graph. Each retained face involves just two cut links with fixed internal side links. Integrate from the leaves. The trees of different interfaces use disjoint variables, including when a cut wraps to the same box. The single-link integral is at most $C_G\beta^{-h/2}$ by the faithful quadratic chart and compactness. Thus
\[
 \log H\le (Q-3b_0)\log(C_G\beta^{-h/2})
          \le Q\log c_\beta+C'_Gqs^3/M .
\]
The $3b_0$ missing factors cost $O_G(b_0\log\beta)$, which fits since $M=\lfloor\beta^{1/4}\rfloor$. Combining with (7) and (9) proves the upper half of the first estimate in (5).

## 5. Lower bound with the time holonomy retained

Choose a different spatial tree which restricts to a tree on the boundary sphere, rooted at a lower corner. It suffices to take ordered paths in the bottom face, vertical columns over the perimeter, and horizontal runs from one side into the top face interior. Attach the interior vertices along vertical columns from the bottom stopping one step before the top. Every root path has length $O(M)$ with a bounded number of straight runs. Formula (7) is independent of the tree.

Restrict $g$ in each cylinder to $\|1-g\|\le\beta^{-2}$. This costs $O_G(\log\beta)$ in negative log per cylinder. Replacing it by one inside the internal action changes the scaled value by at most $C_G/\beta$ per seam face by the global Lipschitz bound on $v$. In this paragraph use the centered Gaussian of (6) at $g=1$. Let $H_0$ denote its one-color Hessian and $I$ the coordinates remaining after pinning the spatial boundary chords and boundary temporal variables $b$ to zero, omitting every already fixed root or tree entry. The number $k_\partial$ of newly pinned coordinates per color is $O(qM^2)$. The Schur complement on the pinned coordinates dominates the Gram form of the boundary faces alone. Indeed minimizing over the interior cannot affect those faces. The boundary form is positive definite. A zero of the spatial boundary curls is a gradient on each cubical two-sphere, hence zero along the tree-fixed boundary. The time faces then force the boundary $b$ to be constant on each slice and thus zero by its root. This argument uses a time root fixed also at the seam in the Gaussian at $g=1$. The boundary Gram form has integer entries, so
\[
        \det H_0/\det (H_0)_{II}\ge1 .                             \tag{10}
\]
Consequently replacing the boundary coordinates by independent uniform unit balls in scaled Lie coordinates costs at most $C_G k_\partial$ in log Gaussian normalization, before accounting for their action. The latter has expected cost $O_G(k_\partial)$ by bounded incidence and the zero mean of each independent boundary variable.

**Variance check for the pinned interior.** Pinning to zero decreases all linear variances. In the unrestricted Gaussian, the scaled $b$ at a vertex is read by summing the time-face curls along its spatial tree path, because the spatial tree entries vanish at both ends. The covariance of the full linear curls is an orthogonal projection, so this variance is $O(M)$ per color. For a spatial chord its value is the circulation on its tree cycle $j$. The transverse action after integrating $b$ dominates the direct sum of spatial curl energies. Thus at any slice this variance is bounded by $\langle j,\Delta_1^{-1}j\rangle$ for the spatial open-box edge Laplacian $\Delta_1=d_1^*d_1+d_0d_0^*$, using $d_0^*j=0$ here with all vertex columns.

The product basis has sines in the edge direction $i$, cosines in the two others, and eigenvalues $4\sum_a\sin^2(\pi n_a/(2m_a))\ge c|n|^2/M^2$ with $1\le n_i<m_i$, $0\le n_a<m_a$ otherwise. This follows by multiplying the one-dimensional incidence and its adjoint, with mixed terms canceling. For one straight segment the coefficient of a normalized basis vector is bounded by $C M^{-3/2}(M/n_i)$ by a geometric sum. Its inverse-Laplacian quadratic form is bounded by
\[
    C M\sum_{n_i\ge1} n_i^{-2}
         \sum_{0\le n_a,n_b\le 2M}(n_i^2+n_a^2+n_b^2)^{-1}
       \le C M\log(2M).
\]
A bounded number of such segments suffices for the cycle. This proves the stated bound for every scaled chord in the pinned Gaussian too.

Restrict the pinned Gaussian to the symmetric event that all interior logs divided by $\sqrt\beta$ stay in the chart. Its probability is at least $1-C_G q M^3 e^{-c_G\beta/(M\log(2M))}\ge1/2$. Use this conditional law times the independent boundary balls. Relative to the Gaussian integral on $I$, the interior quadratic energy cancels in the exponent. Its cross term with the boundary has mean zero. The **signed** Taylor error of $v$ through degree three has a cubic term with zero expectation by simultaneous sign symmetry and a remainder bounded by $C_G a_*^4$. Thus the mean scaled error per face is at most
\[
       C_G M^2\log^2(2M)/\beta \le C'_G/M .
\]
The absolute log Haar error costs at most $C_G\sqrt{M\log(2M)/\beta}$ per chord, also affordable. Apply Jensen to the exponential of the remaining corrections. Together with (10) and the $g$ restriction this gives a lower bound of $\log J_B(1)-C_G(qM^2+\log\beta)$ on the logarithm of the restricted internal integral.

Finally restrict the gauge-transformed cut links to radius $\beta^{-1/2}$. Every crossing face uses only cut links and boundary links, including the restricted seam holonomy. Its scaled cost is $O_G(1)$, with $O(Q)$ such faces. The cut-link balls give at least $Q\log c_\beta-C_GQ$ in log measure. Summation proves the other half of the pressure bound in (5). This step uses only the probability Haar integral at one bare coupling.

## 6. What survives in the thermal trace

For the open spatial box, set $p_i=\pi n_i/m_i$, $0\le n_i<m_i$. If $k(n)$ of the $n_i$ are nonzero, this mode contributes $(k(n)-1)_+$ transverse edge vectors with eigenvalue $4\sum_i\sin^2(p_i/2)$. Indeed the edge basis above has $k(n)$ choices, and for nonzero $n$ the gradient occupies one. This verifies both the absence of a zero mode and $\omega\asymp |n|/M$ uniformly. With $\psi(x)=-\log(1-e^{-x})$,
\[
  0\le\Phi(q)\le C_G s^3/q^3 .
\]
For instance use at most $C j^2$ lattice vectors in a shell $j\le|n|<j+1$, $j\ge1$, and integrate $x^2\psi(cx)$, finite at both endpoints.

Put $l=\lfloor M/2\rfloor$. Then
\[
 (f(2l,s)-f(l,s))/l\le\log\lambda_0\le f(l,s)/l
\]
by monotonicity and nonnegativity of $X$. The first part of (5) and the bound on $\Phi$ give $|\log\lambda_0-A|\le C_Gs^3/M$. This proves the second part of (5). It compares the *actual* transfer top, with its full volume factor, at the same coupling as the two ordinary traces.

Take $q_0=\lfloor M^{1/4}\rfloor$. Monotonicity gives, for every $u\ge q_0$,
\[
   X(u,s)\le X(q_0,s)\le C_Gs^3 M^{-3/4},
   \qquad F(u,s)\le2C_Gs^3 M^{-3/4}.                            \tag{11}
\]
For $s\sim R D_N$, $u\sim tD_N$ with $R,t>0$ fixed, define the **regulated** energies $E_i=-D_N\log(\lambda_i/\lambda_0)$ on positive eigenvalues. Zero eigenvalues have no thermal weight. For $B_N=s^3 M^{-3/4}$ and any $K>2C_G/t$, eventually
\[
 \sum_{E_i\ge K B_N}e^{-u E_i/D_N}
    \le \exp\{C_GB_N-(u-q_0)K B_N/D_N\}\longrightarrow0.          \tag{12}
\]
The limit uses the logarithmic running of the bare coupling. The constants are uniform in the parent if the shape limits and running comparisons are uniform. This controls a high energy tail in the actual periodic ensemble. The cutoff $K B_N$ itself diverges. For a fixed energy $E$ the resulting count bound is only $\log\#\{i:E_i\le E\}\le C_GB_N+q_0E/D_N$. Thus this argument has no finite uniform rank conclusion, even at fixed physical volume.

In the separate joint limit $q\to\infty$, $q^4/M\to0$, the spatial Riemann sums in rescaled momenta $q p$ give
\[
 \frac{q^3\Phi(q)}{s^3}\longrightarrow
   \frac{2h}{(2\pi)^3}\int_{\mathbb R^3}\!\psi(|x|)\,d^3x
       =\frac{h\pi^2}{45}.
\]
The meshes are $O(q/M)$ for every box. On compact annuli $q\omega(p)$ tends to $|qp|$ uniformly, and away from the coordinate planes the multiplicity is two. Modes on a coordinate plane contribute $O_G((M/q)^2)$ per box by the two-dimensional shell bound. The three-dimensional shell estimate bounds the small ball and large-radius tails uniformly by integrals tending to zero. Expanding $\psi$ in positive exponentials gives the integral. Equation (5) now proves the two asymptotics in the verdict since $2-2^{-3}=15/8$. The scale condition $q^4/M\to0$ is essential for this error estimate. Applying the asymptotic at fixed positive physical $q/D_N$ would violate it.

**Independent numerical check of (7).** Exploratory double precision, NumPy 1.26.4, one BLAS thread. On a spatial $2\times3\times2$ open box with the ordered tree I obtained $v_B=12$, $e_B=20$, nine chords and $|\det[U,D]|=1$. For $q=2,3,5$ and $\theta=0,0.7,\pi$ I compared the log determinant of $K^*K$ with $\sum_j\log[2(\cosh(q\omega_j)-\cos\theta)]$. The maximum absolute difference was $8.53\times10^{-14}$. For reproduction, take $C$ to be the spatial face-edge incidence, $S$ the cyclic forward shift with bottom-left entry $e^{i\theta}$, and use
\[
 K=\begin{pmatrix}
 I_q\otimes CU&0\\
 (I_q-S)\otimes U&I_q\otimes D
 \end{pmatrix}.
\]
The check exercises the root determinant and short-circle factors only. It is neither an enclosure nor a Wilson simulation.

## 7. Prior art, objections and next test

[Chatterjee, Theorem 2.1 and §§9–10](https://arxiv.org/pdf/1602.01222v6) develops the weak-coupling free-energy comparison on boxes for $U(N)$. [The project’s open-box argument](../proofs/maxwell-scale.md) contains the cut-link forest, the boundary Schur complement and entropy comparison. The [quarter-power review](maxwell-quarter-audit.md) also discusses spatial tree choices and fourth moments in the fully open problem. I used those methods with open space and **periodic time**, adding a residual temporal holonomy, a twisted determinant, and extraction of the actual top eigenvalue. The [strip estimate](wilson-strip-moments.md) supplies moments on the same Wilson measure. The local Maxwell convergence theorem is not a premise. The free-gas coefficient is familiar in lattice thermodynamics, for example in [Bringoltz and Teper](https://arxiv.org/abs/hep-lat/0506034v2). No priority claim or inference about an infrared threshold is intended.

The [one-direction criterion](../proofs/purity.md) needs $F(n,2n)\le-\log(.943)$ at a common bounded physical length for its .943 version. This is much smaller than the right side in (11). Even a cutoff-independent finite trace bound would leave the required small deficit open. Two states with energies $0,m_N\downarrow0$ pass a fixed finite rank bound. An extra fixed degeneracy contributes a constant logarithm compatible with (11), and an independent factor with $\exp(o(B_N))$ states at bounded energy could be invisible to normalized local probes and to the leading asymptotic. These are tests of the implication, not Wilson constructions. The trace estimates concern all regulated sectors. No passage from (12) to a positive physical spectral edge, phase uniqueness, or Yang–Mills identification follows.

The direct pressure estimate first loses the desired accuracy at the cost $O_G(qs^3/M)$ in (5). Better estimates of the twisted free determinant alone cannot pay it. On the multiscale route the next test is the post-conversion regular and forced comparison identified in §2, including the coupling fed back into the masks. Proving that on matched witnesses would address accumulation of the ultraviolet scalar. The final finite-scale dynamics would still have to supply the smallness required for the gap.
