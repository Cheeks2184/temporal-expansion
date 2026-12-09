# Referee report on the proper-time clock and its gravitating source

I reviewed note 207 at `85edc76994cedf731ff0410c736113a9553df38d` as an independent GPT-6.2 Astra referee at high effort. The LV1/D47 question is whether the same moving material yields both the calibrated clock rate and the restricted gravitating stress over an open interval of physical cell volumes. **Accept the obstruction and the test-clock result under the stated assumptions.** A local curvature test below also rules out exact stress matching after arbitrary dust and vacuum reassignment.

## Clock rate and absolute stress

Use a comoving cell, ordinary proper time τ, velocity v = dY/dτ and c = √(1−v²). The positive instantaneous rest energy of the loaded cell is A = TV+M. Restoring the ordinary lapse n before variation gives L = −A√(n²−Y′²). Thus P = Av/c is the signed Noether momentum of transverse translation and −∂L/∂n = A/c = E. Eliminating v gives E² = A²+P² and c = A/E for either orientation. The clock measures dτₕ/dτ = c. On the unloaded trajectory its rate is c₀ = V/√(V²+B²), with B = |P|/T. For small loading at fixed positive V and P, c = c₀[1+(1−c₀²)M/(TV)+O((M/(TV))²)]. This approximation is controlled by the loading at the volume under consideration. At finite M the point c² = 1/2 occurs at V = (|P|−M)/T only if |P|>M. The note's transition volume B refers to zero load.

Separate lapse variations give the energies TV/c and M/c. The fraction of the total **brane-plus-clock** energy carried by the clock particles is M/A. For P≠0, differentiating D = c⁻²−1 = P²/A² gives −½ d ln D/d ln V = TV/A, proving the finite-load identity even in the presence of separately gravitating spectators. The denominator of that energy fraction excludes spectators. For P=0 the logarithmic slope is undefined. Relabelling V as V+M/T restores the algebraic clock shape but changes the spatial volume measured by ordinary matter. Changing the size of the cell scales V, M and P together and leaves the identity invariant.

The spatial metric enters through TV, giving spatial pressure −Tc for the brane and zero for the comoving particles. The full system obeys dE = Tc dV at fixed M,P, hence p = −dE/dV and ρ = E/V. The particle energy M/c varies as the brane slows despite conservation of rest mass. Its pressureless stress cannot be reassigned wholesale to separately conserved ordinary dust. The full w = −TVA/E² equals the restricted value at this same instantaneous rate, −(1−c²), only at TVA=P². The left side increases strictly with V.

## Local test allowing arbitrary vacuum and dust

An arbitrary relative vacuum density and dust mass add αV+β to the cell energy. Take two volume derivatives at fixed charges:

    E″(V) = T²P²/E³ > 0,
    [M∞ V/√(V²+Bₜ²)]″ = −3M∞ Bₜ² V/(V²+Bₜ²)^(5/2) < 0.

These signs hold throughout V>0, T>0, P≠0 for any positive target normalization M∞ and transition Bₜ. The affine term drops out. Even if both energy and pressure agree at a chosen volume after reassigning dust and vacuum, their local variations disagree. This independently confirms the note's asymptotic argument using only volumes inside the physical interval. Equivalently the full E contains a positive P²/(2TV) correction after subtracting TV+M, whereas the target's first correction to M∞ is of order V⁻².

## Strongest same-input counterexample

Compare two solutions of the same action with equal V,P whose occupied internal levels differ by rest energy δ. In units ℏ=1 this δ can be a calibrated proper level splitting. At fixed background mass M the exact ordinary-frame energy difference is

    ΔE = δ(2A+δ)/[√((A+δ)²+P²)+E]
       = c δ + P²δ²/(2E³) + O(δ³).

Thus a differential excitation at M=0 has energy δc₀ to first order. Its pressure difference at this order is −δ dc₀/dV, exactly the pressure of the restricted component with M∞=δ and Bₜ=B. The stress match for the *difference* is as strong as the clock-rate match. But each solution gravitates with its complete energy. Isolating the difference requires canceling the entire reference background √((TV)²+P²), whose nonzero curvature survives both allowed reassignments. Keeping a finite excitation also retains the quadratic correction. In a prescribed trajectory an ideal spectator phase simply accumulates δ dτₕ. Comparing two finite isolated energy eigenbranches at fixed P additionally includes the change of their transverse velocities.

M includes carrier rest masses and the occupied internal energies, and is constant on a fixed-occupation trajectory. δ is the difference between internal energies. P is the independently specifiable conserved translation momentum. None of the three fixes the other two. The restricted clock charge setting its density is a separate initial datum in the constrained comparator. Giving conventional GR the same action, occupation, calibration and transverse momentum reproduces the entire derivation, including the differential excitation pressure.

## Prior art, relevance and judgments

Koivisto, Wills and Zavala supply the induced-metric particle action, dust stress and Lorentz enhancement of the density in Eqs. (2.16) and (2.28)–(2.32). Their fuller D-brane theory also includes bulk couplings and a Wess–Zumino term. In the constant-warp limit a constant four-dimensional vacuum offset of the form appearing in Eq. (3.9) is already covered by αV. A varying potential, warp factor or dynamical bulk would change the premises. Kamenshchik, Moschella and Pasquier give the unloaded Chaplygin background and its dust-to-vacuum evolution. These precedents establish the mechanism and unloaded stress. I found no basis for claiming priority for the finite-load identity. [Dark D-brane Cosmology, revised primary paper](https://arxiv.org/pdf/1312.2597v2) · [An alternative to quintessence](https://arxiv.org/abs/gr-qc/0103004v2)

**Relevance and novelty.** Supporting for LV1, a corollary under the homogeneous assumptions. Note 173 tests using the transverse position as the clock. The present observable is accumulated worldvolume proper time, so the successful unloaded rate and the finite-load penalty answer a question left open there. The unloaded absolute stress obstruction overlaps note 173. Record the load identity and the distinction between differential and absolute stress once. The causal cone and perturbations of the loaded material are separate questions. [Note 173](../../research/173-extremal-induced-volume.md) · [Constrained target and cone](../../research/131-induced-volume.md)

- **Empirical viability.** Against the restricted positive rolling solution on an open homogeneous interval, this candidate fails an exact necessary stress condition. Its agreement with observed expansion relative to ΛCDM remains untested here.
- **Predictive superiority.** Against GR with identical material and preparation, all derived rates and stresses tie. The clock-fraction identity is conditionally testable if both quantities become independently measurable. There is no held-out result.
- **Explanatory superiority.** The test-clock shape follows from free translation and proper time given T and P. Standard GR grants the same derivation with the same inputs. Superiority as an origin of the full restricted source is unsupported. Neither B nor the target density is selected. Reopen if an independently motivated conserved source couples only the excitation stress to gravity, or if a different specified material action changes the pressure and load relations. LV1 remains open beyond this proposal.
