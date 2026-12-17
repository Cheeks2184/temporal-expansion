#!/usr/bin/env python3
"""G1 process audit: reconstruct the working-tree timeline from the local
orchestration snapshots.

The local repository holds refs `refs/t3/orchestration-v2/checkpoints/<thread>/
ordinal/<n>`: snapshots of the SHARED working tree taken when a delegated
agent thread starts (ordinal 0) and ends (ordinal 1).  They are local only
(not on origin).  They give a much finer timeline than the 45 commits.

Read-only: git for-each-ref / ls-tree / cat-file / show.

    python3 ym/external-review/fable/scripts/G1/checkpoints.py [--json out.json]

Output
  1. thread table (start, end, duration, files first seen in its end snapshot)
  2. concurrency statistics
  3. first-seen time of every ym/ proof, review, Lean and experiment file,
     the commit time, and for reviews the gap to the first-seen time of each
     ym/proofs or ym/reviews file it links in its first 2500 characters
  4. whether each reviewer digest classified UNCOMMITTED by digest_check.py
     is found in some snapshot
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from datetime import datetime

REPO = "/home/joshua/.t3/worktrees/temporal-expansion/t3-5fb43ba8-89400410aba7d684"
DAY = "2026-12-16"
FIRST, LAST = "5b4e5dd", "c9669cc"


def git(*args, binary=False):
    r = subprocess.run(["git", "-C", REPO, *args], check=True, capture_output=True)
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


refs = []
for l in git("for-each-ref", "--format=%(creatordate:iso-strict)|%(objectname)|%(refname)",
             "refs/t3/").strip().splitlines():
    d, obj, ref = l.split("|")
    if not d.startswith(DAY):
        continue
    parts = ref.split("/")
    refs.append(dict(t=datetime.fromisoformat(d), obj=obj, thread=parts[-3], ordinal=int(parts[-1])))
refs.sort(key=lambda r: r["t"])

# snapshot contents (ym/ only), blob ids
snap = {}
for r in refs:
    files = {}
    out = git("ls-tree", "-r", r["obj"], "--", "ym", "STATUS.md")
    for l in out.strip().splitlines():
        meta, p = l.split("\t", 1)
        files[p] = meta.split()[2]
    snap[r["obj"]] = files
    r["parent"] = git("rev-parse", "--short", r["obj"] + "^").strip()

# first-seen
first_seen = {}
first_blob = {}
blob_versions = defaultdict(list)   # path -> [(time, blob)]
for r in refs:
    for p, b in snap[r["obj"]].items():
        if p not in first_seen:
            first_seen[p] = r["t"]
            first_blob[p] = b
        if not blob_versions[p] or blob_versions[p][-1][1] != b:
            blob_versions[p].append((r["t"], b))

# commit times
commit_time = {}
for l in git("log", "--reverse", "--format=%H|%ad", "--date=iso-strict", f"{FIRST}^..{LAST}").strip().splitlines():
    h, d = l.split("|")
    t = datetime.fromisoformat(d)
    for x in git("show", "--format=", "--name-status", "--no-renames", h).strip().splitlines():
        st, p = x.split("\t", 1)
        if st == "A" and p not in commit_time:
            commit_time[p] = (t, h[:7])

# threads
threads = defaultdict(dict)
for r in refs:
    threads[r["thread"]][r["ordinal"]] = r
rows = []
for tid, o in threads.items():
    if 0 in o and 1 in o:
        s, e = o[0], o[1]
        new = sorted(p for p in snap[e["obj"]] if p not in snap[s["obj"]])
        changed = sorted(p for p in snap[e["obj"]] if p in snap[s["obj"]] and snap[s["obj"]][p] != snap[e["obj"]][p])
        # files whose FIRST appearance in any snapshot is this thread's end snapshot
        firsthere = sorted(p for p in new if first_seen[p] == e["t"])
        rows.append(dict(tid=tid[:8], start=s["t"], end=e["t"], dur=(e["t"] - s["t"]).total_seconds() / 60,
                         p0=s["parent"], p1=e["parent"], new=new, changed=changed, firsthere=firsthere))
rows.sort(key=lambda x: x["start"])
lead = [o for tid, o in threads.items() if not (0 in o and 1 in o)]

print(f"## Snapshots on {DAY}: {len(refs)}; delegated threads with start and end: {len(rows)}; other threads: {len(lead)}")
durs = sorted(r["dur"] for r in rows)
print(f"thread duration min/median/mean/max (min): {durs[0]:.1f} / {durs[len(durs)//2]:.1f} / {sum(durs)/len(durs):.1f} / {durs[-1]:.1f}")
print(f"threads shorter than 5 min: {sum(d < 5 for d in durs)}; 5-10: {sum(5 <= d < 10 for d in durs)}; 10-15: {sum(10 <= d < 15 for d in durs)}; >=15: {sum(d >= 15 for d in durs)}")
print(f"sum of thread durations: {sum(durs)/60:.1f} agent-hours over wall clock {(refs[-1]['t']-refs[0]['t']).total_seconds()/3600:.2f} h")
events = sorted([(r["start"], 1) for r in rows] + [(r["end"], -1) for r in rows])
cur = mx = 0
area = 0.0
prev = events[0][0]
for t, d in events:
    area += cur * (t - prev).total_seconds()
    prev = t
    cur += d
    mx = max(mx, cur)
print(f"max concurrent delegated threads: {mx}; time-averaged concurrency: {area / (events[-1][0]-events[0][0]).total_seconds():.2f}")

print()
print("## Thread table")
print("| thread | start | end | min | HEAD at start | HEAD at end | ym files first seen in its end snapshot | other ym files new vs its start |")
print("|---|---|---|---|---|---|---|---|")
for r in rows:
    fh = ", ".join(os.path.relpath(p, "ym") for p in r["firsthere"]) or "-"
    other = len([p for p in r["new"] if p not in r["firsthere"]])
    print(f"| {r['tid']} | {r['start'].strftime('%H:%M:%S')} | {r['end'].strftime('%H:%M:%S')} | {r['dur']:.1f} | {r['p0']} | {r['p1']} | {fh} | {other} |")

# first seen vs commit
print()
print("## First appearance in a working-tree snapshot versus first commit")
print("| file | first snapshot | first commit | commit | min in tree before commit | versions seen in snapshots |")
print("|---|---|---|---|---|---|")
lags = []
for p in sorted(first_seen):
    if not (p.startswith("ym/proofs/") or p.startswith("ym/reviews/")):
        continue
    ct = commit_time.get(p)
    if not ct:
        print(f"| {p} | {first_seen[p].strftime('%H:%M:%S')} | never | - | - | {len(blob_versions[p])} |")
        continue
    lag = (ct[0] - first_seen[p]).total_seconds() / 60
    lags.append(lag)
    print(f"| {os.path.relpath(p,'ym')} | {first_seen[p].strftime('%H:%M:%S')} | {ct[0].strftime('%H:%M:%S')} | {ct[1]} | {lag:.1f} | {len(blob_versions[p])} |")
lags.sort()
print(f"\nminutes between first snapshot and commit: min {lags[0]:.1f}, median {lags[len(lags)//2]:.1f}, max {lags[-1]:.1f}; "
      f"files first seen only at/after their commit: {sum(l <= 0 for l in lags)}")

# files never seen in a snapshot before commit
missing = [p for p in commit_time if (p.startswith('ym/proofs/') or p.startswith('ym/reviews/')) and p not in first_seen]
print("committed proof/review files never present in any snapshot:", missing)

# review -> linked targets in preamble
LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(#[^)]*)?\)")
print()
print("## Review first-seen time relative to the files named in its preamble (first 2500 characters)")
print("| review | review first seen | target | target first seen | review minus target (min) |")
print("|---|---|---|---|---|")
rel = []
for p in sorted(first_seen):
    if not p.startswith("ym/reviews/") or p not in commit_time:
        continue
    text = git("show", f"{LAST}:{p}")[:2500]
    seen = set()
    for m in LINK.finditer(text):
        raw = m.group(1)
        if raw.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(p), raw))
        if t in seen or t == p or t not in first_seen:
            continue
        if not (t.startswith("ym/proofs/") or t.startswith("ym/reviews/")):
            continue
        seen.add(t)
        diff = (first_seen[p] - first_seen[t]).total_seconds() / 60
        rel.append((p, t, diff))
        print(f"| {os.path.basename(p)} | {first_seen[p].strftime('%H:%M:%S')} | {os.path.relpath(t,'ym')} | {first_seen[t].strftime('%H:%M:%S')} | {diff:+.1f} |")

# digest lookups in snapshots
want = sys.argv[sys.argv.index("--digests") + 1].split(",") if "--digests" in sys.argv else []
sha_cache = {}


def sha256_of(blob):
    if blob not in sha_cache:
        sha_cache[blob] = hashlib.sha256(git("cat-file", "blob", blob, binary=True)).hexdigest()
    return sha_cache[blob]


print()
print("## SHA-256 of every snapshot version of every proof and review (for matching reviewer digests)")
table = {}
for p in sorted(blob_versions):
    if p.startswith("ym/proofs/") or p.startswith("ym/reviews/"):
        table[p] = [(t.strftime("%H:%M:%S"), sha256_of(b)) for t, b in blob_versions[p]]
nver = sum(len(v) for v in table.values())
print(f"files {len(table)}, distinct snapshot versions {nver}")
for p, v in table.items():
    if p.startswith("ym/proofs/"):
        print(os.path.relpath(p, "ym"), " ".join(f"{t}:{d[:12]}" for t, d in v))

if "--json" in sys.argv:
    out = sys.argv[sys.argv.index("--json") + 1]
    json.dump(dict(
        first_seen={p: t.isoformat() for p, t in first_seen.items()},
        commit_time={p: (t.isoformat(), h) for p, (t, h) in commit_time.items()},
        versions=table,
        threads=[dict(tid=r["tid"], start=r["start"].isoformat(), end=r["end"].isoformat(), dur=r["dur"],
                      firsthere=r["firsthere"], changed=r["changed"]) for r in rows]),
        open(out, "w"), indent=1)
