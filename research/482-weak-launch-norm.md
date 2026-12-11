# 482 · A growing number difference in a contracting perturbation

**LV2/P1.** The [positive initial mass-number rate](481-electron-pair-continuum.md) need not imply a kinetic instability. Compare the same collision tangent at fixed comoving temperature and the same radiation clock with the [registered norm](../predictions/weak-launch-norm.md) at 28adb51. The reference matrix is fI, f=1/(1+exp y), and the perturbation is B=H(y)V from 480. For a Hermitian tangent T (real symmetric here) the Hessian of the fermionic relative entropy gives

    ‖T‖² = ∫ y² Tr(T²) / [f(1−f)] dy.

Indeed the scalar integrand x ln x+(1−x)ln(1−x) has second derivative 1/[x(1−x)] and fI commutes with every tangent. The linear reference terms drop out. This uses a frozen equilibrium weight. A reference temperature evolving along a cooling history adds another derivative. The two charge populations contribute equal factors and cancel from the logarithmic rate. The trace of B times its Hamiltonian commutator vanishes. Only the collision derivative enters. For matrix-valued kinetic entropy in another setting see [Fürst, Mendl and Spohn](https://doi.org/10.1103/PhysRevE.86.031122). The collision prescriptions here remain those of [Bennett et al.](https://arxiv.org/abs/2012.02726).

## Weighted contraction

The norm logarithmic derivative is ⟨B,C′B⟩/‖B‖². Remove Tr(V²) from both sides. In place of M in 480 use M₂=∫y² H²/[f(1−f)]dy=3.57890498×10⁻⁶. Multiply the external-leg response by h₁. Every neutral diagonal derivative is proportional to its own vᵢ. In the charged calculation replace the mass-three electron fraction by Tr(V²Pₑ)/Tr(V²)=0.2883063944. The partner cross term still omits the two-projector part since PₑVPₑ=0. In the mass basis off-diagonal outputs cannot contribute to this instantaneous trace with the diagonal V. They matter for later evolution.

To verify the contraction, symmetrize each integral under the reversals of 480–481. The elastic product h₁E becomes (h₁−h₃)E/2. Write u=h₁+h₂, v=h₃+h₄. The neutral pair product becomes [2uv−4(u²+v²)]/4 after also averaging within each pair. In the charged integrals use −C(h₁²+hⱼ²)/2 ± D h₁ hⱼ, with j=2 and minus for annihilation, j=3 and plus for scattering. This checks the weights and reverse products on the same domains. It does not independently determine the launch clock.

## Result and scope

The fine neutral, electron annihilation and electron scattering contributions are −13.0904454, −1.5795456 and −6.6833135 per e-fold. They sum to **−21.3533045 per e-fold** for the norm, twice that for its square. The number difference instead has derivative +0.110178 times itself per e-fold. Since the spectral shape has both signs, a projection can increase as cancellations between its lobes change. No unstable eigenvalue follows. The largest relative discrepancy between direct and symmetrized quadratures is below 9.2×10⁻¹⁴. The finite 0…120 number-weight integration for M₂ and the 50/65 energy cutoffs are numerical approximations. [Four rows](../data/weak-launch-norm.csv) · [Driver](../experiments/weak_launch_norm.py)

**Judgments.** Conditional computed supporting corollary, independently verified. This rules out instantaneous growth in this norm for the supplied tangent only. A global entropy inequality for the evolving reference bath, cooling solution and measured abundances remain distinct. No predictive preference or explanatory advantage follows. GR with the same thermal state, expansion, matrix collisions and inner product gives the identical rates.

[Independent check](../reviews/2026-12-11-transfer/weak-launch-norm.md) confirms both opposite signs and the trace weights. The tangent is restricted to Hermitian occupation perturbations.
