#!/usr/bin/env python3
"""G1 process audit: do the digests recorded by internal reviewers identify a
text that is preserved in the repository?

Read-only (git log / git show only).

Each internal review usually says "I examined [file](path) at SHA-256 `...`".
This script pairs every digest quoted in a review (64 hex, or a back-ticked
prefix of 12..63 hex) with the nearest preceding Markdown link (within 400
characters) whose target resolves to a file under ym/.  It then compares the
digest with the SHA-256 of every committed version of that target in commits
5b4e5dd..c9669cc and classifies the pair:

  FINAL      digest == text of the target at c9669cc (review covers final text)
  EARLIER    digest == an earlier committed version; the target changed later
  UNCOMMITTED digest matches no committed version of the target: the reviewed
             draft was never committed, the committed text differs from it
  OTHERFILE  digest matches a committed version of a different ym/ file
             (link pairing ambiguity); reported separately

    python3 ym/external-review/fable/scripts/G1/digest_check.py
"""
import hashlib
import os
import re
import subprocess
from collections import defaultdict, Counter

REPO = "/home/joshua/.t3/worktrees/temporal-expansion/t3-5fb43ba8-89400410aba7d684"
FIRST, LAST = "5b4e5dd", "c9669cc"


def git(*args, binary=False):
    r = subprocess.run(["git", "-C", REPO, *args], check=True, capture_output=True)
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


commits = git("log", "--reverse", "--format=%H|%ad", "--date=format:%H:%M",
              f"{FIRST}^..{LAST}").strip().splitlines()
order, ctime, by_idx = {}, {}, {}
for i, l in enumerate(commits, 1):
    h, t = l.split("|")
    order[h] = i
    ctime[i] = t
    by_idx[i] = h[:7]

versions = defaultdict(list)       # path -> [(commit idx, sha256)]
where = defaultdict(list)          # sha256 -> [(path, idx)]
for h, i in order.items():
    for l in git("show", "--format=", "--name-status", "--no-renames", h).strip().splitlines():
        st, p = l.split("\t", 1)
        if st == "D" or not (p.startswith("ym/") or p in ("STATUS.md", "AGENTS.md", "ROADMAP.md")):
            continue
        d = hashlib.sha256(git("show", f"{h}:{p}", binary=True)).hexdigest()
        versions[p].append((i, d))
        where[d].append((p, i))

LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(#[^)]*)?\)")
DIG = re.compile(r"(?<![0-9a-f])([0-9a-f]{64})(?![0-9a-f])|`([0-9a-f]{12,63})`")

pairs = []
for p in sorted(x for x in versions if x.startswith("ym/reviews/")):
    text = git("show", f"{LAST}:{p}")
    first_commit = versions[p][0][0]
    for m in DIG.finditer(text):
        d = m.group(1) or m.group(2)
        if len(d) == 40:      # git commit ids of this or external repositories
            continue
        if any(c.startswith(d) for c in order):
            continue
        window = text[max(0, m.start() - 400):m.start()]
        links = list(LINK.finditer(window))
        target = None
        if links:
            raw = links[-1].group(1)
            if not raw.startswith("http"):
                target = os.path.normpath(os.path.join(os.path.dirname(p), raw))
        matches = [k for k in where if k.startswith(d)]
        if target in versions:
            tv = versions[target]
            final = tv[-1][1]
            hit = [(i, k) for i, k in tv if k.startswith(d)]
            if hit and final.startswith(d):
                cls = "FINAL"
            elif hit:
                cls = "EARLIER"
            elif matches:
                cls = "OTHERFILE"
                target = where[matches[0]][0][0] + " (digest belongs to this file)"
            else:
                cls = "UNCOMMITTED"
        elif matches:
            cls = "OTHERFILE"
            t2 = where[matches[0]][0][0]
            fin = versions[t2][-1][1]
            target = t2 + (" [final]" if fin == matches[0] else " [earlier version]")
        else:
            cls = "EXTERNAL-OR-UNKNOWN"
        pairs.append((p, first_commit, target, d[:12], cls))

seen = set()
uniq = []
for x in pairs:
    key = (x[0], x[2], x[3])
    if key not in seen:
        seen.add(key)
        uniq.append(x)

cnt = Counter(x[4] for x in uniq)
print("## Unique (review, target, digest) pairs:", len(uniq))
for k, v in cnt.most_common():
    print(f"{k}: {v}")

for cls in ("UNCOMMITTED", "EARLIER"):
    print()
    print(f"## {cls}")
    print("| review (first commit #, time) | target | digest | target first committed (#, time) | target versions |")
    print("|---|---|---|---|---|")
    for p, fc, t, d, c in uniq:
        if c != cls:
            continue
        tv = versions[t]
        print(f"| {p.split('/')[-1]} (#{fc}, {ctime[fc]}) | {t} | {d} | #{tv[0][0]} {ctime[tv[0][0]]} | "
              + ", ".join(f"#{i}:{k[:8]}" for i, k in tv) + " |")

print()
print("## Targets whose only reviewed digests are UNCOMMITTED (no reviewer digest equals any committed text)")
by_target = defaultdict(set)
for p, fc, t, d, c in uniq:
    if t in versions:
        by_target[t].add(c)
for t in sorted(by_target):
    if t.startswith("ym/proofs/") or t.startswith("ym/reviews/"):
        s = by_target[t]
        if "FINAL" not in s and "EARLIER" not in s:
            print(t, sorted(s))

print()
print("## Proof files (ym/proofs) by strongest digest evidence")
for t in sorted(x for x in versions if x.startswith("ym/proofs/")):
    s = by_target.get(t, set())
    tv = versions[t]
    status = "FINAL text reviewed" if "FINAL" in s else (
        "only an EARLIER committed text reviewed" if "EARLIER" in s else (
            "only UNCOMMITTED drafts reviewed" if "UNCOMMITTED" in s else "no digest quoted by any review"))
    print(f"{t.split('/')[-1]:28s} versions {len(tv)} -> {status}")

print()
print("## EXTERNAL-OR-UNKNOWN digests (count by digest)")
for d, n in Counter(x[3] for x in uniq if x[4] == "EXTERNAL-OR-UNKNOWN").most_common():
    print(d, n)
