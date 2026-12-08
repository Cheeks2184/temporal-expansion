# Literature scout report

Cell: Claude Fable 5.2 with web search and page fetch, no file access. Run on 8 December 2026. Every claim was checked against arXiv abstracts or full-text HTML, INSPIRE records, or the page linked; numbers are as printed there. Nothing is pinned by checksum. Anything not checked is marked UNVERIFIED. The report is reproduced as returned.

## 1. Generalized unimodular gravity

- (a) The constraint is `(−g^00)^(−1/2) = N(γ)`, with `γ = det γ_ij` (https://arxiv.org/abs/1903.09897; original proposal https://arxiv.org/abs/1705.09470).
- (b) The effective fluid has `u_μ = −δ^0_μ N` and `p = wε, w = 2 d ln N/d ln γ, ε = λ/√γ` (eq. 2.4).
- (c) With `Ω = 1 + w + 2 d ln w/d ln γ`, the scalar sound speed is `c_s² = w(1+w)/Ω`. No ghost and no gradient instability requires `w/Ω > 0, 1+w > 0` (eq. 6.51). For Ω = 0 the scalar is non-dynamical and w < −1 is allowed, but w = −1 "cannot be crossed".
- (d) The tensor action (eq. 6.22) is the GR one, so tensors are luminal. This is the cell's reading of the equation; the paper does not state it in words.
- (e) No confrontation with data exists; an arXiv search on the phrase returns 10 papers, none fitting data.
  - The authors say the no-crossing result is "likely to disable" the theory as dark energy.
  - Kamenshchik–Tronconi–Venturi claim crossing "at least at the level of the Friedmann model", with no perturbation analysis (https://arxiv.org/abs/2003.10862).
  - The covariantized theory is equivalent to k-essence (https://arxiv.org/abs/2011.06521).
  - Latest paper: Fabris–Kamenshchik 2026 (https://arxiv.org/abs/2606.16378).

## 2. Projectable Hořava–Lifshitz and mimetic gravity

- Mukohyama: the Hamiltonian constraint is global, so a pressureless-dust component appears as an integration constant (https://arxiv.org/abs/0905.3563).
- Chamseddine–Mukhanov: isolating the conformal mode with an auxiliary metric and scalar makes it dynamical, and it mimics cold dark matter (https://arxiv.org/abs/1308.5410).
- Relation: IR projectable HL is GR plus a fluid with `10^-42 ≲ c_s² ≲ 10^-20`, and the conclusions "hold also for the mimetic matter scenario". Strong coupling (cutoff up to ~10 TeV) "obscures" Hořava's quantum-gravity programme (https://arxiv.org/abs/1601.05405).
- Viability of projectable HL: the scalar graviton is a ghost or unstable, and strongly coupled as λ→1 (https://arxiv.org/abs/0910.1998); only the non-projectable version is free of both (https://arxiv.org/abs/1007.3503); projectable HL is nonetheless perturbatively renormalizable (https://arxiv.org/abs/1512.02250); caustic avoidance is conjectured only (https://arxiv.org/abs/0906.5069).
- Viability of mimetic gravity: gradient or ghost instabilities (https://arxiv.org/abs/1604.08586, https://arxiv.org/abs/1703.02923); the original theory has c_T = c (https://arxiv.org/abs/1811.06830).
- GW170817 bounds, khronometric: `|β| ≲ 10^-15` (https://arxiv.org/abs/1711.08845). Then either `|α| ≲ 10^-7` with λ unconstrained, or `|α| ≲ 0.25×10^-4` with `λ ≈ α/(1−2α)`. BBN gives `λ ≲ 0.1` (https://arxiv.org/abs/2103.00929).
- GW170817 bounds, Einstein-aether: `|c13| ≤ 10^-15` (https://arxiv.org/abs/1802.04303); `|c_a| ≲ 10^-7`, `|c_θ| ≲ 0.3`, c_ω essentially free. Pulsars tighten α1 about tenfold (https://arxiv.org/abs/2104.04596).

## 3. Everpresent Λ

- Prediction: Λ fluctuates with zero mean and magnitude ~1/√V ~ H², so it is always of order the ambient density; the sign flips roughly every Hubble time (https://arxiv.org/abs/astro-ph/0209274, https://arxiv.org/abs/2304.03819).
- Zwane–Afshordi–Sorkin: it fits "as well as ΛCDM" and eases the H0 and Lyα-BAO tensions (https://arxiv.org/abs/1703.06265).
- Das–Nasiri–Yazdi II: a small fraction of seeds beat ΛCDM on supernovae, but Model 1 "struggles" on the CMB. Even with Λ suppressed near last scattering, χ² is "much larger than that of ΛCDM", and the favoured fluctuations are smaller than typical (https://arxiv.org/abs/2307.13743).
- Barrow: CMB isotropy forces the fluctuations too small to dominate at z < 1000 (https://arxiv.org/abs/gr-qc/0612128).
- 2024–2026: no DESI confrontation found. The only related work is on causal-set action fluctuations (https://arxiv.org/abs/2407.03395).

## 4. Dark-energy evidence

Preference for w0wa over ΛCDM, as printed:

| Combination | DR2 key paper (2025) | DR2 Results IV (July 2026, adds Lyα AP) |
| --- | --- | --- |
| DESI alone | 1.7σ | 1.9σ |
| DESI + CMB | 3.1σ | 2.7σ |
| DESI + Pantheon+ | 1.7σ | not given |
| DESI + Union3 | 2.7σ | not given |
| DESI + DESY5 | 3.3σ | not given |
| DESI + DES-Dovekie | not given | 2.1σ |
| DESI + CMB + Pantheon+ | 2.8σ | not given |
| DESI + CMB + Union3 | 3.8σ | not given |
| DESI + CMB + DESY5 | 4.2σ | not given |
| DESI + CMB + DES-Dovekie | not given | 3.2σ |

Sources: https://arxiv.org/abs/2503.14738 (Table 6) and https://arxiv.org/abs/2607.27410.

- DES-Dovekie recalibration: 3.2σ, "reduced from 4.2σ", with `w0 = −0.803 ± 0.054, wa = −0.72 ± 0.21`, and "only a weak preference" (https://arxiv.org/abs/2511.07517).
- No DR3 cosmology paper exists. The survey finished in April 2026 and five-year results are expected in 2027 (https://news.osu.edu/desi-finishes-observations-for-largest-3d-map-of-universe/). Euclid DR1 cosmology: UNVERIFIED, nothing found.
- Crossing w = −1: DESI reports a "clear preference for models that feature a phantom crossing", while alternatives "cannot yet be ruled out" (https://arxiv.org/abs/2503.14743).
- Fragility: the signal is concentrated in the LRG2 bin (https://arxiv.org/abs/2607.28918), and there is a ~0.04 mag supernova offset (https://arxiv.org/abs/2408.07175). There is no consensus.

## 5. Bounds

- (a) Ġ/G: lunar laser ranging `(−5.0 ± 9.6)×10^-15 /yr` (https://arxiv.org/abs/2012.12032); ephemerides `−2.9×10^-14 < Ġ/G < +4.6×10^-14 /yr (3σ)` (https://arxiv.org/abs/2201.09804); MESSENGER `|Ġ|/G < 4×10^-14 /yr` (https://doi.org/10.1038/s41467-017-02558-1); pulsar J1713+0747 `(−0.1 ± 0.9)×10^-12 /yr` (https://arxiv.org/abs/1802.09206). Newer results: UNVERIFIED, none found.
- (b) c_GW − c lies between `−3×10^-15` and `+7×10^-16` times c (https://arxiv.org/abs/1710.05834).
- (c) Gravitational Cherenkov: `c − c_g < 2×10^-15 c` (galactic origin) or `2×10^-19 c` (extragalactic) (https://arxiv.org/abs/hep-ph/0106220). Update: `−3×10^-14 < s̄^(4)_00` (https://arxiv.org/abs/1508.07007).
- (d) Species speed differences: `c_p − c_γ < 1×10^-23`, `c_γ − c_e < 10^-15`, `|c′−c|_eμ < 4×10^-21` (https://arxiv.org/abs/hep-ph/9812418); `−5.8×10^-12 ≤ κ̃_tr − (4/3)c_e^00 ≤ 1.2×10^-11` (https://arxiv.org/abs/0904.2031); LEP synchrotron `5×10^-15` (https://arxiv.org/abs/0905.4346); `δ_e ≲ 5×10^-21` (https://arxiv.org/abs/1306.6095); electron c-coefficients at ~10^-21 (https://arxiv.org/abs/1809.10742); data tables, v19, February 2026 (https://arxiv.org/abs/0801.0287).

## 6. Emergent Lorentz invariance

- (a) Collins et al.: a Planck-scale preferred frame plus Standard Model loops gives percent-level Lorentz violation unless bare parameters are fine-tuned (https://arxiv.org/abs/gr-qc/0403053).
- (b) Bednik et al. (https://arxiv.org/abs/1305.0011): at weak coupling the running is logarithmic and too slow. At a strongly coupled fixed point `δc ∝ (Λ/Λ*)^(Δ−d)`, where Δ is the dimension of the least irrelevant Lorentz-violating operator. This requires no vector operator with `d−1 ≤ dim ≤ d`. The best case is two powers. Holographic Lifshitz flows have `α ≲ 0.35` (d=4), giving `δc ∼ (Λ/Λ*)^(2α)`, which is "not very strongly suppressed".
- (c) Groot Nibbelink–Pospelov: in the supersymmetric Standard Model the lowest Lorentz-violating operators are dimension five (https://arxiv.org/abs/hep-ph/0404271).
- (d) Quantum cellular automata. D'Ariano–Perinotti: the BCC lattice is the unique one; the speed is `c = a/(√3 t_P)`, with Planck-scale propagation up to √3c at negligible probability; covariance holds only for |k| ≪ 1, and fermion doubling is present (https://arxiv.org/abs/1306.1934). Bisio et al.: the Lorentz group is recovered at low energy and is "nonlinearly distorted" at the Planck scale (https://arxiv.org/abs/1503.01017). Objections: the Dirac walk is only first-order covariant (https://arxiv.org/abs/1404.4499); the QED automaton implies a speed deviation and anisotropy, bounding `Δx ≲ 5.8×10^-36 m` (https://arxiv.org/abs/2506.20136). These are free theories only; that (a) applies once interactions are added is the cell's inference.
- (e) Causal sets: there is no equivariant measurable map from sprinklings to directions, hence no preferred frame (https://arxiv.org/abs/gr-qc/0605006). Swerves are a Lorentz-invariant momentum diffusion with one parameter (https://arxiv.org/abs/0810.5591), bounded by `k < 10^-61 GeV³` (https://arxiv.org/abs/astro-ph/0607485).

## 7. Kinematical groups

- Bacry–Lévy-Leblond proved that, given rotation covariance, parity and time reversal as automorphisms, and "a weak hypothesis on causality", only the de Sitter groups and their contractions occur (https://doi.org/10.1063/1.1664490). That this hypothesis means non-compact boosts is from secondary sources, UNVERIFIED in the original.
- Bacry–Nuyts completed the classification (https://arxiv.org/abs/1711.06111). That they did so by dropping parity and time reversal is from a search summary only.
- Stability: semisimple algebras are rigid by Whitehead's lemma, which is sufficient but not necessary. Mendes: https://doi.org/10.1088/0305-4470/27/24/019. Chryssomalakos–Okon: https://arxiv.org/abs/hep-th/0410212.
- Assumed: kinematics is a finite-dimensional Lie algebra, and rigidity is a physical selection rule.
- Not fixed: the magnitude or sign of the scales, so Λ is not predicted (the cell's inference).
- Criticism: Chryssomalakos–Okon note that Mendes leaves uniqueness "pending". An external published critique: UNVERIFIED.

## 8. Wang–Hui–Khoury (https://arxiv.org/abs/1208.4612)

- (i) The Compton wavelength satisfies `m0^-1 ≲ Mpc`.
- (ii) For `g^J = A²(φ) g^E` with the Milky Way or Sun screened, `ΔA/A ≪ 1` over the last Hubble time (below 10^-6 from the screening inequality). Self-acceleration needs O(1).
- Assumptions: universal coupling and adiabatic tracking of a unique minimum.

## 9. Time dilation

- White et al.: `b = 1.003 ± 0.005 (stat) ± 0.010 (sys)`, from 1504 supernovae (https://arxiv.org/abs/2406.05050).
- Lewis–Brewer: `n = 1.28 +0.28/−0.29`, from 190 quasars (https://arxiv.org/abs/2306.04053).

## 10. Prior art on GW170817 and disformal acceleration

- Sakstein–Jain: `c_γ²/c² = 1 − φ̇²/M_γ⁴`, so `φ̇²/M_γ⁴ ≲ 6×10^-15` and `M_γ ≳ 10 MeV`. Footnote 9 says theories "where the cosmic acceleration arises from disformal couplings are also constrained as photons travel slower than gravitons", citing https://arxiv.org/abs/1612.00453 (https://arxiv.org/abs/1710.05893).
- Ezquiaga–Zumalacárregui: a disformal factor "changes the GW-cone whenever D ≠ 0". Only conformally related or disformally tuned theories survive, and a whole-action redefinition leaves c_g/c unchanged (https://arxiv.org/abs/1710.05901).
- Creminelli–Vernizzi: requiring c_T = c on nearby solutions leaves one quartic/quintic function (https://arxiv.org/abs/1710.05877).
- Baker et al.: constraints on scalar-tensor, vector-tensor and bimetric theories (https://arxiv.org/abs/1710.06394).
- Bettoni et al.: an anomalous speed requires spontaneous Lorentz breaking plus Weyl coupling (https://arxiv.org/abs/1608.01982).
- Lombriser–Lima: self-acceleration with c_T = c fits 3σ worse (https://arxiv.org/abs/1602.07670).
- Counterexample: DHOST self-acceleration with c_T = c (https://arxiv.org/abs/1712.06556).

## Unexploited sharp questions

1. Is the Kamenshchik–Tronconi–Venturi crossing background excluded by eq. 6.51 or the k-essence equivalence, and can any stable N(γ) fit DESI DR2?
2. Is the `c_s²` window `10^-42–10^-20` compatible with small-scale structure and caustic formation?
3. Can any everpresent-Λ realization class match DESI DR2 BAO plus Dovekie while passing the CMB? Nobody has tested this.
4. What Δ and Λ/Λ* satisfy the 10^-21–10^-23 species bounds, and does the fine-tuning argument kill interacting automata?
5. Does rigidity constrain anything beyond the existence of the scales? Probably a clean negative result.

## Follow-up searches by the lead

- DESI DR2 Hubble distances: `D_H/r_d = 21.863 ± 0.427` at z = 0.510 and `8.632 ± 0.101` at z = 2.330, as tabulated in https://arxiv.org/abs/2506.17926 (Table 1) and https://arxiv.org/abs/2503.14739. Other compilations give ±0.425 for the first error. Not read from the release itself.
- Thawing dark energy without a crossing fits DESI DR2 about as well as the two-parameter form in several analyses (https://arxiv.org/abs/2504.15190, https://arxiv.org/abs/2504.16337, https://arxiv.org/abs/2605.13546). Read from search summaries only.
- Timescape: disfavoured by AIC on DES supernovae with angular BAO (https://arxiv.org/abs/2406.05048). No DESI DR2 test was found in one search.
