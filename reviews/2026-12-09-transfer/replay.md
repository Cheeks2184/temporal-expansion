# Clean replay of cf4667f

Assignment: GPT-6 Luna xhigh, configured priority worker. Worker report below. The service tier was not independently measured.

R1 d40-replay r1 OK

V `python3 -m unittest discover -s tests -v` in the clean archive: PASS, 71 tests (1.704 s). All 103 README no-argument experiment entry points ran serially with numerical thread limits set to one: PASS, 103/103 (10.683 s).

V Pantheon transfer replay in the archive with `/tmp/te-planck-independent/venv/bin/python`: PASS (about 3.1 s). Output is byte-identical to `data/pantheon-transfer.json`; both SHA-256 hashes are `473fdc9a1b7007d9e4dec52b9194f9569bf90d9407b0fb4e47858247a141e0ca`.

V Local links across 10 changed Markdown files: PASS, 570 resolved. `git diff --check 6b80018..cf4667f` in the assigned worktree: PASS.

V Resources: intake 225/2769 PIDs and 10 GiB available memory; final 222/2769 and 10 GiB available. `pids.events` did not increase; cgroup OOM counters remained zero.

A Commit: `cf4667f380c7eb83484c543eaa5332448d20a3ed`; clean archive SHA-256: `49093d47028bc8d4887c29d34eef7bb7b630858cbf01a8da3d31d3b4168c9bfc`. Replay JSON and per-entrypoint summary remain at `/tmp/te-d40-replay-pantheon-transfer.json` and `/tmp/te-d40-replay-entrypoint-results.json`. I removed the extracted archive and logs; the supplied input directory and CLASS binary were left intact.

E No source edits. The pre-existing deletion of `reviews/2026-12-08-primary-fit/explanation.md` was unchanged.
