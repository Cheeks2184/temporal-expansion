# Bounded clean-archive replay: warped-bulk checkpoint

**Assignment.** Replay revision `84bd85c1cab0b13dfcca9e748f8225e1e4bb10b5` against published baseline `b6c85c390a3b8411efb93d6cc14e2383206d8964`. Scope: documented Python test discovery, changed local Markdown links, frozen five-year DESI text/curve identity, independent finite-difference reproduction of note 321's mixed-event null-convergence witness, and review metadata. The unchanged large cluster experiment was not rerun. No production edits or commits were made.

## Preflight and execution

At entry the enclosing `app-t3code.slice` had 1,187 processes against a 2,769 limit; historical `pids.events max` was 30,487,153. Memory OOM, OOM-kill, and group-kill counters were zero. Host memory reported 8.9 GB available and the filesystem had 9.7 GB free. After the test run the slice had 1,182 processes; PID-denial and OOM counters were unchanged. Jobs were serial; numerical thread limits were set to one.

The documented command, using `/tmp/d42-camb-review/bin/python`, passed:

```
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
  /tmp/d42-camb-review/bin/python -m unittest discover -s tests -v
```

Result: **71 tests passed** in 1.688 seconds.

The changed Markdown files contain **1,164 local link targets**. All resolve in the target commit tree. The worktree itself has a pre-existing deletion, `reviews/2026-12-08-primary-fit/explanation.md`, which makes one link appear missing in a worktree-only scan; the file exists in the target tree (blob `a37f2fb2b06c01b72e10e7b563d9b54005394c0b`). I preserved the deletion.

The frozen DESI files are byte-identical to the published baseline: `predictions/desi-five-year.md` is blob `1c372278eb5a5de93fddbf45fbec2a03cbb4b1b6`, and `predictions/desi-five-year-curves.json` is blob `386429776df156e93a806f24384d3ae38a3d3f8f`, at both revisions.

## Independent finite-difference witness

I reconstructed `A(n) = -1/4 ln(0.85 + 0.15 exp(6n))`, `u(n) = 0.15 exp(6n)/(0.85 + 0.15 exp(6n))`, and `H(n)^2 = 0.31 exp(-3n) + 0.69/sqrt(0.85 + 0.15 exp(6n))`, with `n = ln(a)` and `H0 = 1`. I integrated `dy/dn = exp(A) sqrt(u)/H` by 128-point Gauss–Legendre quadrature from `n = 0`, then finite-differenced `A(n)` and `y(n)` on successively refined grids. The radial second derivative came only from the chain rule
`A_yy = (A_nn y_n - A_n y_nn)/y_n^3`; I did not use the closed-form radial-curvature expression to generate it.

| Step in `n` | Finite-difference `F/H0^2 = -exp(2A) A_yy` | Absolute error vs 0.08521969605 | Relative error |
| ---: | ---: | ---: | ---: |
| 0.08 | 0.0852638574203 | 4.42e-5 | 5.18e-4 |
| 0.04 | 0.0852223939639 | 2.70e-6 | 3.17e-5 |
| 0.02 | 0.0852198635841 | 1.68e-7 | 1.97e-6 |
| 0.01 | 0.0852197065107 | 1.05e-8 | 1.23e-7 |
| 0.005 | 0.0852196967167 | 6.67e-10 | 7.82e-9 |

A separate five-point finite difference of `ln(H(n))` at `a = 1` gives `ddot(a)/(a H0^2) = 0.379749967873`, absolute error `3.21e-8` against 0.379750. Thus the mixed-event deficit is reproduced: `0.379750 - 0.08521969605 = 0.29453030395 H0^2`. The sequence shows fourth-order convergence to the stated finite-warp value.

## Referee metadata and scalar attribution

The three new referee reports identify the revision they examined, and each referenced commit object is present:

- `shift-charge-spectator-response.md`: `232306a12d71cc7872467deb79f026d5f65bb647`.
- `toral-holonomy-minima.md`: `ad99a9152da660cea7b47bc275809ebf8ec2232d`.
- `warped-probe-null-convergence.md`: `ebb679979fa02689a1b63c3d4a3a14930e83e94f`.

The scalar referee explicitly classifies note 322 as a **finite-interval corollary of note 221**, says the overlapping susceptibility and kinetic-sign result is already established there, and recommends retaining the endpoint result as the additional contribution while crediting the referee for that finite-interval extension. The review ledger likewise records that disposition. This correctly avoids presenting the repeated scalar obstruction as a new independent claim.

## Result

The requested archive checks pass. The only apparent Markdown-link miss is explained by the preserved pre-existing worktree deletion; there are no missing local links in the target commit tree. No new PID denial, OOM, or T3 execution block occurred.
