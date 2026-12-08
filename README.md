# Temporal expansion and emergent causality

Can a relation between temporal and spatial geometry make a measurable prediction beyond relativity? This project follows the question from the definition of a clock through mathematical counterexamples to comparison with published observations.

Start with [the current findings](STATUS.md), [the research queue](ROADMAP.md) and [the claim ledger](ledgers/claims.md). The [research charter](AGENTS.md) specifies how to open and review a pass. The repository borrows scoped claims, independent review, replayable evidence and preservation of negative results from the [Lonely Runner project](https://github.com/Cheeks2184/lonely-runner-formalization).

## Reproduce the experiments

From the repository root, use Python 3.12. These commands run offline with the standard library. The small original PTB release is included under its own license.

```sh
python3 -m unittest discover -s tests -v
python3 -m experiments.ptb_clock
python3 -m experiments.clock_transfer
python3 -m experiments.propagation
python3 -m experiments.optical_microwave
```

The first clock experiment fits all 11 frequency-ratio campaigns, checks sensitivity to a correlated calibration error and measures the influence of each campaign. The second compares the inferred constant alpha drift with an earlier experiment at a different laboratory. The propagation command reproduces the nearby-source gravitational-wave timing calculation and checks the leading lattice response. To re-download PTB's release into memory and compare its SHA-256 digest, run `python3 -m experiments.ptb_clock --verify-upstream`.

The optical–microwave experiment projects out the leading alpha response and quantifies the leakage that mismatched observing windows can produce. [Analysis and assumptions](research/05-optical-microwave.md)

## Where evidence lives

- [Geometry derivation](research/01-lapse.md) and [oscillator counterexample](research/02-causal-propagation.md)
- [Clock analysis](research/03-relative-clocks.md) and [two-cone calculation](research/04-relative-cones.md)
- [Literature map](literature/README.md) and [observational catalog](data/README.md)
- [Review decisions](ledgers/review.md) and [candidate and claim ledger](ledgers/claims.md)

The proofs here are written mathematical arguments. The tests replay specific examples and statistical calculations. Formal proof artifacts can be introduced when a theorem would benefit from them.

The [clock covariance figure](research/clock-drift.png) uses the same measurements in all three rows. To regenerate the standalone PNG, use `uv run --no-project --with matplotlib==3.10.7 python -m experiments.clock_figure`. Matplotlib is optional for the research tests.
