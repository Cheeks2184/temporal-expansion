# Radiation excited during a finite sound-speed crossing

**LV2/D42.** The gapped incoming-mode prescription of [note 275](275-transported-incoming-radiation.md) becomes singular when the dark and radiation sound speeds coincide. The coupled initial-value equations remain regular. Test a different preparation, a forward dark wave with zero initial radiation curvature and velocity. The [finite numerical test](../ROADMAP.md) was committed at b21788d before integration. This tests a linear gravitational transfer, independently of the quadratic mixed-wave experiment. A swept forcing frequency has a finite-window stationary-phase response. [Kevorkian](https://doi.org/10.1137/0120039)

## Preparation in conformal units

Use the two-perfect-fluid flat Einstein universe of note 275 with no ordinary dust. Set the crossing scale factor and conformal Hubble rate to one, η_*=0 and equal background energy densities there. Set the comoving wave number k in units of ℋ_*. Define c²=(1+2a⁶)⁻¹, e=a⁻⁴ and d=√3 c for the radiation and dark densities in units of either crossing density. Friedmann gives ℋ=a√[(d+e)/2], a′=aℋ, g_d=3a²d(1−c²)/4 and g_r=a²e. Thus at the crossing s=c=1/√3, c′=−2s, g_d=1/2. On the prepared interval |η|≤W=k^(−2/5) use the exact Einstein-constrained system of note 275. Dark comoving density in enthalpy units and velocity start at (u,v)=(1,ic_i); the real field is obtained by adding the conjugate Fourier mode and scaling the overall perturbation into the linear regime. The physical radiation data are (z,w)=(3ζ_r,−3ζ_r′/k)=(0,0). No independent metric potential is added. Read out the modulus of (z−iw/s)/2 at exit, normalized to the incident unit u. This is an instantaneous forward acoustic projection in the radiation basis, while gravitational forcing is still present.

The radiation equations give z″+k²s²z=−2k²Φ. At leading short wavelength the forcing is 2g_d u. A forward wave with local phase −k∫c dη drives the forward radiation projection with magnitude set by the integral of g_d exp[ik∫(s−c)dη]/(ks). Freezing that prefactor and the dark amplitude to the unit incident value at the crossing, discarding a constant phase, and linearizing the speed difference gives

    A_F = g_d*/(ks) |∫_{−W}^{W} exp(ik |c′_*| η²/2) dη|.

This retains both endpoints. Launch amplitude evolution, metric feedback, speed curvature and driven endpoint response can change the value. Accuracy below is measured by solving the original system. The finite Fresnel estimate is distinct from its infinite-window asymptote.

## Finite replay

| k/ℋ_* | Coupled amplitude | Finite Fresnel estimate | Absolute difference / coupled amplitude |
| ---: | ---: | ---: | ---: |
| 512 | 0.000206862861 | 0.000232043020 | 12.17% |
| 2048 | 0.0000273012402 | 0.0000289004774 | 5.86% |
| 8192 | 0.00000311672013 | 0.00000321105409 | 3.03% |

The [reference replay](../experiments/rolling_sound_crossing.py) advances the regular four-component complex system and the background together using RK4. The largest fractional amplitude change on halving the time step was 1.2×10⁻⁸ or less; an [independent implementation](../reviews/2026-12-09-transfer/linear-speed-crossing-replay.md) reproduced the three amplitudes. Its 2.94% error at the highest wave number uses the estimate as denominator. Both conventions meet the 15% criterion; doubled resolution meets the 1% criterion. These are deterministic convergence checks.

The largest physical wave number at k=8192 is about 8420 ℋ_*/a_* at entry. The two proper angular frequencies there are c_i k/a_i and s k/a_i. A material description must support the whole proper-frequency and wave-number trajectory, with negligible damping or additional modes on the interval. The calculations assume ideal hydrodynamic radiation; its mean free path also matters. No ultraviolet or fluid cutoff has been independently measured here. The registered numerical criterion passes for this preparation. Its physical-band requirement remains open. The result gives neither an emitted on-shell amplitude after separation nor an observed cosmological signal. An identical material in GR predicts the same transfer. Empirical viability of the original cosmology and predictive superiority over ΛCDM remain open; no microscopic law or scale was eliminated.
