# Fixed-shape thermal rank and the Wilson vacuum scalar

Independent source review and proposed analytic lemmas, GPT-6.3 Astra, 16 December 2026. The reference question is the fixed-shape version of [the purity test](../proofs/purity.md) at project revision `4839410`. I inspected the [November 15 manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf) and [November 4 Lean archive](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) (Apache 2.0 with notices). Lean paths below are relative to that archive's lean directory. This was a source inspection, with no full build or kernel replay.

**Judgment.** I cannot certify even an arbitrarily large cutoff-independent upper bound from the results examined. The exact scalar is retained, and its single-torus divergence is proved. The missing comparison is between its values per cell at the **same input action**. I give a way to work entirely with cubes, a quantitative obstruction to substituting independently tuned partition functions, a flat Hessian test that removes a source of calibration ambiguity, and a sufficient local estimate for the remaining comparison. I see no contradiction to finite thermal rank. The new derivations below require review.

## 1. Two cubes suffice, including for other shapes

Fix the compact matrix group with simple nonabelian Lie algebra and its faithful unitary realization of dimension \(d\), periodic untwisted Wilson links, probability Haar, action \(\beta\sum_\square(1-\operatorname{ReTr} U_\square/d)\). Use a fixed length unit so \(a_N=1/D_N\). At fixed parent period \(P_p\), take \(\beta=\beta_{Np}\) on **all** auxiliary lattices. Take the mesh limit before any limit in \(p\). Use through-slice reflection with conjugation and oriented-link reversal, one lattice step of physical time \(a_N\), and the full gauge-invariant transfer including flux sectors. With \(u\sim tD_N\), \(s\sim RD_N\) for physical \(t,R>0\), let \(f=\log Z\), and let \(\lambda_0\) be the top one-step eigenvalue on the spatial \(s^3\) torus. The finite-lattice vacuum normalization divides each eigenvalue by \(\lambda_0\). No infinite-volume phase projection enters.

For the ordinary positive trace in [purity §1](../proofs/purity.md#1-scope-and-prior-work) define
\[
 X=f(u,s,s,s)-u\log\lambda_0,\qquad F=2f(u,s,s,s)-f(2u,s,s,s).
\]
Then \(0\le X\le F\le 2X\), since \(F=2X-X(2u)\) and \(0\le X(2u)\le X\). Thus either requested finite bound suffices. For \(h=f/\text{number of sites}\), \(h\) is nonincreasing in each side by monotonicity of the sequence \(\ell^q\) norm of the transfer eigenvalues. For integers \(2\le l\le\min(u,s)\), \(b\ge\max(2u,s)\),
\[
 F\le 2us^3\,[h(l^4)-h(b^4)]. \tag{1}
\]
Here \(h(l^4)\) abbreviates \(h(l,l,l,l)\). For \(u=l,s=2l,b=2l\) this is the known Grover total-purity comparison. No divisibility or spectrum comparison between different spatial sections is needed. In particular, *rectangular RG and its possible anisotropic kinetic reset are unnecessary*. Choose any two fixed admitted physical cube sides \(A,B\) bracketing the shape, with \(l=AD_N,b=BD_N\). For the question of **some** fixed physical shape they can be chosen from the original period list, which need not be dyadically closed. For smaller specified shapes one would need sufficiently small admissible cubes, possibly by stopping at a finer fixed level.

## 2. Exact scalar accounting

For a cube of physical side \(Q\) write \(n_m=QD_m\), \(V_m=n_m^4\), \(L_m=D_m/D_{m-1}\). Let \(\rho_m\) be the unnormalized pushed density, \(v_m=V_m^{-1}\log\rho_m(1)\) and
\[
 I_m=\int e^{-V_m v_m}\rho_m\,dU,\qquad
 s_m=v_{m-1}-L_m^4 v_m.
\]
At the Wilson start \(v_N=0\). The Markov push preserves the integral exactly. On reaching any fixed \(k\),
\[
 \frac{f((QD_N)^4)}{(QD_N)^4}
 =D_N^{-4}\left[\sum_{m=k+1}^{N}D_{m-1}^4 s_m(Q)
                +Q^{-4}\log I_k(Q)\right]. \tag{2}
\]
For an admitted trajectory \(|\log I_k|\le C_k V_k\) with \(C_k\) independent of finer cutoff and period. Equation (1) now only needs an upper bound on the **signed** sum in (2) differenced between \(A,B\). An absolute majorant \(|s_m(A)-s_m(B)|\le C D_{m-1}^{-4-\epsilon}\) suffices, since \(L_m\ge3\). The terminal term costs at most \(2 C_k D_k^4\) in brackets, however large. No summation of an error proportional to the fine volume is allowed.

* Manuscript (7.4), Thm 7.1 pp. 45–47, Lemma 16.1 and end of §16.1 p. 197 give this normalization and the stripped bounds. The lower bound restricts to a no-flag link ball with positive Haar measure. The upper uses the absolute forced sum. In Lean see YM/RG/History.lean:155–241, YM/Vac/Shelter.lean:98–141 and YM/SectorNext/VACUUM_NORMALIZATION/Stripped.lean:67–115. At identity every anchored regular term vanishes and the empty gas contributes one. YM/FullVolume/Scalar.lean:68–143 proves raw partition loss, the stripped lower bound and \(v_k\to-\infty\) at fixed \(k,p\). YM/FullVolume/Cross.lean:83–88 keeps the latter conclusions on a constructed run. Divergence of \(v_k\) on each torus leaves cancellation in (2) undecided.
* For one step with the manuscript's Gaussian decomposition (11.3)–(11.4), (12.14), pp. 169, 186–189, equivalently the **conditional** identity in YM/SectorNext/VACUUM_NORMALIZATION/Ledger.lean:53–64,89–108 and Factors.lean:28–51, write \(V=V_{m-1}\), \(D_g=\dim G\). Then
\[
 s_m=-4\log Z_{\kappa\beta_m}
 +(3L_m^4+1)\log\!\left[j(0)(2\pi/\beta_m)^{D_g/2}\right]
 -\frac{\log\det B_0}{2V}-\frac{z}{V}. \tag{3}
\]
Here \(Z_{\kappa\beta_m}\) is a **one-link** penalty normalizer, \(B_0\) the flat no-hole truncated Gram matrix, \(z\) the residual negative log at identity after the displayed factors (the sum of ReLog.raw at 1 in that Lean formulation). The non-tree link count is \(3V_m+V\). Include the residual determinant chains, integrated connected logarithm, degree-zero terms and every identity-value extraction exactly once. Subtracting a masked \(F_i(1)\) also leaves its failed-mask correction. The Lean theorem assumes its Counter and summability inputs and gives \(|z|\le Va\) for its named local bound \(a\). That bound alone cannot be used for the difference. Equation (2) needs no particular realization of (3).
* The first two terms of (3) cancel at equal **running** \(\beta_m\). Equal bare \(\beta_N\) need not imply that equality. The residual is evaluated at flat **output**. Fine flags and forced components can contribute to it. Dropping all forced input because the output has no flags changes the integral.
* Assumptions 17.3 and Thm 17.4 pp. 200–201 concern the interactions and inverse coupling. Cor. 18.5 p. 210 and Thm 19.1 p. 212 explicitly exclude the vacuum additive constant. The disk estimates and positive trees in §§18–19 are useful local ingredients. No zero-free interacting partition function on a complex disk is asserted (p. 213). Uniform control of normalized expectations cannot restore a discarded scalar.

## 3. A quantitative obstruction to separate tuning

YangMills/WilsonLattice.lean:11–58 uses one common side and a two-index beta. YangMills/CutoffTrajectory.lean:30–39 gives a band. In YM/RG/History.lean:192–231 the shared datum across periods is the path array. The endpoints and drifts constrain the readout but do not identify two bare betas. Lemma 16.2 pp. 196–197 shoots separately at every depth and period. In YM/FullVolume/Arc.lean:40–73 and Rods.lean:34–80, each retained arc covers a common interval of **coarse** targets. This does not by itself put a prescribed parent bare beta on another arc. The advance rule can be used while the input stays admitted, even on a singleton interval. One only needs admission down to a fixed \(k\), with no shooting to the prescribed endpoint there.

**Independent estimate.** Writing \(V=n^4\) for a fine cube, for large \(\beta\) and \(\log\beta=o(V)\) one has constants \(0<c<C\) depending only on the group and realization with
\[
 cV/\beta\le -f'_n(\beta)\le CV/\beta . \tag{4}
\]
Indeed \(f_n(\beta)=-(3D_g/2)V\log\beta+O_G(V+\log\beta)\). For the upper bound retain the \(3V-3\) eliminable plaquettes of YM/Next/RANK/Axial.lean:347–383. Their integral is a power of the single-link integral, which is \(O_G(\beta^{-D_g/2})\) by the faithful quadratic chart and strict cost off that chart. For the lower bound fix a spanning tree and restrict its \(3V+1\) free links to a ball of radius \(c_0/\sqrt\beta\). Each plaquette costs \(O_G(1/\beta)\) and each free Haar ball has mass at least \(c_1\beta^{-D_g/2}\) (compare Thermal.lean:28–57 in the normalization directory). Convexity of \(f_n\) bounds \(f'_n(\beta)\) between the secants to \(\beta/K\) and \(K\beta\). Choose fixed \(K\) with \((3D_g/2)\log K\) larger than twice the uniform extensive error constant plus a margin. This proves (4) without differentiating an asymptotic remainder.

Consequently changing the action on just one cube between comparable betas costs \(\asymp_G V|\Delta\beta|/\beta\) in the raw logarithm. To pay only \(O(1)\) by this substitution needs \(|\Delta\beta|=O(\beta D_N^{-4})\) at fixed physical side. One-loop agreement, even control through each fixed inverse power of beta, is far weaker. This bounds the sensitivity. The actual difference of selected betas could be zero. A joint cancellation could evade this cost but would need proof.

## 4. Same-torus calibration to winding accuracy

The long-wave argument on pp. 530–531, YM/Integration/KineticGerm.lean:16–80 and ActualRunKineticGerm.lean:17–27 compares readouts of the **same germ** on a torus. Its \(O(1/n)\) error times local costs beats coupling powers. For the complete density germ there is a stronger test.

**Proposed lemma.** Take a lawful representation on side \(n\), \(V=n^4\). Fix axes \(\mu\ne\nu\) and a unit color \(T\) in the normalized metric \(-\operatorname{ReTr}(T^2)/d=1\). Let \(H_{xy}\) be the Hessian of \(-\log\rho\) at identity varying only the links \((x,\mu)\) in direction \(T\). Define
\[
 \mathcal B(\rho)=-\frac1{2V}\sum_{x,y}
    \operatorname{lift}(x_\nu-y_\nu)^2 H_{xy},
\]
with shortest signed representatives. The square removes any tie at half-period. For the regular threshold \(\tau\), cap \(\delta\), cover radius \(M\), exponent \(a\), path width \(\sigma\), row cap \(C\) and loop cap \(\Lambda\), for \(n\ge 100\),
\[
 |\mathcal B(\rho)-\beta|
 \le C_G n^{10}\left[
  \tau^{-2}\delta\,e^{-a n/[10(2M+1)]}
 + (|\beta|C^2+\Lambda)e^{-\sigma n/20}\right]. \tag{5}
\]
Increasing the absolute polynomial prefactor is harmless. See YM/RG/Activities.lean:28–35,70–111,134–147, Masks.lean:130–167, PathActions.lean:78–82,145–172,201–229 and YM/Lattice/Support.lean:49–78.

To see this, restrict to the commuting link line in this one color, with independent real parameters at the sites. Near identity all masks are good, the forced gas equals one and the scalar drops out. A nonwrapping regular term sees a single lift about its anchor \(o\). Its Hessian matrix \(J\) has zero row sums. Indeed on the support the constant \(\mu\)-link direction is a gradient of the lifted \(\mu\)-coordinate, extended arbitrarily outside. Gauge invariance gives exact invariance under adding that constant on the abelian slice. For \(b_x=\operatorname{lift}(x_\nu-o_\nu)\) all pair differences on the support agree with the principal differences. Thus
\[
 -\tfrac12\sum_{x,y}(b_x-b_y)^2J_{xy}=b^t Jb=0
\]
by the affine-null condition. A wrapping term needs at least \(n/[10(2M+1)]\) connected balls since the anchor belongs to the support. Each Hessian entry costs at most the term's unweighted derivative bound times \(\tau^{-2}\). The two coordinate derivatives commute, so the ordered left derivatives suffice. Summing the weighted bound over \(V\) anchors, allowing \(V^2\) entries and \(n^2\) for the multiplier, then dividing by \(V\), gives the first error. Absolute derivative bounds justify summation on a common small good neighborhood at fixed torus.

For the direct plaquette and each pair of linearized curvatures the same identity reads the affine quadratic response on its lift. At order two the transports contribute only their identity value. The unit affine test has one unit curl. Summing the full **cover** responses gives \(\beta\) by metric_zero, while loop_jets gives zero for the loop and higher terms have no Hessian. Signed channels give the same unit response. For row pairs and loop atoms of total length below \(n/20\) the pairing agrees exactly with the cover response. In the remaining tail each linear curl involves just four signed links, so both the torus pairing and cover response cost at most \(O_G(1+n^2)\) per coefficient before summing translations and dividing by \(V\). The true-length exponential budgets give the second error. In particular no torus-affine field or analytic continuation between mesh momenta is being postulated.

**Consequence for a second implementation on the parent cube.** A new calculation need not reproduce every chosen decomposition of a fixed density. Suppose it starts at the identical Wilson beta and uses the identical physical block kernels, with possibly different lawful activity decompositions and hence slightly different running betas. The right side of (5) is at most \(e^{-n_m^{1/2}}\) eventually on the selected schedule, uniformly over admitted periods. Indeed \(M_m=O(1+\log^2\widehat\beta_m)\), \(\widehat\beta_m=O(1+\log D_m)\), the support exponent is bounded below, and \(1/\sigma_m,C_m,\Lambda_m,\tau_m^{-1}=D_m^{o(1)}\) by YM/RG/History.lean:70–109 and YM/Lattice/Scale.lean:117–126. Require these bounds also for the second implementation.

For clarity, the small differences in intermediate betas do propagate. Put \(d_j=|\beta_j-\beta'_j|\) and \(W_m=\sum_{j>m}V_{j-1}d_j\), with \(d_N=0\). By YM/RG/Block.lean:40–74, keep all intermediate fields and tags and interpolate the kernel betas along a line. At fixed final field the joint log-weight score along the line is bounded by \(C W_m\), since the tag likelihood and prediction are independent of beta and the penalty cost is bounded. Zero-weight branches stay zero. Each first or second final-link log derivative of a positive integrand costs \(O_G(1+\widehat\beta_{m+1})\) at fixed kernel penalty, and its interpolation derivative costs \(O_G(d_{m+1})\). The log integral Hessian is the mean second derivative plus covariance of first derivatives. Differentiating these expectations adds covariances with the bounded score, giving entrywise variation \(O_G((1+\widehat\beta_{m+1})^2 W_m)\). These finite integrals have bounded integrands and derivatives with positive denominator. Consequently
\[
 d_m\le 2e^{-n_m^{1/2}}+C n_m^6(1+\widehat\beta_{m+1})^2 W_m,\qquad
 W_{m-1}=W_m+V_{m-1}d_m .
\]
The product of these polynomial losses from level \(j\) down to any coarser level is at most \(\exp[O((\log n_j)^2)]\), since \(D_j\ge3^j\) and the mesh is gentle. The errors remain summably small, uniformly in depth, by iterating from \(W_N=0\). Since the chosen parent runs in the interior at high levels, a band-gated second calculation reaching lawful outputs at each admitted input also stays admitted down to a sufficiently fine fixed level. At a first candidate exit its output beta is still comparable by the one-step drift. This argument concerns two calculations on **one** torus. It allows a cover-compatible implementation to be used if one can build it with the same kernel and scale data. It gives no equality of the unrestricted density germs on distinct tori.

## 5. The remaining two-torus step

Here is one explicit sufficient bridge. Retain a common implementation on the parent, \(A\) and \(B\) cubes, starting all three at the parent bare beta. A fixed fine stopping level is sufficient. At each level compare lifted local data on a common list, with a nonnegative discrepancy \(d_m^*\) controlling the absolute beta difference and the normalized regular and forced differences on that list. Compare the parent with each auxiliary cube. Require, uniformly in \(p,N\), whenever the two inputs stay in band,
\[
 \begin{split}
 d_N^*&\le \eta_N,\\
 d_{m-1}^*+|s_m(Q)-s_m(Q')|&\le C D_m^C\,d_m^*+\eta_{m-1},
 \qquad \eta_i=C\exp(-cD_i^\alpha),\quad \alpha>0 .
 \end{split}\tag{6}
\]
An output beta must be covered even at the putative first exit. This version permits very large Lipschitz losses and requires no contraction in a cross-period Banach space. Iteration costs at most \(\exp[O((\log D_j)^2)]\) on an error first inserted at level \(j\). Thus all discrepancies at \(m\) are \(O(e^{-c'D_m^\alpha})\) after reducing the rate. The same first-exit argument using the interior parent gives admission down to one fixed \(k\). Equations (1)–(2) prove the finite bound. The parent need never be used as an endpoint of (1), so its physical volume introduces no growing prefactor. A separate implementation on the parent may use §4 if applicable.

**What is available toward (6).**

1. At fixed step the common cover arrays, kernel periodization and stationary matching are real inputs (§§8.7, 9.5.2). For the flat determinant choose one repeated tree, using tree-independence before (11.3). For finite range \(r_0\) in coarse cells, spectrum in \([u_0,U_0]\) with \(u_0>0\), and \(h_0\) coordinates per cell, the difference of log determinants **per cell** is at most
   \[
    2h_0\,q^{K+1}/((K+1)(1-q)),\qquad q=1-u_0/U_0,
    \quad Kr_0<\min(n_{m-1},n'_{m-1}).
   \]
   Indeed the diagonal walks of \(I-B_0/U_0\) through length \(K\) coincide for the periodizations of the same stencil. Bound the remaining trace by the spectral norm in the Mercator series. Compare §10.4 Lemma 10.5, Prop. 10.7 and YM/SectorNext/VACUUM_NORMALIZATION/Etch.lean:64–123,177–192. This proves a fixed-step estimate. Across the schedule one must control \(r_0,U_0/u_0,h_0\), or use the full support-weighted chain estimates of (10.24)–(10.25) including the determinant bullet on p. 127. Lemma 9.3 by itself estimates mixed **second derivatives** of prescribed determinants.
2. A connected support reaching distance \(n/10\) costs at least \(n/[10(2M+1)]\) cover balls. Thus a spare exponent in an absolute rooted sum pays exponentially for such terms. A path can repeat, so use true length separately. For small **cover number** one may lift the connected covering balls, retaining overlaps and final flag reads on both tori. The same lift works back because the entire connected union has diameter bounded by \((2M+1)\) times their number. The direct local enumeration of §11 (pp. 146–147), the ordered chains, the two connected expansions in §12 and Assumptions 18.3 give substantial evidence for this comparison. For identical lifted component recipes on that union the shared sample integrals and compatibility counts agree term by term. The disk argument §§17–19 gives within-period perturbation control on normalized inputs. A fixed-power error in \(g_m\), even to every fixed order separately, cannot in general pay \(D_m^4\). For example \(e^{-\sqrt{\log D_m}}\) beats those powers but fails that test.
3. **Unverified step.** Give a single lift-compatible construction of the complete one-step maps with estimates on truncating the incoming lists, on the same numerical schedule and kernel as the calibrated family. One implementation of the estimate would use two support exponents with a fixed spare margin. Discard large *cover-number* inputs in the weaker norm, compare projected equal inputs by bijecting all small connected histories, and bound the remaining output by the stronger norm. Track separately every operation that can move a long contribution to a short support, especially the sum of affine Hessians, its feedback into the new base and forced attachments, and all scalar extractions. A discarded tail in a weighted norm need not be small in that very norm. A uniform norm bound also permits period-dependent coefficients on a one-cell support. For example a formal additive correction depending on period only, of size \(D_{m-1}^{-2}\) per cell, passes any fixed inverse-beta power test and spoils (2). This illustrates the logical issue only. Such a correction cannot be freely inserted into the exact Wilson push.
4. The common-list prescription (§18.1 pp. 206–208) fixes choices across **depths at fixed period**. Equivalence to a plain label sum there can cost the number of sites. The proof on p. 216 explicitly distinguishes local sums from that argument. Sections 56, 59 and 63 have additional winding controls for formal orders and re-expression. See in particular p. 527 and YM/WilsonCoeffUV/Thermo/VacuumCalculus.lean, YM/WilsonCoeffUV/Winding/Vacuum.lean. I did not verify (6) for the exact interacting vacuum from those controls. The support of a function specifies which field arguments it uses. It does not certify how its coefficient was computed across periods. Similarly, the symmetry and budget conditions of YM/RG/Activities.lean only compare labels within a torus.

**Next test.** Establish the local comparison in item 3 first for the pre-reset integrated component list and its flat evaluations, allowing polynomial losses as in (6). The scalar and kinetic terms should be read before discarding any supports. No free-energy limit, rectangular extension or uniqueness of the selected decomposition is needed for the implication above. Even a successful finite bound would leave the small-deficit hypothesis in the gap argument open. A spectrum of \(r>1\) degenerate states alone gives \(X=F=\log r\). An independent multiplicity growing with cutoff can leave all normalized local tests unchanged while making that deficit diverge. Even a fixed two-state system with physical energies \(0,m_N\downarrow0\) has bounded \(X,F\) and a closing gap. These are controls on the implication only.
