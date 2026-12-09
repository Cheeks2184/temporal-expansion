# Independent review of the material-tension and chronometer tests

Revision examined: `d27f9f4a2ac84a8e095e8ab0aa8ffa983c430201`. Registration: `a242b3f8c20cac03ba233788bf978d7fdf1c7aae`. Reviewer: GPT-6.2 Astra, high effort, independent scientific review. I checked the derivation and computed the expansion histories and thermal errors independently before running the submitted chronometer implementation. This review concerns LV1 and LV3. An independently specified stable material action deriving a dark scale, or a reference covariance unable to support the proposed separation bound, would change the respective decisions.

**Disposition.** Accept note 182 as an analytic obstruction for the specified material action. Accept note 183 as a computed weak-resolution result for the historical BC03 design and the two fixed PR3 endpoints. In note 183, write the statistical ceiling as approximately 0.281006, or use the outward bound 0.281007. The published-diagonal ceiling 0.090203 applies to the registered dust convention. Below I give conservative bounds that also allow the specified neutrino correction. Neither result settles the parent ledger question.

## LV1 — vary the material before imposing the cosmology

Take signature −+++ with unit matter light speed. Hold the three scalar labels and transverse length field fixed in the inverse-metric variation. With material velocity u, its orthogonal projector h and label Gram matrix B, differentiating n=√det B gives δn=(n/2)hμν δg^μν. For F=−T(n)√(1+X)−U(n), this gives

    Tμν = F gμν − n Fₙ hμν − 2 Fₓ ∂μY ∂νY.

On the aligned homogeneous branch let v be the proper-time derivative of Y and c²=1−v². The measured energy density is T/c+U and the isotropic pressure is (nT′−T)c+nU′−U. A constant-tension check returns the usual negative graph pressure. Keeping the material density fixed in the metric variation would incorrectly discard its compression work.

Take a material cell of physical volume V and conserved particle number N=nV. Its conserved shift momentum is P=VTv/c. Thus q=P/N is independent of V, and after eliminating v the fixed-charge Routhian is

    L_cell − Pv = −V E(n,q),        E = √(T(n)²+n²q²)+U(n).

Taking minus the volume derivative of VE at fixed N,P gives p=nEₙ−E. The target v/c=d/n therefore forces T=(q/d)n²=βn² on every visited open density interval. With U=0 it gives p/ρ=c²>0, against the target −c². Changing separately conserved homogeneous spectators changes elapsed time along the trajectory, leaving this pressure discrepancy at fixed n. There is no identification between ordinary particle number and the dark labels. The argument requires an isotropic aligned state, separately conserved dark number and clock shift charge, minimal coupling, and a positive smooth tension on a finite rolling interval. Neither a choice of scale-factor units nor a different comoving cell changes n/d.

At fixed q, recovering the required E=Rn/√(n²+d²) forces U=E−βn√(n²+d²). The pressure reconstructed from nEₙ−E is −Rn³/(n²+d²)^(3/2). The function U uses the same d=q/β as the selected charge sector. Keeping that function and varying q generally loses the match. R and the transition relative to a specified particle density remain physical inputs. An allowed constant shift of U changes the gravitational vacuum coefficient.

**Test of both sound modes.** Write L(n,v)=F(n,−v²). From Lᵥ=nq one obtains v′=(q−Lₙᵥ)/Lᵥᵥ at fixed q. Hence E′=qv−Lₙ and E″=−Lₙₙ+(q−Lₙᵥ)²/Lᵥᵥ. The target has E″=−3R d² n/(n²+d²)^(5/2). Locally perturb the material labels as x+π, and Y as Y₀+ψ. The spatial Jacobian supplies n div π and a quadratic boundary term. The proper-density correction supplies −n|π̇|²/2. In a locally inertial frame the resulting coefficients are

    Kπ=−nLₙ,         Gπ=−n²Lₙₙ,       M=nLₙᵥ,
    Kψ=T/c³,         Gψ=T/c.

The mixing term in the quadratic Lagrangian is M(div π)ψ̇. For a longitudinal plane wave, x=ω²/k² solves (Kπ x−Gπ)(Kψ x−Gψ)−M²x=0. The Legendre identity gives Gπ=n²[E″−(q−Lₙᵥ)²/Kψ]<0. For Kπ>0 the roots have negative product, so one is real and negative even with mixing. The two transverse label displacements have kinetic term Kπ and no gradient at this order. An independent sign check is

    Kπ=n(E′−qv)=n d² [R−β(n²+d²)]/(n²+d²)^(3/2).

Negative Kπ gives a material ghost. Kπ=0 is a degenerate principal system and cannot persist across a rolling interval for fixed positive R,β,d. This analysis tests the local two-derivative matter symbol. It neither calculates a cosmological growth rate nor specifies an effective cutoff. Keeping only the fixed-q homogeneous Routhian as a one-field perturbation action would omit the second longitudinal mode.

**Alternative explanations and counterexamples.** The α=−3 barotropic transient Chaplygin fluid gives p=−ρ³/R² and exactly the same density curve, but its adiabatic derivative is 3p/ρ<0. A time-dependent equation of state fits the curve by construction. A tension reconstructed as a function of Y instead of n can depend on the matter history relating Y to n. In contrast, the calibrated constrained action supplies the square-root law, a charge and branch data, and has one local dark scalar cone on its regular branch. It already recovers the target shape and positive rest speed from those premises. Einstein gravity, ordinary species, minimal matter coupling and the frame defining the clock are common. Flat ΛCDM uses a vacuum density without the rolling clock or material displacements. Those comparisons remove any inference that matching the trajectory or counting the parameters fitted to distances explains a scale. Additional invariants such as the squared spatial clock gradient in the material rest frame vanish on the aligned background and can change the perturbation coefficients. A constraint removing a displacement also changes the mode count. Either requires its own specified action and checks.

**Prior art and relevance.** Nicolis gives the metric variation, transverse sector and full two-sound determinant for the more general phase/material action in equations 17–31. Guo and Zhang supply a variable Chaplygin pressure law involving the scale factor. Sen and Scherrer treat the transient generalized Chaplygin branch. Barvinsky, Kolganov and Vikman give the constrained scalar comparator. The material test specializes known fluid theory to the imposed charge trajectory and tuned stress. Its relevance is supporting for LV1 and its novelty is a corollary. It is worth recording because it closes the concrete proposal to replace the calibrated volume by a material tension. [Nicolis](https://arxiv.org/pdf/1108.2513v1) · [Guo and Zhang](https://arxiv.org/abs/astro-ph/0506091v1) · [Sen and Scherrer](https://arxiv.org/abs/astro-ph/0507717v2) · [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1)

**Judgments.** Empirically, pure tension fails the target homogeneous stress identity and the tuned medium reproduces that background in one sector. Its failure of the local stability requirement is theoretical. Predictively, no observation was reserved or scored. Explanatorily, scale selection by this action is unsupported. LV1 stays open for an independently justified action that derives an input and controls the physical modes across spectator histories.

## LV3 — independent integration at the registered pivots

The registration commit adds the comparison before its implementation. Its two endpoints, physical Hubble normalizations, all BC03 rows, point-redshift approximation, inequalities D<1 and D≥3, cheap statistical bound and early stopping rule were explicit. It discloses prior exposure to historical values. The archived endpoints inherit PR3 primary spectra, the instrumental gain penalty, DESI DR2 and DES-Dovekie with shared magnitude, the fit boxes and early-dark restriction. I found no BC03 likelihood, new H₀ prior, recalibration, reoptimization or additional training score in the reach statistic. The notebook's own fiducial Planck curve is for its comparison plot. It supplies neither endpoint. The age measurements rely on passive populations and the BC03 age calibration. Finite windows, training uncertainty and a change of sample remain outside this test. [Primary-fit protocol](../../predictions/induced-primary.md) · [Chronometer registration](../../predictions/restricted-chronometer-reach.md)

**Release audit.** The local notebook, table and README all matched their [manifest](../../data/restricted-chronometer-reach.json) in bytes and SHA-256. The comma-delimited table columns are z, Hz, errHz, stat_contr, met_contr and reference. Every errHz≥stat_contr>0 in the same 15 strictly increasing rows. Errors and model differences are in km s⁻¹ Mpc⁻¹, giving dimensionless whitened differences. Notebook cell 8 (zero-based) reads 0–2 and also reads column 3 as a string called `ref`. That variable is unused by the covariance and column 3 is the statistical contribution according to the header. Cells 10 and 12 define C=diag(errHz²)+bbᵀ+eeᵀ with b,e the observed H times interpolated fractional IMF and outlier-omitted synthesis biases. Stellar-library and all-model variants are constructed separately. Already included metallicity and star formation history terms must not be added a second time. The full covariance uses central H values. Both upper bounds hold for every b,e and require neither the central values nor the external interpolation table. Positive marginal error bars alone would not establish the same ordering in a general correlated release. [Pinned reference notebook](https://gitlab.com/mmoresco/CCcovariance/-/blob/881413330a7f1e1e5203607d6964db49b4c6c461/examples/CC_covariance.ipynb) · [Moresco et al.](https://arxiv.org/abs/2003.07362)

For S=diag(stat_contr²) and A=diag(errHz²), C≥A≥S>0 as quadratic forms. Whitening by S gives eigenvalues at least one and inverting reverses the order. The same argument applies to A. Thus ||Δ||_(C⁻¹)≤||Δ||_(A⁻¹)≤||Δ||_(S⁻¹). No independence assumption about arbitrary unpublished bins is needed. The size of this norm is expected signal separation in the specified covariance metric. It is not a measured discrepancy or a rejection probability.

**Numerical replication.** I used the refined JSON arrays directly. With s=1+z and u=(1−y₀)/y₀ I integrated d ln ρ_dark/d ln s=3u/(s⁶+u) by composite Simpson quadrature in ln s (256 panels). The vacuum uses u=0, not its seventh fitted coordinate, which is an instrumental gain. I combined particles and radiation by flat Friedmann closure, with physical densities ω_cb, ω_ν=0.000644866570625114, ω_γ=2.47298×10⁻⁵ and two effectively massless species with N_ur=2×3.044/3. H(0) recovers 68.30868079 and 67.16280741 for vacuum and restricted, respectively. The tabulated rates below are model predictions.

| z | Vacuum H | Restricted H | Restricted minus vacuum |
|---:|---:|---:|---:|
| 0.1791 | 74.619254 | 74.573102 | −0.046152 |
| 0.1993 | 75.425161 | 75.438874 | +0.013713 |
| 0.3519 | 82.105265 | 82.374297 | +0.269032 |
| 0.3802 | 83.455585 | 83.746656 | +0.291071 |
| 0.4004 | 84.440049 | 84.743726 | +0.303677 |
| 0.4247 | 85.646807 | 85.962671 | +0.315864 |
| 0.4497 | 86.913625 | 87.239070 | +0.325445 |
| 0.4783 | 88.393876 | 88.727128 | +0.333251 |
| 0.5929 | 94.646750 | 94.986679 | +0.339929 |
| 0.6797 | 99.710205 | 100.038242 | +0.328038 |
| 0.7812 | 105.968176 | 106.272128 | +0.303951 |
| 0.8754 | 112.083378 | 112.359423 | +0.276045 |
| 1.0370 | 123.217072 | 123.439487 | +0.222415 |
| 1.3630 | 147.904565 | 148.014638 | +0.110073 |
| 1.9650 | 200.115347 | 200.032717 | −0.082630 |

For the dust convention the independent norms are 0.281006012164 (statistical) and 0.090202428785 (published diagonal). The largest single |Δ|/σ_stat is 0.158691090 at z=0.4783. The submitted implementation gives 0.281006012159 and 0.090202428781. At threshold D≥3, common scaling of **all standard errors** by 1/g at fixed correlation matrix gives D_new=gD. Necessary gains derive from upper bounds on D and actual required gains may be larger. In particular 10.67 is a conservative necessary gain even for the optimistic statistical-only design, not a sufficient gain for BC03.

**Thermal check.** At fixed present massive-neutrino density define A(s)=⟨√(1+s²p₀²/m²)⟩ with the conserved comoving number weighting. The density in units of its normalized dust value is A(s)/A(1). Monotonicity and A(1)≥1 give 0≤A(s)/A(1)−1≤s²⟨p₀²⟩/(2m²). The Fermi–Dirac moment ratio 15ζ(5)/ζ(3)<13 and Tν₀/m<0.003 imply an upper fractional correction f=6.5(0.003s)². Dividing ΔH² by H_thermal+H_dust≥200√(ω_cb s³) gives an individual rate envelope 50ω_ν s^(3/2) f/√ω_cb in the table units. Summing the two envelopes per row gives norm corrections ≤0.000038856 and ≤0.000020019 in the statistical and published-diagonal metrics. Hence outward ceilings allowing thermal motion are 0.281045 and 0.090223. The corresponding conservative gain lower bounds are 10.67 and 33.25 respectively if the stated contributions scale together. A second numerical check integrated the normalized Fermi–Dirac energy with p₀/Tν₀ from 0 to 50, 2000 Simpson panels, Tν₀=0.000168 eV and m=0.06 eV. The statistical norm was 0.2810059912, with a whitened contrast-vector change of 2.23×10⁻⁸. The analytic bound controls the decision independently of that numerical check.

**Prior art, relevance and judgments.** Jimenez and Loeb proposed the relative-age H(z) observable. Moresco et al. supplied the historical estimates and the systematics treatment. The endpoint pair and computed ceiling are the project-specific contribution. This is a supporting LV3 design calculation, worth recording to close this particular measurement design. Empirical adequacy of either cosmology remains unscored. Predictively, even fixed endpoints at these pivots fall below the registered one-unit threshold. This does not establish a model-class ordering or a held-out win. Explanatorily both models require the stellar-age calibration, and the design derives no dark scale. Reopen with a different sufficiently precise, characterized age response or covariance. [Jimenez and Loeb](https://arxiv.org/abs/astro-ph/0106145) · [2012 estimates](https://ui.adsabs.harvard.edu/abs/2012JCAP...08..006M/abstract) · [2015 estimate](https://ui.adsabs.harvard.edu/abs/2015MNRAS.450L..16M/abstract) · [2016 estimates](https://ui.adsabs.harvard.edu/abs/2016JCAP...05..014M/abstract) · [Moresco et al. systematic covariance](https://arxiv.org/abs/2003.07362)

## Execution record

Opening checks found 300 of 2769 PIDs in the enclosing app-t3code.slice, pids.events max 30487153, zero OOM and kills, and approximately 10 GiB available RAM. Main was at 11e5aa9 and the review checkout was at d27f9f4 with one pre-existing tracked deletion. Jobs ran serially with numerical thread limits of one. Commands included the following, alongside an independent standard-library Python quadrature as specified above.

```sh
git rev-parse HEAD
git worktree list
git show --stat a242b3f
git diff a242b3f..d27f9f4 -- experiments/restricted_redshift_drift.py
python3 -m experiments.restricted_chronometer_reach /tmp/temporal-cc-8814133/HzTable_MM_BC03.dat
```

The independent calculation used only the archived refined coordinates and columns 0, 2 and 3. Input hashes were computed with Python hashlib and the notebook was read as JSON, without executing its plotting or covariance cells. No fit or survey likelihood was run.
