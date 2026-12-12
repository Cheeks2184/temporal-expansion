# 612 · A covariance subtraction fails for the two DR16 estimators

**LV3/O1.** [Retrospective protocol 53cbba0](../predictions/eboss-qso-consensus.md). Can one tell whether the [screen reversal](611-eboss-qso-component.md) is unusual without the joint mock ensemble? Try the optimal common-mean comparison. For the survey combination method compare [Sánchez et al.](https://arxiv.org/abs/1607.03146) and [Hou et al., §7.3](https://arxiv.org/pdf/2007.08998v2#page=15). Distinguish statistical combination from the subsequent inclusion of observational and modeling systematics.

## Necessary ordering

Let X be the three-vector configuration estimator and Y the proposed optimal linear consensus from all methods, including X. Assume common expectation, one joint error covariance and unrestricted linear unbiased combination that minimizes variance in every direction. For any matrix A, Y+tA(X−Y) is also unbiased. For each vector w differentiate its projected variance at t=0. Since Aᵀw can be arbitrary for nonzero w, Cov(Y,X−Y)=0. Therefore

    Cov(X−Y) = Cov(X) − Cov(Y) ⪰ 0.

Gaussianity is needed for the independent Gaussian contrast interpretation, not for this ordering. If the difference covariance were positive definite and errors jointly Gaussian, the contrast test and the consensus test would separate in joint coordinates (Y,X−Y). Configuration alone is not the joint test.

In transverse, radial, growth order let w=(.09,.12,1), selected retrospectively by rounding a negative eigenvector after normalizing its third coordinate. From [the published inputs](../data/eboss-qso-transfer.md) the exact decimal [replay](../experiments/eboss_qso_consensus.py) gives

| Radius | Configuration variance | Consensus variance | Difference |
| --- | ---: | ---: | ---: |
| 8 h⁻¹ Mpc | .012793234 | .012839263224 | −.000046029224 |
| 12 Mpc | .012695794 | .012754214 | −.000058420 |

Run python -m experiments.eboss_qso_consensus. For each total covariance allow the six upper entries in row order errors (50,5,5,50,.5,.5) times 10⁻⁶, covering even the more precise 581 release. Because all weights are positive, the maximum change of either difference is .000005506. Both signs survive. Thus neither difference defines a covariance. Do not compute a χ² or independence partition from its inverse.

**Judgments.** Conditional computed supporting corollary. This rejects the idealized ordering for the supplied total matrices, without questioning either marginal likelihood. Hou describes combining mock analyses and adding observational systematics to diagonal entries, which need not preserve optimality under final errors. Finite mock uncertainty is distinct from decimal precision. The actual contrast needs the cross-covariance including systematics. No new observation, cosmological preference or explanatory gain follows. Both cosmologies face the same restriction.
