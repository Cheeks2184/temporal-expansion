# Clean replay of checkpoint c43b801

**Scope.** Replayed a temporary `git archive` of `c43b801a572031382640e7dd30047b06b8ee3b53`, compared with `680393e628386a8d9ccc54cd35680958f4a362ac`. Jobs ran serially with OpenBLAS, OpenMP, MKL and NumExpr threads set to one. The host guard stayed at `pids.events max=30487153`, with all OOM counters zero.

**Commands and outcomes.** `python3 -m unittest discover -s tests -v` passed all 71 tests. Each of the 103 no-argument `python3 -m experiments.*` commands in README's “Reproduce the experiments” block exited 0, in listed order. `git diff --check 680393e..c43b801` was clean. Checked 769 local Markdown links across the 12 changed Markdown files; no missing targets or unresolved fragments were found. The README's optional argument-taking, downloaded-data, plotting and Lean commands were outside this no-argument offline replay.

**Independent numerical checks.** For note 155's `t=3/2`, `M=1` construction, exact fractions give photon energies `(5/24, 11/72, 5/36)`, sum `1/2`, intermediate squared masses `17/12` and `11/6`, and final squared mass `9/4`. The momentum-closure angle has cosine `−41/55`, so the triangle is nondegenerate. With `M=1`, `α′=5`, `ω=1/(α′M)=0.2`, the rest gaps are `u=0.48323969741913258974…` and `v=0.84390889145857746200…`; both original equations and the elimination identity agree to 50-digit Decimal precision (residual at most `1e−50`).

For note 156's equality boundary, set `a=1`, `b=√2`, `S=H=a+b`. At `x=b`, the legal `+a` edge lands at the included endpoint `S`; just above `b`, the `−b` edge lands just above zero; at `x=S`, `−b` lands at `a`. All match the circle-rotation representative. This is a numerical boundary sanity check, not a substitute for the irrational-rotation proof or a rate calculation.
