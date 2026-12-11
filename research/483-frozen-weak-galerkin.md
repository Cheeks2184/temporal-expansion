# 483 · Does the positive derivative survive a finite collision step?

**LV2/P1.** Freeze the 3 MeV bath and native expansion conversion of [481](481-electron-pair-continuum.md) and evolve the linearized weak collision operator alone. Omit the coherent Hamiltonian at every step. This is a controlled kinetic diagnostic. Its time coordinate is a dimensionless step in the frozen generator measured in units of one initial e-fold. A cooling universe over the same scale-factor interval has different coefficients. [Registration](../predictions/frozen-weak-galerkin.md) at 062b8ea. For related spectral methods see [Birrell](https://arxiv.org/abs/1409.4500).

## Two invariant matrix sectors

Write P for the electron projector, Q=1−P, and V for the initial mass matrix of 481. Because PVP=0 and Tr V=0, V decomposes into Vₓ=QVQ and Vₑ=PVQ+QVP. The first is traceless in the two-dimensional non-electron space. Neutral collisions act identically on each real traceless component at equilibrium. The charged matrices are combinations of I and P. Their left and right products and anticommutators preserve both sectors. With no commutator neither sector generates the electron diagonal. For Vₓ the charged projection parameter of [482](482-weak-launch-norm.md) vanishes. For Vₑ it equals 1/2 since the two off-diagonal blocks have equal squared trace norm. Thus two scalar integral problems suffice. The mass-three number weight of Vₑ is 2|Uₑ₃|², since the initial vector is an eigenvector on mass label three and PVP=0. Its fraction of the squared distribution norm is 2 Tr(PV²)/Tr(V²). These weights differ.

Use odds perturbations with metric y² f(1−f)dy. Orthonormalize the initial h, the constant and successively higher Legendre functions of 2y/(4+y)−1 by weighted QR on 256 Gauss nodes over [0,65]. Both the launch vector and number test are represented by construction. Retain the first 4, 8 or 12 columns. At every collision quadrature tuple accumulate matrix entries by putting each trial function in the h slots of 480–482 and multiplying by the external test function. Check the raw matrices before symmetrizing. Exponentiate the symmetric matrices by orthogonal diagonalization. The time-zero controls test assembly and normalization, with no independent approximation of h.

## Results and limits

| Frozen step | Number difference / initial | Distribution norm / initial |
| ---: | ---: | ---: |
| 0 | 1 | 1 |
| 0.001 | 1.00004016 | 0.979154 |
| 0.01 | 0.99478142 | 0.828341 |
| 0.05 | 0.89983257 | 0.510095 |
| 0.1 | 0.73278756 | 0.340056 |

At order 24 the largest relative reciprocity defect is below 1.20×10⁻¹¹ and the least negative eigenvalue among all retained systems is −1.19114 per e-fold. Both derivatives reproduce the initial benchmarks within 10⁻⁵ per e-fold and the elastic number residual is below 7×10⁻¹⁴ at order 24. The maximum change in the displayed normalized quantities between dimensions 8 and 12 is 1.99×10⁻⁶, and between quadrature orders at dimension 12 it is below 7.29×10⁻¹¹. [Full output](../data/frozen-weak-galerkin.csv) · [Driver](../experiments/frozen_weak_galerkin.py)

The initial positive number change is visible at 0.001 and has reversed relative to the initial value at 0.01. These samples do not locate a maximum. Negative projected eigenvalues do not certify a spectral gap for the continuum. A finite cooling trajectory including coherent mixing could leave the two invariant sectors immediately.

**Judgments.** Conditional computed supporting corollary with [independent verification](../reviews/2026-12-11-transfer/frozen-weak-galerkin.md). This passes a frozen-operator control. No predicted abundance, held-out test or observed growth follows. Both cosmologies supplied with these same collision and initial data agree. No explanatory input has been removed. Next test the approximation of suppressing coherences when the mass Hamiltonian is restored.
