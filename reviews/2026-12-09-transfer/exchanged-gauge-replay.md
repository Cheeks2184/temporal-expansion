# Exchange checkpoint replay

Routine clean verification by GPT-6 Luna, xhigh, via the configured luna_worker role. Examined 838a31d37305ab12293fe2b6c8933a783ebf424c. The following findings are the worker's returned report.

> All 5 relative Markdown links in the note and review resolved within the clean archive. The independent review says it examined 82aefcaa…, the direct parent of checkpoint 838a31d…; treat that as a revision-binding qualification.
>
> Replay found no discrepancy: all 49 instanton-charge pairs for k₁,k₂=−3…3 cancel at relative angle π; the exchanged fermion pair contributes +1 on K3 and the gravitino contributes −1; the diagonal meson derivative vanishes while one-sided derivatives are +vᵢ and −vᵢ.
>
> env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 -m unittest discover -s tests in the clean archive: PASS, 71 tests.

The [scientific review](exchanged-gauge-vacua.md) derived the comparison from the registered question at the parent revision. The clean replay checks the resulting checkpoint.
