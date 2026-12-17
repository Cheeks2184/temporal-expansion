# Yang–Mills working state

**Open.** Work on `research/yang-mills`. [Source assessment](ym/sources/frontier.md) · [Proof graph and assumptions](ym/LEDGER.md) · [Selective verification](ym/sources/replay.md). The previous cosmology program is [archived](README.md#prior-project) with all original working changes preserved.

**Best reduction.** On a fixed November hierarchy, a positive threshold m for one local energy-density two-point function suffices for a physical gap of at least m/2. The [proof](ym/proofs/stress.md) uses locality, spectral support, analytic completion and the finite translation Ward identity on a cyclic algebra. An independent derivation recovered the implication and the sharp free-field factor. The [geometric step](ym/formal/MassGap/CausalStrip.lean) has a Lean replay. Integrated review is in progress.

**Next decisive task.** Bound the positive low-energy weight of this stress channel along the actual Wilson tuning. Analyze what Lorentz covariance and conservation add to the inverse-square bound, then test whether a finite-scale dynamical inequality can distinguish a true threshold from an arbitrarily weak gapless tail. Follow the periodic partition-function and local block routes independently. The [window criterion](ym/proofs/window.md) avoids direct access to the phases and states the exact limit order.

The designated phase has a nontrivial UV trace test. The group reports formal existence and matching results relative to its specified reference. Our local replay covers only interfaces, auxiliary estimates and new marked lemmas. Full physical identification and the Yang–Mills gap remain separate obligations.
