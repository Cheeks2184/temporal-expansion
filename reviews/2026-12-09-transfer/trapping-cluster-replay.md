# Clean replay: note 304 and cluster controls

Examined clean `git archive` of `82d002c4af7e33c4fce3af37ba65c0bd97c51c5a` (parent `088bad4a927809e0af554b68fc9ac7a324100203`). Execution verifier; model and effort were not exposed by this worker interface. This is a numerical replay of [note 304](../../research/304-heterotic-particle-trapping.md) and the fixed-point controls in [note 297](../../research/297-cluster-shell-geometry.md), not a new physical review.

## Note 304 root count

Enumerating signed `D8` roots independently gives 112 roots in each gauge factor. For a velocity along its first Cartan coordinate, 28 roots per factor have nonzero slope: the four sign choices of `±e₁±eⱼ` for each `j=2,…,8`. Their Gram matrix is `diag(28,4,4,4,4,4,4,4)` in each factor, so each block spans rank 8 and both blocks span all 16 Wilson directions. The remaining 84 roots in each factor have zero linear slope for that velocity. This confirms the root counts and transverse rank used in note 304.

## Cluster fixed points

The cached upstream release is exactly `759723f51e236f1932648fbe32bd86b207694196`. All 49 manifest files (5,595,222 bytes) match both their listed SHA-256 values and Git blob hashes. The native driver compiled against those unmodified release sources with `g++ -O2 -std=gnu++98`; NumPy replay used the archived Python evaluator. Both were run at the default centers and with `--release-centers`.

The native control's only initialization mismatches against the published `fgas.ini` are lens mass 6 (`34.2` default versus `33.8` released) and mass 9 (`34.3` versus `34.2`). The other ten centers match. Gas terms are unchanged by the switch. Joint log likelihoods were:

| Centers | Point | Native C++ | NumPy Python | Absolute difference |
| --- | ---: | ---: | ---: | ---: |
| Default | 0 | −15.545900030500 | −15.545900025519 | 4.981×10⁻⁹ |
| Default | 1 | −33.717571041606 | −33.717571036629 | 4.977×10⁻⁹ |
| Released | 0 | −14.029762187312 | −14.029762183343 | 3.969×10⁻⁹ |
| Released | 1 | −32.279274588093 | −32.279274584128 | 3.965×10⁻⁹ |

Across the gas, lens and joint components at both points, the largest C++/Python difference is 4.981×10⁻⁹ for the default centers and 3.969×10⁻⁹ for released centers. These reproduce the note's stated tolerances. The native joint values are unchanged at printed precision when the reference source efficiency is changed from 1 to 0.8.

## Verification record

- In the clean archive, `python3 -m unittest discover -s tests`: 71 tests passed.
- Native control: built and evaluated with the default centers and with `--release-centers`; both completed successfully. Python fixed-point evaluator: run in both modes; both completed successfully.
- Note and review local links: all 2 local links in note 304 resolve; the independent derivation has no local links.
- `git diff 82aefca 82d002c -- 'predictions/desi-five-year*'`: empty; the preserved five-year forecast files are unchanged.
- Resource guard: before numerical jobs, enclosing `app-t3code.slice` showed `pids.max=2769`, `pids.events max=30487153`, `oom=0`, `oom_kill=0`, and 8.3–10.4 GB `MemAvailable`; final counters remained `max=30487153`, `oom=0`, `oom_kill=0`. All numerical-library thread counts were set to one.

These checks establish reproducibility of the stated roots and likelihood reference points; they do not validate nuisance marginalization or the physical production and capture assumptions in note 304.
