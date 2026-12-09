# Independent checkpoint replay

**Verification complete** at archive revision `04ae5b45b19ff6f18e6b5b8675c47692dbfc858b` (the requested `04ae5b4`). No PID denial, OOM, or T3 block occurred.

Commands and results:

- `python3 -m unittest discover -s tests -v` — **71 tests passed**.
- `python3 -m experiments.current_clock` — passed all assertions.
- `python3 -m experiments.microscopic_volume_clocks` — passed susceptibility, frequency, and pressure checks.
- `python3 -m experiments.charged_clock_waves` — passed all 12 cases; matrix and secular growth rates matched.
- Note 207 has no dedicated experiment script in the documented suite. An independent check at \(T=M=P=V=1\) gave \(s=0.5\), \(p=-0.894427\), and \(w=-0.4\), versus the restricted source’s \(w=-0.2\).
- Note 213 at \(V=U=P=\sigma=1\): for \(F=1\), slope \(1\) and pressure \(-1/\sqrt2\); for \(F=1+D\), slope \(0\) and pressure \(0\). The corresponding \(c^2\) values were \(1/2\) and \(4/5\).
- DESI: `uv run --no-project --with camb==2.0.5 --with numpy==2.5.5 --with scipy==1.18.1 python -m experiments.five_year_distances 0.51 2.33` produced identical output from the test archive and `f3b2bf3d2bf2646068a73306d10365bbf4856431`. The forecast documentation, input JSON, evaluator, and fitted-parameter source were unchanged between revisions.

Before execution: app-slice PIDs were 1,205/2,769; `pids.events` showed `max 30487153`. Agent-slice memory was 9.16/11.90 GB, with 9.4 GB disk free. The PID event count and OOM counters did not increase. The source checkout remains unmodified, and both temporary archives were removed.
