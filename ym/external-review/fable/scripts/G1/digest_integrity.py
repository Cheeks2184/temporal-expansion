#!/usr/bin/env python3
"""G1 process audit: are the SHA-256 digests quoted by internal reviewers real?

Every digest quoted in ym/reviews (64 hex, or back-ticked prefix of 12..63 hex;
40-hex git ids skipped) is looked up in
  (a) every committed version of every file in commits 5b4e5dd..c9669cc,
  (b) every version of every file under ym/ and the root state files in the
      local working-tree snapshots of 16 December (refs/t3/...checkpoints),
  (c) the external artifact digests pinned in ym/sources/audit.py.
Anything else is reported as unresolved (it may be an external PDF that the
reviewer hashed, which this script cannot check offline).

Read-only.
    python3 ym/external-review/fable/scripts/G1/digest_integrity.py
"""
import glob
import hashlib
import os
import re
import subprocess
from collections import Counter

REPO = "/home/joshua/.t3/worktrees/temporal-expansion/t3-5fb43ba8-89400410aba7d684"
os.chdir(REPO)


def git(*args, binary=False):
    r = subprocess.run(["git", "-C", REPO, *args], check=True, capture_output=True)
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


blobs = {}        # blob id -> set(paths)
src = {}          # blob id -> "committed" / "snapshot"
for h in git("log", "--format=%H", "5b4e5dd^..c9669cc").split():
    for l in git("ls-tree", "-r", h, "--", "ym", "STATUS.md", "AGENTS.md", "ROADMAP.md", "README.md").strip().splitlines():
        meta, p = l.split("\t", 1)
        b = meta.split()[2]
        blobs.setdefault(b, set()).add(p)
        src[b] = "committed"
for l in git("for-each-ref", "--format=%(creatordate:short)|%(objectname)", "refs/t3/").strip().splitlines():
    d, obj = l.split("|")
    if d != "2026-12-16":
        continue
    for x in git("ls-tree", "-r", obj, "--", "ym", "STATUS.md", "AGENTS.md", "ROADMAP.md", "README.md").strip().splitlines():
        meta, p = x.split("\t", 1)
        b = meta.split()[2]
        blobs.setdefault(b, set()).add(p)
        src.setdefault(b, "snapshot")
digest = {hashlib.sha256(git("cat-file", "blob", b, binary=True)).hexdigest(): b for b in blobs}
external = set(re.findall(r"\b[0-9a-f]{64}\b", open("ym/sources/audit.py").read()))

DIG = re.compile(r"(?<![0-9a-f])([0-9a-f]{64})(?![0-9a-f])|`([0-9a-f]{12,63})`")
seen = {}
for f in sorted(glob.glob("ym/reviews/*.md")):
    for m in DIG.finditer(open(f).read()):
        d = m.group(1) or m.group(2)
        if len(d) == 40:
            continue
        seen.setdefault(d, set()).add(os.path.basename(f))
cls = Counter()
unres = []
for d, fs in seen.items():
    hit = [k for k in digest if k.startswith(d)]
    if hit:
        cls["project file, " + src[digest[hit[0]]] + " version"] += 1
    elif any(e.startswith(d) for e in external):
        cls["external artifact pinned in sources/audit.py"] += 1
    else:
        cls["unresolved (not a project file version; possibly an external document)"] += 1
        unres.append((d[:16], sorted(fs)))
print("distinct digests quoted in ym/reviews:", len(seen))
for k, v in cls.most_common():
    print(f"  {v:4d}  {k}")
print()
print("unresolved digests and the reviews quoting them:")
for d, fs in unres:
    print(f"  {d}  {', '.join(fs)}")
