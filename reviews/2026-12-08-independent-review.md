# Independent scientific review · 8 December 2026

This review was written from outside the research loop. It audits what the project has established, says where the effort has gone, and sets a direction for the next phase. The matching queue is in the [roadmap](../ROADMAP.md). Evidence, commands and the limits of the review are at the end.

Three targets recur below. **U** is the existence of one maximum signal speed shared by every sector. **T** is relativistic clock behaviour. **A** is cosmic acceleration.

## Verdict

1. **The mathematics is sound and the sources are real.** Every test, experiment and formal proof replays. Twenty cited sources were fetched and all exist with the attributed content. Fourteen notes were rederived or tested numerically by independent referees and none failed.
2. **The project has not advanced on its question since note 48.** The central claim D3 was written at 00:52 and has never been revised. The last note that changed the standing of an acceleration mechanism is note 48, committed at 06:03. Thirty-six notes followed it. None changes the standing of any acceleration mechanism, and four restate that a quantum or lattice system has no exact signal front.
3. **Most results are known theorems restated under hypotheses that already contain the physics.** In the audited sample six of eight are routine corollaries of classical results, and one is new. The label "sharp" appears 104 times. It measures effort, not progress.
4. **The strongest branch was closed the hard way.** The disformal acceleration models were excluded with a multimessenger timing argument and nine notes of sharp constants. The project's own formulas refute them from two published expansion-rate measurements, and the general conclusion was already in the 2017 literature.
5. **The original intuition was abandoned one step too early.** Claim A1 shows a freely varied homogeneous lapse is gauge. The natural next question is what happens when the lapse is *not* freely varied but tied to spatial geometry. That case is known, it is exactly a relation between temporal and spatial expansion, it produces a dark sector without touching clocks or signal speeds, and it is testable against data released this year. The project never looked at it.

The recommendation is to freeze six lines of work, spend two passes consolidating, and then put the effort on the lapse–volume mechanism with a prediction registered before the final DESI results expected in 2027.

## What was checked

| Check | Method | Result |
| --- | --- | --- |
| Replay | 65 unit tests, all 80 documented offline experiments, four Lean modules with `leanchecker` | All pass. Tests take 1.8 s, experiments 3.7 s in total, Lean 2.8 s. |
| Sources | 20 citations fetched by an independent worker, including eight 2025–2026 preprints | All exist. Descriptions are loose in four places (see Evidence). No fabricated source. |
| Proofs, mission-critical | Notes 11, 12, 15, 21, 27, 48 rederived from the Lagrangian by an independent referee, with brute-force searches for counterexamples | No algebraic or numerical error. Several physical gaps (below). |
| Proofs, sampled | Notes 18, 19, 36, 51, 59, 68, 74, 84 rederived or tested numerically by a second referee | 8 of 8 correct. Novelty: one moderate, six low, one none. |
| Relevance | Every note read and coded for target, data type and whether it changes a candidate mechanism | Table below. |
| Prior art | Literature search on ten mechanisms and bounds the project does not cite | Summarised in the candidate table. |

## Assessment

**Mathematical soundness: good.** The written arguments hold up. The formal proofs are genuine but cover only small algebraic steps: Pascal coefficients, three polynomial sign lemmas and an interval lemma. No physical statement is formalized, and the ledger says so.

**Novelty: low.** The lattice, detector and winding results descend from a short list of classical theorems: analyticity of bounded-generator dynamics, Hegerfeldt's theorem with the two-constants bound, the Denjoy–Carleman and Ingham quasi-analyticity criteria, the Abel translation equation, Fine–Wilf, and small-divisor estimates. The referee's estimate for the 78 rows labelled proved-math is that about 85–90% are correct, about a quarter are non-trivial, and 5–10% are new. The one sampled result that looks new is the logarithmic correction in claim B24, which is a sketch with untracked constants.

**Physical relevance: narrow.** Results are conditioned until they cannot fail. Thirteen notes analyse light circling a compact universe, a configuration with no observational counterpart. Five notes establish the differentiability of the past boundary of a model that the data exclude. Eight notes bound detector statistics in models with no spatial structure.

**Empirical rigor: careful work on the wrong measurements.** Provenance, checksums and covariance caveats are exemplary. But 20 notes analyse atomic-clock ratios, which by the project's own claims C1 and D4 cannot see a common change of clock rate. No note uses supernova distances, baryon acoustic oscillations or the microwave background, the only data that measure acceleration. The roadmap defers them until a model exists, and no model was sought.

**Process: the review step never says no.** The review ledger has 83 sections and 83 acceptances. No result was rejected, withdrawn or judged not worth recording. Reviewers checked whether each statement was true, and it was. Nobody was asked whether it mattered or was already known. One replay shows the pattern: `experiments/exponential_receiver.py` asserts agreement between two grid resolutions at frequencies away from the supremum that claim B24 is about, so it passes without testing the claim.

The failure is in how the next question is chosen. The charter rewards a verified checkpoint every 10–45 minutes and counts a scoped impossibility as success. The cheapest way to satisfy both is to pick the nearest question that can be closed sharply. Repeated 84 times at one commit every 5.6 minutes, that is a random walk away from the mission.

## Advancing or fragmenting

| Line of work | Notes | Use measured or published values | Changed a candidate mechanism |
| --- | ---: | ---: | ---: |
| Lapse, lattice, scalar and cone foundations (01–04, 06, 10) | 6 | 2 | 5 |
| Disformal acceleration (11, 12, 15, 21, 27, 48–50, 53) | 9 | 2 | 6 |
| Atomic clocks and varying constants | 20 | 16 | 0 |
| Winding and ring clock inverse problems | 13 | 0 | 1 |
| Classical lattice fronts and detectors | 10 | 1 | 1 |
| Astrophysical spectra and timing | 10 | 10 | 1 |
| Quantum detector continuation | 8 | 1 | 3 |
| Past-boundary regularity (29, 32, 34, 38, 43) | 5 | 0 | 0 |
| Anisotropy and moving-clock tests | 3 | 3 | 1 |

The coding was generous: 18 of 84 notes say they accept, reject or reopen a mechanism for U, T or A. Fourteen of those come from the first 48 notes. Three lines of work holding 38 notes produced one such statement between them. The ledger has 104 rows, two of them open (B2 and D3) and none conjectural. A project with no conjectures is not searching for an explanation.

Several notes found things that matter to other communities: the Boulder ratio change between campaigns, two archive files with identical contents, a table that disagrees with its figure, and a calibration disagreement in strontium ion clocks. They are worth one file addressed to those groups. They are not steps toward this project's question.

## Corrections to the strongest result

Claims D6, D9 and D12 exclude acceleration driven by a constant disformal coupling by comparing gravitational-wave and photon arrival times. The mathematics is right. Four things are missing.

**The models have no decelerated past, and that alone refutes them.** The project proved that an accelerating state persists into the whole regular past (D9, D12) and used this only to extend the timing argument. Its direct consequence is that matter clocks never saw deceleration. In the scalar-only branch the material Hubble rate is

$$H_m(z)/H_0=\sqrt{\frac{1+|s_o|}{(1+z)^{-6}+|s_o|}}\le\sqrt{3/2},\qquad |s_o|>2 ,$$

so it never exceeded 1.225 times today's value, and it changes by at most 2.1% between redshifts 0.51 and 2.33. DESI's second data release gives Hubble distances $D_H/r_d=21.863\pm0.427$ and $8.632\pm0.101$ at those redshifts, a ratio of $2.53\pm0.06$ that needs no calibration of the ruler or of $H_0$. Under independent Gaussian errors the branch misses by about 26 standard errors. The order of events is also reversed: these models accelerate first and decelerate later. The DESI values were taken from papers that tabulate the release and must be replayed from the primary files before the ledger records an exclusion. [Replay of the bound](../experiments/lapse_volume.py)

**Three further exclusions were reported by the referee and need a primary-source replay.** Solar-system tests bound the disformal factor at $|D\dot\phi^2|<4\times10^{-7}$ where acceleration needs more than 2 (Ip, Sakstein and Schmidt, arXiv:1507.00568). The same paper's Newton constant scales as the cube of the tensor-to-photon speed ratio, so every accelerating state has $\dot G/G\ge1.5H_0$, about four orders above lunar laser ranging. Gravitational waves are the slow wave in every accelerating branch, so cosmic rays would lose energy to gravitational Cherenkov radiation (Moore and Nelson, arXiv:hep-ph/0106220). Each is independent of the source-lag assumption that D6 carries.

**The scalar equation is ill-posed inside matter.** The kinetic coefficient $K=1+D\rho/b^2$ is negative for the required sign of $D$ wherever the local density exceeds roughly the cosmic mean. The host galaxy, the neutron stars and the detector all sit there. The referee reports that the cited source (Koivisto, Mota and Zumalacárregui) states the sign condition in the sentence after the equation the project uses.

**The conclusion is prior art.** Sakstein and Jain (arXiv:1710.05893) state that theories in which acceleration arises from disformal couplings are constrained by the same event, and Ezquiaga and Zumalacárregui (arXiv:1710.05901) give the general statement. The project's contribution is a set of sharp constants inside a family that was already closed. Claims D10, D11 and D21 concern a scalar speed nobody observes and carry no empirical weight.

There is also a gap. The **conformal** coupling $\tilde g=A(\phi)^2g$ was never analysed. It keeps every cone equal, so no timing argument touches it, and the referee showed it can produce matter-frame acceleration with Einstein-frame deceleration:

$$q_m=\frac{q_E-\alpha'/(1+\alpha)}{1+\alpha},\qquad \alpha=\frac{d\ln A}{d\ln a}.$$

It needs the conformal factor to change by at least 6% over the last half e-fold while $\dot G/G$ today is below $10^{-4}H_0$, and screened versions are covered by the no-go theorem of Wang, Hui and Khoury (arXiv:1208.4612). Closing it is one pass and completes the impossibility result for universally coupled scalars.

## Connections the ledger does not draw

**1. The lattice and detector results are one theorem.** Claims B1, B9, B12, B17 and B19–B24 all follow from a spectral condition implying analyticity in time. A bounded generator gives entire matrix elements. An energy bounded below gives a bounded analytic boundary value. An energy tail gives uniqueness exactly when a logarithmic integral diverges. Stated once, the consequence is a three-way classification:

- A continuous-time lattice with bounded finite-range interactions cannot have an exact cone and transport at once. It has only exponentially small leakage (Lieb–Robinson).
- A discrete-time local update rule can have both. The project's own driven dimer chain (B14) is one. Such a rule with nonzero index is not generated by any local Hamiltonian.
- A relativistic field theory has exact cones for commutators, at the price of unbounded local generators. Raw detection probabilities still have no exact front. Only differences between preparations are causal.

This contradicts a line in the previous roadmap, which says a finite-step update rule cannot establish the origin of causality. By B12 it is the only lattice route to an exact cone.

**2. The null results are an elimination argument.** Normalised to the Hubble rate, $H_0\approx6.9\times10^{-11}$ per year, the natural size of any temporal expansion:

| Where temporal structure could act | Best bound | Relative to $H_0$ |
| --- | --- | --- |
| Differential clock rates between species (varying constants) | $\dot\alpha/\alpha$ to $2.5\times10^{-19}$ per year (PTB, 2023) | $4\times10^{-9}$ |
| Common clock rate against gravity ($\dot G/G$) | $(-5.0\pm9.6)\times10^{-15}$ per year (lunar laser ranging) | $1.4\times10^{-4}$ |
| Gravitational against electromagnetic cone | $-3\times10^{-15}$ to $+7\times10^{-16}$ (GW170817) | — |
| Limiting speeds of different particles | $10^{-15}$ to $10^{-23}$ | — |
| Cosmological clock stretch | exponent $1.003\pm0.005\pm0.010$ (1,504 supernovae) | — |
| The gravitational constraint sector | not constrained by any local test | open |

The second row is absent from the repository. It is the only clock comparison sensitive to a common change of rate, which is what "temporal expansion" literally means, and it already sits almost four orders of magnitude below the Hubble rate. The last row is where the remaining room is.

**3. Claim A1 has a converse, and it is the original intuition made exact.** If the homogeneous lapse is tied to the scale factor, $N=N(a)$, instead of varied freely, the Hamiltonian constraint is lost. Time-translation invariance then conserves $E=Na^3(\rho-3H^2/8\pi G)$, and the Friedmann equation gains a fluid:

$$H^2=\frac{8\pi G}{3}\Big(\rho-\frac{E}{N(a)\,a^3}\Big),\qquad w_{\rm extra}=\frac13\frac{d\ln N}{d\ln a}.$$

$N\propto a^{-3}$ is unimodular gravity, and the fluid is a cosmological constant that arises as an integration constant. $N$ constant is the projectable or mimetic case, and the fluid is pressureless (Mukohyama's "dark matter as an integration constant"). The general case is generalized unimodular gravity (Barvinsky and Kamenshchik, arXiv:1705.09470), where $w=2\,d\ln N/d\ln\gamma$ for spatial volume element $\gamma$. Matter still follows one metric and gravitational waves travel at light speed. That is why every clock and cone test in the ledger is null while the expansion history can still change. [Numerical check for six lapse laws](../experiments/lapse_volume.py)

**4. U and T are one target.** Given a relativity principle, a finite invariant speed and time dilation are the same fact. Claim D3 asks one mechanism to explain three things. It should ask for the origin of Lorentz symmetry, the origin of acceleration, and separately whether anything links the two.

## Assumptions to drop

- **That an explanation must be a new field coupled to matter.** Every such coupling is now excluded or bounded far below the Hubble rate. The alternatives are a restricted symmetry (item 3), an inhomogeneous lapse, and a discrete substrate.
- **That homogeneity is harmless.** Note 01 observes that a spatially varying lapse is physical, since it is the gravitational potential, and then sets it aside. A proposed explanation of acceleration by clock-rate differences between voids and bound structures (timescape cosmology) is the inhomogeneous version of this project's idea.
- **That predictive value means a deviation from relativity in the laboratory.** There is none to four to twenty-three decimal places. The surviving predictive content is cosmological.
- **That causal-order approaches can be dismissed because order is their input.** The charter asks for explanatory and predictive value. Causal-set theory made the one quantitative prediction that links discreteness, Lorentz invariance and the size of the cosmological constant. It should be judged on that prediction.
- **That a sharper bound in an excluded model is progress.**

## Candidate mechanisms not examined

| Candidate | What it would explain | Discriminating observation | Standing and risk |
| --- | --- | --- | --- |
| **Lapse tied to spatial volume** (generalized unimodular gravity) | A, with U and T untouched by construction | Dark-energy history and sound speed are fixed by one function. Published stability conditions forbid crossing $w=-1$. In this review's algebra they also require $dw/d\ln a>3\lvert w\rvert(1+w)$, and subluminal sound requires $3\lvert w\rvert(1+w)(1+\lvert w\rvert)$, above the whole canonical quintessence band. | Never compared with data. Equivalent to a subclass of k-essence, so the gain may be interpretive only. Its authors thought the no-crossing rule likely fatal, but 2025–2026 analyses find thawing models fit DESI about as well as models that cross. Highest priority. |
| **Inhomogeneous lapse** (timescape, backreaction) | A as a clock-rate effect inside general relativity | A one-parameter distance relation testable on calibration-free BAO ratios | Favoured on one supernova sample by its proponents, disfavoured by AIC on DES supernovae with angular BAO (arXiv:2406.05048). Relativistic simulations find clock-rate differences far too small. One bounded test. |
| **Discrete causal order** (everpresent Λ) | U exactly, T by counting, A by number fluctuations of order $H^2$ | Stochastic dark energy that changes sign | Fits supernovae in some realisations but fails the microwave background badly (Das, Nasiri and Yazdi, arXiv:2307.13743). Not yet tested on DESI. One bounded test, low prior. |
| **Conformal clock coupling** | A with all cones equal | History of Newton's constant since redshift 0.6 | Expected no-go. Closes the scalar family. |
| **Kinematic groups** (Bacry and Lévy-Leblond; algebra stability) | That a speed and a cosmological time scale exist together as the two invariants of the generic kinematic algebra | Predicts a strictly constant Λ | Structural, fixes no magnitude. One literature note, no calculation. |
| **Exact-cone substrates** (cellular automata; strongly coupled fixed points) | U | Species speed differences below $10^{-21}$ need a suppression exponent of at least 1.3 between the TeV and Planck scales. Weak coupling gives logarithms (claim B4). Strongly coupled fixed points allow at most 2, and the explicit holographic examples give about 0.7 (Bednik, Pujolàs and Sibiryakov). | Hard known problem. Record the thresholds and stop unless a new idea appears. |

Three connections to other open problems deserve a sentence each. The lapse–volume family contains both a cosmological constant and pressureless dark matter as integration constants, so one constraint could in principle supply the whole dark sector. The stability conditions appear to allow only the order Λ-like then dust-like, the reverse of what a unified dark fluid needs. Proving or refuting that is a bounded question. Second, a thawing dark energy lowers the Hubble constant inferred from the microwave background and worsens that tension, which counts against the candidate. Third, preferred-time theories are where relativistic versions of modified galactic dynamics survive the gravitational-wave speed bound. That is a lead for later, and only if the first candidate survives.

## Research direction

The thesis to test is this. **A relation between temporal and spatial expansion cannot appear in any clock or signal-speed measurement. It can only appear in the constraint sector of gravity, where it is equivalent to a dark fluid whose history and sound speed are fixed by a single function.** If that is right, the dark sector is the price of a restricted time symmetry. If the admissible histories cannot fit the distance data, the idea is dead in its most exact form, and that is the scoped impossibility result the charter asks for.

Each pass below names the ledger row it can change.

**Pass 1. Close the universally coupled scalar family (row D3, acceleration).** Replay the expansion-history bound from the primary DESI release with checksums. Replay the solar-system, $\dot G$ and Cherenkov exclusions from their primary sources. Derive the conformal case: the minimum change of Newton's constant since redshift 0.6 compatible with matter-frame acceleration and Einstein-frame deceleration, compared with ranging, ephemeris and Cassini bounds. Cite the 2017 prior art. *Decision:* if the conformal case fails, record one theorem covering conformal and disformal couplings and freeze the family. If it survives, it becomes a candidate.

**Pass 2. Write the state of the question (rows B2, D3).** No new result. Replace the reverse-chronological status file with one page: the elimination table, the three-way cone classification with its classical sources, the suppression exponent that emergent Lorentz symmetry needs, and D3 split into three rows. Add relevance and novelty to every ledger row.

**Pass 3. Lapse–volume theory (row D3, acceleration).** From the primary papers (arXiv:1705.09470, 1903.09897, 2011.06521), verify the fluid, the sound speed $c_s^2=w(1+w)/\Omega$ with $\Omega=1+w+2\,d\ln w/d\ln\gamma$, and the stability conditions $w/\Omega>0$, $1+w>0$. Derive the admissible region in the plane of $w$ and $dw/d\ln a$ and check this review's bounds. Decide whether the k-essence equivalence leaves any observable difference. Decide the unified-dark-sector question above. Characterise the closed family $w=-1/(1+(a/a_t)^{3\kappa})$, which is stable for $\kappa>1$, has $c_s^2=\lvert w\rvert/(\kappa-1)$, and makes acceleration transient. *Decision:* if no stable subluminal history has $w$ near $-0.8$ today, record the obstruction and stop.

**Pass 4. Lapse–volume against data (row D3, acceleration).** Before fitting, write the statistic, data products and thresholds in a predictions file. Use DESI DR2 distances with their covariance, compressed microwave-background priors and one supernova sample, all small public files. Compare with a cosmological constant and with the two-parameter $w_0$–$w_a$ form by the same statistic. Then freeze a prediction for the final DESI distances. *Decision:* the candidate is disfavoured if the best admissible history is worse than a cosmological constant by the registered threshold, or if only superluminal histories fit. A rough reading of the current DESI, microwave-background and recalibrated DES fit ($w_0=-0.80\pm0.05$, $w_a=-0.72\pm0.21$) puts the central value inside the stable band and just outside the subluminal one, so the test is live in both directions.

**Pass 5. Inhomogeneous lapse (row D3, acceleration).** Search for an existing DESI DR2 test of timescape first. If none exists, compute its distance relation and test the calibration-free ratios used in Pass 1. One pass, then decide.

**Pass 6. Everpresent Λ (row D3, link).** Optional. Register the fraction of realisations that must pass, then test on the same distance products.

**Stopping.** If Passes 3 to 6 all fail, commission the adversarial audit the charter requires. The project's product is then a specific impossibility statement: no temporal mechanism is distinguishable from general relativity with a dark fluid by any current local or cosmological observation.

## Notes 85–98

Fourteen notes reached main while this review was being written. They were read in summary and not audited. Three continue the winding-light problem, four test supernova light-curve widths on measured DES photometry, five extend the disformal family to potentials and a field-dependent coupling, one bounds a detector and one calibrates a clock. The supernova notes are the first to use cosmological data, which is a step in the right direction. The rest continue the pattern described above.

The disformal notes matter for Pass 1. Note 97 finds that a coupling passing through zero lets all four speeds coincide while matter clocks still report acceleration, and note 98 closes that case with another timing bound. Note 97's own identity $d(D\dot\phi^2)/d\ln a=2b^2(q_E-q_m)$ gives a shorter route. If the solar-system limit $|D\dot\phi^2|<4\times10^{-7}$ holds as the referee read it, the coincidence lasts at most $4\times10^{-7}/(q_E-q_m)$ e-folds, about twelve thousand years for a difference of one half. The useful form of the result is therefore a ceiling on $q_E-q_m$, the part of the measured acceleration that is a clock effect. Pass 1 should state it that way for the whole family, potentials and variable couplings included.

## Frozen lines and reopening conditions

| Line | Reopen only if |
| --- | --- |
| Winding and ring clock inverse problems (13 notes, and the previous "next bounded question") | A compact direction or a guided closed light path is identified in data |
| Past-boundary regularity of the disformal models (5 notes) | Pass 1 fails to exclude the models |
| Further sharp constants inside the disformal family (potentials, variable couplings) | Pass 1 leaves a history that passes every non-timing bound |
| Detector continuation and lattice front bounds (18 notes) | A candidate substrate predicts a measurable leakage or dispersion scale |
| Atomic-clock archive replays (20 notes) | A candidate predicts a differential clock response of stated size and sign |
| Lens delays, burst dispersion, absorber spectra | A candidate predicts energy- or path-dependent propagation |

## Charter changes

The project owner approved these on 8 December 2026 and they are now in `AGENTS.md`.

1. **Mission gate.** A pass opens by naming the ledger row whose classification could change and the observation that would change it. At most one pass in five may proceed without one.
2. **Cheapest test first.** Before deriving bounds inside a model, compare its background history with expansion-rate, solar-system and $\dot G$ data.
3. **Relevance and novelty are recorded.** Each row carries decisive, supporting or tangential, and new, corollary or textbook. "Sharp" is not a classification.
4. **Review can say no.** A reviewer returns a relevance verdict and a prior-art search for the conclusion, and may answer "correct but not worth recording". Reviewer reports are stored, not only the lead's summary of them.
5. **Synthesis cadence.** After every eight notes, one pass adds no result and rewrites the one-page state of the question.
6. **Registered predictions.** Statistics and thresholds are committed before new data are examined.

## Limits of this review

- The proof audit sampled 14 of the first 84 notes. The estimate of correctness has a wide interval. Notes 85–98 were not audited.
- The referees are instances of one model family, different from the family that wrote the project. They did not see this review's conclusions.
- The stability band, the closed family and the reading of the DESI fit are this review's own algebra on published formulas. They are entered in the ledger as conjectural and are the first thing Pass 3 should check.
- Literature numbers came from fetched abstracts and full-text pages, and the DESI distances from papers that tabulate them. None is pinned by checksum.
- The solar-system, $\dot G$, Cherenkov and ill-posedness findings are a referee's derivations from cited papers. Only the expansion-history bound was derived twice independently.

## Evidence

**Replay.** `python3 -m unittest discover -s tests` (65 tests before this review, 71 after); every `python3 -m experiments.*` module documented in the README; `lake build` and `lake env leanchecker` for Lattice, Dust, Burst and Kinetic on Lean 4.32.1. `experiments.tidal_figure` needs two external PDFs and was not run.

**Cells.** The reviewer was Claude Fable 5.2. Two Claude Haiku 5.5 workers at xhigh effort did the source check and the note coding. Three Claude Fable 5.2 cells did the disformal referee report, the sampled-proof referee report and the literature search. None could edit the repository. Their reports are stored in full: [disformal referee](2026-12-08-cells/disformal-referee.md), [sampled-proof referee](2026-12-08-cells/sampled-proofs-referee.md), [literature scout](2026-12-08-cells/literature-scout.md), [source check](2026-12-08-cells/source-check.md) and the [note coding table](2026-12-08-cells/note-coding.tsv).

**Source check.** All 20 records exist. The PRL record and arXiv:2512.21428 are the same paper. Four descriptions are loose: the Thiele experiment is feedforward, not a heralded gate; Zhou et al. report a new measurement combined with earlier beam results; the ENGRAVE paper concerns SN2025ulz, which its authors judge unrelated to the trigger; and Magueijo's abstract does not say the disformal relation is constant.

**Literature used above.** Generalized unimodular gravity: arXiv:1705.09470, 1903.09897, 2011.06521, 2003.10862. Projectable and mimetic dust: arXiv:0905.3563, 1308.5410, 1601.05405. Everpresent Λ: arXiv:astro-ph/0209274, 1703.06265, 2307.13743, gr-qc/0612128. DESI: arXiv:2503.14738, 2503.14739, 2503.14743, 2607.27410, 2511.07517; thawing fits: arXiv:2504.15190, 2504.16337, 2605.13546. Bounds: arXiv:2012.12032, 2201.09804, 1710.05834, hep-ph/0106220, hep-ph/9812418, 1306.6095. Emergent Lorentz symmetry: arXiv:gr-qc/0403053, 1305.0011, hep-ph/0404271, 1306.1934, gr-qc/0605006. Kinematic groups: doi:10.1063/1.1664490, arXiv:hep-th/0410212. Disformal prior art: arXiv:1710.05893, 1710.05901, 1710.05877, 1710.06394, 1608.01982, 1507.00568. Time dilation: arXiv:2406.05050, 2306.04053.
