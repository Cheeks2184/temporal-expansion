# Independent review of the weak launch norm

**LV2/P1 · 2026-12-11 · GPT-6.3 Astra, high effort.** Accept the simultaneous signs as a conditional computed supporting corollary. At 3 MeV the signed mass-three number difference grows at **+0.110177637 per e-fold** while the frozen Fermi norm contracts at **−21.353304460 per e-fold**. Its square has logarithmic rate **−42.706608919 per e-fold**. This rules out instantaneous amplification in that norm along this preparation only.

I checked the [registration at 28adb51](../../predictions/weak-launch-norm.md) and the working tree through 999686e. SHA-256 prefixes were `d6f127680d0aa61a` for the [driver](../../experiments/weak_launch_norm.py), `818f61045e0d3d09` and `20e8fd76f0d2c2b0` for the [neutral](../../experiments/neutral_pair_continuum.py) and [charged](../../experiments/electron_pair_continuum.py) routines, `bb215073433f1cfc` for the [CSV](../../data/weak-launch-norm.csv) and `23d1c11044d69a77` for the [draft](../../research/482-weak-launch-norm.md).

## Hessian and flavor challenge

At each momentum diagonalize the Hermitian tangent T. The reference fI stays scalar. Expanding each eigenvalue of the fermionic relative entropy gives b² Tr(T²)/[2f(1−f)] to second order, so the Hessian has no extra half. **Minor wording correction** in the draft is to specify “Hermitian (real symmetric here)”. An arbitrary real antisymmetric matrix can give negative Tr(T²). The implemented preparation is symmetric. In comoving variables the measure is y²dy. Equal charge copies cancel from the ratio. The frozen norm rate is ⟨B,C′B⟩/⟨B,B⟩ since Tr(B[H,B])=0 and [δH,fI]=0. At b=0 this is a rate of the nonzero tangent B, not a logarithm of zero relative entropy.

I rotated diag(0.280656,−0.652144,0.371488) to the flavor basis with the real 461 angles, calling the resulting matrix V. Tr(V²)=0.642062921216, whereas the squared flavor diagonals sum to only 0.01880787356. Omitting coherent entries would lose most of the norm. With P the electron projector, PVP=0 but Tr(PV²)/Tr(V²)=0.288306394411. For each pair of diagonal flavor couplings A,D I contracted (ADV+VAD)/2 and (AVD+DVA)/2 directly with either V or the third mass projector F, dividing by Tr(FV) for projector F and Tr(V²) for V. The LL external and partner factors are 0.20556671 and −0.08273969 for the norm versus 0.08260628 and 0.06020628 for number. LR and RR each agree between external and partner. Equivalently the norm weights each mass-label contraction by vᵢ²/Σvⱼ². The electron fraction 0.0224 would be wrong for the norm.

## Reversals and independent integration

The total-energy cutoff preserves detailed balance and the permutations. Write a=h₁−h₃, b=h₂−h₄, I=h₁+h₂ and O=h₃+h₄. Reverse the neutral legs, then simultaneously interchange both incoming and both outgoing partners. The elastic and pair contractions, before the common neutral half, become

    −(4a²+2ab+4b²)/4,     −(4I²−2IO+4O²)/4.

Both are nonpositive. The first gives the same integral as the driver's single reversal. The second uses simultaneous partner exchange since a lone swap can change the angular weight. For annihilation this simultaneous exchange takes h₁ to h₂, while scattering reversal takes h₁ to h₃. The external loss becomes −C(h₁²+hⱼ²)/2 and the mixed term retains −D h₁h₂ or +D h₁h₃ respectively. The scattering routine already evaluates both orientations, so near-exact reversal there is a weak independent test of support.

With one numerical thread I rebuilt the exact-launch diagnostics from [FortEPiaNO 6cac851](https://bitbucket.org/ahep_cosmo/fortepiano_public/src/6cac851dcc8224693937dbf8d1cbd3367c26af53/). The 40/30 electron run returned all four hard-coded inputs and the common factor 0.03324608533064751 exactly at printed precision. All four norm rows reproduced byte for byte. Relative to 24/65, maximum relative shifts were 6.31×10⁻¹² or less for neutral, 7.28×10⁻¹² for annihilation, 4.98×10⁻¹¹ for scattering and 1.55×10⁻¹¹ for the total. The finest reversal residual was 1.45×10⁻¹⁴ or less. No registered norm control failed.

I also integrated both moments without the driver's angular kernels or support partitions, using the [center-of-momentum densities and Jacobian](electron-pair-continuum.md#independent-integration-using-center-of-momentum-angles), the two neutral quadratic forms above and direct charged flavor contractions. I integrated h via the exponential differences of the two shifted Fermi functions using expm1. Independent radial integrals through 150 gave M=0.0010581164202228 and M₂=3.57890498158711×10⁻⁶. Total energy edges were the channel threshold, 0.65, 1.4, 2.8, 5.6, 11, 18, 32, 48 and 72. Equal Gauss–Legendre orders in energy, transformed total momentum and both polar cosines gave the following logarithmic rates per e-fold.

| Order | Number total | Neutral norm | Annihilation norm | Scattering norm | Norm total |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 14 | +0.110177637001 | −13.09044538347 | −1.57954556878 | −6.68331351239 | −21.35330446464 |
| 22 | +0.110177636933 | −13.09044538323 | −1.57954556893 | −6.68331350727 | −21.35330445942 |
| 30 | +0.110177636945 | −13.09044538323 | −1.57954556892 | −6.68331350756 | −21.35330445971 |

Number tests a signed integral with cancellations. The Hessian instead pairs the collision output with the whole incoming matrix weighted by inverse Fermi variance. The opposite rates even exclude this tangent being a single real eigenvector of the frozen linear evolution. They do not bound the rest of the spectrum. These checks share the physical prescription and give numerical convergence evidence without certified tails or a functional-analytic proof of differentiability on arbitrary distributions.

## Prior art, relevance and judgments

[Fürst, Mendl and Spohn](https://arxiv.org/abs/1207.6926) and [Fürst et al.](https://arxiv.org/abs/1411.2576v2) treat matrix fermion entropy and H theorems for other collision laws. [Froustey, Pitrou and Volpe](https://arxiv.org/abs/2008.01074) and [Bennett et al.](https://arxiv.org/abs/2012.02726v3) supply the relevant neutrino kinetics and numerical context. Record this specific paired benchmark to prevent misreading the positive [481](../../research/481-electron-pair-continuum.md) projection as a growing mode. A general entropy theorem for a moving reference bath would require separate work.

- **Empirical viability remains open** for both κ=2 and flat ΛCDM. There is no measured abundance, cooled distribution or late stress here. Follow the same population through cooling, including changes of the reference weight and bath.
- **Predictive performance ties** on the identical supplied launch. No withheld observable enters.
- **Explanatory superiority is unsupported here.** GR with the same expansion, three active species, real mixing, weak interactions, effective electron dispersion, equilibrium bath, charge-even preparation and norm recovers both rates. Neither framework selects that preparation or eliminates a cosmological input.
