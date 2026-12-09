# Independent derivation for LV1/D49 — what a single heterotic-circle traversal populates

Examined revision `088bad4a927809e0af554b68fc9ac7a324100203`. Research reviewer, GPT-6.2 Astra, high effort. The registered discriminator is whether a slow passage through the enhanced point produces enough restoring energy in *each* of the sixteen unstable directions to select the circle there. The baseline is nine-dimensional Einstein gravity with exactly the same compactification, loop energy and incoming state.

**Verdict.** A radial passage produces a rank-one quadratic energy. Adding equal velocities along the first Cartan coordinates of both gauge factors populates roots spanning all sixteen Wilson directions. A fixed finite set of light species supplies a Wilson Hessian proportional to the passage speed to the power 7/2. The negative vacuum Hessian stays finite in the slow limit. Even counting the charged fermions, the estimated onset of positivity needs momenta of order the string scale. There is no parametrically slow, controlled window of full stabilization by this one passage. A transient minimum at finite speed, and actual capture there, remain separate open questions.

## Masses and the vacuum comparator

Set ℏ=c=1, use the paper's dimensionless radius R (proper radius in units of √α′), Wilson line A, and E=R²+A²/2. Let Mₛ=1/√α′ and U=(Mₛ/2π)⁹. Work at fixed **nine-dimensional dilaton** in a frame whose metric agrees with the string metric by a constant choice of units. If the ten-dimensional dilaton is held fixed as the radius changes, the reduced dilaton varies and the Einstein-frame potential must be transformed before using these derivatives. At q=(E−1,A)=0, Eq. (5.36) gives the coordinate energy Hessian U diag(416,−306 I₁₆); the vacuum energy is approximately +431.4 U. Table 5 quotes a different positive radial entry (831). I use Eq. (5.36) and its (E,A) coordinates for both Hessians. Only its radial sign enters the criterion. The Wilson entry agrees in both places. These energy Hessians per unit physical eight-volume have mass dimension nine. A modulus pole mass needs the inverse kinetic metric. [Fraiman, Graña, Parra de Freitas and Sethi, Eqs. (2.5–2.7), (5.30), (5.36), Tables 3–5](https://arxiv.org/pdf/2307.13745v2)

For an enhancing state of circle momentum n, winding w and sixteen-dimensional gauge weight π, the signed mass on the light branch is Mₛ(n−wE−π·A)/R. Its square is the physical mass squared. At the point n=w, so the linear mass gradient up to a common sign is Mₛ Q with Q=(w,π). The charged spectrum is:

| Sector | (w,π) at the point | Signed weight count |
| --- | --- | ---: |
| Circle gauge roots | (±1,0), n=w | 2 |
| Gauge roots in the two D₈ factors | (0,±eᵢ±eⱼ), i<j in the same block | 112+112 |
| Fermions in the two chiral spinors | (0,(±½,…,±½)) in one block, restricted sign parity | 128+128 |
| Bifundamental fermions | (0,±eᵢ±e′ⱼ) | 256 |

The source's scalar tachyon class has no massless states here. A gauge root has seven external transverse polarizations in eight noncompact spatial dimensions. Its eighth physical state includes the internal gauge polarization (equivalently the longitudinal mode away from enhancement). I use seven for a bound insensitive to the longitudinal constraint. A ten-dimensional Majorana–Weyl fermion supplies eight physical spin states per signed gauge weight in this enumeration. Both signs already occur; there is no extra particle/antiparticle factor. Neutral moduli and massless neutral bosons have no linear mass gradient.

## Distribution and dilution

Let s_Q=Mₛ|Q·q̇_*| be the signed-mass slope in absolute value (mass squared), measured in proper time at crossing, and h_Q=s_Q/Mₛ². A straight zero-impact passage from the adiabatic vacuum gives f_Q(k)=exp(−π k²/s_Q) per transverse oscillator at physical entry momentum k. This is the outgoing occupation of the local oscillator with frequency squared k²+s_Q²(t−t_*)². Each free charged fermion spin block has avoided-crossing Hamiltonian with diagonal entries ±s_Q(t−t_*) and off-diagonal k, giving the same single-passage probability and respecting the Pauli bound. A mode with identically zero slope and mass has no production by this mechanism. For finite s_Q require H, the fractional drift rate of s_Q and rates for changes in kinetic normalizations small compared with √s_Q, with linear evolution across several production times. Use fixed, dephased out-occupations and collisionless propagation afterward. In particular this calculation does not assign the out-state stress to the middle of the nonadiabatic crossing. [Kofman et al., single-pass production](https://arxiv.org/pdf/hep-th/0403001v2) · [Watson, Eqs. (33–38)](https://arxiv.org/pdf/hep-th/0404177)

Write b=a/a_* for subsequent expansion. At fixed comoving occupations the particle energy per physical volume is Σ g_Q b⁻⁸ ∫ f_Q(k) √[(k/b)²+m_Q²] d⁸k/(2π)⁸. At the enhanced point the first derivative vanishes. Its second derivative is

```text
Kgas/U = C b⁻⁷ Σ_Q g_Q h_Q^(7/2) Q Qᵀ,       C = 5π²/8 .
```

Indeed the momentum integral multiplying Mₛ² Q Qᵀ is S₇ Γ(7/2)(s_Q/π)^(7/2)/[2(2π)⁸], with S₇=π⁴/3. The integration measure makes 1/k integrable. Number density per spin state at entry is s_Q⁴/(2π)⁸. Replacing the distribution by stationary particles would introduce an artificial cusp at the origin and miss this curvature. The particle Hessian decays as b⁻⁷ while the energy at zero mass decays as b⁻⁹. At fixed nonzero mass a sufficiently redshifted population instead has nearly pressureless external stress.

## Two traversals and the least-curved direction

**Radius only.** For A(t)=0 and Ė_* nonzero, both circle roots are produced with h_R=|Ė_*|/Mₛ. Every charged Wilson weight stays massless along the traversal. The produced Hessian has sole positive entry 2g_v C U b⁻⁷ h_R^(7/2) on E, where g_v counts the specified polarizations. In coordinates (R,A) the circle state can depend quadratically on A through its signed mass; the squared mass at the crossing still gives zero Wilson Hessian. The total retains sixteen negative eigenvalues.

**Radial and two Wilson velocities.** Keep Ė_* nonzero and put Ȧ₁=Ȧ′₁=v, all other Wilson velocities zero, h=|v|/Mₛ. Each D₈ contributes the 28 roots ±e₁±eⱼ, j=2,…,8. All have h_Q=h. The four sign choices at each j cancel their off-diagonal terms, giving a Gram matrix diag(28,4,4,4,4,4,4,4) in each block. With both blocks and the two circle roots the produced Hessian has rank 17. For zero radial speed it has rank 16 and the vacuum still supplies positive radial curvature. The gauge contribution alone in these coordinates has minimum eigenvalue

```text
C U b⁻⁷ g_v min{2 h_R^(7/2), 4 h^(7/2)}
```

for the specified polarizations. The weakest Wilson directions are the fourteen coordinates transverse to the driven Cartans. Seven transverse polarizations give the Wilson lower bound 28 C U b⁻⁷ h^(7/2). A **sufficient gauge-only** test is 28 C b⁻⁷ h^(7/2)>306, formally h>1.178 b². Treating eight states as identical free oscillators gives 1.133 b². Failure of a lower bound alone cannot rule out the other species.

**Fermions.** Put t=7/2 and take out the common factor C U b⁻⁷ hᵗ. All 128 spinor weights per block have relative slope 1/2. Their weighted Gram per spin is 32·2⁻ᵗ I₈ in each block. The bifundamental has 56 weights of relative slope 1, two of slope 2, and 198 of slope zero. On each undriven coordinate it contributes 4 per spin. On the pair of driven coordinates the block is 28 I₂ + 2·2ᵗ (1,1)(1,1)ᵀ. All cross terms involving an undriven coordinate vanish. The least Wilson eigenvalue of the specified transverse gauge plus free fermion population, including eight spin states, is therefore

```text
λW/U = C b⁻⁷ h^(7/2) [4 g_v + 8(4 + 32/2^(7/2))].
```

For g_v=7 the bracket is 82.6274. The ratio λW/U is 509.687 b⁻⁷ h^(7/2), and positivity against the vacuum requires h>0.86435 b² for this counted population. With a common free-passage occupation for the eighth gauge degree it becomes h>0.85276 b². The independent gauge-only bound uses the seven decoupled transverse modes. The eighth-state estimate illustrates polarization sensitivity; it is not a real-time string calculation. Flat constant-electric-field Yang–Mills production has a corresponding equality of vector polarizations. Real fermion energies add to these Gram sums; their sign in the virtual one-loop partition function is a different contribution. [Nikishov, vector polarization in a constant electric field](https://arxiv.org/abs/hep-th/0104019)

I checked the counts independently by enumerating the signed roots, even-parity spinor weights and vector products. Their normalized Gram entries for (undriven diagonal, driven diagonal, driven cross-block) were respectively (4,28,0), (2.828427,2.828427,0), and (4,50.627417,22.627417) per polarization.

## Control, stress and capture

At fixed spectrum, every local, scale-free, single-passage light mode with finite inverse-momentum moment contributes O(h^(7/2)) for these Wilson velocities. Rescaling time by √s_Q and momentum by 1/√s_Q removes the slope from its linear mode equations. A different regular longitudinal mode function can change a finite coefficient but cannot supply an inverse power of the speed. The unsuppressed Wilson curvature of the vacuum prevents a slow limiting sequence from passing the sign test even at b=1. Increasing the radial speed while keeping the Wilson speed small helps only the circle roots at linear order. Weak string coupling suppresses higher genera and changes the moduli inertia, but rescales neither term relative to the other at a fixed string-frame traversal speed and dilaton.

The typical physical momentum has k² of order s_Q. In the counted estimate some bifundamental slopes already reach 2h Mₛ² when the formal bound first passes; the Wilson excursion per formation time is itself of order √h for the unit-slope roots. Neither string derivative corrections nor global variation of the mass function then have a parametric suppression. A fixed massive oscillator with a parabolic crossing and minimum gap m₀ contributes an extra exp(−πm₀²/s_Q); the gapped spectrum decouples in the low-energy, slow-passage treatment. Extending a single such formula to the exponentially numerous string modes at string-scale speeds has no controlled error estimate here. Virtual oscillator corrections *are included* in the quoted static vacuum Hessian. No second vacuum zero-point energy should be added. The paper gives 341.6 U from the massless contribution to the vacuum value and 431.4 U including the tower. [Fraiman et al., Table 4](https://arxiv.org/pdf/2307.13745v2)

Even a positive local quadratic form at finite speed could persist only for b⁷ < λW(1)/(306 U) with a fixed collisionless distribution in this approximation. Establishing **capture** requires specifying the incoming kinetic energy and impact parameters, solving the sourced moduli equations, and showing a turn or damping within the tachyon-free basin before dilution or annihilation undoes the restoring force. At small displacement only the quadratic form is probed. At larger displacement the massive particle force per quantum is bounded by its mass gradient. No capture radius or return time follows from the Hessian at zero. Weak coupling can actually worsen a turning-energy comparison since the inertia of a dimensionless modulus scales as M₉⁷, parametrically Mₛ⁷/g₉² at fixed radius.

For an isotropic eight-dimensional external space the pressure is Σ g_Q b⁻⁸ ∫ f_Q (k/b)²/(8ω_Q) d⁸k/(2π)⁸, with ω_Q²=(k/b)²+m_Q². At the point Pgas=ρgas/8. Internal radius and Wilson forces follow from −∂qρgas at fixed comoving distribution. The continuity equation has source +q̇·∂qρgas on its right, balanced by the moduli energy loss. For a spatially flat Einstein background,

```text
28 M₉⁷ H² = Tmod + Λ(q) + ρgas + ρfix ,
Ptotal = Tmod − Λ(q) + Pgas + Pfix ,
Tmod = ½ Gᵢⱼ q̇ⁱ q̇ʲ .
```

Here the stabilizing sector carries any additional dilaton energy and pressure. A fixed reduced dilaton requires a force balance against the loop tadpole, together with stability as q and the gas evolve. For a dynamical reduced dilaton Φ₉ the torus vacuum density in the Einstein frame carries the multiplier exp(18Φ₉/7) in the convention g_E=exp(−4Φ₉/7)g_string. Omitting its supporting sector leaves the dynamics incomplete. Incoming modulus kinetic energy contributes to H even at weak coupling, since its kinetic metric is of gravitational size. A small H during production and small interaction/decay rates afterward are independent checks on a proposed history. The positive gas energy at the symmetric point adds to the positive loop vacuum energy. The single circle leaves eight large spatial dimensions; a four-dimensional model needs the geometry, stress and stabilization of five further dimensions.

## Prior art, relevance and reopening

Particle production near enhanced symmetry and radion trapping at the heterotic self-dual radius are established proposals. Thermal heterotic work also used variable masses of light states to obtain a restoring Hessian for several moduli including Wilson lines. Those occupations are set by a bath; here the incoming trajectory selects the charged roots and fixes their abundance in the leading single-passage theory. This review's scope is the two registered trajectories, their weighted least Wilson curvature, and its comparison with the nonsupersymmetric vacuum saddle. [Kofman et al.](https://arxiv.org/abs/hep-th/0403001) · [Watson](https://arxiv.org/abs/hep-th/0404177) · [Estes, Liu and Partouche](https://arxiv.org/abs/1102.5001)

- **Empirical viability.** Open for cosmology. The ranking is a local theoretical test in nine dimensions, without a calibrated late-time observable.
- **Predictive superiority.** Equal-input gravity has the same masses, production probabilities, stress and instability. The two traversal ranks are conditional predictions of the common material. No discriminating observation has passed.
- **Explanatory superiority.** The symmetry fixes the candidate ratio Rproper/√α′=1. It does not select occupation of the point or calibrate α′ in ordinary matter units. The charge lattice removes the freedom to choose individual light species populations once the incoming vacuum and trajectory are specified. The baseline derives that same conditional reduction. The dilaton sector, string scale, incoming trajectory, extra compactification and vacuum energy remain inputs. The restricted lapse or rolling stress has no derivation here.

Relevance is **supporting** for D49. The root ranks and dilution are conditional mathematical corollaries; the vacuum Hessian is a published numerical input. Full selection in the controlled slow limit is unsupported. A finite-speed claim could reopen with an explicit string production and backreaction calculation that verifies the sign, loop and derivative errors, dilaton balance, and residence in the local basin through a specified expansion interval. A large externally prepared population, a thermal history, or many return passages would require a new preparation and its own stress budget.
