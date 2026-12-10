# Independent numerical check of the fixed-charge phase

GPT-6 Luna, xhigh, configured priority worker. Numerical replay of c1764a80f6f1e78c53af05588047ec7460c9b10f from a clean archive. The following is the returned report. The [standalone script](homogeneous_phase_replay.py) is the worker's scratch calculation preserved with the report.

> Note 418 predicts dΦ₂₁/dg at zero equal to −(Q₂²−Q₁²)/ℏ times the integral of VW²/D² in proper time. The finite calculation converged to −0.467611933225; relative error fell from 5.08% at g=0.04 to 0.0832% at g=0.000625.
>
> `python3 -m unittest discover -s tests` with all four thread limits set to 1: PASS, 77 tests.
>
> `python3 -m experiments.multiplier_matching` with the same limits: PASS, moments matched and all 12 finite cases satisfied the bound.
>
> Scratch finite-g phase calculation: PASS; Simpson results agreed for 500–4000 intervals. Used Q=(1,1.7) J s, W=1 m³, A=1 s², b=1 s, ℏ=1 J s, and a positive nonconstant V(τ) over 1 s.
>
> app-t3code.slice PID counters: PASS; pids.events max stayed 30487153, pids.max 2769; pids.current went from 454 to 451.

This test checks the finite-coupling phase derivative. Scientific review of the measure and its scope is separate.
