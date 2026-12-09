# Independent replay of the finite dimer graph

GPT-6 Luna xhigh, routine finite-graph verification, starting revision 866c3a26d935387b07539281c0f659eb66e142c2. Worker report follows.

> Added the offline finite-graph replay at experiments/dimer_strain_replay.py. Independent positive RK weights preserve the equal-amplitude kernel; unequal diagonal and flip strain responses lift it. The replay found 144 matchings and a zero-flux component of 42 states and 96 flip edges. At strain 0.4, the minimum unnormalized row residual was 0.125927078104; the normalized state’s energy derivative at zero was 0.435519238095.
>
> OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 experiments/dimer_strain_replay.py from the workspace: PASS; matched kernel and derivative vanish at three sampled strains, and the mismatch witness passes.
>
> Enclosing app-t3code.slice resource check: PASS; pids.current 1664 before and 1667 after, pids.max 2769, pids.events max stayed 30487153, OOM counters stayed 0.
>
> Period-two bonds are treated as distinct parallel periodic links. This checks a finite material graph; it does not infer support stress or continuum cosmology.

The assignment covered computational regression on a genuine periodic graph. The scientific comparison and priority assessment require separate review. [Replay](../../experiments/dimer_strain_replay.py)
