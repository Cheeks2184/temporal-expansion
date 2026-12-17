# Adversarial audit of the centered Wilson comparison

**Role and disposition.** GPT-6.3 Astra, extra-high reasoning, independent review subagent with the proof disclosed. I found no counterexample to (1) of [the submitted comparison](../proofs/wilson-centered.md), SHA-256 `b9c7fc3ed364639918fe5dd65a754aa7c5616baf9ecd87c3be0e7fc82353c1c5`. **Pass conditional on the assigned inputs.** I took exactly (1) and (4) of [the interior entropy argument](../proofs/wilson-interior-entropy.md), SHA-256 `c9d814a5d56cf7d05f83db98d14396692505b887fc5f9aa7d35441bc95ca859d`, and the [reviewed moments](../proofs/wilson-moments.md), SHA-256 `be92e55316ad9427f0ba321074de09cfecb22a09457baa2210a7d6b38a0e5d16`, as hypotheses. This review does not certify their proofs. Sections 1–4 check the submitted argument. Section 5 gives a counterexample to a tempting extension. Section 6 is a separate proposed strengthening requiring independent review.

Use the stated simply connected compact simple group, fixed faithful unitary representation of dimension $d_{\rm rep}$, lattice spacing one and arbitrary fixed tangential links on $B_n$. Interior Haar probability has weight $e^{-\beta E}$. Each increasing pair occurs once, with price $1-\operatorname{ReTr}(U_p)/d_{\rm rep}$ and real pairing $\operatorname{ReTr}(A^*B)/d_{\rm rep}$. Use one positive orientation per nontree edge and a deterministic spanning tree rooted at zero, possibly changing with the parameters. Constants may depend on the fixed chart. The comparison is Euclidean and microscopic. There is no time reflection, sector projection or Hamiltonian estimate in it.

## 1. Which frame may be frozen?

The path to a positive edge's base $y$ uses that edge only if it approaches $y$ from $y+\hat i$. Monotonicity in each coordinate and the later coordinates being already at their final values force this to be the last step. In that case $g_y=hU_e^{-1}$ and $g_y^{-1}b_e g_y U_e=U_e h^{-1}b_e h$. Otherwise the velocity is $H U_e$ with $H$ independent of $U_e$. The two flows are right and left multiplication respectively by fixed exponentials in the one varied variable. Product divergence differentiates each component only in its own link, so it vanishes even though other components depend on this link. No conditional divergence in a gauge-fixed measure is needed.

Freeze the entire family of vertex rotations at the configuration being differentiated. The energy equality holds as a function of all link arguments under this fixed transformation, and similarly for a rooted holonomy since $g_0=1$. This proves the differentiation rule even though the transformed boundary data may differ. The integration by parts is in the original free links. Applying the frozen-frame rule to a second derivative of a field-dependent coefficient would require a separate argument.

The ordered strip to compare the two paths to $y+\hat i$ crosses at most $\sum_{k>i}|y_k|$ squares, with unchanged cost on reversal. All faces needed in $B_{3R}$ and its bounded collar have translated boxes of radius at least $c n$ available. Conditioning on their complements gives (2) since $n^{-2}\le C/\sqrt\beta$. No independence is used.

## 2. Source, signs and residual average

Put $T_i b(y)=\operatorname{Ad}_{V_i(y)}b(y+\hat i)$. For a positive face the four inserted terms, cyclically moved under the trace, give
\[
 -\operatorname{ReTr}\big[(b_i+T_i b_j-T_j b_i-b_j)V_{ij}\big]/d_{\rm rep}
   =\langle (d_V b)_{ij},\pi V_{ij}\rangle .
\]
This uses skew adjoints and fixes both the sign and the absence of a factor two. With the positive Laplacian the exact free replacement is
\[
 \langle X,d\delta v\rangle=X_{x,\zeta}+\langle X,W\rangle-\langle dX,dv\rangle .
\]
The two products sorting $ijk$ to $kji$ give $P_{ij}(T_jP_{ik})P_{jk}=(T_iP_{jk})P_{ik}(T_kP_{ij})$ for the plaquette matrices. Their projected linear difference is $-d_VF$. Compactness bounds the remainder by a constant times the square of the sum of the six chords. Thus $\|d_V X\|_2\le C/\sqrt\beta$ at each site by fourth moments. Each transport replacement incurs $C R/\sqrt\beta$ in probability $L^2$ per unit coefficient by Hölder with (2) at order four.

For $s$ differences of the free Green function, a frequency annulus of radius $h$ contributes at most $C h^{2+s}(1+h|y|_\infty)^{-6}$. Six integrations suffice even at $s=3$. Summation gives the stated decay. In the cutoff annulus the discrete Laplacian product has terms of sizes $R^{-2}R^{-2}$ and $R^{-1}R^{-3}$, each gaining $R^{-1}$ on differencing. The singular term cancels exactly. Hence $\|b\|_{\ell^1}+\|dv\|_{\ell^1}\le C R$ and (4) holds even in probability $L^2$. A check on the low mode is $\sum W=-\zeta$. A constant curvature would cancel the source, so omitting this average would invalidate the proof.

**Block entropy.** Write $D_x=D(\mu_{C_x}\Vert\omega_m)$. The offset is chosen using the law, before sampling. The sum over all offsets of eligible $D_x$ is at most $m^4\beta D_*(2R)$, hence the minimum costs at most $\beta D_*(2R)$. The origins fit since $j+R+O(m+1)<2R$. At most $C(R/m)^4$ blocks occur. At most $C R^4/m$ bases are lost to seams. Freezing $W$ on each block costs $C m/R$ after summation. The block-tree path in the global frame has chord norm at most $C m^4 R/\sqrt\beta$ in $L^4$. The common rotation at the block root may depend on all the fields. Taking a norm before estimating a block removes it. The other rotations cost $C m^4 R/\sqrt\beta$ in $L^2$ against the scaled faces. All these bounds use only (2) and (3) of the submitted comparison.

For the remaining fixed subset in one orientation, the entropy variational inequality applied to input (4) gives $\|\sum\sqrt\beta\,\widetilde F\|_2\le C m^2\sqrt{1+D_x}$. Minkowski in probability and Cauchy–Schwarz over blocks bound the result by
\[
 C R^{-4}m^2(R/m)^2\sqrt{(R/m)^4+\beta D_*(2R)}
 \le C\big(m^{-2}+\sqrt\beta R^{-2}\sqrt{D_*(2R)}\big).
\]
This proves (5) in $L^2$, with no independence, entropy change under a random rotation, or selection of a random favorable offset.

**Powers.** Set $z=a/T$. Then $z\ge m^{-1/16}\ge\beta^{-1/16000}$ and $u=z^{\sigma/4}\ge\beta^{-1/64000}$. In the nontrivial range $j\le u^{-1/72}$, so $j\ll R$, $R\ge\beta^{1/5}$ and $2R\le T$ if $T\ge2a$. Rounding below $2a$ keeps $u$ bounded below, making the TV bound trivial. Up to numerical factors $R^2/\sqrt\beta=u$ and $\sqrt\beta/R^2=u^{-1}$. Input (1) gives $\sqrt{D_*(2R)}\le C z^{\sigma/2}=C u^2$. The other three costs are $O(\beta^{-1/1000})$, $O(\beta^{1/1000-1/5})$ and $O(\beta^{4/1000-1/4})$. They are all smaller than $u$.

## 3. Matrix test and covariance

At frequency $p$ write $q_i=e^{ip_i}-1$. The symbols of $d$ and $\delta$ are exterior multiplication by $q$ and contraction by $\bar q$. Their anticommutator is $|q|^2 I$. Thus $d\delta/|q|^2$ is self-adjoint, is the identity on $\operatorname{im}d$ and vanishes on $\ker\delta$ for $p\ne0$. The multiplier gives the projection on the closure by truncating away from zero. No inverse of the scalar Laplacian on all of $\ell^2$ is asserted. The cutoff agrees with the infinite kernel on every stencil between two patch faces since $2j+2<R/2$. In particular the identity derivative of the loop is $\langle f_l,P e_{x,\zeta}\rangle$ with the positive sign. For $f=\sum t_i f_i$, $d_1^*P f=d_1^* f$ and the nontree restriction on the right has squared norm $|t|^2$. This proves $\Sigma\succeq \|d_1^*\|^{-2} I$ even on a very long tree. Differences of fillings lie in $\ker d_1^*$.

There are $O(j^4)$ real coordinates and at most $Cj^4$ steps per loop, counting both traversals of any shared tree stem. Contracting the loop by coordinate strips gives $\|f_i\|_1\le Cj^5$. The sum of link chords along it has $L^p$ norm $C_p j^5/\sqrt\beta$. Taylor expansion of the smooth extension on short products and boundedness on long ones give a scaled error $C j^{10}/\sqrt\beta$ in $L^2$. Projecting the reversed matrix changes the sign exactly. Linear Stokes then matches the face expansion whose total error is $C j^{5+2}/\sqrt\beta$. In the derivative there is only one chord sum and a sum of at most $Cj^4$ bounded insertions, giving $Cj^9/\sqrt\beta$ in $L^p$ for each fixed $p$. These estimates include the identity derivative of the logarithm on the tangent space.

Haar integration of $\mathcal A(h e^{-\beta E})$ gives the **positive** derivative term after division by $\sqrt\beta$. Multiplying by $f_i$ sums the identity derivatives to $\Sigma_{il}$, with the color index included. The three errors per row are $Cj^5u$, $Cj^{10}/\sqrt\beta$ and $Cj^{5+4+9}/\sqrt\beta$, with the indicated test norms. Thus $j^{20}u$ in (6) has slack.

## 4. TV and the order of limits

In the Gaussian interpolation the derivative of the $Y$ test gives $\sqrt s\,\partial_{il}f$ and the Gaussian derivative gives $\sqrt{1-s}\,\partial_{il}f$. The two signed half-covariance contractions cancel. The remaining coefficients are integrable at both ends and summing rows costs $Cj^4$.

The cutoff should be read as a product over whole group chords, supported compactly inside a true log chart. Its missing mass is $O(j^4 j^{10}/\beta)$. With the other original links fixed, changing a nontree link affects exactly one chord by two translations. Its scaled log coordinate derivative uses a velocity $O(\beta^{-1/2})$ and differentiates only its own chart and cutoff factors. The conditional normalizer is constant in that coordinate. After averaging, the Gibbs contribution is at most $C\sqrt\beta\sum_{p\ni e}\mathbb E r(U_p)\le C$. This proves the coordinate variation bound for the retained subdensity extended by zero. Using a conditional moment uniform in the other links would be unjustified. The Gaussian derivative has norm at most $\sqrt{(\Sigma^{-1})_{ii}}$.

Product smoothing costs $Cj^4t$ in translations and at most $Cj^{24}u(t^{-1}+t^{-2})$ in smooth tests. Only one or two factors of the product kernel get differentiated. The lost mass covers the failure mark and the discrepancy between the true and extended readings. Taking $t=u^{1/3}$ proves (1) including growing patches with $j=o(u^{-1/72})$. The rate tends to zero on fixed patches whenever $n/a\to\infty$ and $\beta\to\infty$. Conditioning an infinite bare Gibbs law on the complement of the free links gives this same estimate by averaging. No interchange with a continuum or thermodynamic limit is required.

## 5. A singular extension and the constant mode

**Counterexample to joint TV on all projected faces.** Already on a single positive three-cube the exact Gaussian satisfies $dX=0$ identically. In the ordered frame take all local links equal to identity except $U_1(\hat e_2)=e^A$ and $U_1(\hat e_2+\hat e_3)=e^B$. Neither occurs on a coordinate path in order $1,2,3,4$. At zero,
\[
 (dF)_{123}=-\pi(e^A e^{-B})+\pi(e^{-B})-\pi(e^{-A})
            =\tfrac12[A,B]+O((|A|+|B|)^3).
\]
Choose small noncommuting $A,B$. A scalar component is a nonzero real analytic function on the connected product group of the local links, hence its zero set is Haar null. The Wilson law is absolutely continuous there at every finite $\beta$. The two full face laws have TV one. The submitted choice of a basis of cycles avoids this obstruction.

Independently, a centered free curvature plus an independent bounded, random, spatially constant two-form still obeys the free closedness and compactly supported link integration-by-parts identities. The constant may be conjugation invariant in law and mean zero. Its variance survives in a single face. The $W$ estimate is what excludes this example in the submitted proof.

## 6. Proposed strengthening by exact differentiation in the observed coordinates

**New argument for independent review.** With the same assumptions, put
\[
 \kappa=\frac{\sigma}{8-\sigma},\quad w=z^{2\kappa},\quad
 R'=\lfloor a z^\kappa/2\rfloor .
\]
I obtain the following bounds, uniformly in the deterministic tree and boundary.
\[
 \begin{aligned}
 d_{\rm TV}(\mathcal L,\Gamma)&\le C j^2 w &&(1\le j<n),\\
 D(\mu_{B_j}\Vert Q_j)&\le C j^4 w^2 &&(1\le j\le\beta^{1/32}).
 \end{aligned} \tag{A}
\]
Here $\mu_{B_j}$ includes **all internal group links**. Construct $Q_j$ by taking the correlated Gaussian chord vector $Z\sim\Gamma$, exponentiating each Lie value divided by $\sqrt\beta$, and supplying independent Haar tree links, independent of $Z$. Reconstruct the nontree links by undoing the tree gauge. The second bound concerns group links. KL to a Gaussian giving zero mass to a failure mark would generally be infinite. The first bound allows $j=o((T/a)^\kappa)$.

### 6.1. Put the leading error in the face norm

Work first with $j\le\beta^{1/32}$. Since $0<\kappa<1/7$, we have $w\ge\beta^{-1/56000}$, $R'\gg j+m$, $\beta^{1/5}\le 2R'\le T$. Repeat the tests of §§1–2 with $R'$ for each orthonormal face and color $q$ of $B_j$. For $B_q=\mathcal A_q/\sqrt\beta$, write $\operatorname{div}_\mu B=\operatorname{div}_{\rm Haar}B-\beta B E$. Then
\[
 \|-\operatorname{div}_\mu B_q-X_q\|_{L^2(\mu)}\le Cw. \tag{B}
\]
Indeed the two principal costs are $z^{2\kappa}$ and $z^{-2\kappa+\sigma(1+\kappa)/2}=z^{2\kappa}$. The remaining powers from §2 are smaller. This step uses the squared test in the free block, with no need for a fourth moment of that sum under its marginal.

Let $S=\operatorname{im}d_{1,B_j}$ on patch faces, $P_S$ its projection, $C_0=\operatorname{res}P\operatorname{res}^*$, and $L$ the matrix with rows $(P_S f_i)^*$. Thus $C_0=P_S C_0 P_S$ and $\Sigma=L C_0 L^*$. One needs
\[
 C_0\succeq c P_S,\qquad \|\Sigma^{-1/2}L\|_{\rm op}\le C. \tag{C}
\]
For the first, any $s\in S$ has a compactly supported exact extension with norm at most $C\|s\|$, by the [open-box extension argument](../proofs/maxwell-local.md#3-a-dimension-independent-restriction-estimate). Indeed the minimum-norm primitive is co-closed and has norm at most $Cj\|s\|$ by the path edge eigenvalue $4\sin^2(\pi/(2(2j+1)))$ in the product Hodge Laplacian. Reflect the primitive, including signs, into a collar of width $O(j)$, cut it off with Lipschitz constant $C/j$ and take its curl. Multiplicities are bounded and the cutoff error costs $C\|s\|$. Pairing the extension with $P\operatorname{res}^*s$ gives $\|s\|^2$, proving the first bound. The second follows from $\Sigma\succeq cLL^*$. This projection of the fillings is essential for the norm estimate.

For the smooth scaled log vector $Y$, put $A_e=\sqrt\beta\,\pi V_e$ inside the patch. The loop Taylor estimate bounds each entry of $Y-LdA$ in $L^2$ by $Cj^{10}/\sqrt\beta$, since $dA\in S$. Each entry of $dA-X$ costs $Cj^2/\sqrt\beta$. Using (C) and $\Sigma\succeq cI$ gives
\[
 \big\|\Sigma^{-1/2}(Y-LX)\big\|_{L^2(\mu;\ell^2)}
     \le C(j^{12}+j^4)/\sqrt\beta . \tag{D}
\]
There is no claim that the actual $X$ lies in $S$.

### 6.2. Correct the variations, including their divergence

Choose a smooth $0\le\psi\le1$ equal to one near identity and supported compactly where $\chi$ is the actual chart logarithm. Write $H_e$ for the observed group chord and $\Psi=\prod_e\psi(H_e)$ over nontree edges. Define $p=1-\mathbb E_\mu\Psi^2\le Cj^{24}/\beta^2$ by fourth moments of the path sum and a union bound. Work under $\mu'=\Psi^2\mu/(1-p)$, where $1-p\ge1/2$ for large $\beta$.

Let $D_l$ lift differentiation in the $l$th scaled log coordinate, changing only the original nontree link of that chord. For fixed remaining links this is a left and right translate of the derivative of $\exp(y/\sqrt\beta)$. Extend smoothly with a larger chart cutoff equal to one on a neighborhood of $\operatorname{supp}\psi$. Then $D_l Y_h=\delta_{lh}$ on $\operatorname{supp}\Psi$, its speed and Haar divergence are bounded by $C/\sqrt\beta$, and
\[
 \|\operatorname{div}_\mu D_l\|_4\le C
\]
by the incident face moments, exactly as in §4. No derivative of a conditional normalization occurs.

Define
\[
 K=C_0 L^*,\qquad H_{ql}=B_q Y_l-K_{ql},\qquad
 Q_q'=B_q-\sum_l H_{ql}D_l .
\]
The identity derivative equals $K_{ql}$ since $C_0 P_S=C_0$. On the support of the cutoff, $Q_q' Y_l=K_{ql}$ exactly. The required estimates on the original law are
\[
 |K_{ql}|\le Cj^4,\qquad
 \|H_{ql}\|_4\le Cj^9/\sqrt\beta,\qquad
 |D_l H_{ql}|\le Cj^8/\sqrt\beta . \tag{E}
\]
The first two follow from the bounded insertions and §3. For the third, differentiate the **identity of functions** expressing $B_qY_l$ by a product with one insertion in the ordered $V$ frame. The scaling factors have canceled. Each ordered path uses the one changed original link at most once. Consequently $|D_l V_e|\le C/\sqrt\beta$ for every patch edge, including contributions from both endpoint frames. The inserted $b$ is deterministic. At most $Cj^4$ possible insertions and $Cj^4$ differentiated positions occur, with the same bound for the term using the second derivative of $\chi$. Compact chart derivatives and unitary prefixes and suffixes give (E). Freezing a variable frame a second time would have skipped terms in this estimate.

On $\Psi>0$ set
\[
 S_q'=-\operatorname{div}_{\mu'} Q_q'
   =-\operatorname{div}_\mu B_q+
    \sum_l(D_l H_{ql}+H_{ql}\operatorname{div}_\mu D_l)
       -2 Q_q'\Psi/\Psi .
\]
The middle sum costs at most $C j^{13}/\sqrt\beta$ in $L^2(\mu')$ by (E) and Hölder. In the last term the square of the denominator cancels against the tilt. Since $Q_q'Y_l=K_{ql}$ and each cutoff derivative in scaled coordinates is at most $C/\sqrt\beta$, $|Q_q'\Psi|\le Cj^8/\sqrt\beta$ on the positive set. Thus by (B)
\[
 \|S'_q-X_q\|_{L^2(\mu')}\le C(w+j^{13}/\sqrt\beta)\le C'w . \tag{F}
\]
The last inequality uses $13/32-1/2=-3/32$. Integration by parts is valid with the smooth unnormalized weight $\Psi^2 e^{-\beta E}$ including its zeros.

### 6.3. Fisher information, the discarded law and exterior information

Let $\nu$ be the law of $Y$ under $\mu'$. It has smooth compactly supported density by the chord chart and the original nontree variables. For smooth tests $h$, $LK=\Sigma$ gives
\[
 \int \Sigma\nabla h\,d\nu=\mathbb E_{\mu'}[h(Y)L S'],\quad
 \Sigma\nabla\log(d\nu/d\Gamma)(Y)
    =Y-\mathbb E_{\mu'}[L S'\mid Y]\quad\nu\text{-a.e.}
\]
By conditional Jensen, (C), (D), (F) and the $O(j^4)$ face count,
\[
 I_\Sigma(\nu\Vert\Gamma)
 :=\int |\Sigma^{1/2}\nabla\log(d\nu/d\Gamma)|^2\,d\nu
 \le C(j^{24}/\beta+j^4 w^2)\le C'j^4 w^2 .
\]
The Gaussian log-Sobolev inequality after whitening yields $D(\nu\Vert\Gamma)\le I_\Sigma/2$. One can mix in $\epsilon\Gamma$ and use lower semicontinuity at zero to accommodate the zeros of the density. Pinsker and the missing mass $p$ prove the TV bound in (A). For $j>\beta^{1/32}$ the asserted TV bound is trivial since $j^2w\ge1$.

For the KL assertion let $Q$ denote the group-chord part of $Q_j$. By data processing under exponentiation the retained group-chord law costs at most $Cj^4 w^2$ relative to $Q$. Two crude estimates suffice for the remaining part.

* With respect to product Haar on the chords, the uncut marginal density is at most $\exp(C\beta j^4)$. Condition on all links other than the nontree links and bound the action oscillation by bounded incidence. The chord change is a product of Haar translations. The normalized discarded law therefore has density at most $p^{-1}\exp(C\beta j^4)$ if $p>0$.
* As measures, $Q\ge\exp(-C\beta j^4)\,\mathrm{Haar}$. In the variables $Z/\sqrt\beta$, restrict each Lie variable to a fixed ball covering the group under exp. This exists by minimizing geodesics for the bi-invariant metric. On the product of balls the Gaussian density is at least $\exp(-C\beta j^4)$ by $\Sigma\succeq cI$ and $\|\Sigma\|\le C j^{14}$ from the row filling norms. The pushforward of Lebesgue measure on one such ball dominates $c$ times Haar by the bounded volume Jacobian and surjectivity, using the area formula with multiplicity. Tensoring costs at most an exponential in $j^4$.

By convexity the additional entropy is at most $p(C\beta j^4+\log(1/p))$. This is $O(j^4 w^2)$ since $\beta p\le C j^{24}/\beta\le C\beta^{-1/4}$ and $p\log(1/p)\le C\sqrt p$. The actual tree links have independent product Haar law conditional on the group chords. Indeed arbitrary vertex transformations in the patch fixing its root preserve the marginal after integrating the outside links, preserve the chords and act transitively on the tree assignments, with invariant law product Haar. This uses $j<n$. Adjoining these variables and undoing the tree gauge proves (A).

In particular if $\mathcal E$ is the exterior of the **free links of $B_n$**, including its tangential boundary, in a larger Wilson specification or infinite bare Gibbs law, then
\[
 I(U_{B_j};\mathcal E)\le
 \mathbb E D(\mathcal L(U_{B_j}\mid\mathcal E)\Vert Q_j)
 \le C j^4 w^2,\qquad j\le\beta^{1/32}.
\]
This follows by the entropy chain rule with one deterministic reference for every boundary. The rate saturates at the cap on $T$. It supplies no decay to zero as $n\to\infty$ at fixed $\beta$, no uniqueness across phases and no control after arbitrarily many blocking steps.

## 7. Prior art and limits of review

I checked [Chatterjee, v6, Theorem 2.1 and §§13–17](https://arxiv.org/pdf/1602.01222v6) on axial Maxwell theory, partition functions and quadratic approximation, and [Brennecke, v2, Theorems 1–2](https://arxiv.org/pdf/2511.07297v2) on the limiting free-energy constant. Those results concern free energy. I found no stated uniform centered TV theorem at one prescribed patch under arbitrary tangential Wilson data in these sources. [Ledoux, Nourdin and Peccati, v2, (1.1)–(1.2)](https://arxiv.org/pdf/1403.5855v2) give the Gaussian entropy normalization and Stein framework. Section 6 uses just the classical Gaussian inequality there, with a direct score calculation for the Wilson marginal. Chatterjee and Ledoux et al. list the [arXiv nonexclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/license.html). Brennecke lists [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No text or source code was imported. No priority claim.

The [periodic comparison](../proofs/maxwell-scale.md) has different translation and range hypotheses. The present audit concerns the specified hash and the conditional inputs only. All checks are analytic. No simulation or formal verification was performed. A decoupled soft sector outside these readings is unconstrained, as is the spectral edge of the physical theory.
