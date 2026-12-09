# Archived checkpoint and curvature-identity replay

GPT-6 Luna, xhigh reasoning, requested priority tier. Independent routine execution report, preserved as returned.

**Verification passed** on the clean Git archive of `7abf6eb2729bd40bb47a8a0fce2f59ef06c12b2c`.

- The documented offline Python suite passed: **71 tests**.
- All **121** zero-argument experiment commands in the README replay block passed.
- For \(J=(D+3)(D+4)\rho\), a 21-point finite-difference check gave a maximum absolute error of **5.86×10⁻¹⁰** against \(\rho_\star(27u^5-15u^3)\). It used \(h=10^{-3}\).
- Commands ran serially with numerical thread limits set to one. No Lean or network downloads were run. Logs and the archive are in `/tmp/temporal-verify-AKT2XJ`.

Resource counters showed no new PID denial or OOM: `app-t3code.slice` was at 621/2,769 PIDs before the run and 623/2,769 afterward; `pids.events` was unchanged, and OOM counters remained zero. Available host memory was about 8.6 GiB before and 9.3 GiB afterward.

The existing tracked deletion was left untouched. The shared checkout’s HEAD now reports `662bad162cf04f3ee35cc0be1a685f4ab88cf112`; the results above are specifically for the requested archived revision `7abf6eb`. D47 is the closest ledger row; this replay check adds computational verification only and does not change its scientific classification.


