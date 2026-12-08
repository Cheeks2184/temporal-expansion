# Independent clean-checkout regression report

Assignment: GPT-6 Luna, xhigh, bounded clean replay. Revision 1d5c627338651d683081354eae68e08441a6aa33. Report returned by the execution worker.

Replayed checkpoint from its clean archive at /tmp/te-regress-117; no repository edits.

D45 reproduced: --score found zero passes among 4,096 paired histories on either mesh; best survivor χ² was 75.326 coarse and 79.060 refined, against a 16.271 ceiling. This supports the scoped ensemble result, not a general causal-structure claim.

* python3 -m unittest discover -s tests -v: PASS, 71 tests on Python 3.12.3.
* All 102 experiment commands in README’s first shell block: PASS.
* lake build and lake env leanchecker for Lattice, Dust, Burst, Kinetic: PASS.
* uv run --no-project --with sympy==1.14.0 python -m experiments.pressure_certificate: PASS, coefficients (233, 171).
* Pinned NumPy/SciPy experiments.everpresent_log --score: PASS; Simon anchor 761/2000, mean H₀ 40.1758; paired outcome table matched the note, with zero passes.
* Warning-as-error C++ build and 4,096-label runs at quadrature 1 and 2: PASS. Survivors by stochastic mesh were 640/720 at quadrature 1 and 642/720 at quadrature 2; all 8,192 rows per run were validated.

Relevance: high for reproducing this registered ensemble result; broader survey-transfer and causal-structure conclusions remain outside this replay. Existing literature and independent-computation context is recorded in the research note and review ledger.
