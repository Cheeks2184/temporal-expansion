# Computational replay of the corrected exponential minima

Revision 19baba0. The delegated GPT-6 Luna xhigh worker ran a temporary clean Git archive with offline NumPy 2.5.5 and SciPy 1.18.1. The independent scientific review that identified the correction is [separate](exponential-and-compact-lift.md).

With numerical libraries at one thread, the worker ran both commands:

    uv --offline run --no-project --with numpy==2.5.5 --with scipy==1.18.1 python -m experiments.exponential_distances /tmp/temporal-dovekie-c9a4
    uv --offline run --no-project --with numpy==2.5.5 --with scipy==1.18.1 python -m experiments.exponential_radiation .26511561 .92608825 .25775390 .30711158 .80811710 .30604602

The shared score was 1637.96104727 and 1637.96104748 at relative integration tolerances 10⁻⁸ and 10⁻¹⁰. Two separated starts recovered the lower basin at each tolerance. The split scores were 1636.71916045 and 1636.71916063. Five starts recovered the lower split basin at each tolerance. The refined shared start (.42,2.5,.28) returned an abnormal line-search termination. The remaining starts satisfied the registered agreement check. Global optimality remains open.

The corrected shared state retained positive comoving momentum for each radiation density. At a=10⁻⁴ the scalar-to-radiation ratios in ascending Ωᵣ₀ order were 1.10164×10⁹, 7.35325×10⁸ and 5.52168×10⁸, each increasing by ten orders of magnitude at a=10⁻⁹. The enclosing process-limit counter stayed at 30487153 with zero OOM events. The worker made no repository edits. The lead transcribed the completed return and checked both optimizer logs.
